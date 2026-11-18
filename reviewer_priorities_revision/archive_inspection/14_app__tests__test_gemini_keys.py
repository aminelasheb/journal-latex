"""Offline budget/rotation tests. No real keys or Gemini calls are used."""

import ast
import contextlib
import hashlib
import io
import sqlite3
import tempfile
import unittest
from collections import Counter
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
from types import SimpleNamespace
from typing import Optional
from unittest.mock import Mock

from gemini_keys import DailyKeyLimitReached, GeminiKeyPool, load_api_keys


class KeyPoolTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.directory = Path(self.temp.name)
        self.keys_path = self.directory / "keys.txt"
        self.usage_path = self.directory / "usage.sqlite3"
        self.keys_path.write_text("fake-key-1\nfake-key-2\n", encoding="utf-8")
        self.day = "2026-11-08"
        # Avoid logging each of the hundreds of simulated attempts.
        self.output = contextlib.redirect_stdout(io.StringIO())
        self.output.__enter__()
        self.addCleanup(self.output.__exit__, None, None, None)

    def pool(self, factory=None):
        return GeminiKeyPool(
            self.keys_path, self.usage_path,
            client_factory=factory or (lambda key: SimpleNamespace(key=key, close=Mock())),
            day_provider=lambda: self.day,
        )

    def test_sixteen_keys_allow_exactly_twenty_attempts_each(self):
        self.keys_path.write_text(
            "\n".join(f"fake-key-{n}" for n in range(16)), encoding="utf-8")
        pool = self.pool()
        clients = [pool.acquire_client().key for _ in range(320)]
        self.assertEqual(Counter(clients), {f"fake-key-{n}": 20 for n in range(16)})
        self.assertEqual(clients[:20], ["fake-key-0"] * 20)
        self.assertEqual(clients[20:40], ["fake-key-1"] * 20)
        with self.assertRaises(DailyKeyLimitReached):
            pool.acquire_client()

    def test_restart_resumes_used_key_and_counter(self):
        first = self.pool()
        for _ in range(19):
            first.acquire_client()
        restarted = self.pool()
        self.assertEqual(restarted.acquire_client().key, "fake-key-1")
        self.assertEqual(restarted.acquire_client().key, "fake-key-2")

    def test_new_day_replenishes_budgets(self):
        pool = self.pool()
        for _ in range(40):
            pool.acquire_client()
        with self.assertRaises(DailyKeyLimitReached):
            pool.acquire_client()
        self.day = "2026-11-09"
        self.assertEqual(pool.acquire_client().key, "fake-key-1")

    def test_comments_duplicates_bom_and_blank_lines(self):
        self.keys_path.write_text(
            "\ufeff# comment\n\n fake-key-1 \nfake-key-1\nfake-key-2\n", encoding="utf-8")
        self.assertEqual(load_api_keys(self.keys_path), ["fake-key-1", "fake-key-2"])
        self.keys_path.write_text("# no keys\n", encoding="utf-8")
        with self.assertRaises(ValueError):
            load_api_keys(self.keys_path)

    def test_key_reordering_does_not_reset_counter(self):
        pool = self.pool()
        for _ in range(20):
            pool.acquire_client()
        self.keys_path.write_text("fake-key-2\nfake-key-1\n", encoding="utf-8")
        restarted = self.pool()
        for _ in range(20):
            self.assertEqual(restarted.acquire_client().key, "fake-key-2")
        with self.assertRaises(DailyKeyLimitReached):
            restarted.acquire_client()

    def test_database_stores_fingerprints_and_redacts_errors(self):
        pool = self.pool()
        pool.acquire_client()
        with contextlib.closing(sqlite3.connect(self.usage_path)) as connection:
            rows = connection.execute("SELECT day, key_id, requests FROM daily_usage").fetchall()
        self.assertEqual(rows, [(self.day, hashlib.sha256(b"fake-key-1").hexdigest(), 1)])
        raw = self.usage_path.read_bytes()
        self.assertNotIn(b"fake-key-1", raw)
        self.assertEqual(pool.redact_error(Exception("bad fake-key-1")), "bad [REDACTED]")

    def test_concurrent_reservations_share_budget(self):
        # Independent pool objects simulate separate pipeline processes.
        pools = [self.pool() for _ in range(4)]

        def attempt(index):
            try:
                return pools[index % len(pools)].acquire_client().key
            except DailyKeyLimitReached:
                return "exhausted"

        with ThreadPoolExecutor(max_workers=4) as executor:
            results = list(executor.map(attempt, range(48)))
        self.assertEqual(Counter(results), {
            "fake-key-1": 20, "fake-key-2": 20, "exhausted": 8})

    def test_corrupt_database_is_not_silently_reset(self):
        self.usage_path.write_bytes(b"invalid database")
        with self.assertRaises(sqlite3.DatabaseError):
            self.pool()
        self.assertEqual(self.usage_path.read_bytes(), b"invalid database")

    def generator(self):
        # Load only the caller function: the Gemini SDK is optional for offline
        # tests, and importing the pipeline otherwise creates output folders.
        path = Path(__file__).resolve().parents[1] / "extraction-gemini-vision.py"
        tree = ast.parse(path.read_text(encoding="utf-8-sig"))
        tree.body = [node for node in tree.body
                     if isinstance(node, ast.FunctionDef) and node.name == "generate_with_backoff"]
        namespace = {
            "GeminiKeyPool": GeminiKeyPool, "DailyKeyLimitReached": DailyKeyLimitReached,
            "Optional": Optional, "MODEL_NAME": "fake-model", "POST_SUCCESS_PAUSE": 0,
            "allow_request": Mock(), "time": SimpleNamespace(sleep=Mock()),
        }
        exec(compile(tree, str(path), "exec"), namespace)
        return namespace["generate_with_backoff"], namespace

    def test_retry_consumes_slot_and_rotates_at_twenty(self):
        calls = []

        def factory(key):
            def generate_content(**kwargs):
                calls.append(key)
                if len(calls) == 1:
                    raise RuntimeError("quota exceeded")
                return SimpleNamespace(text="[]")
            return SimpleNamespace(models=SimpleNamespace(generate_content=generate_content))

        pool = self.pool(factory)
        for _ in range(19):
            pool.acquire_client()
        generate, _ = self.generator()
        self.assertEqual(generate(pool, ["fake-content"]), "[]")
        self.assertEqual(calls, ["fake-key-1", "fake-key-2"])

    def test_daily_exhaustion_is_not_retried(self):
        pool = self.pool()
        for _ in range(40):
            pool.acquire_client()
        generate, namespace = self.generator()
        with self.assertRaises(DailyKeyLimitReached):
            generate(pool, ["fake-content"])
        namespace["time"].sleep.assert_not_called()

    def test_clients_are_reused_and_closed(self):
        factory = Mock(side_effect=lambda key: SimpleNamespace(key=key, close=Mock()))
        pool = self.pool(factory)
        first = pool.acquire_client()
        self.assertIs(first, pool.acquire_client())
        factory.assert_called_once_with("fake-key-1")
        pool.close()
        first.close.assert_called_once_with()

    def test_older_sdk_without_close_is_supported(self):
        pool = self.pool(factory=lambda key: SimpleNamespace(key=key))
        pool.acquire_client()
        pool.close()


if __name__ == "__main__":
    unittest.main()

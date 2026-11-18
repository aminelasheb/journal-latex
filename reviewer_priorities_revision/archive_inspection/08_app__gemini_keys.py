"""Rotate Gemini keys with a persistent, atomic daily request budget."""

import hashlib
import sqlite3
from contextlib import closing
from datetime import datetime
from pathlib import Path
from zoneinfo import ZoneInfo


class DailyKeyLimitReached(RuntimeError):
    """No configured key has any requests left today."""


def load_api_keys(path):
    """Read one key per line, ignoring blank lines, comments and duplicates."""
    keys = []
    seen = set()
    for line in Path(path).read_text(encoding="utf-8-sig").splitlines():
        key = line.strip()
        if not key or key.startswith("#") or key in seen:
            continue
        keys.append(key)
        seen.add(key)
    if not keys:
        raise ValueError("No API keys found in the configured key file.")
    return keys


class GeminiKeyPool:
    """Reserve attempts before sending them, including retries and failures.

    Counters use key fingerprints rather than key text. SQLite transactions
    share the budget across restarts and simultaneous pipeline processes.
    Days follow Gemini's midnight reset in America/Los_Angeles.
    """

    def __init__(self, keys_path, usage_path, client_factory, max_per_day=20,
                 day_provider=None):
        if max_per_day < 1:
            raise ValueError("max_per_day must be positive.")
        self.keys = load_api_keys(keys_path)
        self.usage_path = Path(usage_path)
        self.client_factory = client_factory
        self.max_per_day = max_per_day
        self._clients = {}
        if day_provider is None:
            timezone = ZoneInfo("America/Los_Angeles")
            day_provider = lambda: datetime.now(timezone).date().isoformat()
        self.day_provider = day_provider
        with closing(sqlite3.connect(self.usage_path)) as connection:
            with connection:
                connection.execute("""
                    CREATE TABLE IF NOT EXISTS daily_usage (
                        day TEXT NOT NULL,
                        key_id TEXT NOT NULL,
                        requests INTEGER NOT NULL CHECK (requests >= 0),
                        PRIMARY KEY (day, key_id)
                    )
                """)

    def acquire_client(self):
        """Consume one slot and return the corresponding authenticated client.

        Reserve before network activity: an interrupted request must not be
        sent again for free after a restart. Never reset an unreadable database.
        """
        with closing(sqlite3.connect(self.usage_path)) as connection:
            with connection:
                connection.execute("BEGIN IMMEDIATE")
                day = self.day_provider()
                for index, key in enumerate(self.keys, start=1):
                    key_id = hashlib.sha256(key.encode("utf-8")).hexdigest()
                    row = connection.execute(
                        "SELECT requests FROM daily_usage WHERE day=? AND key_id=?",
                        (day, key_id),
                    ).fetchone()
                    used = row[0] if row else 0
                    if used >= self.max_per_day:
                        continue
                    connection.execute("""
                        INSERT INTO daily_usage (day, key_id, requests)
                        VALUES (?, ?, 1)
                        ON CONFLICT(day, key_id) DO UPDATE
                        SET requests = requests + 1
                    """, (day, key_id))
                    break
                else:
                    raise DailyKeyLimitReached(
                        f"Daily limit reached: {len(self.keys)} keys x "
                        f"{self.max_per_day} attempts. Retry after midnight "
                        "America/Los_Angeles."
                    )

        if key_id not in self._clients:
            self._clients[key_id] = self.client_factory(key)
        print(f"[API] Key {index}/{len(self.keys)}: "
              f"attempt {used + 1}/{self.max_per_day} today.")
        return self._clients[key_id]

    def redact_error(self, error):
        message = str(error)
        for key in self.keys:
            message = message.replace(key, "[REDACTED]")
        return message

    def close(self):
        for client in self._clients.values():
            # google-genai 1.10 has no public close(); newer versions do.
            close = getattr(client, "close", None)
            if callable(close):
                close()
        self._clients.clear()


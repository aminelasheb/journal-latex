"""Verify subprocess isolation and incomplete extraction detection."""

import json
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

import fitz
import pipeline


class PipelineTests(unittest.TestCase):
    def setUp(self):
        temporary = tempfile.TemporaryDirectory()
        self.addCleanup(temporary.cleanup)
        self.root = Path(temporary.name)
        self.pdf = self.root / "input.pdf"
        with fitz.open() as pdf:
            pdf.new_page()
            pdf.save(self.pdf)
        self.work = self.root / "isolated-job"
        self.keys = self.root / "keys.txt"
        self.keys.write_text("fake-key", encoding="utf-8")
        self.model = self.root / "model.pt"
        self.model.touch()
        self.patch_keys = patch.object(pipeline, "API_KEYS_PATH", self.keys)
        self.patch_model = patch.object(pipeline, "YOLO_MODEL_PATH", self.model)
        self.patch_keys.start()
        self.patch_model.start()
        self.addCleanup(self.patch_keys.stop)
        self.addCleanup(self.patch_model.stop)

    def test_every_stage_uses_the_same_isolated_workspace(self):
        def stage(command, **options):
            name = Path(command[1]).name
            self.assertEqual(options["cwd"], self.work.resolve())
            self.assertEqual(options["env"]["PIPELINE_WORK_DIR"], str(self.work.resolve()))
            self.assertEqual(options["env"]["PIPELINE_STYLE_MODE"], "false")
            if name == "extraction-gemini-vision.py":
                (self.work / "extractionOut/page_1.json").write_text("[]", encoding="utf-8")
            if name == "classify_extractions.py":
                self.assertEqual(command[-1], str(self.work / "extraction-classification-out"))
        with patch.object(pipeline.subprocess, "run", side_effect=stage) as run:
            result = pipeline.run_pipeline(self.pdf, self.work)
        self.assertEqual(run.call_count, 7)
        self.assertEqual(result, self.work / "extraction-classification-out")

    def test_missing_page_cannot_be_reported_as_success(self):
        with patch.object(pipeline.subprocess, "run"):
            with self.assertRaisesRegex(ValueError, "Missing or invalid"):
                pipeline.run_pipeline(self.pdf, self.work)

    def test_invalid_resource_or_range_does_not_clear_previous_results(self):
        existing = self.work / "extraction-classification-out"
        existing.mkdir(parents=True)
        saved = existing / "page_1.json"
        saved.write_text("preserve this", encoding="utf-8")
        with self.assertRaises(ValueError):
            pipeline.run_pipeline(self.pdf, self.work, first_page=2)
        self.assertEqual(saved.read_text(), "preserve this")
        self.model.unlink()
        with self.assertRaises(FileNotFoundError):
            pipeline.run_pipeline(self.pdf, self.work)
        self.assertEqual(saved.read_text(), "preserve this")


if __name__ == "__main__":
    unittest.main()

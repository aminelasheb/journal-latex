"""API lifecycle, uploads and downloads, with no Gemini/network requests."""

import io
import json
import os
import tempfile
import time
import unittest
from pathlib import Path
from unittest.mock import Mock, patch
from uuid import uuid4
from zipfile import ZipFile

import fitz
from fastapi.testclient import TestClient

from extraction_service.app import create_app
from extraction_service.jobs import JobManager, timestamp
from extraction_service.runner import assemble_results


def pdf_bytes(pages=2, encrypted=False):
    with fitz.open() as document:
        for index in range(pages):
            page = document.new_page()
            page.insert_text((72, 72), f"Exercise page {index + 1}")
        options = {"encryption": fitz.PDF_ENCRYPT_AES_256, "owner_pw": "owner", "user_pw": "secret"} if encrypted else {}
        return document.tobytes(**options)


def fake_pipeline(directory, job, stop):
    output = directory / "extraction-classification-out"
    output.mkdir()
    for page in range(job["first_page"], job["last_page"] + 1):
        (output / f"page_{page}.json").write_text(json.dumps([{
            "id": f"p{page}_ex1", "type": "exercise", "classification": "RC",
            "images": False, "image_type": "none", "properties": {"instruction": "Écris."},
        }], ensure_ascii=False), encoding="utf-8")
    (directory / "pipeline.log").write_text("Completed offline test", encoding="utf-8")
    return assemble_results(directory, job)


class ExtractionApiTests(unittest.TestCase):
    def setUp(self):
        temporary = tempfile.TemporaryDirectory()
        self.addCleanup(temporary.cleanup)
        self.storage = Path(temporary.name)

    def wait_finished(self, client, job_id):
        deadline = time.monotonic() + 5
        while time.monotonic() < deadline:
            job = client.get(f"/jobs/{job_id}").json()
            if job["status"] in ("succeeded", "failed"):
                return job
            time.sleep(0.01)
        self.fail("Job did not finish")

    def upload(self, client, **data):
        return client.post("/jobs", files={"file": ("manual.pdf", pdf_bytes(), "application/pdf")}, data=data)

    def test_swagger_and_multipart_openapi(self):
        with TestClient(create_app(self.storage, fake_pipeline)) as client:
            self.assertEqual(client.get("/docs").status_code, 200)
            self.assertTrue(client.get("/health").json()["worker_alive"])
            schema = client.get("/openapi.json").json()
            self.assertIn("multipart/form-data", schema["paths"]["/jobs"]["post"]["requestBody"]["content"])

    def test_upload_status_combined_json_original_page_names_and_zip(self):
        with TestClient(create_app(self.storage, fake_pipeline)) as client:
            submitted = self.upload(client)
            self.assertEqual(submitted.status_code, 202, submitted.text)
            job = self.wait_finished(client, submitted.json()["id"])
            self.assertEqual(job["status"], "succeeded")
            self.assertEqual(job["files"], ["page_1.json", "page_2.json"])
            self.assertEqual(job["processed_pages"], 2)
            result = client.get(job["result_url"])
            self.assertEqual(result.status_code, 200)
            self.assertEqual([x["classification"] for x in result.json()], ["RC", "RC"])
            self.assertIn("attachment", result.headers["content-disposition"])
            page = client.get(job["status_url"] + "/files/page_2.json")
            self.assertEqual(page.json()[0]["id"], "p2_ex1")
            self.assertIn("page_2.json", page.headers["content-disposition"])
            with ZipFile(io.BytesIO(client.get(job["archive_url"]).content)) as archive:
                self.assertEqual(set(archive.namelist()), {"result.json", "page_1.json", "page_2.json"})
            self.assertEqual(client.get(job["status_url"] + "/logs").status_code, 200)

    def test_page_range_style_and_input_are_passed_to_runner(self):
        runner = Mock(side_effect=fake_pipeline)
        with TestClient(create_app(self.storage, runner)) as client:
            accepted = self.upload(client, first_page="2", last_page="2", style_mode="true")
            job = self.wait_finished(client, accepted.json()["id"])
            self.assertEqual(job["files"], ["page_2.json"])
            directory, metadata, stop = runner.call_args.args
            self.assertEqual(directory.name, job["id"])
            self.assertTrue(metadata["style_mode"])
            with fitz.open(directory / "input.pdf") as pdf:
                self.assertEqual(len(pdf), 2)

    def test_jobs_are_isolated_and_persist_after_restart(self):
        runner = Mock(side_effect=fake_pipeline)
        app = create_app(self.storage, runner)
        with TestClient(app) as client:
            ids = [self.upload(client).json()["id"] for _ in range(2)]
            for job_id in ids:
                self.assertEqual(self.wait_finished(client, job_id)["status"], "succeeded")
        self.assertNotEqual(ids[0], ids[1])
        new_runner = Mock(side_effect=fake_pipeline)
        with TestClient(create_app(self.storage, new_runner)) as client:
            for job_id in ids:
                self.assertEqual(client.get(f"/jobs/{job_id}/result").status_code, 200)
        new_runner.assert_not_called()

    def test_running_download_is_conflict(self):
        def blocked(directory, job, stop):
            stop.wait(3)
            raise RuntimeError("Stopped test")
        with TestClient(create_app(self.storage, blocked)) as client:
            job_id = self.upload(client).json()["id"]
            self.assertEqual(client.get(f"/jobs/{job_id}/result").status_code, 409)

    def test_failed_job_has_error_and_no_download(self):
        def fail(*args):
            raise RuntimeError("Classification failed")
        with TestClient(create_app(self.storage, fail)) as client:
            job = self.wait_finished(client, self.upload(client).json()["id"])
            self.assertEqual(job["status"], "failed")
            self.assertIn("Classification", job["error"])
            self.assertEqual(client.get(job["result_url"]).status_code, 409)

    def test_invalid_encrypted_and_oversized_uploads_are_removed(self):
        runner = Mock()
        with TestClient(create_app(self.storage, runner)) as client:
            for content in [b"not a PDF", pdf_bytes(encrypted=True)]:
                response = client.post("/jobs", files={"file": ("x.pdf", content, "application/pdf")})
                self.assertEqual(response.status_code, 400)
            with patch.dict(os.environ, {"EXTRACTION_MAX_UPLOAD_MB": "0"}):
                self.assertEqual(self.upload(client).status_code, 413)
        runner.assert_not_called()
        self.assertEqual(list((self.storage / "jobs").iterdir()), [])

    def test_invalid_page_ranges_and_missing_upload_are_rejected(self):
        runner = Mock()
        with TestClient(create_app(self.storage, runner)) as client:
            for parameters in [{"first_page": "0"}, {"first_page": "3"},
                               {"first_page": "2", "last_page": "1"}, {"last_page": "99"}]:
                self.assertEqual(self.upload(client, **parameters).status_code, 422)
            self.assertEqual(client.post("/jobs").status_code, 422)
            with patch.dict(os.environ, {"EXTRACTION_MAX_PAGES": "1"}):
                self.assertEqual(self.upload(client).status_code, 422)
        runner.assert_not_called()

    def test_unknown_jobs_and_files_cannot_escape_storage(self):
        with TestClient(create_app(self.storage, fake_pipeline)) as client:
            self.assertEqual(client.get(f"/jobs/{uuid4()}").status_code, 404)
            self.assertEqual(client.get("/jobs/invalid-id").status_code, 422)
            job = self.wait_finished(client, self.upload(client).json()["id"])
            for filename in ["input.pdf", "job.json", "page_999.json", "..%2Finput.pdf"]:
                self.assertEqual(client.get(job["status_url"] + "/files/" + filename).status_code, 404)

    def test_restart_recovers_queued_and_marks_interrupted_job_failed(self):
        manager = JobManager(self.storage, fake_pipeline)
        ids = []
        for state in ["queued", "running"]:
            job_id = str(uuid4())
            ids.append(job_id)
            directory = manager.directory(job_id)
            directory.mkdir()
            (directory / "input.pdf").write_bytes(pdf_bytes())
            manager.write({
                "id": job_id, "status": state, "filename": "manual.pdf", "first_page": 1,
                "last_page": 2, "style_mode": False, "total_pages": 2,
                "created_at": timestamp(), "files": [], "error": None,
            })
        with TestClient(create_app(self.storage, fake_pipeline)) as client:
            self.assertEqual(self.wait_finished(client, ids[0])["status"], "succeeded")
            interrupted = client.get(f"/jobs/{ids[1]}").json()
            self.assertEqual(interrupted["status"], "failed")
            self.assertIn("restarted", interrupted["error"])

    def test_result_requires_all_pages_and_valid_classes(self):
        directory = self.storage / "job"
        output = directory / "extraction-classification-out"
        output.mkdir(parents=True)
        (output / "page_1.json").write_text('[{"type":"exercise","classification":"unknown"}]', encoding="utf-8")
        with self.assertRaises(ValueError):
            assemble_results(directory, {"first_page": 1, "last_page": 1})
        self.assertFalse((directory / "result.json").exists())
        (output / "page_1.json").write_text("[]", encoding="utf-8")
        with self.assertRaises(FileNotFoundError):
            assemble_results(directory, {"first_page": 1, "last_page": 2})
        self.assertFalse((directory / "result.json").exists())


if __name__ == "__main__":
    unittest.main()

"""Swagger REST API for the existing YOLO / Gemini / CamemBERT pipeline."""

import os
import shutil
from contextlib import asynccontextmanager
from pathlib import Path
from typing import Annotated, Literal
from uuid import UUID, uuid4

import fitz
from fastapi import FastAPI, File, Form, HTTPException, UploadFile
from fastapi.responses import FileResponse, RedirectResponse
from pydantic import BaseModel

from extraction_service.jobs import JobManager, timestamp
from extraction_service.runner import PipelineRunner


class JobResponse(BaseModel):
    id: str
    status: Literal["queued", "running", "succeeded", "failed"]
    filename: str
    first_page: int
    last_page: int
    style_mode: bool
    total_pages: int
    processed_pages: int
    created_at: str
    started_at: str | None = None
    finished_at: str | None = None
    error: str | None = None
    files: list[str]
    status_url: str
    result_url: str
    archive_url: str


def create_app(data_dir=None, runner=None):
    storage = Path(data_dir or os.environ.get("EXTRACTION_DATA_DIR", "service-data")).resolve()

    @asynccontextmanager
    async def lifespan(application):
        manager = JobManager(storage, runner if runner is not None else PipelineRunner())
        application.state.manager = manager
        manager.start()
        try:
            yield
        finally:
            manager.close()

    application = FastAPI(
        title="MALIN — Extraction Service / Lab", version="1.0.0",
        description=("Upload a school PDF, follow its processing and download classified exercise JSON. "
                     "Current pipeline: Ghostscript → PyMuPDF + YOLO → Gemini → CamemBERT. "
                     "Jobs are processed one at a time; submission returns immediately."),
        lifespan=lifespan,
    )

    def manager():
        return application.state.manager

    def get_job(job_id):
        try:
            return manager().read(str(job_id))
        except FileNotFoundError:
            raise HTTPException(404, "Unknown job.")

    def response(job):
        job = dict(job)
        prefix = f"/jobs/{job['id']}"
        job.update(
            status_url=prefix, result_url=prefix + "/result", archive_url=prefix + "/archive",
            processed_pages=len(list((manager().directory(job["id"]) /
                                      "extraction-classification-out").glob("page_*.json"))),
        )
        return job

    def completed(job_id):
        job = get_job(job_id)
        if job["status"] != "succeeded":
            raise HTTPException(409, f"Job is {job['status']}; results are not ready.")
        return job

    @application.get("/", include_in_schema=False)
    def index():
        return RedirectResponse("/docs")

    @application.get("/health", tags=["Service"])
    def health():
        if not manager().worker.is_alive():
            raise HTTPException(503, "Extraction worker is not running.")
        return {"status": "ok", "worker_alive": True}

    @application.post("/jobs", response_model=JobResponse, status_code=202, tags=["Extraction"],
                      summary="Upload a PDF and start extraction + classification")
    def submit(
        file: Annotated[UploadFile, File(description="Unencrypted PDF to process")],
        first_page: Annotated[int, Form(ge=1, description="First PDF page, starting at 1")] = 1,
        last_page: Annotated[int | None, Form(ge=1, description="Last PDF page; blank = end")] = None,
        style_mode: Annotated[bool, Form(description="Preserve text formatting")] = False,
    ):
        job_id = str(uuid4())
        directory = manager().directory(job_id)
        directory.mkdir()
        path = directory / "input.pdf"
        max_bytes = int(os.environ.get("EXTRACTION_MAX_UPLOAD_MB", "250")) * 1024 * 1024
        try:
            size = 0
            with path.open("wb") as destination:
                while chunk := file.file.read(1024 * 1024):
                    size += len(chunk)
                    if size > max_bytes:
                        raise HTTPException(413, "PDF exceeds the configured upload limit.")
                    destination.write(chunk)
            try:
                with fitz.open(path) as pdf:
                    if not pdf.is_pdf or pdf.needs_pass:
                        raise ValueError("An unencrypted PDF is required.")
                    pages = len(pdf)
            except Exception:
                raise HTTPException(400, "The file is not a readable, unencrypted PDF.")
            end = pages if last_page is None else last_page
            if not first_page <= end <= pages:
                raise HTTPException(422, "Page range is outside this PDF.")
            max_pages = int(os.environ.get("EXTRACTION_MAX_PAGES", "300"))
            if end - first_page + 1 > max_pages:
                raise HTTPException(422, "Requested page range exceeds the configured page limit.")
            job = {
                "id": job_id, "status": "queued", "filename": file.filename or "document.pdf",
                "first_page": first_page, "last_page": end, "style_mode": style_mode,
                "total_pages": end - first_page + 1, "created_at": timestamp(),
                "started_at": None, "finished_at": None, "files": [], "error": None,
            }
            manager().enqueue(job)
            return response(job)
        except Exception:
            # directory is generated here and is always a child of the job root.
            if directory.resolve().parent == manager().root:
                shutil.rmtree(directory)
            raise
        finally:
            file.file.close()

    @application.get("/jobs/{job_id}", response_model=JobResponse, tags=["Extraction"],
                     summary="Check job status and available page files")
    def status(job_id: UUID):
        return response(get_job(job_id))

    @application.get("/jobs/{job_id}/result", response_class=FileResponse, tags=["Downloads"],
                     summary="Download the final JSON combining all classified exercises")
    def result(job_id: UUID):
        completed(job_id)
        return FileResponse(manager().directory(job_id) / "result.json", media_type="application/json",
                            filename="result.json")

    @application.get("/jobs/{job_id}/files/{filename}", response_class=FileResponse, tags=["Downloads"],
                     summary="Download a classified page JSON under its original filename")
    def page_file(job_id: UUID, filename: str):
        job = completed(job_id)
        if filename not in job["files"] or Path(filename).name != filename:
            raise HTTPException(404, "Unknown output file.")
        return FileResponse(manager().directory(job_id) / "extraction-classification-out" / filename,
                            media_type="application/json", filename=filename)

    @application.get("/jobs/{job_id}/archive", response_class=FileResponse, tags=["Downloads"],
                     summary="Download page JSONs, combined result and illustrations as ZIP")
    def archive(job_id: UUID):
        completed(job_id)
        return FileResponse(manager().directory(job_id) / "results.zip", media_type="application/zip",
                            filename=f"extraction-{job_id}.zip")

    @application.get("/jobs/{job_id}/logs", response_class=FileResponse, tags=["Extraction"],
                     summary="Download the processing log")
    def logs(job_id: UUID):
        get_job(job_id)
        path = manager().directory(job_id) / "pipeline.log"
        if not path.is_file():
            raise HTTPException(409, "Processing has not started yet.")
        return FileResponse(path, media_type="text/plain", filename="pipeline.log")

    return application


app = create_app()

"""Run the real pipeline in a child process, then assemble downloads."""

import json
import os
import signal
import subprocess
import sys
import time
from pathlib import Path
from zipfile import ZIP_DEFLATED, ZipFile

from config import PROJECT_DIR
from classification.src.exercise_classifier import CLASS_NAMES


def assemble_results(job_dir, job):
    job_dir = Path(job_dir)
    outputs = job_dir / "extraction-classification-out"
    files = [f"page_{page}.json" for page in range(job["first_page"], job["last_page"] + 1)]
    exercises = []
    for filename in files:
        page = json.loads((outputs / filename).read_text(encoding="utf-8"))
        if not isinstance(page, list) or any(
            not isinstance(exercise, dict) or exercise.get("type") != "exercise"
            or exercise.get("classification") not in CLASS_NAMES for exercise in page
        ):
            raise ValueError(f"Invalid classified output: {filename}")
        exercises.extend(page)
    (job_dir / "result.json").write_text(
        json.dumps(exercises, ensure_ascii=False, indent=2) + "\n", encoding="utf-8",
    )
    with ZipFile(job_dir / "results.zip", "w", compression=ZIP_DEFLATED) as archive:
        archive.write(job_dir / "result.json", "result.json")
        for filename in files:
            archive.write(outputs / filename, filename)
        for crop in sorted((job_dir / "output/detImages/predict/crops").glob("*.png")):
            archive.write(crop, f"images/{crop.name}")
    return files


class PipelineRunner:
    def __call__(self, job_dir, job, stop):
        command = [
            sys.executable, "-u", str(PROJECT_DIR / "pipeline.py"),
            "--pdf", str(job_dir / "input.pdf"), "--work-dir", str(job_dir),
            "--first-page", str(job["first_page"]), "--last-page", str(job["last_page"]),
        ]
        if job["style_mode"]:
            command.append("--style")
        timeout = int(os.environ.get("PIPELINE_JOB_TIMEOUT_SECONDS", "7200"))
        with (job_dir / "pipeline.log").open("w", encoding="utf-8") as log:
            process = subprocess.Popen(
                command, stdout=log, stderr=subprocess.STDOUT,
                cwd=PROJECT_DIR, start_new_session=(os.name != "nt"),
                env={**os.environ, "PYTHONIOENCODING": "utf-8"},
            )
            started = time.monotonic()
            try:
                while process.poll() is None:
                    if stop.wait(0.5):
                        raise RuntimeError("Service stopped during processing; submit the PDF again.")
                    if time.monotonic() - started > timeout:
                        raise RuntimeError("PDF processing exceeded the configured time limit.")
                if process.returncode:
                    raise RuntimeError("Extraction failed. Consult this job's logs for details.")
            finally:
                if process.poll() is None:
                    if os.name == "nt":
                        subprocess.run(["taskkill", "/PID", str(process.pid), "/T", "/F"],
                                       stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
                    else:
                        os.killpg(process.pid, signal.SIGTERM)
                    try:
                        process.wait(timeout=5)
                    except subprocess.TimeoutExpired:
                        if os.name == "nt":
                            process.kill()
                        else:
                            os.killpg(process.pid, signal.SIGKILL)
                        process.wait(timeout=5)
        return assemble_results(job_dir, job)

"""One persistent queue and one worker per service container."""

import json
import os
import queue
import threading
from datetime import datetime, timezone
from pathlib import Path


def timestamp():
    return datetime.now(timezone.utc).isoformat()


class JobManager:
    def __init__(self, data_dir, runner):
        self.root = Path(data_dir).resolve() / "jobs"
        self.root.mkdir(parents=True, exist_ok=True)
        self.runner = runner
        self.queue = queue.Queue()
        self.stop = threading.Event()
        self.lock = threading.RLock()
        self.worker = None

    def directory(self, job_id):
        return self.root / str(job_id)

    def read(self, job_id):
        with self.lock:
            return json.loads((self.directory(job_id) / "job.json").read_text(encoding="utf-8"))

    def write(self, job):
        with self.lock:
            directory = self.directory(job["id"])
            temporary = directory / "job.json.tmp"
            temporary.write_text(json.dumps(job, ensure_ascii=False), encoding="utf-8")
            os.replace(temporary, directory / "job.json")

    def enqueue(self, job):
        self.write(job)
        self.queue.put(job["id"])

    def start(self):
        for path in sorted(self.root.glob("*/job.json")):
            job = json.loads(path.read_text(encoding="utf-8"))
            if job["status"] == "running":
                job.update(status="failed", error="Service restarted during processing; submit the PDF again.",
                           finished_at=timestamp())
                self.write(job)
            elif job["status"] == "queued":
                self.queue.put(job["id"])
        self.worker = threading.Thread(target=self._run, name="extraction-worker", daemon=True)
        self.worker.start()

    def _run(self):
        while not self.stop.is_set():
            try:
                job_id = self.queue.get(timeout=0.25)
            except queue.Empty:
                continue
            try:
                job = self.read(job_id)
                job.update(status="running", started_at=timestamp())
                self.write(job)
                try:
                    files = self.runner(self.directory(job_id), job, self.stop)
                    job.update(status="succeeded", files=files, error=None)
                except Exception as error:
                    job.update(status="failed", error=str(error))
                job["finished_at"] = timestamp()
                self.write(job)
            finally:
                self.queue.task_done()

    def close(self):
        self.stop.set()
        if self.worker is not None:
            self.worker.join(timeout=15)

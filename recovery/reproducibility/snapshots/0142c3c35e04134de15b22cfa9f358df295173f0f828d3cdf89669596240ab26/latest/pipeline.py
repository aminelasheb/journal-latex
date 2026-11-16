"""Portable extraction/classification pipeline with an isolated work directory."""

import argparse
import json
import os
import shutil
import subprocess
import sys
from pathlib import Path

from config import API_KEYS_PATH, PROJECT_DIR, YOLO_MODEL_PATH


STAGE_DIRECTORIES = (
    "files", "files_style", "files_images", "output", "files-out",
    "extractionOut", "extractionOutStyle", "extractionOutStyle_Cleaned",
    "extraction-classification-out",
)


def run_pipeline(pdf_path, work_dir, first_page=1, last_page=None, style_mode=False):
    import fitz

    pdf_path, work_dir = Path(pdf_path).resolve(), Path(work_dir).resolve()
    for resource in (pdf_path, API_KEYS_PATH, YOLO_MODEL_PATH):
        if not resource.is_file():
            raise FileNotFoundError(f"Required resource not found: {resource.name}")
    with fitz.open(pdf_path) as pdf:
        if not pdf.is_pdf or pdf.needs_pass:
            raise ValueError("An unencrypted PDF is required.")
        last_page = len(pdf) if last_page is None else last_page
        if not 1 <= first_page <= last_page <= len(pdf):
            raise ValueError("Invalid PDF page range.")
    # Validate resources before clearing only this run's known stage folders.
    work_dir.mkdir(parents=True, exist_ok=True)
    for name in STAGE_DIRECTORIES:
        target = work_dir / name
        if target.is_symlink() or target.resolve().parent != work_dir:
            raise ValueError("Unsafe work directory layout.")
        if target.exists():
            shutil.rmtree(target)
        target.mkdir()

    environment = os.environ.copy()
    environment.update({
        "PIPELINE_WORK_DIR": str(work_dir),
        "PIPELINE_STYLE_MODE": str(style_mode).lower(),
        "PYTHONUNBUFFERED": "1", "PYTHONIOENCODING": "utf-8",
    })

    def run(script, *args):
        print(f"[RUN] {script}", flush=True)
        subprocess.run(
            [sys.executable, str(PROJECT_DIR / script), *map(str, args)],
            cwd=work_dir, env=environment, check=True,
        )

    pages = ("false", first_page, last_page)
    run("pdfToImages.py", pdf_path, work_dir / "files", *pages)
    run("pdfToTxtStyle.py", pdf_path, work_dir / "files_style", *pages)
    run("detectImages.py")
    run("cropImages.py")
    run("drawBoxes.py")
    run("extraction-gemini-vision.py")
    extracted = work_dir / ("extractionOutStyle" if style_mode else "extractionOut")
    if style_mode:
        run("postprocessing.py")
        extracted = work_dir / "extractionOutStyle_Cleaned"
    # Do not report success when the Gemini script silently skipped a page.
    expected = [f"page_{page}.json" for page in range(first_page, last_page + 1)]
    for filename in expected:
        path = extracted / filename
        if not path.is_file() or not isinstance(json.loads(path.read_text(encoding="utf-8")), list):
            raise ValueError(f"Missing or invalid extracted page: {filename}")
    destination = work_dir / "extraction-classification-out"
    run("classify_extractions.py", "--input-dir", extracted, "--output-dir", destination)
    return destination


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--pdf", type=Path, required=True)
    parser.add_argument("--work-dir", type=Path, required=True)
    parser.add_argument("--first-page", type=int, default=1)
    parser.add_argument("--last-page", type=int)
    parser.add_argument("--style", action="store_true")
    args = parser.parse_args()
    try:
        run_pipeline(args.pdf, args.work_dir, args.first_page, args.last_page, args.style)
    except Exception as error:
        parser.exit(1, f"[ERR] {error}\n")


if __name__ == "__main__":
    main()

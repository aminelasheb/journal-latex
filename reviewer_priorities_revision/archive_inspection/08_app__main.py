"""
MALIN - extractionPipeline-TxtStyle

Hybrid Vision-Language Extraction for Inclusive and Accessible Educational Content

Authors:
    Mohamed Amine Lasheb
    Olivier Pons
    Isabelle Barbet
    Caroline Huron

Publication:
    Mohamed Amine Lasheb, Olivier Pons, Isabelle Barbet, Caroline Huron.
    "Hybrid Vision-Language Extraction for Inclusive and Accessible Educational Content."
    15th International Baltic Conference on Databases and Information Systems (DB&IS 2026),
    University of Tartu, Tartu, Estonia, June 2026, pp. 234-248.
    DOI: 10.1007/978-3-032-30863-4_15
    HAL: hal-05676837
"""

import os
import shutil
import subprocess
import sys
from pathlib import Path
from config import STYLE_MODE  # <--- add this

BASE_DIR = Path(__file__).resolve().parent

DIRS_TO_RESET = ["files", "files_style", "files_images", "output", "files-out", "extractionOutStyle", "extractionOut", "extractionOutStyle_Cleaned"]


def reset_directories():
    for directory in DIRS_TO_RESET:
        dir_path = BASE_DIR / directory
        shutil.rmtree(dir_path, ignore_errors=True)
        os.makedirs(dir_path, exist_ok=True)
        print(f"[OK] Reset: {dir_path}")


def run_script(script_name, *args):
    script_path = BASE_DIR / script_name

    if not script_path.exists():
        print(f"[ERR] Script not found: {script_path}")
        sys.exit(1)

    print(f"\n[RUN] Running {script_name}...")

    process = subprocess.Popen(
        [sys.executable, str(script_path), *map(str, args)],
        stdout=subprocess.PIPE,
        stderr=subprocess.STDOUT,
        text=True,
        encoding="utf-8",
        errors="replace"
    )

    for line in iter(process.stdout.readline, ''):
        if line:
            print(line, end="")
        else:
            break

    process.stdout.close()
    process.wait()

    if process.returncode == 0:
        print(f"[OK] {script_name} finished successfully")
    else:
        print(f"[ERR] {script_name} failed. Stopping pipeline.")
        sys.exit(1)


if __name__ == "__main__":

    # Portable CLI used by the REST service; no-argument execution below keeps
    # the original local configuration for existing users.
    if len(sys.argv) > 1:
        from pipeline import main as portable_main
        portable_main()
        sys.exit(0)

    pdf_path = Path(
        r"C:\Users\lasheb\Desktop\PFE\PFE\les manuels scolaires\MagnardCE22025.pdf"
    )

    # =========================
    # 🔧 CONTRÔLE DES PAGES
    # =========================
    ALL_PAGES = False          # True = tout le PDF, False = sous-ensemble
    FIRST_PAGE = 17            # 1-based
    LAST_PAGE = 18           # 1-based, inclus

    if ALL_PAGES:
        all_flag = "true"
        first_page = ""
        last_page = ""
    else:
        all_flag = "false"
        first_page = str(FIRST_PAGE)
        last_page = str(LAST_PAGE)
    # =========================

    reset_directories()

    # PDF -> images (Ghostscript)
    run_script(
        "pdfToImages.py",
        pdf_path,
        BASE_DIR / "files",
        all_flag,
        first_page,
        last_page
    )

    # PDF -> CSV style/texte (PyMuPDF)
    run_script(
        "pdfToTxtStyle.py",
        pdf_path,
        BASE_DIR / "files_style",
        all_flag,
        first_page,
        last_page
    )


    run_script("detectImages.py")
    run_script("cropImages.py")
    run_script("drawBoxes.py")
    run_script("extraction-gemini-vision.py")

    if STYLE_MODE==True :
        run_script("postprocessing.py")

    # Classify each extracted exercise and preserve the original page filename.
    classification_input = BASE_DIR / (
        "extractionOutStyle_Cleaned" if STYLE_MODE else "extractionOut"
    )
    run_script("classify_extractions.py", "--input-dir", classification_input)

    print("\n[DONE] All tasks completed successfully!")

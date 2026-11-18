"""
MALIN - extractionPipeline-TxtStyle

Hybrid Vision-Language Extraction for Inclusive and Accessible Educational Content

Authors:
    Mohamed Amine Lasheb
    Olivier Pons
    Isabelle Barbet
    Caroline Huron

Publication:
    DB&IS 2026, pp. 234-248
    DOI: 10.1007/978-3-032-30863-4_15
    HAL: hal-05676837
"""

import os
import json
import cv2
from pathlib import Path
from config import WORK_DIR

# Base directory = where this script is located
base_dir = WORK_DIR

# Paths
images_path = base_dir / "files"
json_path = base_dir / "output" / "detImages" / "predict"
output_path = base_dir / "files-out"

# Create folders if they don't exist
json_path.mkdir(parents=True, exist_ok=True)
output_path.mkdir(parents=True, exist_ok=True)

# Iterate over ALL images
for image_file in images_path.iterdir():

    if image_file.suffix.lower() not in [".png", ".jpg", ".jpeg"]:
        continue

    image_name = image_file.name
    json_file = json_path / f"{image_file.stem}.json"

    # Load image
    img = cv2.imread(str(image_file))

    if img is None:
        print(f"[WARN] Could not load {image_file}")
        continue

    # ---------------------------------------------------------
    # If JSON exists -> load it
    # If JSON does not exist -> create empty shapes list
    # ---------------------------------------------------------
    if json_file.exists():

        with open(json_file, "r", encoding="utf-8") as f:
            data = json.load(f)

    else:

        data = {
            "shapes": []
        }

        # Create the missing JSON file
        with open(json_file, "w", encoding="utf-8") as f:
            json.dump(data, f, ensure_ascii=False, indent=2)

        print(f"[CREATE JSON] {json_file}")

    # Extract page number from image name
    page_num = ''.join([c for c in image_name if c.isdigit()]) or "0"

    # ---------------------------------------------------------
    # Draw bounding boxes
    # ---------------------------------------------------------
    for shape in data.get("shapes", []):

        pts = shape["points"]

        x1, y1 = map(int, pts[0])
        x2, y2 = map(int, pts[1])

        shape_id = shape["id"]

        # Thicker rectangle in RED
        cv2.rectangle(
            img,
            (x1, y1),
            (x2, y2),
            (0, 0, 255),
            6
        )

        # Label text
        label_text = f"p{page_num}c{shape_id}"

        font = cv2.FONT_HERSHEY_SIMPLEX

        scale = 2.8
        thickness = 8

        (text_w, text_h), baseline = cv2.getTextSize(
            label_text,
            font,
            scale,
            thickness
        )

        box_cx = (x1 + x2) // 2
        box_cy = (y1 + y2) // 2

        text_x = box_cx - text_w // 2
        text_y = box_cy + text_h // 2

        # Padding
        padding = 20

        tx1 = text_x - padding
        ty1 = text_y - text_h - padding
        tx2 = text_x + text_w + padding
        ty2 = text_y + padding

        # Black background for label
        overlay = img.copy()

        cv2.rectangle(
            overlay,
            (tx1, ty1),
            (tx2, ty2),
            (0, 0, 0),
            -1
        )

        alpha = 0.85

        img = cv2.addWeighted(
            overlay,
            alpha,
            img,
            1 - alpha,
            0
        )

        # White text
        cv2.putText(
            img,
            label_text,
            (text_x, text_y),
            font,
            scale,
            (255, 255, 255),
            thickness,
            cv2.LINE_AA
        )

    # Save output image
    out_file = output_path / image_name

    cv2.imwrite(str(out_file), img)

    print(f"[OK] Saved {out_file}")

"""Add a predicted classification to each exercise, preserving source JSONs."""

import argparse
import copy
import json
import os
import tempfile
from pathlib import Path

from classification.src.exercise_classifier import CLASS_NAMES, ExerciseClassifier


BASE_DIR = Path(__file__).resolve().parent
DEFAULT_MODEL = BASE_DIR / "classification/modeles/ex_classif/saved_model_classification_ft_camembert.pt"
DEFAULT_TOKENIZER = BASE_DIR / "classification/modeles/camembert-base"


def classify_file(source_path, output_path, classifier):
    source_path, output_path = Path(source_path), Path(output_path)
    if source_path.resolve() == output_path.resolve():
        raise ValueError("Classification output must not overwrite the source JSON.")
    exercises = json.loads(source_path.read_text(encoding="utf-8-sig"))
    if not isinstance(exercises, list):
        raise ValueError("The extraction JSON must contain an array of exercises.")
    enriched = []
    for index, exercise in enumerate(exercises, start=1):
        if not isinstance(exercise, dict) or exercise.get("type") != "exercise":
            raise ValueError(f"Item {index} must be an exercise object.")
        try:
            classification = classifier.predict(exercise)
        except Exception as error:
            raise RuntimeError(
                f"Exercise {exercise.get('id', index)} could not be classified: {error}"
            ) from error
        if classification not in CLASS_NAMES:
            raise ValueError(f"Unknown predicted class for exercise {exercise.get('id', index)}.")
        # Keep every source field, placing classification immediately after type.
        result = {}
        for key, value in exercise.items():
            if key == "classification":
                continue
            result[key] = copy.deepcopy(value)
            if key == "type":
                result["classification"] = classification
        enriched.append(result)
        print(f"[CLASS] {source_path.name} / {exercise.get('id', index)}: {classification}")

    # Publish only complete page results; a failure cannot leave a partial JSON.
    output_path.parent.mkdir(parents=True, exist_ok=True)
    temporary_path = None
    try:
        with tempfile.NamedTemporaryFile(
            mode="w", encoding="utf-8", dir=output_path.parent,
            prefix=f".{output_path.name}.", suffix=".tmp", delete=False,
        ) as temporary:
            temporary_path = Path(temporary.name)
            json.dump(enriched, temporary, ensure_ascii=False, indent=2)
            temporary.write("\n")
        os.replace(temporary_path, output_path)
    finally:
        if temporary_path is not None:
            temporary_path.unlink(missing_ok=True)
    print(f"[OK] {output_path}: {len(enriched)} exercises")
    return len(enriched)


def classify_directory(input_dir, output_dir, classifier_factory):
    input_dir, output_dir = Path(input_dir), Path(output_dir)
    if not input_dir.is_dir():
        raise FileNotFoundError(f"Extraction directory not found: {input_dir}")
    if input_dir.resolve() == output_dir.resolve():
        raise ValueError("Input and output directories must be different.")
    files = sorted(input_dir.glob("*.json"))
    if not files:
        raise ValueError(f"No extraction JSON files found in {input_dir}")
    # Load once for the whole directory, not once per exercise or per page.
    classifier = classifier_factory()
    total, failures = 0, []
    for source_path in files:
        try:
            total += classify_file(source_path, output_dir / source_path.name, classifier)
        except Exception as error:
            failures.append(source_path.name)
            print(f"[ERR] {source_path.name}: {error}")
    if failures:
        raise RuntimeError("Classification failed for: " + ", ".join(failures))
    print(f"[DONE] Classified {total} exercises across {len(files)} JSON files.")
    return total


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--input-dir", type=Path, default=BASE_DIR / "extractionOut")
    parser.add_argument("--output-dir", type=Path, default=BASE_DIR / "extraction-classification-out")
    parser.add_argument("--model", type=Path, default=DEFAULT_MODEL)
    parser.add_argument("--tokenizer", type=Path, default=DEFAULT_TOKENIZER)
    parser.add_argument("--device", choices=["cpu", "cuda"], default=None)
    args = parser.parse_args()
    try:
        classify_directory(
            args.input_dir, args.output_dir,
            lambda: ExerciseClassifier(args.model, args.tokenizer, device=args.device),
        )
    except Exception as error:
        parser.exit(1, f"[ERR] {error}\n")


if __name__ == "__main__":
    main()

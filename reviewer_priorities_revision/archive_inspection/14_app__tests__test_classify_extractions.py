"""JSON integration tests without requiring the machine-learning libraries."""

import ast
import contextlib
import copy
import io
import json
import tempfile
import unittest
from pathlib import Path
from unittest.mock import Mock

from classify_extractions import classify_directory, classify_file
from classification.src.exercise_classifier import CLASS_NAMES, exercise_inputs


class ClassificationJsonTests(unittest.TestCase):
    def setUp(self):
        temporary = tempfile.TemporaryDirectory()
        self.addCleanup(temporary.cleanup)
        self.root = Path(temporary.name)
        self.input = self.root / "extractionOut"
        self.output = self.root / "extraction-classification-out"
        self.input.mkdir()
        self.sample = {
            "id": "p18_ex1", "type": "exercise", "images": False,
            "image_type": "none", "properties": {
                "number": "1", "instruction": "Complète les phrases.",
                "labels": ["être", "avoir"], "statement": "a. L’élève … ici.\nb. Il … un livre.",
                "hint": None, "example": None, "references": None,
            }, "extra_field": {"preserve": True},
        }
        self.classifier = Mock()
        self.classifier.predict.return_value = "RC"
        self.output_capture = contextlib.redirect_stdout(io.StringIO())
        self.output_capture.__enter__()
        self.addCleanup(self.output_capture.__exit__, None, None, None)

    def write(self, filename, exercises):
        path = self.input / filename
        path.write_text(json.dumps(exercises, ensure_ascii=False), encoding="utf-8")
        return path

    def test_all_files_same_names_order_and_fields_preserved(self):
        second = copy.deepcopy(self.sample)
        second["id"] = "p18_ex2"
        page18 = self.write("page_18.json", [self.sample, second])
        page19 = self.write("page_19.json", [self.sample])
        original_bytes = {p.name: p.read_bytes() for p in [page18, page19]}
        factory = Mock(return_value=self.classifier)
        self.classifier.predict.side_effect = ["RC", "CM", "CocheMot"]
        self.assertEqual(classify_directory(self.input, self.output, factory), 3)
        factory.assert_called_once_with()
        self.assertEqual(self.classifier.predict.call_count, 3)
        for filename, expected_classes in [
            ("page_18.json", ["RC", "CM"]), ("page_19.json", ["CocheMot"]),
        ]:
            self.assertEqual((self.input / filename).read_bytes(), original_bytes[filename])
            source = json.loads(original_bytes[filename])
            results = json.loads((self.output / filename).read_text(encoding="utf-8"))
            self.assertEqual([x["classification"] for x in results], expected_classes)
            for before, after in zip(source, results):
                self.assertEqual(list(after)[:3], ["id", "type", "classification"])
                after.pop("classification")
                self.assertEqual(after, before)

    def test_reclassifies_existing_classification_instead_of_using_it(self):
        self.sample["classification"] = "CM"
        source = self.write("page_18.json", [self.sample])
        classify_file(source, self.output / source.name, self.classifier)
        result = json.loads((self.output / source.name).read_text(encoding="utf-8"))
        self.assertEqual(result[0]["classification"], "RC")
        self.assertEqual(json.loads(source.read_text(encoding="utf-8"))[0]["classification"], "CM")

    def test_prediction_failure_does_not_publish_partial_page(self):
        source = self.write("page_18.json", [self.sample, self.sample])
        self.classifier.predict.side_effect = ["RC", RuntimeError("model error")]
        with self.assertRaisesRegex(RuntimeError, "p18_ex1"):
            classify_file(source, self.output / source.name, self.classifier)
        self.assertFalse((self.output / source.name).exists())

    def test_bad_page_does_not_prevent_other_pages_but_fails_the_run(self):
        (self.input / "page_17.json").write_text("broken JSON", encoding="utf-8")
        self.write("page_18.json", [self.sample])
        with self.assertRaisesRegex(RuntimeError, "page_17.json"):
            classify_directory(self.input, self.output, lambda: self.classifier)
        self.assertFalse((self.output / "page_17.json").exists())
        self.assertTrue((self.output / "page_18.json").exists())

    def test_empty_page_remains_empty(self):
        source = self.write("page_18.json", [])
        self.assertEqual(classify_file(source, self.output / source.name, self.classifier), 0)
        self.classifier.predict.assert_not_called()
        self.assertEqual(json.loads((self.output / source.name).read_text(encoding="utf-8")), [])

    def test_source_cannot_be_overwritten(self):
        source = self.write("page_18.json", [self.sample])
        with self.assertRaises(ValueError):
            classify_file(source, source, self.classifier)
        with self.assertRaises(ValueError):
            classify_directory(self.input, self.input, lambda: self.classifier)

    def test_invalid_shape_and_unknown_class_are_rejected(self):
        for data in [{"not": "an array"}, [None], [{"type": "lesson"}]]:
            source = self.write("invalid.json", data)
            with self.assertRaises(ValueError):
                classify_file(source, self.output / source.name, self.classifier)
        source = self.write("page_18.json", [self.sample])
        self.classifier.predict.return_value = "invented-class"
        with self.assertRaises(ValueError):
            classify_file(source, self.output / source.name, self.classifier)

    def test_missing_or_empty_directory_is_reported_before_model_load(self):
        factory = Mock()
        for path in [self.input, self.root / "missing"]:
            with self.assertRaises((ValueError, FileNotFoundError)):
                classify_directory(path, self.output, factory)
        factory.assert_not_called()

    def test_inputs_include_hint_example_and_word_bank_without_mutation(self):
        self.sample["properties"].update(hint="Un indice.", example="Un exemple.")
        original = copy.deepcopy(self.sample)
        first, second = exercise_inputs(self.sample)
        self.assertEqual(first, "Complète les phrases. Un indice. Un exemple.")
        self.assertEqual(second, "être\navoir\na. L’élève … ici.\nb. Il … un livre.")
        self.assertEqual(self.sample, original)

    def test_null_or_missing_text_needs_no_training_label(self):
        self.assertEqual(exercise_inputs({"properties": {}}), ("", ""))
        self.assertEqual(exercise_inputs({"properties": {
            "instruction": None, "hint": None, "example": None,
            "statement": None, "labels": None,
        }}), ("", ""))
        with self.assertRaises(ValueError):
            exercise_inputs({"properties": {"labels": "invalid bank"}})

    def test_checkpoint_class_order_matches_original_inference(self):
        path = Path(__file__).resolve().parents[1] / "classification/src/inference.py"
        tree = ast.parse(path.read_text(encoding="utf-8-sig"))
        mapping = next(ast.literal_eval(node.value) for node in ast.walk(tree)
                       if isinstance(node, ast.Assign)
                       and any(isinstance(target, ast.Name) and target.id == "labelDict"
                               for target in node.targets))
        self.assertEqual(tuple(name for name, _ in sorted(mapping.items(), key=lambda x: x[1])), CLASS_NAMES)


if __name__ == "__main__":
    unittest.main()

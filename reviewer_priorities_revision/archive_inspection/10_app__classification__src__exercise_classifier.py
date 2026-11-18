"""Predict one exercise using the existing fine-tuned CamemBERT checkpoint."""

import sys
from pathlib import Path


# Output order used to train the existing checkpoint (March 2025 labels).
CLASS_NAMES = (
    "Associe", "AssocieCoche", "CM", "CacheIntrus", "Classe", "ClasseCM",
    "CliqueEcrire", "CocheGroupeMots", "CocheIntrus", "CocheLettre",
    "CocheMot", "CocheMot*", "CochePhrase", "Echange", "EditPhrase",
    "EditTexte", "ExpressionEcrite", "GenreNombre", "Phrases", "Question",
    "RC", "RCCadre", "RCDouble", "RCImage", "Texte", "Trait",
    "TransformeMot", "TransformePhrase", "VraiFaux",
)


def exercise_inputs(exercise):
    """Build the instruction/hint/example and statement inputs without labels."""
    properties = exercise.get("properties")
    if not isinstance(properties, dict):
        raise ValueError("Exercise properties must be an object.")

    def text(field):
        value = properties.get(field)
        if value is None:
            return ""
        if not isinstance(value, str):
            raise ValueError(f"Exercise properties.{field} must be text or null.")
        return value

    instruction = " ".join(
        value for value in (text("instruction"), text("hint"), text("example")) if value
    )
    word_bank = properties.get("labels")
    if word_bank is None:
        word_bank = []
    if not isinstance(word_bank, list) or any(not isinstance(x, str) for x in word_bank):
        raise ValueError("Exercise properties.labels must be a list of strings.")
    statement = "\n".join(value for value in [*word_bank, text("statement")] if value)
    return instruction, statement


class ExerciseClassifier:
    def __init__(self, model_path, tokenizer_path, device=None):
        # Keep directory processing and its tests usable without loading ML.
        import torch
        from transformers import AutoTokenizer
        from classification.src import models_bert_torch

        self.torch = torch
        self.encoding = models_bert_torch.convert_to_transformer_inputs
        self.max_length = models_bert_torch.MAX_SEQUENCE_LENGTH
        model_path = Path(model_path)
        tokenizer_path = Path(tokenizer_path)
        if not model_path.is_file():
            raise FileNotFoundError(f"Classification checkpoint not found: {model_path}")
        if not tokenizer_path.is_dir():
            raise FileNotFoundError(f"Tokenizer directory not found: {tokenizer_path}")
        self.device = torch.device(device or ("cuda" if torch.cuda.is_available() else "cpu"))
        self.tokenizer = AutoTokenizer.from_pretrained(
            str(tokenizer_path), do_lower_case=True, use_fast=False, local_files_only=True,
        )
        # The trusted local checkpoint was pickled with this top-level module
        # name by the original classification/src/inference.py script.
        sys.modules.setdefault("models_bert_torch", models_bert_torch)
        self.model = torch.load(model_path, map_location=self.device, weights_only=False)
        if not isinstance(self.model, (
            models_bert_torch.SingleBert, models_bert_torch.DualBert,
            models_bert_torch.SiameseBert,
        )):
            raise ValueError("Unsupported classification checkpoint architecture.")
        if self.model.classifier.out_features != len(CLASS_NAMES):
            raise ValueError("Checkpoint output size does not match the 29 known classes.")
        self.double = isinstance(self.model, (
            models_bert_torch.DualBert, models_bert_torch.SiameseBert,
        ))
        self.model.to(self.device)
        self.model.eval()

    def predict(self, exercise):
        instruction, statement = exercise_inputs(exercise)
        encoded = self.encoding(
            instruction, statement, self.tokenizer, self.max_length, double=self.double,
        )

        def tensor(values):
            return self.torch.tensor([values], dtype=self.torch.long, device=self.device)

        if self.double:
            ids = [tensor(encoded[0]), tensor(encoded[3])]
            masks = [tensor(encoded[1]), tensor(encoded[4])]
            segments = [tensor(encoded[2]), tensor(encoded[5])]
        else:
            ids, masks, segments = (tensor(values) for values in encoded[:3])
        with self.torch.inference_mode():
            scores = self.model(ids, attention_mask=masks, token_type_ids=segments)
        return CLASS_NAMES[scores.argmax(dim=-1).item()]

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
# Assure-toi d'avoir fait : pip install json_repair
from json_repair import repair_json
from pathlib import Path
from config import WORK_DIR

# =========================
# CONFIGURATION
# =========================

BASE_DIR = WORK_DIR

# Dossier contenant les fichiers JSON bruts gÃ©nÃ©rÃ©s par Gemini
INPUT_DIR = BASE_DIR / "extractionOutStyle"

# Dossier pour sauvegarder les versions corrigÃ©es
OUTPUT_DIR = BASE_DIR / "extractionOutStyle_Cleaned"
os.makedirs(OUTPUT_DIR, exist_ok=True)


def pre_clean_string(text: str) -> str:
    """
    Nettoyage chirurgical des erreurs de backslashs gÃ©nÃ©rÃ©es par le LLM
    AVANT de tenter de rÃ©parer la structure JSON.
    """
    # 1. Retirer les balises Markdown ```json ... ```
    t = text.strip()
    if t.startswith("```json"):
        t = t[7:].strip()
    if t.startswith("```"):
        t = t[3:].strip()
    if t.endswith("```"):
        t = t[:-3].strip()

    # -----------------------------------------------------------
    # RÃ‰PARATIONS DES BACKSLASHS (Ordre important)
    # -----------------------------------------------------------

    # A. Sauts de ligne : \\n devient \n
    # Le LLM Ã©crit souvent 2 chars (\ + n), on veut le caractÃ¨re de contrÃ´le.
    t = t.replace("\\\\n", "\\n")

    # B. Cas critique des guillemets avec 3 backslashs : \\\" devient \"
    # C'est ton erreur actuelle : \color{\\\" -> le parser voit 3 barres.
    # On remplace par \" (1 barre + guillemet) pour que ce soit un guillemet Ã©chappÃ© valide.
    t = t.replace('\\\\\\"', '\\"')

    # C. Cas critique des guillemets avec 2 backslashs : \\" devient \"
    # Cela arrive quand le LLM essaie d'Ã©chapper le backslash devant le guillemet.
    # Dans une string JSON, \\" signifie "Backslash littÃ©ral + Fin de string".
    # Cela CASSE le json. On remplace par \" (Guillemet Ã©chappÃ©).
    t = t.replace('\\\\"', '\\"')

    # D. LaTeX gÃ©nÃ©ral : \\\\bf devient \\bf (4 barres -> 2 barres)
    # Pour avoir un seul backslash littÃ©ral en JSON, il en faut 2 dans le code source.
    # Si le LLM en met 4, on rÃ©duit Ã  2.
    t = t.replace("\\\\\\\\", "\\\\")

    # E. Nettoyage rÃ©siduel (3 barres -> 2 barres)
    # Au cas oÃ¹ il reste des \\\bf
    t = t.replace("\\\\\\", "\\\\")

    return t


def fix_and_save(filename):
    in_path = os.path.join(INPUT_DIR, filename)
    out_path = os.path.join(OUTPUT_DIR, filename)

    try:
        with open(in_path, "r", encoding="utf-8") as f:
            raw_content = f.read()
    except Exception as e:
        print(f"[ERR] Erreur lecture {filename}: {e}")
        return

    # 1. PrÃ©-nettoyage manuel (slashs)
    pre_cleaned = pre_clean_string(raw_content)

    # 2. Utilisation de json_repair pour la structure
    # Cette librairie est trÃ¨s forte pour fermer les accolades manquantes
    # ou ignorer les virgules en trop, une fois que les strings sont propres (Ã©tape 1).
    try:
        # repair_json renvoie un objet python (dict/list) directement
        try:
            data = json.loads(raw_content)
        except json.JSONDecodeError:
            data = repair_json(pre_cleaned, return_objects=True)

        # 3. Sauvegarde propre
        with open(out_path, "w", encoding="utf-8") as f:
            json.dump(data, f, ensure_ascii=False, indent=2)

        print(f"[OK] Succes : {filename}")

    except Exception as e:
        print(f"[ERR] Echec total sur : {filename}")
        print(f"      Raison : {e}")

        # Sauvegarde du fichier cassÃ© (mais prÃ©-nettoyÃ©) pour inspection
        with open(out_path.replace(".json", "_BROKEN.txt"), "w", encoding="utf-8") as f:
            f.write(pre_cleaned)


def main():
    if not os.path.exists(INPUT_DIR):
        print(f"[ERR] Le dossier {INPUT_DIR} n'existe pas.")
        return

    files = [f for f in os.listdir(INPUT_DIR) if f.endswith(".json")]
    print(f"Traitement de {len(files)} fichiers dans {INPUT_DIR}...")

    for f in files:
        fix_and_save(f)

    print("Post-traitement termine.")


if __name__ == "__main__":
    main()

# Extraction mechanism concordance

Published evidence: P13 DB&IS 2026 supplied PDF pp.8–12, checked against its existing full text. Working-code evidence: existing audit and 11-file SHA-256 manifest; targeted cropImages.py, drawBoxes.py and classifier inspection. The working tree extends HEAD c3bfe81; this is not a release tag for all files. No inference or new benchmark was run.

| Mechanism | Published method | Inspected current code | Verified status | Scientific implication |
|---|---|---|---|---|
| Native text | PDFMiner; phrase/global style/local overrides | pdfToTxtStyle.py imports fitz; PyMuPDF spans/words, dominant style weighted by span length, geometric word overrides | Described in P13; different parser inspected | Input channels agree conceptually; parsing fidelity need not match |
| Native evidence format | Text-style CSV | Semicolon CSV with phrase,font_family,size,color_hex,style_tag,overrides | Implemented | CSV is not itself pedagogical segmentation |
| Image localization/crops | Ghostscript + YOLOv11x + OpenCV; identified crops | Visual scripts generate detections, PNG crops and overlay IDs | Crop naming verified in cropImages.py/drawBoxes.py | Weights/configuration identity with evaluation not established by naming |
| Crop validation | P13 pp.10–11: unknown references trigger formatting error | No explicit output crop-existence validator established on inspected active route | Published versus unverified code mechanism | Do not label current list/JSON checks as crop validation; existence still differs from ownership |
| Style restoration | Regex plus sequence/text alignment after semantic extraction | postprocessing.py repairs JSON and backslash escaping in style mode | Different operations | JSON repair does not demonstrate restored typography or unchanged characters |
| VLM request | Gemini multimodal request; local Llama/Qwen have two-step prompting | extraction-gemini-vision.py selects gemini-2.5-flash; prompt+CSV+annotated image | Gemini call inspected; no provider response_schema/config established | Do not imply the supplied route reproduces all published model configurations |
| Prompt/schema | Published semantic fields and crop references | prompt.txt/promptStyle.txt selected by mode; classifier checks type/properties and text types | Prompt selection/consumer checks inspected, not full semantic validation | Prompt instructions are not enforced output constraints |
| Page completeness | Published experiment evaluates extraction on 100 pages/791 exercises | pipeline.py requires each requested page to have a JSON list before classification | Basic completion check implemented | Empty list can pass shape checking; not proof every exercise recovered |
| Evaluation | Four configurations, best Gemini text F1 .897; common source protocol | No matched frozen prediction/configuration set established for modified tree | Published result only | Preserve reported results and attribution; do not transfer them to current code or Patty |

M3 documentation discrepancy is addressed by adjacent implementation text and a qualified published-method figure caption. Reproduction of the published mechanisms remains conditional on a matching release, assets and evaluation artifacts. Missing implementations were neither added nor erased from the published description.

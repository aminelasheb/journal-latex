# Citation and cross-reference integrity audit — C1

## Outcome

**C1 is fully resolved in the rebuilt deliverable.** The document remains 23 pages with 23 references. This finding concerns citation/cross-reference integrity only; it does not resolve C2/C3 or certify submission readiness. No new scientific review agents, source-repository audits, literature searches or scientific rewriting were performed.

Final PDF: `MALIN_Journal.pdf`, SHA-256 `43921466b502b7d9f512cd23f8b1fc9f6dd2400fda597c431e4b2a93a0134c71`. The latest deliverable, not the obsolete root `main.pdf`, was inspected. All 23 pages were rendered; pages 4, 11, 14 and 15 were visually inspected at page resolution for the main C1 defects. Page-resolved text and numerical link checks also cover the other C1 examples and the full active document.

## Cause demonstrated from the previous artifacts

The old `build/compile.ps1` ran pdfLaTeX from the project root, set `TEXINPUTS` with the root first, and directed output into `build`. The previous log explicitly shows reads of the absolute root `main.aux`, `main.out` and `main.bbl`, while new results were written under `build`. The root `.aux` retained the earlier 25-reference map (PubLayNet 15, DocBank 16, DocLayNet 17, INFORSID 13, ICALT 14, Yadav 22, Pacini 24) and earlier figure labels. The generated build `.aux` instead contained the current 23-reference map. Copying a newer `.bbl` into the root did not fix the stale `.aux`: the body still used old labels even when the printed bibliography changed. Repeated passes read the same stale root data, so lack of warnings was insufficient.

Evidence preserved before alteration: `build\citation_integrity\baseline-20261115-233401` includes root/build `.aux`, `.bbl`, logs, output PDFs, the old build script, manuscript sources and figures. Existing Git changes were not reset or committed. The source copies form the exact recoverable baseline; the archived diff is additional context.

## Corrections

Only `build/compile.ps1` needed a functional change. It now:

1. Archives the explicitly named `main.*` generated artifacts from both root and build into a unique `build/compile-history/<id>/root|build` directory; nothing is recursively deleted.
2. Runs pdfLaTeX and BibTeX with `build` as their common working directory. The current directory precedes source lookup in `TEXINPUTS`/`BIBINPUTS`; installed MiKTeX defaults remain available. Environment and caller location are restored afterward.
3. Uses the absolute `main.tex` source, keeps `elsarticle-num.bst`, runs BibTeX on the same `main.aux`, and repeats LaTeX until `.aux` hashes stabilize (maximum five reference passes).
4. Refuses delivery on unstable/undefined/duplicate references, enables recorder output, and copies only the successfully rebuilt `build/main.pdf` to `MALIN_Journal.pdf`.

The final log reads `(main.aux)`, `(main.out)` and `(main.bbl)` from the build working directory; `build/main.fls` records the actual inputs. Stale root `.aux`, `.bbl` and `.out` no longer exist outside their recovery archives.

**No LaTeX citation key or reference label required replacement.** The intended keys and labels were correct in the active sources. All active manuscript `.tex`/`.tikz` inputs, `main.tex` and `references.bib` are byte-identical to their baseline copies. Scientific text, numerical results and bibliography content were preserved. No numerical citation labels were hardcoded.

## Explicit reviewer examples, checked in the rendered PDF

| C1 example | Current PDF location | Intended key/label | Verified rendered resolution |
|---|---|---|---|
| PubLayNet, DocBank, DocLayNet | p.4 §2.2.1 | `publaynet`, `docbank`, `doclaynet` | [13–15]; middle [14] is DocBank |
| Earlier MALIN visual extraction | p.5 §2.3 | `lasheb2025inforsid`, `lasheb2025icalt` | [21,22] |
| Table 4 model / classifier rows | p.14 Table 4 | `lincker2023model`, `lincker2023classification` | [8], [9] |
| Table 4 visual / illustration rows | p.14 Table 4 | `lasheb2025inforsid`, `yadav2025` | [21], [20] |
| Table 4 hybrid row and Table 5 caption | p.14 | `lasheb2026hybrid` | [2], with original source locator retained |
| ICALT precision/recall/F1 discrepancy | p.15 §2.9.3 | `lasheb2025icalt` | [22, Table II; PDF p.5] |
| Illustration role study and discrepancy | p.9 §2.6.2; p.15 §2.9.3 | `yadav2025` | [20]; [20, Tables 2,4] |
| Architecture reference and caption | p.10 §2.8.2; p.11 | `fig:architecture` | Figure 2; caption Figure 2, Patty architecture |
| Native-text channel in architecture caption | p.11 caption → p.7 | `fig:hybridarchitecture` | Fig.1 → Figure 1, hybrid extraction; no self-reference |
| Single-case accessibility abstract | p.16 §2.9.4 | `pacini2023` | [23], matching AAATE 2023; no nonexistent [24] |

## Full-document checks and evidence

`build/check_citation_integrity.py` recursively follows the **active** `main.tex` inputs, including TikZ files. Dormant `sections/evolution.tex` and standalone figure wrappers are excluded from the manuscript check. It records all 68 citation commands and all 7 reference commands, including table cells and captions. There are no missing keys or duplicate active labels. No active `\autoref` or `\cref` commands were present; all seven existing `\ref` commands are covered below. Bibliographic style remains `elsarticle-num` with natbib numerical sorting/compression.

The verifier compares the final `.aux` key→number map with the actual `.bbl` entry order. It extracts the PDF's bibliography identities and numbers, and inspects **92 rendered internal links** (85 citation endpoints and 7 object references) against their intended named destinations and visible labels: zero mismatches. The 57 plain numerical bracket groups/ranges extracted from body text all expand to existing bibliography entries. Citations with postnotes are additionally covered by the link checks. Compressed middle entries such as DocBank in [13–15] are checked through the bibliography order/identities, not assumed to have their own clickable endpoint.

Bibliographic identities were checked against the preserved reference records and the actual PDF bibliography entries; this verifies document-internal attribution and numbering, not a new external metadata or experimental-results audit. The machine record includes every source citation context, resolved key, rendered link, full bibliography entry and source-integrity hash comparison: `build/citation_integrity/verification.json`.

### All active object references

| Source occurrence | Label | Displayed number | Target PDF page |
|---|---|---|---|
| `sections\components.tex:12` | `eq:crop` | 1 | 6 |
| `sections\workflow.tex:9` | `fig:architecture` | 2 | 11 |
| `sections\workflow.tex:19` | `fig:hybridarchitecture` | 1 | 7 |
| `sections\workflow.tex:30` | `tab:pattycontrols` | 3 | 12 |
| `sections\evaluation.tex:4` | `tab:evidence` | 4 | 14 |
| `sections\evaluation.tex:24` | `tab:hybrid` | 5 | 14 |
| `sections\evaluation.tex:72` | `eq:acceptance` | 3 | 16 |

The unreferenced Table 1/2 labels and equation 2 label were also checked against their current captions/equation anchors; lack of an in-text reference does not create a broken link. Caption citations resolve as follows: hybrid figure [2], architecture figure [10], stage-contract table [10], hybrid-comparison table [2]. Source-code links `[Sxx]` are separate URI links, not numbered bibliography citations; their definitions were unchanged.

### Full current bibliography identity map

| PDF number | BibTeX key | Source title | Bibliography PDF page |
|---|---|---|---|
| [1] | `lincker2025thesis` | {Structuration, classification et génération automatiques pour l'accessibilité des manuels scolaires} | 20 |
| [2] | `lasheb2026hybrid` | {Hybrid Vision-Language Extraction for Inclusive and Accessible Educational Content} | 20 |
| [3] | `malinplatform` | {MALIN: working textbook extraction, classification and adaptation platform} | 21 |
| [4] | `anrmalin` | {MAnuels scoLaires INclusifs (MALIN), ANR-21-CE38-0014} | 21 |
| [5] | `gomez2020` | Subitizing and counting impairments in children with developmental coordination disorder | 21 |
| [6] | `cartable2022` | {Les Fantastiques Exercices de mathématiques cycles 2 et 3: rapport final} | 21 |
| [7] | `pacini2025` | {Modeling transcription process of educational documents for visually impaired students} | 21 |
| [8] | `lincker2023model` | {Layout- and Activity-based Textbook Modeling for Automatic PDF Textbook Extraction} | 21 |
| [9] | `lincker2023classification` | Noisy and Unbalanced Multimodal Document Classification: Textbook Exercises as a Use Case | 21 |
| [10] | `pattyaudit` | Patty: MALIN adaptation platform, release 20251015-152730 | 21 |
| [11] | `docling` | {Docling Technical Report} | 21 |
| [12] | `mineru` | {MinerU2.5: A Decoupled Vision-Language Model for Efficient High-Resolution Document Parsing} | 21 |
| [13] | `publaynet` | {PubLayNet: Largest Dataset Ever for Document Layout Analysis} | 22 |
| [14] | `docbank` | DocBank: A Benchmark Dataset for Document Layout Analysis | 22 |
| [15] | `doclaynet` | DocLayNet: A Large Human-Annotated Dataset for Document-Layout Segmentation | 22 |
| [16] | `m6doc` | {M6Doc: A Large-Scale Multi-Format, Multi-Type, Multi-Layout, Multi-Language, Multi-Annotation Category Dataset for Modern Document Layout Analysis} | 22 |
| [17] | `layoutlmv3` | {LayoutLMv3: Pre-training for Document AI with Unified Text and Image Masking} | 22 |
| [18] | `omnidocbench` | {OmniDocBench: Benchmarking Diverse PDF Document Parsing with Comprehensive Annotations} | 22 |
| [19] | `w3cimages` | {Images Tutorial} | 22 |
| [20] | `yadav2025` | Towards Inclusive Education: Multimodal Classification of Textbook Images for Accessibility | 22 |
| [21] | `lasheb2025inforsid` | {De l'image à la représentation structurée: analyse et modélisation des manuels scolaires} | 22 |
| [22] | `lasheb2025icalt` | Extracting and Structuring Textbooks for Inclusive Education: A Computer Vision Approach | 23 |
| [23] | `pacini2023` | {Textbook's accessibility for children with dyspraxia and visual disability} | 23 |

## Verification and stopping boundary

Build succeeded and `.aux` converged; final log has no undefined citations/references, duplicate labels, rerun request or overfull boxes. The existing renderer reports zero horizontal boundary issues and confirms the 28 original PDF hashes remain unchanged. All manuscript source comparisons passed. No Patty/extraction source was changed.

Only C1 has been addressed. Contribution, pipeline demonstration, author declarations, rights and all other scientific/editorial findings remain for subsequent sessions.

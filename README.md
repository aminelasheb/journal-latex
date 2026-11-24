# MALIN — Journal Manuscript

**MALIN: Preserving Textbook Exercises across Extraction, Classification and Review-Enabled Adaptation**

This repository contains the LaTeX sources of our MALIN journal manuscript on AI-assisted textbook extraction, exercise classification and interactive adaptation for accessible education.

## Manuscript

Read the current compiled manuscript in [MALIN_Journal.pdf](MALIN_Journal.pdf).

The [graphical abstract](submission/graphical_abstract.pdf) is a separate submission asset; its wrapper and original caption are in `submission/`, with editable TikZ in `figures/graphical_abstract.tikz`.

## Sources

- `main.tex` — Main document
- `sections/` — Manuscript sections
- `figures/` — TikZ diagrams
- `references.bib` — Bibliography
- `build/compile.ps1` — Compilation script

## Compilation

Use PowerShell with MiKTeX, pdfLaTeX, BibTeX and the required LaTeX packages, including the `elsarticle-num` bibliography style:

```powershell
./build/compile.ps1
```

If MiKTeX is not detected, supply `-TexBin "path/to/miktex/bin/x64"`.

The script writes the final PDF to the repository root. Supporting materials cited in the manuscript are maintained separately.

A reviewer-facing supplementary candidate is prepared locally in `submission/MALIN_S1_S2_Reviewer_Package.zip`. Its README separates self-contained original checks from replay requiring authorized source files or protected exports. This local candidate is not a public deposit or an uploaded submission attachment.

This manuscript is developed collaboratively within the MALIN research project.

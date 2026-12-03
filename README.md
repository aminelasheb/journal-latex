# AI-Assisted Textbook Adaptation — Journal Manuscript

**AI-Assisted Textbook Adaptation for Inclusive Education: From Extraction and Classification to Interactive Resources**

Working title, subject to final coauthor approval. This MethodsX Review synthesizes AI-assisted textbook extraction, multimodal exercise classification and interactive adaptation developed within the MALIN research programme. Educational and accessibility research provides the scientific basis for these methods, with professional preparation and review supported by Patty.

## Manuscript

Read the current compiled manuscript in [MALIN_Journal.pdf](MALIN_Journal.pdf).

The [graphical abstract](submission/graphical_abstract.pdf) is maintained separately for coauthor review. Its wrapper and caption are in `submission/`, with editable TikZ in `figures/graphical_abstract.tikz`. Confirm the asset's eligibility under the publisher's graphical-abstract policy before submission.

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

The local supplementary package `submission/MALIN_S1_S2_Reviewer_Package.zip` contains the S1 decision and literature records and the S2 verification materials. Its instructions distinguish self-contained checks, source-dependent replay and replay requiring authorized access to protected textbook exports. Distribution requires author clearance.

This manuscript is developed collaboratively within the MALIN research project.

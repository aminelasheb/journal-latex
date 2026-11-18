# Redundancy audit

The entire baseline PDF and active related-work text were checked before additions. No second Related Work section or comparison table was created.

- LayoutLMv3: the existing masking/alignment statement remains; repetitive warnings about untested models are consolidated. No additional generic multimodal-encoder summary.
- PubLayNet/DocBank/DocLayNet/M6Doc: existing coverage retained; no dataset counts or second catalogue.
- Docling/MinerU/Donut/Nougat/olmOCR: mechanisms, source channels and version limits retained in place; no new parser explanation or benchmark score.
- Classification: §2.2.3 already reports CamemBERT/LayoutLMv2/LiLT, fusion, scores, splits and runtime differences. New §2.1.2 prose compares label semantics and external annotation provenance, with a cross-reference instead of repeating those details.
- Generation/Patty: §§2.2.4–2.2.5 already detail prompts, providers, component names, typed validation, rendering, correction and export. The new paragraph discusses external source augmentation and inspectable authoring; it points to the existing implementation sections.
- Image accessibility: the existing task-sensitive alternatives paragraph is unchanged. No duplicate account of illustration roles or their results.
- QTI/APIP/H5P/PROV-O/EPUB/DAISY/WCAG: the original standards paragraph and Table 2 are unchanged. The final synthesis connects their responsibilities rather than explaining the standards again.
- D1–D8, isolated converter, export checks, 53 failures and discussion: untouched. The new prose does not duplicate their technical specifications or present them as external validation.

The net change is 284 whitespace-delimited source tokens in the related-work file. Two short thematic paragraphs are added, the existing LayoutLMv3 paragraph is consolidated and the final synthesis is sharpened. All pre-existing references are retained; four distinct works are added with no duplicate keys or DOIs. No active manuscript file outside sections/literature.tex and references.bib was changed during this task.

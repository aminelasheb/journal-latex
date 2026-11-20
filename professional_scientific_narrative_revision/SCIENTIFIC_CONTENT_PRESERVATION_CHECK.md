# Scientific content preservation

Verified against the recoverable baseline, with final checks repeated after the two layout fixes.

- Byte-identical: main.tex, references.bib, frontmatter (title, approved Abstract, highlights, specifications/graphical abstract), entire state-of-the-art source, and every figure asset.
- All 7 table environments and 3 equation environments are unchanged; D1–D8 decisions, PASS/FAIL/UNDETERMINED, PFU and adjudication remain intact.
- Every citation, reference and label command is retained, including those in captions and tables. Final rendered check: 39 references, 97 citation commands, 19 cross-reference commands, 136 rendered links, zero link errors. The style remains elsarticle-num.
- Numeric-token multisets match exactly for components, preparation, evaluation, discussion and conclusion. Intentional metadata relocation changes counts/dates/runtime identifiers in review-design, implementation, workflow and Data/code prose; those values are accounted for in RELOCATED_TECHNICAL_INFORMATION.md and S2. This is not a claim that every number remained at its original location.
- Published hybrid results (100 pages/791 exercises; .931 global, .897 content, .998 JSON, .978 image recall) and classifier results (2,566 exercises; .802 accuracy/.714 macro-F1) retain their original protocols and separate study attribution.
- Cohort 278/225/278, 275v1/3v2 and 53 disjoint strict failures (42+4+6+1), occurrence accounting and diagnostic limitations remain unchanged.
- Synthetic procedure, 40 interface assertions, six targeted checks, eight helper checks and seven checker expectations are unchanged in scientific scope. No checks or models were rerun as new experiments.
- PDFMiner/published alignment versus PyMuPDF/service mechanisms; Gemini2.5 versus Patty2.0 call path; 32 study classes versus29 runtime names; manual class assignment; empty-output and approval/export boundaries remain explicit.
- Missing matched service-to-Patty trace, source/asset uncertainty, lack of browser/expert/learner validation and proposed-versus-executed distinctions remain intact.
- Ethics, AI-use declaration, acknowledgments and supplementary disclosure are byte-identical. Data/code is reorganized with its credential-removal/rotation and restricted-access conditions retained. No unrestricted reproducibility is claimed.
- Two figure captions were edited only for terminology and implementation identity. Diagrams, labels, citations, evidence boundaries and AI disclosure remain.
- The new local S1/S2 package preserves the old executable, fixture, result and source-manifest bytes. Only documentation/release manifest changed; it was not uploaded or publicly deposited.

Build: established build/compile.ps1, final PDF 30 pages. No overfull boxes, undefined citations/references, duplicate labels or LaTeX errors in final log. All pages rendered; contact sheets and affected pages inspected. No page-boundary word clipping detected.

Final PDF SHA-256: `78fb2bdb2621e0f63b3862596afb6fcd4d004e132131e48426b1bce216ebdcdc`.

Evidence: prebuild_preservation_checks.json, final_qa.json, verification.json, supporting_package_verification.json, compilation_console.txt, layout/, baseline/ and the exact reversible source patch. Checks establish preservation and rendering integrity, not independent scientific validation or journal acceptance.

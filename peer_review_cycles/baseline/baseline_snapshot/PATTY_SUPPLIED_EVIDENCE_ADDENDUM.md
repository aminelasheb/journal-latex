# New supplied Patty evidence — 16 November 2026

## What is now established

The five supplied screenshots show actual application pages with adapted interactive exercises, rather than the pinned repository's dummy-test screenshots. They provide additional observational evidence of real use of Patty. Their provenance is the user's supplied captures; this session did not authenticate to the service, execute a job or test the controls.

The supplied captures and saved HTML identify textbook **2**, *Outils pour le français*, Magnard, 2025, displayed ISBN **978-2-210-51136-1**. Page **6**, exercise **1**, opens **adaptation 1798**. The page view displays category **TransformeMot**, a green approval marker and an **Unapprove** control. The detail capture shows the exercise input alongside an interactive preview and a manual-edition JSON field whose visible opening specifies **format v2**. These observations establish displayed category, approval state and a rendered adaptation. They do not identify the original prediction, approver, approval timestamp, generation model, settings revision or whether JSON was manually changed.

Other saved page links identify adaptations **1799, 1853 and 1854**. Captures show additional VraiFaux and Classe interactions. The saved textbook page exposes an adapted-exercises ZIP download. These are concrete candidates for recovery, not fabricated or recombined intermediate results.

## New source-content correspondence

In memory, the first 90 normalized characters of the Input panel for adaptation 1798 were compared with native text of each page in the already-located 208-page input PDF for job `52f7b350-f1cb-4b71-9c53-cc5030241715`. Normalization case-folded text and removed non-word characters. The anchor matched **PDF index 6 only**.

This corroborates a source-content relationship and makes **page 6/exercise 1/adaptation 1798** a useful alternative candidate to `p7_ex10`. It does not prove a common uploaded binary, a particular extraction run, full exercise equality, or a link to the November job. That job requested PDF page 7 only; its recorded JSONs must not be relabeled as page-6 extraction. The visible 2025 textbook record creation date also cannot date the generation of this adaptation. Source hash/import records are still needed to establish the exact generating path.

## Why the supplied HTML files do not yet contain a standalone export

The files in `C:\Users\lasheb\Downloads\paty` are browser-saved application pages, with scripts/styles and a `saved_resource.html` subframe. Read-only parsing found:

- In `Malin m25 p6 ex details.html`, both textarea contents are empty in serialized HTML. The manual JSON is visible in the screenshot but its complete value was not persisted in the saved document.
- The associated 687-byte `saved_resource.html` is an empty-body Cloudflare challenge subframe, not the rendered exercise or an autonomous learning resource. It was read as text only; its scripts were not executed.
- The page links to `https://malin.cahiersfantastiques.fr/api/export/adaptation/1798.html`. This is a standalone-export target, not evidence its bytes are included in the attachment.
- The textbook page links to `https://malin.cahiersfantastiques.fr/api/export/textbook/2-adapted-exercises.zip`. The ZIP payload itself is not among the supplied five HTML files or their associated saved-resource files.

Thus the screenshot proves that a populated JSON editor and preview were displayed, while the attachment does not yet provide their complete machine-readable data. This is a browser save-format limitation, not a lack of adaptation in Patty.

## Revised feasibility assessment

The previous audit was scoped to accessible repository artifacts. It did not establish that the deployed platform contained no real adaptations. These new attachments now explicitly establish **deployed-interface observations of real adapted exercises and displayed approval**, with a candidate source-text match.

For candidate 1798, the appropriate working assessment is **B: partial trace with identifiable existing-export recovery targets**. Recovery appears feasible without generating new adaptations, but the completeness/content of those downloads has not been verified. A verified complete trace (A) is not yet established. The connection of the independent latest extraction job to this adaptation remains unverified; the source-content match does not change that automatically.

## Smallest next evidence needed

1. Actual downloaded standalone HTML for adaptation 1798, rather than “Save page as” of its operator page.
2. Actual downloaded adapted-exercises ZIP for textbook 2, to inspect its records, schema versions and identifiers without executing embedded code.
3. For the same page-6 exercise: extraction/import record, original classification versus human selection, concrete adaptation settings/prompt revision/model, correction history and approval metadata where available. If these are absent from the ZIP, obtain a permitted targeted record export from the maintainer.

Check whether the follow-up task in the source instruction is represented across the full adapted phases/pages; the partial preview alone cannot prove omission or preservation. One successful adaptation still does not measure general accuracy, pedagogical equivalence, accessibility conformance or learner benefit.

## Preservation and evidence files

The five HTML inputs and associated asset directories were read only. The images were inspected as user-supplied visual evidence and not republished in the manuscript. No platform action, external request, inference, repository change or manuscript revision occurred. Source-content rights remain to be established for public reproduction.

`analysis/supplied_patty_evidence_2026-11-16.json` records file hashes, detected adaptation IDs, textarea lengths, export targets and the non-textual source-anchor result. The current manuscript remains unchanged at SHA-256 `1cba6d464387ed76c5506c7e327721a39749f926aa103511439af4293a05ef19`.

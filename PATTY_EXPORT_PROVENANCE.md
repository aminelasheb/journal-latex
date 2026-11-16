# Export provenance and source matching

| Information | Evidence class | Boundary |
|---|---|---|
| Format, typed components, phases | PRESENT IN EXPORT | Literal JSON fields; independently parsed |
| Page/exercise number | DERIVABLE WITH VERIFIED EVIDENCE | P<number>Ex<id>.json convention only; not independently confirmed source mapping |
| Textbook/year | KNOWN ONLY FROM OTHER SOURCES | Archive filename; not embedded ISBN or source digest |
| Source PDF/import/extraction batch | NOT AVAILABLE | No matching identity/provenance wrapper |
| Classifier category/checkpoint/prediction/override | NOT AVAILABLE | Component kind is not adaptation class |
| Strategy ID/prompt/settings/model/provider | NOT AVAILABLE | No generation provenance |
| Generation timestamp/adaptation response ID | NOT AVAILABLE | ZIP timestamps are not generation events |
| Manual edits/approval person/status | NOT AVAILABLE | Current JSON might be initial or corrected; history not distinguishable |
| HTML and image mappings | NOT AVAILABLE | No HTML, imagesUrls or assets in supplied members |
| 2025 textbook 2 / adaptation1798 | KNOWN ONLY FROM OTHER SOURCES | Prior screenshot/saved-page observation; cannot attach approval to 2019 exports |

Pinned export.py:336–366 resolves manual_edit before last adjustment before initial response and can omit an unsuccessful selected result. Its book export path skips removed exercises and does not enforce approval. Those code findings explain possible selection/history loss; they do not identify the actual newer ZIP export implementation, which is absent from the pinned snapshot. The supplied ZIPs contain only adapted bodies and nested archives. They provide neither an expected-source-exercise manifest nor omission denominator. Consequently no coverage, success rate or approved-resource count is inferable.

The 2019 CM1/CE2 namespaces were kept separate from Magnard 2025. CE2 P7Ex10 exists, but its adapted instruction is not equal to the known upstream p7_ex10 instruction under whitespace/case normalization. Adaptation may legitimately rephrase, so this is not a conclusive mismatch test; absent PDF/import/asset/class linkage, it remains **unmatched**. No p7c0 image reference exists in these exports. No source-PDF digest, document import or adaptation1798 ID occurs as provenance. No P6Ex1 candidate was located. The appropriate 2025 export remains missing.

No original structured-source equality can be tested from an adapted body alone, and a filename collision is insufficient. Component grammar and text similarities cannot join 2019 outputs to the 2025 source candidate. The prior same-job source→classified JSON evidence and the 2025 UI candidate remain independent evidence strands. Schema acceptance cannot supply missing provenance.

Exact deployed generator, branch, prompts and export time are not identified. Current source describes potential mechanisms, not a certified history for these bodies. The set may be filtered or curated; Fantastic's empty archive says nothing about system success without an expected manifest.


Audit performed locally, 16 November 2026. No manuscript/source-repository modification, compilation, rendering, model inference or external data upload. Rights to publish underlying textbook content remain unverified. Machine evidence and reproducible scripts: `analysis/patty_export_audit/`.

# Interactive components and structures

| Kind | Occurrences (configured nodes) | Artifacts containing kind | CM1 occurrences | CE2 occurrences | Interpretation |
|---|---|---|---|---|---|
| arrow | 403 | 71 | 46 | 357 | passive/structural/template |
| choice | 55 | 16 | 2 | 53 | passive/structural/template |
| editableTextInput | 167 | 38 | 35 | 132 | response control |
| formatted | 78 | 26 | 8 | 70 | passive/structural/template |
| freeTextInput | 546 | 114 | 56 | 490 | response control |
| image | 15 | 6 | 0 | 15 | passive/structural/template |
| itemPlaceholder | 1 | 1 | 0 | 1 | passive/structural/template |
| multipleChoicesInput | 252 | 42 | 28 | 224 | response control |
| selectableInput | 1740 | 80 | 115 | 1625 | response control |
| swappableInput | 42 | 4 | 0 | 42 | response control |
| text | 14252 | 278 | 2115 | 12137 | passive/structural/template |
| whitespace | 10609 | 278 | 1552 | 9057 | passive/structural/template |

Five of the six known response-control kinds occur: freeTextInput, multipleChoicesInput, selectableInput, swappableInput and editableTextInput. **splitWordInput is absent (0/278)**, although supported by the inspected source. All observed kinds are represented in the source schema/renderer. itemPlaceholder and generator-items selectableInput are structural/template descriptors; the latter occurs once and is excluded from concrete selectable-control counts (raw selectableInput kind count 1741; control/template-node count 1740). Configured template nodes do not determine how many controls appear after runtime generation.

Frequency measures describe the exports, not classifier-label distribution, quality or accessibility. They count repeated component nodes, including nested nodes, not independent learner response opportunities. V1/V2 and namespace distributions are in the statistics CSV. Numeric/bool parameter distributions and observed parameter-key sets are retained in audit_results.json.

Runtime correspondence: backend adapted.py defines the six input models; frontend AdaptedExerciseRenderer.vue maps types and resolves images via imagesUrls[identifier] (around lines 241–388), and handles generated pages around lines 441–480. Component renderers exist for multiple choice, selection, swapping, text entry, split words and images. Static compatibility indicates potential renderability; no browser execution, keyboard behavior, response persistence or assistive-technology test was performed on these exact files.

The exported cohort has 1/278 artifacts without configured controls and 1/278 with multiple response-control kinds. There are 2/278 multi-phase artifacts, 197/278 with multiple explicit statement pages and 1/278 generated-statement artifacts. Explicit pages and dynamic generated pages are separate counts. Maximum configured control nodes in one artifact: 81; this is not a measure of complexity experienced by a learner.

Six image-bearing artifacts contain 15 image-node occurrences. No image payloads, image files or image-URL mappings accompany them, so all 15 references are unresolved **within these supplied ZIPs**. This is not proof the assets are absent from the live system. Apparent page offsets (e.g. filename P23Ex11 with p25c1) require source mapping, not automatic error labeling. Navigation coherence depends on phase/page ordering and generated templates; no explicit successful navigation is established statically.


Audit performed locally, 16 November 2026. No manuscript/source-repository modification, compilation, rendering, model inference or external data upload. Rights to publish underlying textbook content remain unverified. Machine evidence and reproducible scripts: `analysis/patty_export_audit/`.

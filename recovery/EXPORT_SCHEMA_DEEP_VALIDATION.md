# Targeted export schema and serialization evidence

This extends the cached cohort, not the archive inventory. All 278 cached content identities were located by member and byte hash, including duplicate member names. Only isolated historical-model validation and serialization were newly executed. No exported HTML/script was run.

## Versions and denominators

Historical pinned Pydantic 2.10.6 accepts 278/278; recordwise agreement with the previous 2.14.3 check: True. Python 3.12.14. Strict historical schema remains 225/278; 275 v1 and three v2. This identifies compatibility with the reference models, not the unknown generating release or deployed backend.

| Property | Failing records with property | v1 records | v2 records | Occurrences | Absent after 2.10.6 model_dump |
|---|---:|---:|---:|---:|---:|
| reducedLineSpacing | 42 | 42 | 0 | 252 | 252 |
| editable | 4 | 4 | 0 | 42 | 42 |
| align | 6 | 5 | 1 | 15 | 15 |
| height | 6 | 5 | 1 | 15 | 15 |

Record sets overlap; do not sum these counts to 53. Counts come from observed unexpected fields, not every alternative-branch error emitted by a union validator. A v2 generator also uses itemsPerPage/colorIndex aliases. Strict compliance by version is 224/275 v1 and 1/3 v2; runtime acceptance is 275/275 and 3/3. Three v2 artifacts support examples of serialization, not a v1/v2 population comparison.

The four extra-property names are absent from the reference typed model and were not found as JSON-property consumers in the inspected frontend adapted-exercise renderer. CSS height/line-height is not evidence of consuming an image height or reducedLineSpacing property. Generator aliases itemsPerPage/colorIndex are consumed at AdaptedExerciseRenderer.vue lines 457/471. The observed model_dump drops the four extra-property sets; no browser rendering loss was tested or inferred.

## Duplicate filename, separate identity

- CE2 P52Ex1.json: canonical hash `0f74e401fb0d4b08c2d421bdea9eba729d74595b7d3d83918530173efec1220c`; format v1; controls {'freeTextInput': 3}; 20 text nodes; strict pass True; pinned runtime pass True.
- CE2 P52Ex1.json: canonical hash `ed527a2da61a2e5481a5e14cb16a63d97bcffad2e2aa460b0553f943091c6731`; format v1; controls {'selectableInput': 24}; 31 text nodes; strict pass True; pinned runtime pass True.

The two bodies have different response structures; neither overwrites or supplies provenance for the other. Differences are stored as paths only in deep_schema_results.json, without protected text values. The files do not establish whether they are revisions of one original activity, independent imports or something else.

## Correct source identities

Full backend/patty/adaptation/adapted.py byte SHA-256: `79b693ad5a6c818b3898ee2094c2ef1d763b93e2c0a000c10c30e334192d1a04`. The previously mislabeled hash was this full module. Marker-extracted block after read_text newline normalization and UTF-8 encoding: `561a3c3a0e14f40c24d5d0eb863d969c95007787741a8e130b5fd3e4b76667f1`. Markers are inside adapted.py, not a source module named patty_json_to_html.py. Exact loader and invocation are in deep_schema_check.py. Full-file hash, block hash and wrapper are separate objects.

Input access/redistribution and producing-release provenance remain unresolved. These descriptive checks are supporting evidence for serialization management, not the principal methodological novelty.
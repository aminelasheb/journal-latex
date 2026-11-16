# JSON syntax, versions and compatibility

All 278/278 unique artifacts parse as standard JSON; no repair or normalization was applied to inputs. Canonical serialization was used only for deduplication hashes. Duplicate object keys: 0/278 records. Every exported object is an adapted-exercise body, not a database-provenance wrapper.

Version counts: **275 v1 and 3 v2**, denominator 278 distinct namespace/content artifacts. CM1: 36/36 v1. CE2: 239/242 v1 and 3/242 v2. No other version was found. v1 top-level structure is format/instruction/example/hint/statement/reference; v2 is format/phases/reference. v1 gives one instruction/example/hint with statement pages; v2 groups these fields by phase and can use a generated statement. This is structural variation, not evidence of improved pedagogy.

## Two actual compatibility checks

- Syntactic validity: 278/278.
- Strict generated JSON Schema: **225/278** compatible (80.94%); **53/278** incompatible. CM1 31/36 pass; CE2 194/242 pass. v1: 224/275 pass; v2: 1/3 pass. These are compliance measurements for this finite exported cohort and named schema, not adaptation success rates.
- Actual isolated Pydantic models: **278/278** accepted by `Exercise.model_validate`. This model permits extra fields and aliases; acceptance does not establish lossless preservation or equality to the stricter published schema. No renderer or backend was started.

Schema: `C:\Users\lasheb\Desktop\patty\Patty\backend\generated\adapted-exercise-schema.json`, SHA-256 `8fe9e048828472e1d35334bb634db5021f1e5e54d298a80b031925c2589b2ffb`, pinned Patty `9bc8e7eaa673d884602ace49f1d1cdd4333c34c8`. Validator: jsonschema 4.26.0; Draft202012Validator, Python 3.12.14. JSON-schema validation uses the real generated schema's dialect selected by jsonschema; no replacement schema was invented. Pydantic 2.14.3 loaded only the exact model block between the source's patty_json_to_html.py markers; SHA-256 `79b693ad5a6c818b3898ee2094c2ef1d763b93e2c0a000c10c30e334192d1a04`. This validator environment differs from pinned production dependencies and does not reproduce a deployed service. Model imports were isolated from application/provider/database code.

## Why checks differ

Generated schema branches restrict additional properties. The observed unrecognized component fields include **reducedLineSpacing**, **editable**, **align** and **height**. The historical Pydantic BaseModel ignores extras: accepting those objects does not demonstrate preservation of these requested display/interaction settings. The v2 generator also uses camelCase `itemsPerPage`/`colorIndex` where the generated schema declares snake_case; the runtime model accepts aliases. Thus a strict-schema failure is not automatically invalid application data, and runtime acceptance is not proof of faithful rendering.

All failing JSON pointers/validators are retained per member/hash in audit_results.json. Focused branch diagnostics (format/kind selected before examining required/additional properties) count: {'reducedLineSpacing': 252, 'editable': 42, 'align': 15, 'height': 15, 'items_per_page': 1, 'itemsPerPage': 1, 'color_index': 1, 'colorIndex': 1}. Counts describe offending field occurrences, not independent errors or invalid-exercise counts; union validators generate many alternative-branch messages. No malformed file was silently fixed. The schema/runtime discrepancy is evidence of version/validator-management requirements, not a correction to any published experiment.

Unknown `kind` values were not found. Descriptor `selectableInput` inside a generator's items configuration is not counted as a concrete response control. Unexpected properties are recorded independently of permissive model acceptance. Exact deployed source version and export route remain unknown. Full per-record top keys, field presence, phases/pages, flags, image references and outcomes are persisted, including both P52Ex1 variants.


Audit performed locally, 16 November 2026. No manuscript/source-repository modification, compilation, rendering, model inference or external data upload. Rights to publish underlying textbook content remain unverified. Machine evidence and reproducible scripts: `analysis/patty_export_audit/`.

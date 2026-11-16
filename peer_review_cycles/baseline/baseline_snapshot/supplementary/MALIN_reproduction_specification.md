# MALIN structural-verification reproduction specification

This accompanying specification contains no textbook content. It does not grant access to the original exports or redistribute third-party software. It is prepared for sharing subject to author review; no public deposit is asserted.

## Reference objects
- Patty commit: 9bc8e7eaa673d884602ace49f1d1cdd4333c34c8.
- Schema: backend/generated/adapted-exercise-schema.json; SHA-256 8fe9e048828472e1d35334bb634db5021f1e5e54d298a80b031925c2589b2ffb.
- Model-source block SHA-256: 79b693ad5a6c818b3898ee2094c2ef1d763b93e2c0a000c10c30e334192d1a04. This is the isolated model block between the patty_json_to_html.py source markers, rather than the entire module. Recover the exact original source from the permitted reference checkout before executing; a hash is not a software distribution.
- Validation environment: Python 3.12.14, jsonschema 4.26.0, Pydantic 2.14.3. The historical application requirements specify Pydantic 2.10.6; the structural result is not a deployment test.

## Finite-cohort procedure
1. Obtain permission to process the four project-provided archives. Treat this as a convenience collection, without random sampling or an expected-source-exercise denominator.
2. Inspect nested ZIP members using bounded recursion and safe paths; do not execute archive content. Record archive/member SHA-256 identifiers.
3. Parse every JSON body without correction. Identify repeated members by hashes; identify equivalent parsed bodies by canonical JSON content. Keep textbook namespace in the identity. Preserve distinct content sharing a filename.
4. The expected retained cohort is 36 CM1 2019 and 242 CE2 2019 bodies. The Fantastic collection is empty. The two CM1 archives repeat bodies; nested CE2/Fantastic archives repeat the standalone archives. CE2 P52Ex1.json has two distinct bodies and must not be collapsed by name.
5. Separately record JSON parsing, Draft 2020-12 validation against the exact historical schema, and Exercise.model_validate acceptance using the isolated historical models. Do not silently repair content. Record validation errors separately from accepted bodies and do not write ignored-field behavior back into source exports.
6. Expected results: JSON 36/36 and 242/242; strict schema 31/36 and 194/242; runtime acceptance 36/36 and 242/242. Combined strict schema: 225/278; runtime acceptance: 278/278.
7. Characterize extra properties and aliases, schema version, and image references. Expected versions: 275 v1 and three v2; six bodies have 15 image nodes. Missing assets and image-URL mappings prevent a rendering test from these bodies alone.

## Interpretation and further reproduction requirements
Neither parser acceptance nor schema rejection measures educational quality. Permissive models can ignore fields. This protocol does not regenerate adaptations, run a renderer, reconstruct classifier decisions or establish a trace from the text--style extraction implementation. Full reproduction additionally requires authorized source identities, release-linked settings/prompts/checkpoints, input-to-output mappings, correction/approval history, complete omission denominators and source assets. Private member manifests and original content remain access-controlled; they are not represented as public supplementary data.


# Added export claims and evidence ledger — 16 November 2026

All findings below reuse the completed export audit; no archive parsing, source audit, model execution or review was rerun during integration. JSON paths refer to `analysis/patty_export_audit/audit_results.json`.

| ID | Manuscript location | Claim | Exact evidence fields/artifacts | Producing script/check | Boundary |
|---|---|---|---|---|---|
| E01 | evaluation.tex; export verification | Four supplied ZIPs, nested copies and duplicate CM1 bodies | archives depth=0/1, sha256; member manifest | audit_exports.py; finalize_cached_stats.py | Supplied corpus only; no random selection or source-coverage inference |
| E02 | evaluation.tex; cohort | 278 artifacts: CM1 36, CE2 242; duplicate filename P52Ex1 has two variants | dedup.namespace_canonical_records; aggregate; dedup.filename_conflicts | finalize_cached_stats.py; unique_record_manifest.csv | Content identity, not 278 adjudicated source exercises |
| E03 | components.tex / evaluation.tex | 275 v1 / 3 v2; version-specific body/phases organization | unique_records[].format/top_keys/phase_count | audit_exports.py; historical adapted.py model block | No superiority or complete navigation claim |
| E04 | components.tex; response controls | Five observed response-control kinds; splitWordInput absent | unique_records[].interactive; PATTY_EXPORT_STATISTICS.csv | audit_exports.py; write_reports.py | Generator descriptors excluded from concrete control counts; no behavior test |
| E05 | evaluation.tex; Table 6 | 278/278 JSON parse; strict schema 225/278; runtime model 278/278 | unique_records[].parse_valid/schema_valid/pydantic_valid | audit_exports.py; validate_runtime_models.py | Syntactic/schema/parser outcomes are distinct from successful adaptations |
| E06 | evaluation.tex; Table 6 by namespace | CM1 36/36,31/36,36/36; CE2 242/242,194/242,242/242 | aggregate; unique_records grouped by namespace | Cached audit_results.json and statistical CSV | Finite cohort denominator; no end-to-end performance |
| E07 | evaluation.tex; environment | Python 3.12.14; jsonschema 4.26.0 Draft202012; Pydantic 2.14.3; source9bc8e7e | python,validator,patty_commit,runtime_check; schema/model SHA fields | dependency_install.log; isolated model harness | Pinned production Pydantic2.10.6 differs; production was not tested |
| E08 | evaluation.tex / discussion.tex | 53 strict incompatibilities; extra properties and generator aliases distinguish validators | runtime_check.json_schema_branch_diagnostics; per-record schema errors | validate_runtime_models.py; PATTY_JSON_SCHEMA_AUDIT.md | Runtime effects untested; no inferred rendering loss or corrected content |
| E09 | evaluation.tex; assets | Six artifacts,15 image nodes; no accompanying assets, mappings or standalone HTML | unique_records[].image_identifiers; archives[].assets/html; top_keys | audit_exports.py; export provenance report | Unresolved within supplied collection only, not proof assets absent from service |
| E10 | workflow.tex / evaluation.tex / declarations.tex | Bodies lack per-record source/class/model/settings/correction/approval provenance | unique_records[].top_keys; PATTY_EXPORT_PROVENANCE.md | All unique bodies parsed; prior targeted export-code inspection reused | Application may store records separately; no approval status inferred |
| E11 | evaluation.tex / discussion.tex | No link to latest extraction or Magnard2025 adaptation1798 recovered | runtime_check.candidate_comparisons; archive namespaces; prior supplied-evidence addendum | validate_runtime_models.py; PATTY_EXPORT_PROVENANCE.md | Filename/text resemblance is not a matched execution |
| E12 | workflow.tex; source/deployment boundary | Separate supplied screenshots show adapted previews/displayed approval; not same 2019 sample | PATTY_SUPPLIED_EVIDENCE_ADDENDUM.md; supplied_patty_evidence_2026-11-16.json | Previously completed saved-page/screenshot audit | Observation, not new service test or attributed per-export approval |

## Immutable identities and analysis environment

- Source commit: `9bc8e7eaa673d884602ace49f1d1cdd4333c34c8`.
- Generated schema: `C:\Users\lasheb\Desktop\patty\Patty\backend\generated\adapted-exercise-schema.json`; SHA-256 `8fe9e048828472e1d35334bb634db5021f1e5e54d298a80b031925c2589b2ffb`.
- Model source: `C:\Users\lasheb\Desktop\patty\Patty\backend\patty\adaptation\adapted.py`; SHA-256 `79b693ad5a6c818b3898ee2094c2ef1d763b93e2c0a000c10c30e334192d1a04`.
- Validation: jsonschema 4.26.0; Draft202012Validator; Python 3.12.14; Pydantic 2.14.3.
- Full archive/member identities: PATTY_ARCHIVE_MANIFEST.csv. Cohort identities: analysis/patty_export_audit/unique_record_manifest.csv. Denominator-specific aggregate counts: PATTY_EXPORT_STATISTICS.csv.
- Per-record schema errors, extra properties, component structures and candidate checks: audit_results.json. Reproducibility scripts are retained in the same folder, with project-local dependencies under deps/. Authorized access to original ZIPs is still necessary; the reports grant no redistribution rights.
- Production environment difference: existing PLATFORM_REPRODUCIBILITY.md records historical Pydantic2.10.6. The isolated validation environment above is not the generating or deployed environment.

## Integration verification

Final PDF SHA-256 `60216fa5705cf782c869b15d8f160cb366564055ec01da0dfd387e166aac65de`; 25 pages. 97 rendered internal links verified, zero label/identity mismatches. Table6 and section2.8.3 appear on PDF p16. Machine evidence: build/patty_export_integration/verification.json. Original experimental evaluation text is unchanged after removing the added audit block and reversing the single documented provenance clarification. Both original result tables are exact. Bibliography, main.tex and corrected compile.ps1 are byte-identical to the integration baseline.

# Independent structural reproduction — R2 correction

The procedure consumes authorized ZIP archives directly. No cached record list, UUID, schema verdict or prior acceptance flag is passed into cohort selection or either validator. Root paths/namespaces are acquisition configuration; expected totals are evaluated only after computation.

## Actual execution

Python 3.12.14; Pydantic 2.10.6; jsonschema 4.26.0; actual frozen historical schema and marker-isolated model source checked by hashes.

| Quantity | Newly recomputed | Previously reported comparison |
|---|---:|---:|
| JSON member occurrences, including duplicates | 556 | 556 |
| Namespace/canonical-content artifacts | 278 | 278 |
| JSON parsing passes | 278 | 278 |
| Strict Draft2020-12 schema passes | 225 | 225 |
| Isolated pinned-model passes | 278 | 278 |
| Namespace/filename identities | 277 | 277 |

CM1:36/36 parse,31/36 strict,36/36 pinned-model; CE2:242/242 parse,194/242 strict,242/242 pinned-model. Versions275v1/3v2. Two different CE2 P52Ex1 contents remain distinct. The recomputed canonical identity set and per-artifact strict/model outcomes agree with the old cache in a separate posthoc comparison. No cached verdict serves as a newly measured result.

## Exact selection and checking

reproduce.py bounds recursion at3,10,000members/archive,32MiB/member,256MiB cumulative uncompressed bytes and ratio1,000. Unsafe traversal/absolute/drive/control-character/symlink members fail closed. Nothing is extracted or executed from archives. Nested textbook namespaces are explicit filename-based acquisition labels; they are not source-exercise provenance. UTF-8/BOM parsing rejects duplicate keys and nonstandard constants. Parsed objects are canonicalized with sort_keys=True, ensure_ascii=False, separators comma/colon, allow_nan=False, UTF-8. Deduplication uses namespace plus canonical SHA256, not filename. Invalid JSON has a separate namespace/raw-digest identity and remains a failed artifact, rather than being silently dropped. Duplicate ZipInfo entries are read individually. Actual Draft202012Validator and historical Exercise.model_validate run on each selected body. Results contain metadata/errors without protected text values.

## Copyright-free route

structural_validation/check_fixtures.py creates original valid, strict-extra-property-invalid and unsupported-version bodies. An original nested ZIP includes equivalent serializations and distinct content sharing a filename. Seven expectation checks pass:5occurrences→4artifacts,4parsepasses,2strictpasses,3pinned-modelpasses,3namespace/filenameidentities, and unsafe-path rejection. This tests checker mechanics, not real adaptation quality. Fixture expectations are encoded before execution.

## Replay and access

Install Python3.12, pydantic==2.10.6 and jsonschema==4.26.0 in an isolated environment. Obtain the two historical source files at their stated hashes and the authorized four archives. Complete archives_config.template.json with paths/namespaces. Run `python reproduce.py --archives-config CONFIG --snapshot SNAPSHOT --output RESULTS` (optional --deps locations for existing packages). With --expect, comparison occurs after results are computed and never changes them. An expected-count mismatch exits unsuccessfully while retaining actual results. Local data-free package contains code/config templates/fixtures; protected exports and third-party sources are excluded. Controlled-access procedure is prepared, not represented as an approved public service. No DOI or release is claimed.

This reproduces finite structural checks, not generation provenance, renderer behavior, pedagogy, accessibility or production integration.

## Distribution and source access

Versioned local candidate: r2_corrections/release_candidate. CONTROLLED_ACCESS.md lists exact source requests, hash verification and permissions/contact decisions. Separate interface and structural environments are required. Old deep_schema_check.py cached flags are not inputs to the independent route. All original evidence is preserved. Public distribution is pending author/rights-holder approval.

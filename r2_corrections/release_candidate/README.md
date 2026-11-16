# MALIN S1/S2 focused R2 candidate

Original copyright-free fixtures, corrected interface prototype (version2), literal expectations and executed results; independent archive-to-schema/model route; S1 methodological decision records/comparison locators; source hash and function locators. CONTROLLED_ACCESS.md describes obtainable files, hashes and the approvals still required. This package contains no third-party source code or protected textbook exports.

## Interface example
Use Python3.12 in a dedicated environment with requirements-interface.txt. Set MALIN_SOURCE_SNAPSHOT to the authorized snapshot directory (see CONTROLLED_ACCESS.md), then run:
`python r2_corrections/interface_validation/tests/run_tests.py`
Expected: original24 + regression16 =40 passing assertions, one original exercise and mutations. Results are regenerated in the tests directory; fixture files are regenerated with local paths. Old shipped results are comparators, not test inputs.

## Copyright-free structural checker
Use a separate Python3.12 environment with requirements-structural.txt and the two approved historical source files; set MALIN_SOURCE_SNAPSHOT, then run:
`python r2_corrections/structural_validation/check_fixtures.py`
Expected:7 literal checks pass (5JSON occurrences,4distinct,4parse,2strict,3model,3namespace/filename IDs, unsafe path rejected). These expectations were defined before execution. Local dependency-directory fallbacks are optional and absent here; standard installed packages are sufficient.

## Authorized export cohort
Create a private config from r2_corrections/structural_validation/archives_config.template.json and obtain permitted archive bytes at documented hashes. Run:
`python r2_corrections/structural_validation/reproduce.py --archives-config CONFIG --snapshot SNAPSHOT --output RESULTS --expect r2_corrections/structural_validation/expected_previous_counts.json`
No cached member list/verdict is read by this route. The optional expectation comparison follows computation. The independent_results.json output supplies archive hashes and actual recalculated per-body verdicts. posthoc_cached_comparison.json is a later comparison only. No public input availability, generation provenance, renderer behavior or pedagogical validity is implied.

S1 contains primary locators and normative decisions. S2 contains metadata and the prior claim-to-code map, not third-party code. Historical deep_schema_check.py was a serializer follow-up using cached verdicts; it is not the independent route supplied here. No DOI or approved release is claimed.

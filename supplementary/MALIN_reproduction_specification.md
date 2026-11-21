# Reproduction commands and actual access tiers

Extract MALIN_S1_S2_Extraction_Pedagogy_Candidate.zip into a fresh directory. Run from that directory. Python3.12.14 was used locally. No source checkout is bundled. No absolute development path is needed: supply explicit paths for authorized inputs. Two isolated environments avoid conflating Pydantic versions.

## Tier1 — entirely original material, standard library only
`python standalone_checks.py`
Eight helper assertions check exact code-point/space/line-break distinctions, null/absence, explicit bank entries and strict duplicate-key rejection. These are original utility tests, not execution of the historical model or real-cohort validation.

## Tier2 — exact authorized source contracts
Create a Python3.12 environment and install requirements-interface.txt (Pydantic2.14.3 and pinned transitive requirements). Set MALIN_SOURCE_SNAPSHOT to a directory containing the exact source layout and hashes in S2/source_manifest.json. The interface route needs only patty/backend/patty/extraction/extracted.py and latest/classification/src/exercise_classifier.py.
`python authorized_edge_checks.py`
This executes the existing40 model/consumer assertions and six precise content/type checks, with separate outputs. It does not infer46 independent exercises. No model provider, weights, database or browser is invoked.

For original counterexamples: `python reproduce_counterexamples.py` (same source requirement). Both behaviors must return true; this executes the retained illustrative version1, not the corrected converter.

## Tier2 — historical schema fixtures
Use a separate environment with requirements-structural.txt (Pydantic2.10.6/jsonschema4.26.0 plus pinned transitive requirements). The exact schema and adapted.py hashes are in the source manifest. Set MALIN_SOURCE_SNAPSHOT.
`python r2_corrections/structural_validation/check_fixtures.py`
Expected7/7 literal expectations; original JSON/ZIP fixtures contain no textbook content. The actual historical schema/model still require authorized access. The test is not entirely self-contained without those two files.

## Tier3 — protected export archives
Obtain the four permitted source ZIPs at the hashes in S2/strict_schema_failure_causes.json / original independent_results.json. Fill r2_corrections/structural_validation/archives_config.template.json with local paths; original protected archives are not bundled.
`python r2_corrections/structural_validation/reproduce.py --archives-config CONFIG --snapshot SNAPSHOT --output results.json --expect r2_corrections/structural_validation/expected_previous_counts.json`
Expected totals are compared after calculation; no cached verdict is an input. For cause accounting:
`python failure_accounting.py --config CONFIG --snapshot SNAPSHOT --output causes`
Both scripts use standard installed packages; optional --deps paths are local convenience only. The latter recomputes every full-schema verdict and diagnostic cause from source bytes, never from S2 verdict tables.

## Tier4 — presently unreproducible stronger claims
No supplied reproduction demonstrates a matched production extraction→classification→adaptation→HTML trace, deployed rendering/approval, learner access or pedagogical equivalence. Historical metric inconsistencies require original predictions not supplied here.

## Actual fresh replay
tests/fresh_replay.json records local fresh-directory replay:8/8 original utility assertions,40/40 historical-contract assertions plus6/6 content/type edges,7/7 historical-schema fixture expectations. Real archives were recomputed once for the new accounting question, yielding278/225/278. The first edge-test draft removed the fixture's required image marker while keeping images=true and correctly failed the image invariant; the corrected CRLF fixture retains the marker. This fixture construction mistake is not a converter defect. No external independent team execution is claimed.


The current local bundle is extraction_pedagogy_revision/MALIN_S1_S2_Extraction_Pedagogy_Candidate.zip. It retains previous original executable checks/results and adds operational decisions and resource-access evidence. It is separate from the link-readable extraction distribution; this revision does not upload or publicly deposit S1/S2. External access and rights remain author-managed.

## Detailed implementation and verification companion
S2/MALIN_implementation_and_verification_details.md retains the exact extraction, converter, classifier-input, provider, worker and test/diagnostic specifications summarized in the main article. The section names are the main-text supplementary locators. No executable, fixture, expected result or protected input is changed by this documentation update.

The pedagogical-category concordance in S1 identifies the thesis sections, classification populations and examples used to explain operation/adaptation distinctions. S2 preserves the separate extraction configuration records. These are documentary clarifications, not changed executable tests or results.

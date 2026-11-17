from pathlib import Path
import shutil,json,hashlib,zipfile,csv
O=Path(__file__).resolve().parent;R=O.parent;S=O/'supporting_materials'
def cp(p,q):q.parent.mkdir(parents=True,exist_ok=True);shutil.copy2(p,q)
def put(p,t):p=O/p;p.parent.mkdir(parents=True,exist_ok=True);p.write_text(t.strip()+'\n',encoding='utf-8')
for p in (R/'supplementary').glob('*'):
 if p.is_file():cp(p,S/'S1'/p.name)
for n in ['OPERATIONAL_PRESERVATION_SPECIFICATION.md','WORKED_PRESERVATION_DECISION.md','INTEROPERABILITY_PRIOR_ART.md','DOCUMENT_PARSING_VERSION_CONCORDANCE.md']:
 cp(O/n,S/'S1'/n)
cp(S/'S1_operational_decisions.csv',S/'S1/MALIN_preservation_decisions.csv')
for n in ['source_manifest.json','CLAIM_TO_CODE_EVIDENCE.md']:cp(R/'recovery/reproducibility'/n,S/'S2'/n)
for n in ['STRICT_SCHEMA_FAILURE_CAUSES.md','strict_schema_failure_causes.json','content_free_verdicts.csv','strict_schema_failure_table.csv','failure_accounting.py']:cp(O/n,S/'S2'/n)
cp(O/'failure_accounting.py',S/'failure_accounting.py')
cp(R/'recovery/interface_validation/converter_prototype/converter.py',S/'legacy_converter_for_counterexamples.py')
cp(R/'r2_corrections/pre_fix_counterexamples.json',S/'S2/original_counterexample_results.json')
cp(O/'tests/fresh_replay.json',S/'S2/fresh_replay_log.json')
put(Path('REPRODUCTION_COMMANDS.md'),'''# Reproduction commands and actual access tiers

Extract MALIN_S1_S2_Final_Candidate.zip into a fresh directory. Run from that directory. Python3.12.14 was used locally. No source checkout is bundled. No absolute development path is needed: supply explicit paths for authorized inputs. Two isolated environments avoid conflating Pydantic versions.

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
''')
put(Path('ARTIFACT_AVAILABILITY_MATRIX.md'),'''# Artifact availability and rights matrix

Version/hash means the relative file SHA256 in supporting_materials/release_manifest.json unless a source hash is explicitly supplied. Local package existence does not establish public deposit or authorized release.

| Artifact | Version/hash | Required for | Access status | Reproduction command | Rights restriction |
|---|---|---|---|---|---|
| Original exercise/SVG, converter2, expectations/results | POC2; file hashes in package manifest | Exact representation example | Local candidate, separable for author-approved release | python authorized_edge_checks.py | Code/fixture licensing needs author approval; actual model inputs separately required |
| Original utility decoder and assertions | source_io.py, standalone_checks.py hashes | Code-point policy and input-decoding checks | Local, no third-party dependency/source | python standalone_checks.py | Proposed license only, no assumed release approval |
| Historical counterexample converter1/script/results | Package hashes | Reproduce two recorded defects | Local original illustrative code; source contracts external | python reproduce_counterexamples.py | Same author/source clearance distinction |
| Selected33 source files | Snapshot0142c3c35e04134de15b22cfa9f358df295173f0f828d3cdf89669596240ab26 | Actual historical model/latest consumer and inspected claims | Private frozen bytes, not in package | MALIN_SOURCE_SNAPSHOT plus relevant tier2 command | Do not infer availability from hashes or a GitHub URL; public file retrieval returned404 during this check |
| Historical schema/adapted.py | 8fe9e048… /79b693ad…; full hashes in manifest | Exact strict/model reproduction | Authorized source request; not bundled | check_fixtures.py or reproduce.py | Third-party redistribution not approved |
| Original strict-schema checker fixtures | Package hashes | Test checker without textbook content | Original fixtures local; schema/model external | check_fixtures.py | Original content separable; executable historical test requires tier2 source |
| Four textbook-derived ZIPs | Archive SHA256 in independent results |278-body cohort replay | Private authorized inputs; excluded | reproduce.py /failure_accounting.py | Protected content; no public redistribution |
| Content-free verdict/error/property tables | Per-body hashes and cause sets | Verify accounting/compare permitted reproduction | Local metadata candidate | Generated by failure_accounting.py | Release still subject to metadata/rights review |
| S1 inventory/spec/comparison/worked record | Manifest hashes | Reuse decision procedure and locate source evidence | Local submission/deposit candidate | Inspect CSV/MD | Proposed CC BY4.0 requires approval; quoted primary-source material not relicensed |
| Platform observation evidence | Original inspection records; producing deployment unknown | UI controls documentary claims | Access-controlled; no new UI session or screenshots generated | No production replay supplied | Existing confidential observations cannot be declared public |

Custodian, institutional contact, approval terms and permanent deposit location are UNRESOLVED AUTHOR ACTIONS. No fictitious endpoint is provided.
''')
put(Path('REPRODUCIBILITY_RELEASE_AUDIT.md'),'''# Reproducibility release audit

Original materials: authored fixture/SVG; converter/prototype tests; strict source decoder and utility checks; archive walker/checker; operational decisions and worked record. Third-party/restricted: actual frozen model/consumer/schema modules and source inspection selection, excluded. Protected: textbook-derived export bodies/pages/assets, excluded. Potentially shareable subject to review: hashes, per-body verdicts/property paths, aggregate tables, source locators and manuscript-derived diagrams. No blanket permissive license is assigned.

The candidate contains all original execution scripts, expected outputs, original bug counterexamples, requirements and hash manifest. Standard-library helper tests run without external contracts. Model-linked40+6 assertions and historical-schema7 checks require explicitly documented source files; archive replay additionally requires protected ZIPs. Fresh local replay uses a clean directory, documented source env var and separate environments, not hidden developer-root imports. Existing dependency directories were reused by explicit PYTHONPATH only for this local run, with exact installed-version locks retained. End users can install the same pinned dependencies into ordinary environments; no development absolute path is required by the scripts.

The source manifest identifies33 exact files. A reference GitHub path returned404, so the candidate does not classify the snapshot as publicly obtainable. The minimal source request is2 files for interface tests and2 different files for historical schema tests. Copies may be supplied only after permission; supervised execution is an alternative with weaker independent-verification value. The controlled-access protocol identifies precise bytes and input requirements, but appointing a custodian and supplying an actual durable contact remain unresolved. A DOI is not fabricated; nothing is published automatically.

Full literal stdout/stderr and result metadata from successful replay are retained. This is local reproducibility verification, not an external independent replication or proof of pedagogy/renderability. Prior R2 results were not overwritten. The original40 assertions still pass;6 content/type edges and8 independent utility assertions are reported by obligation, not as an enlarged population experiment.
''')
for n in ['REPRODUCTION_COMMANDS.md','ARTIFACT_AVAILABILITY_MATRIX.md','REPRODUCIBILITY_RELEASE_AUDIT.md']:cp(O/n,S/n)
cp(R/'r2_corrections/release_candidate/CONTROLLED_ACCESS.md',S/'CONTROLLED_ACCESS.md')
put(Path('supporting_materials/LICENSE_PROPOSAL.md'),'''# License proposal — not a grant
Propose MIT for author-owned original scripts and CC BY4.0 for author-owned original documentation/fixtures, subject to author/institution approval and verified ownership. No license is hereby granted or applied to third-party source, protected textbook content or metadata with unresolved rights. Before release, authors must choose terms, add accurate copyright holders and exclude incompatible material. Package is locally prepared, not published.
''')
# Exact existing package versions; no dependency installation or provider execution.
from importlib.metadata import distributions,version
for label,dep in [('interface',R/'build/deps'),('structural',R/'recovery/reproducibility/deps-pydantic-2.10.6')]:
 packages={d.metadata['Name']:d.version for d in (distributions() if label=='interface' else distributions(path=[str(dep)]))}
 names=['pydantic','pydantic_core','annotated-types','typing_extensions','typing-inspection']
 if label=='structural':packages.update({d.metadata['Name']:d.version for d in distributions(path=[str(R/'analysis/patty_export_audit/deps')])});names+=['jsonschema','jsonschema-specifications','referencing','rpds-py','attrs']
 normalized={k.lower().replace('_','-'):(k,v) for k,v in packages.items()}
 selected=[]
 for n in names:
  if n.lower().replace('_','-') in normalized:
   k,v=normalized[n.lower().replace('_','-')];selected.append(f'{k}=={v}')
 # Pin the intended Pydantic even if the common audit dependencies include another version.
 selected=[x for x in selected if not x.lower().startswith(('pydantic==','pydantic-core==','pydantic_core=='))]
 selected+=['pydantic=='+('2.14.3' if label=='interface' else '2.10.6'),'pydantic_core=='+(version('pydantic_core') if label=='interface' else '2.27.2')]
 # Installed core metadata takes precedence for the interface environment.
 if label=='interface':
  for k,v in packages.items():
   if k.lower().replace('_','-')=='pydantic-core':selected=[x for x in selected if not x.startswith('pydantic_core==')]+[f'pydantic_core=={v}']
 (S/f'requirements-{label}.txt').write_text('\n'.join(sorted(selected))+'\n',encoding='utf-8')
manifest=[{'path':p.relative_to(S).as_posix(),'sha256':hashlib.sha256(p.read_bytes()).hexdigest(),'bytes':p.stat().st_size} for p in sorted(S.rglob('*')) if p.is_file() and '__pycache__' not in p.parts and p.name!='release_manifest.json']
(S/'release_manifest.json').write_text(json.dumps({'version':'MALIN-final-reviewer-corrections-2026-11-17','public_release':False,'files':manifest},indent=2),encoding='utf-8')
with zipfile.ZipFile(O/'MALIN_S1_S2_Final_Candidate.zip','w',zipfile.ZIP_DEFLATED) as z:
 for p in sorted(S.rglob('*')):
  if p.is_file() and '__pycache__' not in p.parts:z.write(p,p.relative_to(S).as_posix())
print('Prepared local package and access-tier documentation:',len(manifest),'files')

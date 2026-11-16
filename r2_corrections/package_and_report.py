from pathlib import Path
import shutil,json,hashlib,difflib,zipfile,csv,re
R=Path(__file__).resolve().parents[1];O=R/'r2_corrections';P=O/'release_candidate';P.mkdir(exist_ok=True)
def put(path,t):
 path=Path(path);path.parent.mkdir(parents=True,exist_ok=True);path.write_text(t.strip()+'\n',encoding='utf-8')
def cp(src,dst):
 dst.parent.mkdir(parents=True,exist_ok=True);shutil.copy2(src,dst)
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
for p in (R/'supplementary').glob('*'):
 if p.is_file():cp(p,P/'S1'/p.name)
for folder in ['interface_validation','structural_validation']:
 for p in (O/folder).rglob('*'):
  if not p.is_file() or '__pycache__' in p.parts or p.name=='archives.private.json':continue
  # The original ZIPs are excluded; these ZIPs are newly authored checker fixtures only.
  cp(p,P/'r2_corrections'/p.relative_to(O))
for n in ['source_manifest.json','CLAIM_TO_CODE_EVIDENCE.md']:
 cp(R/'recovery/reproducibility'/n,P/'S2'/n)
for n in ['R2_PRESERVATION_REGRESSION_RESULTS.json','R2_METHOD_DECISION_PROCEDURE.md','R2_INDEPENDENT_SCHEMA_REPRODUCTION.md']:
 cp(R/n,P/'S2'/n)
if (O/'portable_package_replay.json').is_file():
 cp(O/'portable_package_replay.json',P/'S2/portable_package_replay.json')
put(P/'requirements-interface.txt','pydantic==2.14.3')
put(P/'requirements-structural.txt','pydantic==2.10.6\njsonschema==4.26.0')
put(P/'CONTROLLED_ACCESS.md','''# Authorized review and release procedure

Status: prepared local candidate, not deposited or publicly released. No DOI, access approval or rights clearance is asserted. The authors must appoint a corresponding-author/data custodian and supply its durable contact in the submission record before external requests can be routed. This is an unresolved release decision, not an automatic barrier introduced by the software.

1. Custodian reviews original code/fixture authorship, source licenses, export rights and de-identification. Original scripts and synthetic fixture assets are separable from third-party code; protected textbook pages/export bodies are excluded from this candidate.
2. For editor-authorized confidential review, request the exact snapshot ID 0142c3c35e04134de15b22cfa9f358df295173f0f828d3cdf89669596240ab26 and specify either interface replay or structural replay. Use S2/source_manifest.json to request only necessary relative paths/hashes. Interface replay needs patty/backend/patty/extraction/extracted.py and latest/classification/src/exercise_classifier.py; structural replay needs patty/backend/generated/adapted-exercise-schema.json and patty/backend/patty/adaptation/adapted.py. Every supplied source file must match the manifest. The base commit alone cannot reconstruct modified latest files.
3. Custodian verifies each permission and either transfers approved files under the applicable license/confidential agreement through a private institutional channel or offers supervised execution on retained bytes. Record permission scope, reviewer, date and hashes; denial is reported rather than represented as reproduction. Supervised execution is weaker than independent possession/replay.
4. For real-cohort replay, obtain separately authorized four ZIP archives. Match archive hashes in r2_corrections/structural_validation/independent_results.json, create a local path/namespace configuration from the template, and run reproduce.py. Keep textbook content private. Content-free result identities and verdicts suffice for comparison; do not transmit raw bodies through the report.
5. Use separate environments for interface Pydantic2.14.3 and structural Pydantic2.10.6/jsonschema4.26.0. Set MALIN_SOURCE_SNAPSHOT to the approved snapshot directory retaining specified relative paths. No inference, weights, production repository editing or web credentials are needed.
6. Compare generated results with the provided expectations only after computation; retain actual failures. Verify the package/source manifests before and after execution. The sidecar digest is not a signature or external trust anchor.
7. Following author and rights-holder approval, submit the data-free package as a versioned journal supplement or institutional archive and add the persistent location/contact to the manuscript. Archive source/exports only to the extent authorized. Until these steps are completed, independent access is conditional rather than guaranteed.

Remaining human decisions: custodian/contact, authorship/licenses and source redistribution clearance, rights for controlled input access, publication repository/location, author declarations and confirmation of AI-assisted interpretations. No protected content is authorized for public release by this procedure.
''')
put(P/'README.md','''# MALIN S1/S2 focused R2 candidate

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
''')
# Point the current supplementary reproduction document at the genuinely independent implementation.
put(R/'supplementary/MALIN_reproduction_specification.md',(R/'R2_INDEPENDENT_SCHEMA_REPRODUCTION.md').read_text(encoding='utf-8')+'\n\n## Distribution and source access\n\nVersioned local candidate: r2_corrections/release_candidate. CONTROLLED_ACCESS.md lists exact source requests, hash verification and permissions/contact decisions. Separate interface and structural environments are required. Old deep_schema_check.py cached flags are not inputs to the independent route. All original evidence is preserved. Public distribution is pending author/rights-holder approval.\n')
cp(R/'supplementary/MALIN_reproduction_specification.md',P/'S1/MALIN_reproduction_specification.md')
# Reproduce arithmetic from reported cells, without modifying those cells.
models={'Gemini 2.5 Flash':[.980,.897,.998,.978,.978],'Llama 4':[.910,.767,.996,.894,.855],'Qwen 2.5VL':[.960,.725,.970,.746,.826],'Llama 3.2-V':[.380,.612,.917,.148,.762]}
calc={k:{'inputs_Rid_Ftext_Sjson_Rimg_Slabels':v,'recomputed':v[0]*(.40*v[1]+.25*v[2]+.20*v[3]+.15*v[4])} for k,v in models.items()}
put(P/'S2/published_composite_arithmetic.json',json.dumps({'scope':'Arithmetic from source-reported displayed values, not rerun of original predictions','expression':'Rid*(0.40*Ftext+0.25*Sjson+0.20*Rimg+0.15*Slabels)','models':calc},indent=2))
# Package-relative manifest, excluding the manifest itself and any transient bytecode.
manifest=[{'path':p.relative_to(P).as_posix(),'sha256':sha(p),'bytes':p.stat().st_size} for p in sorted(P.rglob('*')) if p.is_file() and p.name!='release_manifest.json' and '__pycache__' not in p.parts]
put(P/'release_manifest.json',json.dumps({'version':'MALIN-S1-S2-R2-local-candidate','status':'authorization and durable access contact pending','files':manifest},indent=2))
with zipfile.ZipFile(O/'MALIN_S1_S2_R2_release_candidate.zip','w',zipfile.ZIP_DEFLATED) as z:
 for p in sorted(P.rglob('*')):
  if p.is_file() and '__pycache__' not in p.parts:z.write(p,p.relative_to(P).as_posix())
print('Data-free package prepared:',len(manifest),'manifest entries; no source/export bodies included.')

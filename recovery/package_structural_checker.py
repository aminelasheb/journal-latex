from pathlib import Path
import json,hashlib,shutil
R=Path(__file__).resolve().parents[1];O=R/'recovery';D=O/'release_candidate'
d=json.loads((R/'analysis/patty_export_audit/audit_results.json').read_text(encoding='utf-8'))
roots=sorted({r['archive'].split('!')[0] for r in d['unique_records']});aliases={r:f'archive{i+1}' for i,r in enumerate(roots)}
rows=[]
for r in d['unique_records']:
 v={k:r[k] for k in ['member','canonical_sha256','sha256','group','format','schema_valid','pydantic_valid','unexpected_fields','interactive','text_nodes']}
 parts=r['archive'].split('!');v['archive']='!'.join([aliases[parts[0]],*parts[1:]]);rows.append(v)
manifest={'scope':'Content-free cached cohort identities/outcomes; not exercise text or generating provenance','unique_records':rows,'archives':[{'alias':aliases[p],'sha256':hashlib.sha256(Path(p).read_bytes()).hexdigest(),'name':Path(p).name} for p in roots]}
(D/'cohort_manifest.json').write_text(json.dumps(manifest,indent=2),encoding='utf-8')
(D/'archive_map.template.json').write_text(json.dumps({aliases[p]:'REPLACE_WITH_AUTHORIZED_ARCHIVE_PATH' for p in roots},indent=2),encoding='utf-8')
(O/'reproducibility/private_archive_map.json').write_text(json.dumps({aliases[p]:p for p in roots},indent=2),encoding='utf-8')
shutil.copy2(O/'deep_schema_check.py',D/'recovery/deep_schema_check.py')
(D/'requirements-structural.txt').write_text('pydantic==2.10.6\njsonschema==4.26.0\n',encoding='utf-8')
p=D/'README.md';p.write_text(p.read_text()+'''
## Structural checker with authorized archives
Use a separate environment with requirements-structural.txt. Set MALIN_SOURCE_SNAPSHOT to the permitted frozen source tree; MALIN_AUDIT_RECORDS to cohort_manifest.json; MALIN_ARCHIVE_MAP to a completed copy of archive_map.template.json. Run `python recovery/deep_schema_check.py`. The code checks pinned model acceptance/serialization using exact member byte identities and includes duplicate ZIP-name handling. Strict historical-schema counts in the manifest are cached original results; the precise independent strict-validation recipe is specified in MALIN_reproduction_specification.md, not rebranded as newly recomputed by this checker. The included manifests contain no protected exercise text and grant no access to original archives.
''',encoding='utf-8')
print('Portable, content-free cohort/checker package prepared; private archive map kept outside release.')

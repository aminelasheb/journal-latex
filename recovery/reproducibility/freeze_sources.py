from pathlib import Path
import sys,csv,re,json,hashlib,subprocess,shutil,datetime
R=Path(__file__).resolve().parents[2];O=Path(__file__).resolve().parent
latest=Path(r'C:\Users\lasheb\Documents\GitHub\extractionPipeline-TxtStyle');patty=Path(r'C:\Users\lasheb\Desktop\patty\Patty')
ls=[x['file'] for x in csv.DictReader((R/'analysis/latest_extraction_file_manifest.csv').open(encoding='utf-8-sig'))]
ls+=['requirements.txt','prompt.txt','promptStyle.txt','tests/test_pipeline.py','tests/test_classify_extractions.py','tests/test_extraction_api.py']
ps=['backend/patty/extraction/extracted.py','backend/patty/extraction/llm/base.py','backend/patty/extraction/submission.py','backend/patty/classification/submission.py','backend/patty/adaptation/adapted.py','backend/patty/adaptation/strategy.py','backend/patty/adaptation/submission.py','backend/patty/adaptation/orm_models.py','backend/patty/api_router/adaptations.py','backend/patty/api_router/export.py','backend/generated/extracted-exercise-schema.json','backend/generated/adapted-exercise-schema.json','backend/requirements-20-main.txt','frontend/package.json','frontend/package-lock.json','frontend/src/adapted-exercise/AdaptedExerciseRenderer.vue']
secret=re.compile(rb'(?:sk-[A-Za-z0-9]{24,}|AIza[A-Za-z0-9_-]{30,}|gh[pousr]_[A-Za-z0-9]{24,}|-----BEGIN (?:RSA |EC |OPENSSH )?PRIVATE KEY-----)')
items=[];excluded=[];meta={}
for name,repo,files in [('latest',latest,ls),('patty',patty,ps)]:
 def git(*a):return subprocess.run(['git',*a],cwd=repo,capture_output=True,text=True,encoding='utf-8').stdout.strip()
 meta[name]={'base_commit':git('rev-parse','HEAD'),'status':git('status','--porcelain'),'scope':'Selected source evidence only, not complete application release'}
 for f in sorted(set(files)):
  p=repo/f
  if not p.is_file():excluded.append({'repository':name,'file':f,'reason':'Absent'});continue
  b=p.read_bytes()
  if secret.search(b):excluded.append({'repository':name,'file':f,'reason':'Potential secret pattern: content not copied'});continue
  items.append({'repository':name,'file':f,'sha256':hashlib.sha256(b).hexdigest(),'bytes':len(b)})
canonical=json.dumps(items,sort_keys=True,separators=(',',':')).encode();sid=hashlib.sha256(canonical).hexdigest();dest=O/'snapshots'/sid
assert not dest.exists(),'Content-addressed snapshot already exists; reuse it'
for row in items:
 src=(latest if row['repository']=='latest' else patty)/row['file'];q=dest/row['repository']/row['file'];q.parent.mkdir(parents=True,exist_ok=True);shutil.copy2(src,q)
 assert hashlib.sha256(q.read_bytes()).hexdigest()==row['sha256']
manifest={'snapshot_id':sid,'identity_rule':'SHA256 of UTF-8 JSON sorted file records (sort_keys=True,separators comma/colon)','files':items,'repositories':meta,'excluded':excluded,'public_release':False,'snapshot_date':'2026-11-16'}
(O/'source_manifest.json').write_text(json.dumps(manifest,indent=2),encoding='utf-8')
(O/'snapshot-path.txt').write_text(str(dest),encoding='utf-8')
old={x['file']:x['sha256'] for x in csv.DictReader((R/'analysis/latest_extraction_file_manifest.csv').open(encoding='utf-8-sig'))}
concord=[{'file':x['file'],'matches_prior_inspection':old.get(x['file'])==x['sha256']} for x in items if x['repository']=='latest' and x['file'] in old]
(O/'prior_manifest_concordance.json').write_text(json.dumps(concord,indent=2),encoding='utf-8')
text=['# Private content-addressed source snapshot','',f'Snapshot identity: `{sid}`. Date: 16 November 2026. {len(items)} selected files. This is a private research evidence object, not a public release or full deployment snapshot. No repository was modified or reset. Original textbook data, weights, credentials, database contents and exports are excluded. Potential credential-pattern detection precedes copying; this is not a guarantee of a complete secret audit. Author release review remains required.','', '| Repository | Relative source | SHA-256 |','|---|---|---|']
text += [f"| {x['repository']} | {x['file']} | `{x['sha256']}` |" for x in items]
(O/'SOURCE_SNAPSHOT_MANIFEST.md').write_text('\n'.join(text),encoding='utf-8')
(O/'SOFTWARE_VERSION_CONCORDANCE.md').write_text('# Software concordance\n\n'+json.dumps(meta,indent=2)+'\n\nThe prior eleven-file extraction manifest is compared in prior_manifest_concordance.json. A matching base commit alone is never treated as evidence of matching working bytes. The source snapshot identifies only the selected files; deployment, checkpoints and provider behavior remain separate. The experimental converter will have its own version and will not modify either implementation.\n',encoding='utf-8')
(O/'REPRODUCIBILITY_LIMITATIONS.md').write_text('# Reproducibility limits\n\nThe selected source bytes and dependencies are frozen privately. No public deposition, DOI, source license approval, model asset release or production run is claimed. Historical Patty source is distinct from live deployment. Interface observations remain observations; no protected screenshot is redistributed. Exact processing/model/prompt/run and source-exercise linkage for the 278 exports is missing. External reuse requires rights review and authorized access. New synthetic tests isolate actual parser models and consumer functions; they cannot reproduce learned extraction or generation without providers, checkpoints and configuration. Human review/signoff has not been completed by this automated workflow.\n',encoding='utf-8')
print(json.dumps({'snapshot_id':sid,'files':len(items),'excluded':excluded,'prior_manifest_matches':all(x['matches_prior_inspection'] for x in concord)},indent=2))

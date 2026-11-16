"""Targeted Pydantic-version/serialization check; cached cohort, no archive re-inventory."""
from pathlib import Path
import sys,json,hashlib,types,zipfile,io,collections,platform,os
R=Path(__file__).resolve().parents[1];O=R/'recovery';sys.path.insert(0,str(R/'build/deps'));sys.path.insert(0,os.environ.get('MALIN_PINNED_DEPS',str(O/'reproducibility/deps-pydantic-2.10.6')))
import pydantic,pydantic.alias_generators
assert pydantic.__version__=='2.10.6'
d=json.loads(Path(os.environ.get('MALIN_AUDIT_RECORDS',str(R/'analysis/patty_export_audit/audit_results.json'))).read_text(encoding='utf-8'))
S=Path(os.environ.get('MALIN_SOURCE_SNAPSHOT') or (O/'reproducibility/snapshot-path.txt').read_text().strip());source=S/'patty/backend/patty/adaptation/adapted.py'
archive_map=json.loads(Path(os.environ['MALIN_ARCHIVE_MAP']).read_text(encoding='utf-8')) if os.environ.get('MALIN_ARCHIVE_MAP') else {}
text=source.read_text(encoding='utf-8');core=text.split('# patty_json_to_html.py begin')[1].split('# patty_json_to_html.py end')[0]
m=types.ModuleType('recovery_real_adapted');sys.modules[m.__name__]=m
exec('from __future__ import annotations\nfrom typing import Any, Iterable, Literal\nimport typing\nimport pydantic.alias_generators\n'+core,m.__dict__);m.Exercise.model_rebuild(_types_namespace=m.__dict__)
cache={}
def raw(r):
 parts=r['archive'].split('!');root=archive_map.get(parts[0],parts[0]);data=cache.setdefault(root,Path(root).read_bytes())
 for part in parts[1:]:
  with zipfile.ZipFile(io.BytesIO(data)) as z:data=z.read(part)
 with zipfile.ZipFile(io.BytesIO(data)) as z:
  for info in z.infolist():
   if info.filename==r['member']:
    b=z.read(info)
    if hashlib.sha256(b).hexdigest()==r['sha256']:return json.loads(b)
 raise RuntimeError('Cached content identity absent')
def lookup(j,path):
 for x in path.strip('/').split('/'):
  if x=='':continue
  j=j[int(x)] if isinstance(j,list) else j[x]
 return j
counts=collections.defaultdict(lambda: {'occurrences':0,'records':set(),'v1_records':set(),'v2_records':set(),'absent_after_dump_occurrences':0})
rows=[];variants=[]
for r in d['unique_records']:
 j=raw(r)
 try:parsed=m.Exercise.model_validate(j);serialized=parsed.model_dump(by_alias=True);ok=True
 except pydantic.ValidationError:ok=False;serialized={}
 key=r['group']+':'+r['canonical_sha256']
 for node in r['unexpected_fields']:
  for prop in node['fields']:
   if prop not in ['reducedLineSpacing','editable','align','height']:continue
   c=counts[prop];c['occurrences']+=1;c['records'].add(key);c[r['format']+'_records'].add(key)
   try:parent=lookup(serialized,node['path']);absent=prop not in parent
   except (KeyError,IndexError,TypeError):absent=True
   c['absent_after_dump_occurrences']+=absent
 rows.append({'namespace':r['group'],'member':r['member'],'canonical_sha256':r['canonical_sha256'],'format':r['format'],'strict_schema_valid':r['schema_valid'],'pydantic_2_14_3':r['pydantic_valid'],'pydantic_2_10_6':ok})
 if r['group']=='CE2_2019' and r['member']=='P52Ex1.json':
  variants.append({'canonical_sha256':r['canonical_sha256'],'format':r['format'],'controls':r['interactive'],'text_nodes':r['text_nodes'],'schema_valid':r['schema_valid'],'native_model_accepted':ok,'body':j})
def differences(a,b,path=''):
 if type(a)!=type(b):return [path+' [type]']
 if isinstance(a,dict):
  out=[path+'/'+k+' [presence]' for k in set(a)^set(b)]
  for k in set(a)&set(b):out+=differences(a[k],b[k],path+'/'+k)
  return out
 if isinstance(a,list):
  out=[path+' [length]'] if len(a)!=len(b) else []
  for i,(x,y) in enumerate(zip(a,b)):out+=differences(x,y,path+'/'+str(i))
  return out
 return [path+' [value]'] if a!=b else []
variant_paths=differences(variants[0]['body'],variants[1]['body']) if len(variants)==2 else []
for v in variants:v.pop('body')
for c in counts.values():
 for k in ['records','v1_records','v2_records']:c[k]=len(c[k])
out={'pydantic_version':pydantic.__version__,'python':platform.python_version(),'accepted':sum(x['pydantic_2_10_6'] for x in rows),'total':len(rows),'same_as_2_14_3_recordwise':all(x['pydantic_2_10_6']==x['pydantic_2_14_3'] for x in rows),'source_file_sha256':hashlib.sha256(source.read_bytes()).hexdigest(),'normalized_model_block_sha256':hashlib.sha256(core.encode('utf-8')).hexdigest(),'properties':dict(counts),'records':rows,'duplicate_filename_variants':variants,'duplicate_filename_difference_paths':variant_paths,'v2_count':sum(x['format']=='v2' for x in rows),'rendering_executed':False,'scope':'Validation and model serialization only; no provider, database or exported HTML execution.'}
(O/'deep_schema_results.json').write_text(json.dumps(out,indent=2),encoding='utf-8')
print(json.dumps({k:v for k,v in out.items() if k not in ['records','duplicate_filename_difference_paths']},indent=2))

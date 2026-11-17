"""Independent archive-to-cohort strict-schema and pinned-model reproduction.

No cached member list or verdict drives selection/validation. No archive files are
extracted and no exported code is executed. Historical trusted model source only.
"""
from pathlib import Path,PurePosixPath
import argparse,collections,hashlib,io,json,platform,re,stat,sys,types,zipfile
MAX_DEPTH=3;MAX_MEMBERS=10000;MAX_MEMBER=32*1024*1024;MAX_TOTAL=256*1024*1024;MAX_RATIO=1000
SCHEMA_SHA='8fe9e048828472e1d35334bb634db5021f1e5e54d298a80b031925c2589b2ffb'
MODEL_SHA='79b693ad5a6c818b3898ee2094c2ef1d763b93e2c0a000c10c30e334192d1a04'
class InspectionError(ValueError):pass
def h(b):return hashlib.sha256(b).hexdigest()
def canonical(j):return json.dumps(j,sort_keys=True,ensure_ascii=False,separators=(',',':'),allow_nan=False).encode('utf-8')
def parse(b):
 def pairs(items):
  obj={}
  for k,v in items:
   if k in obj:raise ValueError('Duplicate JSON key')
   obj[k]=v
  return obj
 return json.loads(b.decode('utf-8-sig'),object_pairs_hook=pairs,parse_constant=lambda x:(_ for _ in ()).throw(ValueError('Nonstandard JSON constant')))
def load_validators(snapshot):
 import jsonschema,pydantic,pydantic.alias_generators
 from importlib.metadata import version
 if pydantic.__version__!='2.10.6' or version('jsonschema')!='4.26.0':raise InspectionError('Pinned environment required: Pydantic2.10.6 and jsonschema4.26.0')
 snapshot=Path(snapshot)
 sp=snapshot/'patty/backend/generated/adapted-exercise-schema.json';mp=snapshot/'patty/backend/patty/adaptation/adapted.py'
 if h(sp.read_bytes())!=SCHEMA_SHA or h(mp.read_bytes())!=MODEL_SHA:raise InspectionError('Historical schema/model identity mismatch')
 schema=parse(sp.read_bytes());jsonschema.Draft202012Validator.check_schema(schema)
 text=mp.read_text(encoding='utf-8');core=text.split('# patty_json_to_html.py begin')[1].split('# patty_json_to_html.py end')[0]
 m=types.ModuleType('r2_pinned_adapted');sys.modules[m.__name__]=m
 exec('from __future__ import annotations\nfrom typing import Any, Iterable, Literal\nimport typing\nimport pydantic.alias_generators\n'+core,m.__dict__)
 m.Exercise.model_rebuild(_types_namespace=m.__dict__)
 return jsonschema.Draft202012Validator(schema),m.Exercise,{'python':platform.python_version(),'pydantic':pydantic.__version__,'jsonschema':version('jsonschema'),'schema_sha256':h(sp.read_bytes()),'model_module_sha256':h(mp.read_bytes()),'normalized_block_sha256':h(core.encode('utf-8'))}
def nested_namespace(filename,parent):
 n=filename.casefold()
 if 'ce2' in n:return 'CE2_2019'
 if 'cm1' in n:return 'CM1_2019'
 if 'fantastic' in n:return 'Fantastic'
 return parent
def reproduce(entries,snapshot):
 validator,model,environment=load_validators(snapshot)
 budget=0;members=[];archives=[];unique={};conflicts=collections.defaultdict(set)
 def walk(data,label,namespace,depth=0,ancestors=()):
  nonlocal budget
  ah=h(data)
  if depth>MAX_DEPTH or ah in ancestors:raise InspectionError('Archive recursion bound or cycle')
  if len(data)>MAX_TOTAL:raise InspectionError('Archive byte bound')
  archives.append({'archive':label,'namespace':namespace,'depth':depth,'sha256':ah,'bytes':len(data)})
  with zipfile.ZipFile(io.BytesIO(data)) as z:
   infos=z.infolist()
   if len(infos)>MAX_MEMBERS:raise InspectionError('Member count bound')
   for index,info in enumerate(infos):
    name=info.filename;path=PurePosixPath(name.replace('\\','/'));mode=(info.external_attr>>16)&0xffff
    if path.is_absolute() or '..' in path.parts or ':' in name or stat.S_ISLNK(mode) or any(ord(c)<32 for c in name):raise InspectionError('Unsafe archive member')
    if info.is_dir():continue
    if info.file_size>MAX_MEMBER or info.file_size/max(info.compress_size,1)>MAX_RATIO:raise InspectionError('Member size/ratio bound')
    budget+=info.file_size
    if budget>MAX_TOTAL:raise InspectionError('Cumulative byte bound')
    with z.open(info) as f:b=f.read(MAX_MEMBER+1)
    if len(b)!=info.file_size or len(b)>MAX_MEMBER:raise InspectionError('Member byte count mismatch')
    if path.suffix.lower()=='.zip':walk(b,label+'!'+name,nested_namespace(name,namespace),depth+1,ancestors+(ah,))
    elif path.suffix.lower()=='.json':
     record={'archive':label,'member_index':index,'namespace':namespace,'member':name,'raw_sha256':h(b),'parse_valid':True}
     try:j=parse(b);ch=h(canonical(j));key=(namespace,'canonical',ch)
     except (ValueError,UnicodeError,TypeError):j=None;ch=None;key=(namespace,'invalid-raw',h(b));record['parse_valid']=False
     record['canonical_sha256']=ch;members.append(record);conflicts[(namespace,name)].add(ch or 'invalid:'+h(b))
     if key in unique:unique[key]['occurrences'].append(record);continue
     errors=list(validator.iter_errors(j)) if record['parse_valid'] else []
     strict=record['parse_valid'] and not errors
     try:
      if not record['parse_valid']:raise ValueError('Invalid JSON')
      model.model_validate(j);runtime=True
     except (ValueError,TypeError):runtime=False
     unique[key]={'namespace':namespace,'canonical_sha256':ch,'parse_valid':record['parse_valid'],'format':j.get('format') if isinstance(j,dict) else None,'strict_schema_valid_recomputed':strict,'pydantic_valid_recomputed':runtime,'schema_errors':[{'validator':e.validator,'path':list(e.absolute_path),'schema_path':list(e.absolute_schema_path)} for e in errors],'occurrences':[record]}
 for index,item in enumerate(entries,1):
  p=Path(item['path'])
  if p.stat().st_size>MAX_TOTAL:raise InspectionError('Root archive byte bound')
  walk(p.read_bytes(),item.get('id',f'archive{index}'),item['namespace'])
 u=list(unique.values());by_namespace={}
 for ns in sorted({x['namespace'] for x in u}):
  rr=[x for x in u if x['namespace']==ns];by_namespace[ns]={'artifacts':len(rr),'json_parse':sum(x['parse_valid'] for x in rr),'strict_schema':sum(x['strict_schema_valid_recomputed'] for x in rr),'pydantic':sum(x['pydantic_valid_recomputed'] for x in rr)}
 return {'procedure':'r2-independent-cohort/1','environment':environment,'bounds':{'depth':MAX_DEPTH,'members_per_archive':MAX_MEMBERS,'member_bytes':MAX_MEMBER,'cumulative_bytes':MAX_TOTAL,'compression_ratio':MAX_RATIO},'origins':{'archive_hashes':'source-derived','cohort_and_validation':'newly recomputed from authorized bytes','cached_verdicts_used':False},'archives':archives,'json_member_occurrences':len(members),'distinct_artifacts':len(u),'parsing_passes':sum(x['parse_valid'] for x in u),'strict_schema_passes':sum(x['strict_schema_valid_recomputed'] for x in u),'pydantic_passes':sum(x['pydantic_valid_recomputed'] for x in u),'versions':dict(collections.Counter(x['format'] for x in u)),'by_namespace':by_namespace,'namespace_filename_identities':len(conflicts),'filename_conflicts':[{'namespace':ns,'filename':fn,'distinct_contents':len(c)} for (ns,fn),c in conflicts.items() if len(c)>1],'records':u}
def main():
 p=argparse.ArgumentParser(description=__doc__);p.add_argument('--archives-config',type=Path,required=True);p.add_argument('--snapshot',type=Path,required=True);p.add_argument('--output',type=Path,required=True);p.add_argument('--deps',type=Path,action='append',default=[]);p.add_argument('--expect',type=Path)
 a=p.parse_args()
 for dep in reversed(a.deps):sys.path.insert(0,str(dep))
 entries=json.loads(a.archives_config.read_text(encoding='utf-8-sig'))['archives']
 for item in entries:
  path=Path(item['path']);item['path']=str(path if path.is_absolute() else a.archives_config.parent/path)
 result=reproduce(entries,a.snapshot)
 if a.expect:
  expected=json.loads(a.expect.read_text(encoding='utf-8-sig'));result['posthoc_expected_comparison']={k:{'expected':val,'recomputed':result.get(k),'match':result.get(k)==val} for k,val in expected.items()}
 a.output.parent.mkdir(parents=True,exist_ok=True);a.output.write_text(json.dumps(result,indent=2),encoding='utf-8')
 print(json.dumps({k:result[k] for k in ['distinct_artifacts','parsing_passes','strict_schema_passes','pydantic_passes','versions','json_member_occurrences','namespace_filename_identities','filename_conflicts']},indent=2))
 if a.expect and not all(x['match'] for x in result['posthoc_expected_comparison'].values()):raise SystemExit('Expected values differ; independent results retained')
if __name__=='__main__':main()

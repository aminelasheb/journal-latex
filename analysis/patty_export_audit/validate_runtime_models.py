from pathlib import Path
import sys,json,types,zipfile,collections,hashlib,re
O=Path(__file__).resolve().parent;R=O.parents[1];P=Path(r'C:\Users\lasheb\Desktop\patty\Patty');sys.path.insert(0,str(R/'build/deps'))
import pydantic
d=json.loads((O/'audit_results.json').read_text(encoding='utf-8'))
source=P/'backend/patty/adaptation/adapted.py';text=source.read_text()
core=text.split('# patty_json_to_html.py begin')[1].split('# patty_json_to_html.py end')[0]
m=types.ModuleType('isolated_patty_adapted');sys.modules[m.__name__]=m
exec('from __future__ import annotations\nfrom typing import Any, Iterable, Literal\nimport typing\nimport pydantic.alias_generators\n'+core,m.__dict__)
m.Exercise.model_rebuild(_types_namespace=m.__dict__)
cache={}
def raw(r):
 parts=r['archive'].split('!');data=Path(parts[0]).read_bytes() if parts[0]not in cache else cache[parts[0]]
 cache[parts[0]]=data
 for member in parts[1:]:
  with zipfile.ZipFile(__import__('io').BytesIO(data))as z:data=z.read(member)
 with zipfile.ZipFile(__import__('io').BytesIO(data))as z:
  # Duplicate names: select by content identity rather than z.read(name), which picks the last.
  for i in z.infolist():
   if i.filename==r['member']:
    b=z.read(i)
    if hashlib.sha256(b).hexdigest()==r['sha256']:return json.loads(b)
 raise ValueError('Member identity not found')
prefills=collections.Counter();exceptions=[];params=collections.defaultdict(collections.Counter)
for r in d['unique_records']:
 j=raw(r)
 try:
  m.Exercise.model_validate(j)
  r['pydantic_valid']=True;r['pydantic_errors']=[]
 except pydantic.ValidationError as e:
  r['pydantic_valid']=False;r['pydantic_errors']=[{'path':'/'.join(map(str,x['loc'])),'type':x['type']}for x in e.errors(include_input=False,include_context=False)]
 # Most interpretable JSON-schema failure: validate the branch matching format and kind.
 schema=json.loads((P/'backend/generated/adapted-exercise-schema.json').read_text())
 def explain(x,s,path=''):
  if '$ref'in s:s=schema['$defs'][s['$ref'].split('/')[-1]]
  if 'anyOf'in s:
   branches=s['anyOf'];resolved=[schema['$defs'][b['$ref'].split('/')[-1]]if '$ref'in b else b for b in branches]
   selected=[v for v in resolved if isinstance(x,dict) and any(k in x and v.get('properties',{}).get(k,{}).get('const')==x[k] for k in ['format','kind'])]
   if selected:explain(x,selected[0],path)
   else:
    # Containers are selected by their existing defining field.
    selected=[v for v in resolved if isinstance(x,dict) and set(v.get('required',[]))<=set(x) and v.get('type')=='object']
    if selected:explain(x,selected[0],path)
   return
  if isinstance(x,dict):
   props=s.get('properties',{})
   for k in sorted(set(x)-set(props)):
    if s.get('additionalProperties') is False:exceptions.append({'group':r['group'],'member':r['member'],'path':path+'/'+k,'reason':'additionalProperties'})
   for k in s.get('required',[]):
    if k not in x:exceptions.append({'group':r['group'],'member':r['member'],'path':path+'/'+k,'reason':'required'})
   for k,v in x.items():
    if k in props:explain(v,props[k],path+'/'+k)
  if isinstance(x,list):
   for i,v in enumerate(x):explain(v,s.get('items',{}),path+'/'+str(i))
 explain(j,schema)
 # Record parameter-value distributions without copying instructional content.
 def scan(x):
  if isinstance(x,dict):
   k=x.get('kind')
   for f in ['showChoicesByDefault','showOriginalText','increaseHorizontalSpace','reducedLineSpacing','editable','boxed','itemsPerPage','colorIndex']:
    if f in x and isinstance(x[f],(bool,int,float)):params[k or 'container'][f+'='+str(x[f])]+=1
   for v in x.values():scan(v)
  elif isinstance(x,list):
   for v in x:scan(v)
 scan(j)
 # Check only candidate instruction equality in memory, not arbitrary answer-bearing text similarity.
def text_of(x):
 if isinstance(x,dict):
  if x.get('kind')=='text':return x.get('text','')
  if x.get('kind')=='whitespace':return ' '
  return ' '.join(text_of(v)for v in x.values()if isinstance(v,(dict,list)))
 if isinstance(x,list):return ' '.join(map(text_of,x))
 return ''
E=Path(r'C:\Users\lasheb\Documents\GitHub\extractionPipeline-TxtStyle');up=json.loads((E/'service-data/jobs/52f7b350-f1cb-4b71-9c53-cc5030241715/extractionOut/page_7.json').read_text(encoding='utf-8'))
candidate=next(x for x in up if x['id']=='p7_ex10')
norm=lambda s:re.sub(r'\s+',' ',s).strip().casefold()
comparisons=[]
for r in d['unique_records']:
 if r['member'].lower() in ['p7ex10.json','p6ex1.json']:
  j=raw(r);inst=j.get('instruction') if j.get('format')=='v1'else (j.get('phases')or[{}])[0].get('instruction')
  comparisons.append({'group':r['group'],'file':r['member'],'same_filename_candidate_only':True,'instruction_equals_upstream_after_whitespace_case_normalization':norm(text_of(inst))==norm(candidate['properties']['instruction']),'has_source_pdf_digest':False,'verified_match':False})
d['runtime_check']={'pydantic_version':pydantic.__version__,'source_file':str(source),'source_sha256':hashlib.sha256(source.read_bytes()).hexdigest(),'method':'Only the exact model block between patty_json_to_html.py markers loaded in isolated module; no application imports, test models, rendering or inference. model_validate without serialization/repair.','valid':sum(r['pydantic_valid']for r in d['unique_records']),'records':len(d['unique_records']),'json_schema_branch_diagnostics':exceptions,'numeric_bool_parameters':{k:dict(v)for k,v in params.items()},'candidate_comparisons':comparisons}
(O/'audit_results.json').write_text(json.dumps(d,ensure_ascii=False,indent=2),encoding='utf-8')
print(json.dumps({'runtime_valid':d['runtime_check']['valid'],'schema_issues':dict(collections.Counter(x['path'].split('/')[-1]for x in exceptions)),'pydantic_failures':[(r['group'],r['member'],r['pydantic_errors'][:3])for r in d['unique_records']if not r['pydantic_valid']],'candidate_comparisons':comparisons,'images':[(r['member'],r['image_identifiers'])for r in d['unique_records']if r['image_identifiers']]},indent=2))

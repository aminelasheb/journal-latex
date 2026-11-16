"""Bounded read-only export analysis. No archive content is executed or extracted."""
from pathlib import Path,PurePosixPath
import sys,io,zipfile,json,hashlib,csv,collections,re,stat,platform,subprocess
ROOT=Path(__file__).resolve().parents[2]; OUT=Path(__file__).resolve().parent
sys.path.insert(0,str(OUT/'deps'));import jsonschema
P=Path(r'C:\Users\lasheb\Desktop\patty\Patty'); D=Path(r'C:\Users\lasheb\Downloads')
names=['Outils pour le Français CM1 (2019)-adapted-exercises.zip','Outils pour le Français CM1 (2019)-adapted-exercises (1).zip','Outils pour le français CE2 2019-adapted-exercises.zip','Fantastic exercises-adapted-exercises.zip']
names += [p.name for p in Path(r'C:\Users\lasheb\.codex\attachments\9a60f235-4f3c-421c-a03e-61505d2c3fa0').glob('*.zip')]
def h(b):return hashlib.sha256(b).hexdigest()
def fh(p):return h(p.read_bytes())
protected=[ROOT/'main.tex',ROOT/'references.bib',ROOT/'MALIN_Journal.pdf',*(ROOT/'sections').glob('*.tex'),*(ROOT/'figures').glob('*')]
before={str(p):fh(p) for p in protected if p.is_file()}
schema_path=P/'backend/generated/adapted-exercise-schema.json';schema=json.loads(schema_path.read_text())
Validator=jsonschema.validators.validator_for(schema);Validator.check_schema(schema);validator=Validator(schema)
interactive={'freeTextInput','multipleChoicesInput','selectableInput','swappableInput','editableTextInput','splitWordInput'}
kindprops=collections.defaultdict(set)
for v in schema.get('$defs',{}).values():
 if 'const' in v.get('properties',{}).get('kind',{}):kindprops[v['properties']['kind']['const']].update(v['properties'])
allprops=set(k for v in schema['$defs'].values() for k in v.get('properties',{}))
archives=[];members=[];records=[];budget=0
def group(name):
 if 'CE2' in name:return 'CE2_2019'
 if 'CM1' in name:return 'CM1_2019'
 if 'Fantastic' in name:return 'Fantastic'
 return 'UNCONFIRMED'
def walk(data,label,outer,namespace,depth=0,ancestors=()):
 global budget
 digest=h(data)
 if depth>3 or digest in ancestors:raise ValueError('Archive recursion bound/ancestor digest repeated')
 ar={'label':label,'outer':outer,'group':namespace,'depth':depth,'sha256':digest,'bytes':len(data),'members':0,'json':0,'html':0,'assets':0,'nested':0,'other':0,'directories':0,'compressed':0,'uncompressed':0,'unsafe':[],'duplicate_names':[],'zip_comment_bytes':0}
 archives.append(ar)
 with zipfile.ZipFile(io.BytesIO(data)) as z:
  infos=z.infolist();assert len(infos)<=10000
  ar['members']=len(infos);ar['duplicate_names']=[k for k,n in collections.Counter(i.filename for i in infos).items()if n>1];ar['zip_comment_bytes']=len(z.comment)
  for i in infos:
   nm=i.filename;path=PurePosixPath(nm.replace('\\','/'));mode=(i.external_attr>>16)&0xffff
   unsafe=path.is_absolute() or '..' in path.parts or ':' in nm or stat.S_ISLNK(mode) or any(ord(c)<32 for c in nm)
   if unsafe:ar['unsafe'].append(nm);continue
   if i.is_dir():ar['directories']+=1;continue
   assert i.file_size<=32*1024*1024 and i.file_size/max(i.compress_size,1)<=1000
   budget+=i.file_size;assert budget<=256*1024*1024
   with z.open(i) as f:b=f.read(32*1024*1024+1)
   assert len(b)==i.file_size
   suffix=path.suffix.lower();typ='json' if suffix=='.json' else 'html' if suffix in ['.html','.htm'] else 'nested' if suffix=='.zip' else 'assets' if suffix in ['.png','.jpg','.jpeg','.gif','.svg','.webp','.woff','.woff2'] else 'other'
   ar[typ]+=1;ar['compressed']+=i.compress_size;ar['uncompressed']+=len(b)
   item={'archive':label,'outer':outer,'group':namespace,'member':nm,'type':typ,'bytes':len(b),'compressed_bytes':i.compress_size,'sha256':h(b),'zip_timestamp':str(i.date_time),'canonical_sha256':''};members.append(item)
   if typ=='nested':walk(b,label+'!'+nm,outer,group(nm) if group(nm)!='UNCONFIRMED' else namespace,depth+1,ancestors+(digest,))
   if typ=='json':
    duplicate_keys=[]
    def obj(pairs):
     out={}
     for k,v in pairs:
      if k in out:duplicate_keys.append(k)
      out[k]=v
     return out
    rec={'archive':label,'outer':outer,'group':namespace,'member':nm,'sha256':h(b),'parse_valid':False}
    try:j=json.loads(b.decode('utf-8-sig'),object_pairs_hook=obj,parse_constant=lambda x:(_ for _ in ()).throw(ValueError('nonstandard numeric constant')))
    except (ValueError,UnicodeError) as exc:rec['parse_error']=type(exc).__name__;records.append(rec);continue
    rec['parse_valid']=True;rec['duplicate_object_keys']=duplicate_keys
    canon=h(json.dumps(j,sort_keys=True,ensure_ascii=False,separators=(',',':'),allow_nan=False).encode());item['canonical_sha256']=canon;rec['canonical_sha256']=canon
    rec['format']=j.get('format') if isinstance(j,dict)else None;rec['top_keys']=sorted(j)if isinstance(j,dict)else []
    errs=list(validator.iter_errors(j));rec['schema_valid']=not errs
    rec['schema_errors']=[{'path':'/'+ '/'.join(map(str,e.absolute_path)),'validator':e.validator,'schema_path':'/'.join(map(str,e.absolute_schema_path))}for e in errs]
    # Detailed failures: oneOf/anyOf children retain paths without printing protected values.
    rec['schema_error_leaves']=[]
    def leaves(e):
     if e.context:
      for c in e.context:leaves(c)
     else:rec['schema_error_leaves'].append({'path':'/'+'/'.join(map(str,e.absolute_path)),'validator':e.validator,'schema_path':'/'.join(map(str,e.absolute_schema_path))})
    for e in errs:leaves(e)
    rec['kinds']={};rec['interactive']={};rec['component_parameters']={};rec['image_identifiers']=[];rec['data_uri_count']=0;rec['unexpected_fields']=[];rec['flags']=[];rec['generator_count']=0;rec['text_nodes']=0;rec['empty_text_nodes']=0;rec['possible_prefill_fields']=[]
    def scan(x,path=''):
     if isinstance(x,dict):
      k=x.get('kind');descriptor=path.endswith('/generated/items')
      if k:
       rec['kinds'][k]=rec['kinds'].get(k,0)+1
       if k in interactive and not descriptor:rec['interactive'][k]=rec['interactive'].get(k,0)+1
       rec['component_parameters'].setdefault(k,set()).update(x)
       if k not in kindprops:rec['flags'].append({'kind':'unknown_kind','path':path,'value':k})
       elif set(x)-kindprops[k]:rec['unexpected_fields'].append({'path':path,'fields':sorted(set(x)-kindprops[k])})
      if k=='image':rec['image_identifiers'].append(x.get('identifier'))
      if k=='text':rec['text_nodes']+=1;rec['empty_text_nodes']+=not str(x.get('text','')).strip()
      if 'generated' in x:rec['generator_count']+=1
      if 'lines' in x and x['lines']==[]:rec['flags'].append({'kind':'empty_lines','path':path})
      if 'pages' in x and x['pages']==[]:rec['flags'].append({'kind':'empty_pages','path':path})
      if 'phases' in x and x['phases']==[]:rec['flags'].append({'kind':'empty_phases','path':path})
      if 'contents' in x and x['contents']==[]:rec['flags'].append({'kind':'empty_contents','path':path})
      for key,v in x.items():
       if key in ['answer','answers','value','initialValue','selected','correct','correctAnswer','defaultValue']:rec['possible_prefill_fields'].append({'path':path+'/'+key,'type':type(v).__name__})
       scan(v,path+'/'+key)
     elif isinstance(x,list):
      for idx,v in enumerate(x):scan(v,path+'/'+str(idx))
     elif isinstance(x,str) and x.startswith('data:image/'):rec['data_uri_count']+=1
    scan(j)
    rec['component_parameters']={k:sorted(v)for k,v in rec['component_parameters'].items()}
    phases=j.get('phases',[]) if rec['format']=='v2' else [j] if isinstance(j,dict)else []
    rec['phase_count']=len(phases);rec['statement_pages']=sum(len(p.get('statement',{}).get('pages',[]))for p in phases if isinstance(p.get('statement'),dict))
    rec['instruction_count']=sum(isinstance(p.get('instruction'),dict)for p in phases)
    rec['instruction_text_empty']=sum(not any(c.get('text','').strip() for line in p.get('instruction',{}).get('lines',[]) for c in line.get('contents',[]) if isinstance(c,dict))for p in phases if isinstance(p.get('instruction'),dict))
    rec['field_presence']={k:{'present':sum(k in p for p in phases),'nonnull':sum(p.get(k)is not None for p in phases)}for k in ['instruction','statement','example','hint']}
    m=re.fullmatch(r'P(\d+)Ex(.+)\.json',path.name,re.I);rec['filename_page']=int(m[1])if m else None;rec['filename_exercise']=m[2]if m else None
    rec['controls']=sum(rec['interactive'].values());records.append(rec)
  ar['crc_verified_by_read']=not ar['unsafe']
for name in names:
 p=D/name
 if not p.exists():p=Path(r'C:\Users\lasheb\.codex\attachments\9a60f235-4f3c-421c-a03e-61505d2c3fa0')/name
 walk(p.read_bytes(),str(p),str(p),group(name))
# Count corpus records once per namespace and canonical content. Preserve filenames as additional identity.
unique={};conflicts=collections.defaultdict(set)
for r in records:
 if r['parse_valid']:
  unique.setdefault((r['group'],r['canonical_sha256']),r);conflicts[(r['group'],r['member'])].add(r['canonical_sha256'])
u=list(unique.values())
aggregates={}
for g in sorted(set(r['group']for r in u)):
 rr=[r for r in u if r['group']==g];aggregates[g]={'records':len(rr),'versions':dict(collections.Counter(r['format']for r in rr)),'schema_valid':sum(r['schema_valid']for r in rr),'kinds':dict(sum((collections.Counter(r['kinds'])for r in rr),collections.Counter())),'interactive_occurrences':dict(sum((collections.Counter(r['interactive'])for r in rr),collections.Counter())),'component_record_counts':{k:sum(k in r['interactive']for r in rr)for k in interactive},'pages_inferred_from_filenames':len(set(r['filename_page']for r in rr)),'without_controls':sum(r['controls']==0 for r in rr),'multi_control_types':sum(len(r['interactive'])>1 for r in rr),'multi_phase':sum(r['phase_count']>1 for r in rr),'multi_statement_page':sum(r['statement_pages']>1 for r in rr),'image_records':sum(bool(r['image_identifiers'])for r in rr),'flags_records':sum(bool(r['flags'])for r in rr),'empty_text_nodes':sum(r['empty_text_nodes']for r in rr),'generator_records':sum(r['generator_count']>0 for r in rr)}
out={'schema_file':str(schema_path),'schema_sha256':fh(schema_path),'patty_commit':subprocess.check_output(['git','-C',str(P),'rev-parse','HEAD']).decode().strip(),'validator':f'jsonschema {__import__("importlib.metadata").metadata.version("jsonschema")}; '+Validator.__name__,'python':platform.python_version(),'archives':archives,'members':members,'records':records,'unique_records':u,'aggregate':aggregates,'dedup':{'json_member_occurrences':len(records),'unique_binary_json_hashes_global':len(set(r['sha256']for r in records)),'unique_canonical_hashes_global':len(set(r.get('canonical_sha256')for r in records)),'namespace_canonical_records':len(u),'namespace_filename_identities':len(conflicts),'filename_conflicts':[{'group':g,'member':n,'variants':len(v)}for(g,n),v in conflicts.items()if len(v)>1]},'unchanged_manuscript':all(fh(Path(p))==v for p,v in before.items()),'manuscript_hashes':before}
assert out['unchanged_manuscript']
(OUT/'audit_results.json').write_text(json.dumps(out,ensure_ascii=False,indent=2),encoding='utf-8')
with (ROOT/'PATTY_ARCHIVE_MANIFEST.csv').open('w',newline='',encoding='utf-8-sig')as f:
 w=csv.DictWriter(f,fieldnames=members[0].keys());w.writeheader();w.writerows(members)
print(json.dumps({'archives':[{k:v for k,v in a.items()if k not in ['unsafe']}for a in archives],'dedup':out['dedup'],'aggregate':aggregates},ensure_ascii=False,indent=2))

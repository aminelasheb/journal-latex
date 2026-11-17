"""Experimental English/French exercise mapping. No provider, database or renderer."""
from pathlib import Path
import copy,hashlib,importlib.util,json,re,sys
V='malin-interface-poc/2'
TEXT_FIELDS=('instruction','statement','hint','example','references')
FIELDS={'number','instruction','statement','hint','example','references','labels'}
TOP={'id','type','images','image_type','properties','classification'}
IMAGE_TYPES={'none':'none','single':'unique','ordered':'ordered','unordered':'unordered','composite':'composite'}
class ConversionError(ValueError):pass
def load_contracts(snapshot):
 snapshot=Path(snapshot)
 def load(name,path):
  spec=importlib.util.spec_from_file_location(name,path);m=importlib.util.module_from_spec(spec);sys.modules[name]=m;spec.loader.exec_module(m);return m
 legacy=load('recovery_real_extracted',snapshot/'patty/backend/patty/extraction/extracted.py')
 latest=load('recovery_real_classifier',snapshot/'latest/classification/src/exercise_classifier.py')
 return legacy,latest
def canon(x):return json.dumps(x,sort_keys=True,ensure_ascii=False,separators=(',',':'),allow_nan=False).encode('utf-8')
def digest(x):return hashlib.sha256(canon(x)).hexdigest()
def word_bank(labels):
 if not isinstance(labels,list) or any(not isinstance(x,str) for x in labels):
  raise ConversionError('Word bank must be an explicit string list')
 if any(r'\image' in x for x in labels):
  raise ConversionError('Image syntax is unsupported in word-bank labels')
 return '\n'.join(labels) if labels else None
def image_references(properties,identifier):
 # Metadata channels do not carry instructional image markup.
 if r'\image' in identifier or r'\image' in properties['number']:
  raise ConversionError('Image syntax is unsupported in identifiers/numbers')
 refs=[]
 for field in TEXT_FIELDS:
  value=properties.get(field) or ''
  matches=list(re.finditer(r'\\image\{([^{}]+)\}',value))
  if r'\image' in re.sub(r'\\image\{([^{}]+)\}','',value):
   raise ConversionError('Malformed or unsupported image syntax in '+field)
  refs.extend(m.group(1) for m in matches)
 return list(dict.fromkeys(refs))
def convert(exercise,context,assets,legacy,latest,seen=None):
 e=copy.deepcopy(exercise);p=e.get('properties')
 def require(ok,msg):
  if not ok:raise ConversionError(msg)
 require(context.get('source_contract')=='latest-prompt-style/observed-1','Unsupported source contract version')
 require(context.get('target_contract')=='patty-9bc8e7e/extracted','Unsupported target contract version')
 require(set(e)<=TOP,'Unsupported top-level fields')
 require(e.get('type')=='exercise','Unsupported source exercise type')
 require(isinstance(e.get('id'),str) and bool(e['id']),'Missing exercise ID')
 require(isinstance(p,dict) and set(p)<=FIELDS,'Unsupported or absent source properties')
 for key in ['number','instruction','statement']:
  require(isinstance(p.get(key),str) and bool(p[key]),'Missing mandatory converter field: '+key)
 bank=word_bank(p.get('labels'))
 require(e.get('classification') in latest.CLASS_NAMES,'Unknown adaptation class')
 require(context.get('classification_provenance') in ['synthetic-manual','imported-record'],'Unattributed imported class')
 require(isinstance(context.get('source_document_sha256'),str) and bool(re.fullmatch('[a-f0-9]{64}',context['source_document_sha256'])),'Missing source digest')
 require(isinstance(context.get('pdf_page'),int) and not isinstance(context['pdf_page'],bool) and context['pdf_page']>0,'Invalid source page')
 identity=(context['source_document_sha256'],context['pdf_page'],e['id'])
 require(seen is None or identity not in seen,'Duplicate source exercise identity')
 require(isinstance(e.get('images'),bool) and e.get('image_type') in IMAGE_TYPES,'Unsupported image metadata')
 for key in ['hint','example','references']:
  require(p.get(key) is None or isinstance(p[key],str),'Unsupported optional text field: '+key)
 # Call the actual latest consumer, not a reimplementation.
 latest_pair=latest.exercise_inputs(e)
 refs=image_references(p,e['id'])
 require(e['images']==bool(refs),'Image flag/reference inconsistency')
 mapped=[]
 for ref in refs:
  require(ref in assets,'Missing crop mapping: '+ref);a=assets[ref]
  require(a.get('owner')==e['id'] and a.get('document_sha256')==context['source_document_sha256'] and a.get('pdf_page')==context['pdf_page'],'Wrong asset ownership')
  path=Path(a.get('path',''));require(path.is_file(),'Missing image asset')
  require(hashlib.sha256(path.read_bytes()).hexdigest()==a.get('sha256'),'Image digest mismatch')
  require(isinstance(a.get('target_asset_id'),str) and bool(a['target_asset_id']),'Missing target asset identity')
  mapped.append({'crop_id':ref,**{k:v for k,v in a.items() if k!='path'}})
 payload={'id':e['id'],'type':'exercice','images':e['images'],'type_images':IMAGE_TYPES[e['image_type']],
          'properties':{'numero':p['number'],'consignes':[p['instruction']],'enonce':p['statement'],'conseil':p.get('hint'),'exemple':p.get('example'),'references':p.get('references'),'autre':bank}}
 model=legacy.Exercise.model_validate(payload);native=model.model_dump()
 # This assembly is transcribed from frozen extraction/submission.py, not invoked DB code.
 hp=native['properties'];historical_pair=('\n'.join(filter(None,hp['consignes']+[hp['conseil'],hp['exemple']])),hp['enonce'])
 historical_full='\n'.join(filter(None,[historical_pair[0],hp['enonce'],hp['references'],hp['autre']]))
 out={'prototype_version':V,'native_payload':native,'sidecar':{'context':copy.deepcopy(context),'source_contract_keys':sorted(e),'source_property_keys':sorted(p),'labels':copy.deepcopy(p['labels']),'classification':e['classification'],'classification_import_status':'retained-only; not imported into Patty classifier or strategy selection','asset_mapping':mapped},
      'derived':{'latest_classifier_inputs':list(latest_pair),'historical_classifier_inputs':list(historical_pair),'historical_adaptation_full_text':historical_full,'classifier_inputs_equivalent':latest_pair==historical_pair},'source_content_digest':digest(e)}
 if seen is not None:seen.add(identity)
 return out
def reverse(envelope):
 if envelope.get('prototype_version')!=V:raise ConversionError('Unsupported prototype version')
 s=envelope['sidecar'];t=envelope['native_payload'];p=t['properties']
 # Recoverability from the sidecar is insufficient: adaptation consumes native autre.
 if p.get('autre')!=word_bank(s.get('labels')):
  raise ConversionError('Native word-bank and sidecar labels are inconsistent')
 if len(p['consignes'])!=1:raise ConversionError('Instruction segmentation no longer reversible')
 q={'number':p['numero'],'instruction':p['consignes'][0],'statement':p['enonce'],'hint':p['conseil'],'example':p['exemple'],'references':p['references'],'labels':copy.deepcopy(s['labels'])}
 e={'id':t['id'],'type':'exercise','images':t['images'],'image_type':{v:k for k,v in IMAGE_TYPES.items()}[t['type_images']],'properties':{k:q[k] for k in s['source_property_keys']},'classification':s['classification']}
 e={k:e[k] for k in s['source_contract_keys']}
 if digest(e)!=envelope['source_content_digest']:raise ConversionError('Round-trip field mismatch')
 refs=image_references(e['properties'],e['id'])
 mappings=s.get('asset_mapping',[])
 if [a.get('crop_id') for a in mappings]!=refs:
  raise ConversionError('Sidecar asset coverage/order does not match source references')
 c=s['context']
 for a in mappings:
  if (a.get('owner')!=e['id'] or a.get('document_sha256')!=c.get('source_document_sha256')
      or a.get('pdf_page')!=c.get('pdf_page')):
   raise ConversionError('Sidecar asset ownership/context inconsistency')
 # A self-stored digest is a consistency check, not a signature or trust anchor.
 return e

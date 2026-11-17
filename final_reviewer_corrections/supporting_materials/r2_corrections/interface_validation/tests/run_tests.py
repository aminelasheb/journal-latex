from pathlib import Path
import sys,json,copy,hashlib,importlib.util,os
O=Path(__file__).resolve().parents[1];R=O.parents[1];sys.path.insert(0,str(R/'build/deps'));sys.path.insert(0,str(O/'converter_prototype'))
from converter import convert,reverse,load_contracts,ConversionError,digest,V
S=Path(os.environ.get('MALIN_SOURCE_SNAPSHOT') or (R/'recovery/reproducibility/snapshot-path.txt').read_text().strip());legacy,latest=load_contracts(S)
F=O/'synthetic_exercise';F.mkdir(exist_ok=True)
source={'id':'p1_ex1','type':'exercise','classification':'CliqueEcrire','images':True,'image_type':'single','properties':{'number':'1','instruction':'Complète sans corriger les erreurs.','labels':['été','école'],'statement':'À l’___, Léa écrit : « il son ici ! » \\image{p1c0}','hint':'Conserve les accents et la ponctuation.','example':'Exemple : un ___ → un mot.','references':'Fiche originale de démonstration.'}}
svg='<svg xmlns="http://www.w3.org/2000/svg" width="80" height="60"><rect x="10" y="10" width="60" height="40" fill="#126a73"/></svg>'
(F/'p1c0.svg').write_text(svg,encoding='utf-8');(F/'exercise.json').write_text(json.dumps(source,ensure_ascii=False,indent=2),encoding='utf-8')
doc='Original synthetic worksheet, exercise1; no model extraction.';dh=hashlib.sha256(doc.encode()).hexdigest()
context={'source_contract':'latest-prompt-style/observed-1','target_contract':'patty-9bc8e7e/extracted','source_document_sha256':dh,'document_digest_scope':'synthetic worksheet text, not a PDF','pdf_page':1,'classification_provenance':'synthetic-manual'}
assets={'p1c0':{'path':str(F/'p1c0.svg'),'sha256':hashlib.sha256((F/'p1c0.svg').read_bytes()).hexdigest(),'owner':'p1_ex1','document_sha256':dh,'pdf_page':1,'target_asset_id':'synthetic-asset-1'}}
(F/'context.json').write_text(json.dumps(context,indent=2),encoding='utf-8');(F/'assets.json').write_text(json.dumps({k:{**v,'path':'p1c0.svg'} for k,v in assets.items()},indent=2),encoding='utf-8')
results=[]
def test(i,condition,expected,fn):
 try:actual=fn();passed=actual==expected
 except Exception as x:actual=type(x).__name__+': '+str(x);passed=False
 results.append({'id':i,'condition':condition,'expected':expected,'actual':actual,'pass':passed})
def attempt(mod_e=None,mod_c=None,mod_a=None,seen=None):
 e=copy.deepcopy(source);c=copy.deepcopy(context);a=copy.deepcopy(assets)
 if mod_e:mod_e(e)
 if mod_c:mod_c(c)
 if mod_a:mod_a(a)
 return convert(e,c,a,legacy,latest,seen)
def rejected(**kw):
 try:attempt(**kw)
 except ConversionError:return True
 return False
def raw_rejected():
 try:legacy.Exercise.model_validate(source)
 except Exception:return True
 return False
test('T01','Unmodified English record passed to actual Patty Exercise','rejected',lambda:'rejected' if raw_rejected() else 'accepted')
typed=copy.deepcopy(source);typed['type']='exercice';partial=legacy.Exercise.model_validate(typed).model_dump()
test('T02','Only type translated; actual Patty defaults/ignored English properties',{'consignes':[],'enonce':None,'numero':None},lambda:{k:partial['properties'][k] for k in ['consignes','enonce','numero']})
mapped=attempt();(F/'converted_envelope.json').write_text(json.dumps(mapped,ensure_ascii=False,indent=2),encoding='utf-8');(F/'type_only_native.json').write_text(json.dumps(partial,ensure_ascii=False,indent=2),encoding='utf-8')
test('T03','Complete converter payload accepted by real Patty model',True,lambda:legacy.Exercise.model_validate(mapped['native_payload']).properties.enonce==source['properties']['statement'])
test('T04','Word bank retained in native autre and structured sidecar',True,lambda:mapped['native_payload']['properties']['autre']=='été\nécole' and mapped['sidecar']['labels']==['été','école'])
test('T05','Unicode/punctuation copied exactly',True,lambda:mapped['native_payload']['properties']['enonce']==source['properties']['statement'])
test('T06','Intentional blank/error preserved',True,lambda:'À l’___' in mapped['native_payload']['properties']['enonce'] and 'il son ici !' in mapped['native_payload']['properties']['enonce'])
test('T07','Envelope round-trip equality',True,lambda:reverse(mapped)==source)
test('T08','Missing converter-mandatory statement',True,lambda:rejected(mod_e=lambda e:e['properties'].pop('statement')))
test('T09','Unexpected field',True,lambda:rejected(mod_e=lambda e:e['properties'].update({'unknown':'x'})))
seen=set();attempt(seen=seen)
test('T10','Duplicate identity within one ledger',True,lambda:rejected(seen=seen))
test('T11','Missing referenced asset',True,lambda:rejected(mod_a=lambda a:a.clear()))
test('T12','Incorrect exercise asset owner',True,lambda:rejected(mod_a=lambda a:a['p1c0'].update(owner='p1_ex2')))
test('T13','Unknown adaptation class',True,lambda:rejected(mod_e=lambda e:e.update(classification='UNKNOWN')))
test('T14','Unsupported source version',True,lambda:rejected(mod_c=lambda c:c.update(source_contract='unknown')))
test('T15','Unsupported target version',True,lambda:rejected(mod_c=lambda c:c.update(target_contract='unknown')))
test('T16','Imported classification retained with explicit non-inference provenance',True,lambda:mapped['sidecar']['classification']=='CliqueEcrire' and mapped['sidecar']['context']['classification_provenance']=='synthetic-manual')
test('T17','Actual latest consumer includes word bank and preserves order',True,lambda:latest.exercise_inputs(source)[1]=='été\nécole\n'+source['properties']['statement'])
test('T18','Historical classifier pair differs from latest pair',True,lambda:not mapped['derived']['classifier_inputs_equivalent'])
test('T19','Bad image digest',True,lambda:rejected(mod_a=lambda a:a['p1c0'].update(sha256='0'*64)))
test('T20','Missing exercise number would not materialize downstream',True,lambda:rejected(mod_e=lambda e:e['properties'].update(number=None)))
test('T21','Explicit optional null is retained',True,lambda:reverse(attempt(mod_e=lambda e:e['properties'].update(hint=None)))['properties']['hint'] is None)
test('T22','Unknown classification provenance rejected',True,lambda:rejected(mod_c=lambda c:c.update(classification_provenance='model-predicted-without-record')))
def detect_tamper():
 x=copy.deepcopy(mapped);x['native_payload']['properties']['enonce']='changed'
 try:reverse(x)
 except ConversionError:return True
 return False
test('T23','Round-trip detects changed native statement text',True,detect_tamper)
def native_collision():
 a=attempt();b=attempt(mod_e=lambda e:e['properties'].update(labels=['été\nécole']))
 return (a['native_payload']==b['native_payload'] and a['sidecar']['labels']!=b['sidecar']['labels']
         and reverse(a)['properties']['labels']==['été','école']
         and reverse(b)['properties']['labels']==['été\nécole'])
test('T24','Native word-bank serialization collision; sidecar preserves distinct lists',True,native_collision)
def reverse_reject(mutate):
 x=copy.deepcopy(mapped);mutate(x)
 try:reverse(x)
 except ConversionError:return True
 return False
test('R25','Native word bank changed, sidecar unchanged',True,lambda:reverse_reject(lambda x:x['native_payload']['properties'].update(autre='WRONG WORD BANK')))
test('R26','Sidecar labels changed, native bank unchanged',True,lambda:reverse_reject(lambda x:x['sidecar']['labels'].append('autre')))
test('R27','Image syntax in labels rejected even before asset resolution',True,lambda:rejected(mod_e=lambda e:e['properties']['labels'].append(r'\image{missing}')))
test('R28','Image syntax in labels rejected even with an existing mapped ID',True,lambda:rejected(mod_e=lambda e:e['properties']['labels'].append(r'\image{p1c0}')))
for n,field in enumerate(['instruction','statement','hint','example','references'],29):
 test('R'+str(n),'Unresolved image in supported field '+field,True,lambda field=field:rejected(mod_e=lambda e:e['properties'].update({field:r'\image{missing}'})))
test('R34','Image syntax in exercise number rejected',True,lambda:rejected(mod_e=lambda e:e['properties'].update(number=r'\image{missing}')))
test('R35','Image syntax in source ID rejected',True,lambda:rejected(mod_e=lambda e:e.update(id=r'\image{missing}')))
test('R36','Malformed image syntax rejected',True,lambda:rejected(mod_e=lambda e:e['properties'].update(statement=r'\image{unfinished')))
test('R37','Absent optional key stays absent, distinct from explicit null',True,lambda:'hint' not in reverse(attempt(mod_e=lambda e:e['properties'].pop('hint')) )['properties'])
test('R38','Missing sidecar asset mapping rejected on reverse',True,lambda:reverse_reject(lambda x:x['sidecar']['asset_mapping'].clear()))
test('R39','Inconsistent sidecar asset owner rejected on reverse',True,lambda:reverse_reject(lambda x:x['sidecar']['asset_mapping'][0].update(owner='different')))
def coherent_bank_change(x):
 x['sidecar']['labels']=['changed'];x['native_payload']['properties']['autre']='changed'
test('R40','Coherent native/sidecar bank change still fails fixed source-content digest',True,lambda:reverse_reject(coherent_bank_change))
record={'prototype_version':V,'pydantic_version':__import__('pydantic').__version__,'snapshot_id':S.name,'source_fixture_sha256':digest(source),'tests':results,'passed':sum(x['pass'] for x in results),'total':len(results),'original_suite_passed':sum(x['pass'] for x in results if x['id'].startswith('T')),'regression_passed':sum(x['pass'] for x in results if x['id'].startswith('R')),'scope':'One original synthetic exercise plus deterministic mutations; actual isolated Exercise model and latest exercise_inputs; no full parser transport/provider/database/renderer; no cryptographic authentication.'}
(O/'tests/results.json').write_text(json.dumps(record,ensure_ascii=False,indent=2),encoding='utf-8')
print(json.dumps({k:record[k] for k in ['passed','total','pydantic_version','snapshot_id']},indent=2));assert all(x['pass'] for x in results)

from pathlib import Path
import sys,json,zipfile,io,copy,warnings,hashlib,os
O=Path(__file__).resolve().parent;R=O.parents[1]
sys.path[:0]=[str(R/'recovery/reproducibility/deps-pydantic-2.10.6'),str(R/'analysis/patty_export_audit/deps'),str(R/'build/deps')]
from reproduce import reproduce,InspectionError
F=O/'copyright_free_fixtures';F.mkdir(exist_ok=True)
valid={'format':'v1','instruction':{'lines':[{'contents':[{'kind':'text','text':'Complète la phrase originale.'}]}]},'example':None,'hint':None,'statement':{'pages':[{'lines':[{'contents':[{'kind':'text','text':'Un ___ en été.'}]}]}]},'reference':None}
extra=copy.deepcopy(valid);extra['statement']['pages'][0]['lines'][0]['contents'][0]['reducedLineSpacing']=True
bad=copy.deepcopy(valid);bad['format']='unknown-version'
for name,obj in [('valid.json',valid),('invalid_strict_extra.json',extra),('invalid_version.json',bad)]:
 (F/name).write_text(json.dumps(obj,ensure_ascii=False,indent=2),encoding='utf-8')
child=io.BytesIO()
with zipfile.ZipFile(child,'w') as z:z.writestr('P1Ex1.json',json.dumps(valid,ensure_ascii=False))
with warnings.catch_warnings():
 warnings.simplefilter('ignore',UserWarning)
 with zipfile.ZipFile(F/'CM1_fixture.zip','w') as z:
  z.writestr('P1Ex1.json',json.dumps(valid,ensure_ascii=False));z.writestr('P1Ex1.json',json.dumps(valid,ensure_ascii=False,indent=2));z.writestr('P1Ex1.json',json.dumps(extra,ensure_ascii=False));z.writestr('P1Ex2.json',json.dumps(bad,ensure_ascii=False));z.writestr('CE2_fixture.zip',child.getvalue())
snapshot=Path(os.environ.get('MALIN_SOURCE_SNAPSHOT') or (R/'recovery/reproducibility/snapshot-path.txt').read_text().strip())
result=reproduce([{'id':'original-synthetic-fixture','path':str(F/'CM1_fixture.zip'),'namespace':'CM1_2019'}],snapshot)
expect={'json_member_occurrences':5,'distinct_artifacts':4,'parsing_passes':4,'strict_schema_passes':2,'pydantic_passes':3,'namespace_filename_identities':3}
checks=[{'obligation':k,'expected':v,'actual':result[k],'pass':result[k]==v} for k,v in expect.items()]
with zipfile.ZipFile(F/'unsafe_path_fixture.zip','w') as z:z.writestr('../outside.json','{}')
try:reproduce([{'path':str(F/'unsafe_path_fixture.zip'),'namespace':'CM1_2019'}],snapshot);rejected=False
except InspectionError:rejected=True
checks.append({'obligation':'unsafe member path fails closed','expected':True,'actual':rejected,'pass':rejected})
output={'scope':'Original copyright-free checker fixtures; no protected bodies','reference_expectations_encoded_before_execution':True,'checks':checks,'result':result,'passed':sum(x['pass'] for x in checks),'total':len(checks)}
(O/'fixture_results.json').write_text(json.dumps(output,indent=2),encoding='utf-8');print(json.dumps({'passed':output['passed'],'total':output['total']},indent=2));assert all(x['pass'] for x in checks)


"""Execute existing40 and meaningful exact-preservation edges against real contracts."""
from pathlib import Path
import runpy,json,unicodedata,copy
S=Path(__file__).resolve().parent
n=runpy.run_path(str(S/'r2_corrections/interface_validation/tests/run_tests.py'))
source=n['source'];attempt=n['attempt'];reverse=n['reverse'];digest=n['digest'];reject=n['rejected']
def equals_mutation(field,value):
 e=copy.deepcopy(source);e['properties'][field]=value
 return reverse(attempt(mod_e=lambda x:x['properties'].update({field:value})))==e
checks=[
 ('NFD statement copied without NFC folding',equals_mutation('statement',unicodedata.normalize('NFD',source['properties']['statement']))),
 ('CRLF statement copied without LF folding',equals_mutation('statement','Ligne A\r\nLigne B '+r'\image{p1c0}')),
 ('NBSP preserved in instruction',equals_mutation('instruction','Complète\u00a0:')),
 ('Empty and whitespace-only labels preserved explicitly',equals_mutation('labels',['',' ','\u00a0'])),
 ('Leading-zero number string preserved',equals_mutation('number','01')),
 ('Integer number rejected rather than coerced',reject(mod_e=lambda x:x['properties'].update(number=1)))
]
out={'scope':'Six targeted exact-content/type obligations on authored record mutations; no general losslessness','existing_suite_passed':n['record']['passed'],'checks':[{'condition':k,'pass':bool(v)} for k,v in checks],'passed':sum(v for k,v in checks),'total':len(checks)}
(S/'authorized_edge_results.json').write_text(json.dumps(out,indent=2),encoding='utf-8');print(json.dumps(out,indent=2));assert all(v for k,v in checks)

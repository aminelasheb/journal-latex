"""Entirely original fixture/helper checks: no historical source or dependencies."""
from pathlib import Path
import sys,json,unicodedata
S=Path(__file__).resolve().parent
sys.path.insert(0,str(S/'r2_corrections/interface_validation/converter_prototype'))
from converter import digest,word_bank,image_references,ConversionError
from source_io import parse_source_json
def rejects(fn):
 try:fn();return False
 except (ValueError,ConversionError):return True
checks=[
 ('Unicode NFC/NFD remain distinguishable',digest({'text':'é'})!=digest({'text':unicodedata.normalize('NFD','é')})),
 ('NBSP not folded into ordinary space',digest({'text':'a\u00a0b'})!=digest({'text':'a b'})),
 ('CRLF not folded into LF',digest({'text':'a\r\nb'})!=digest({'text':'a\nb'})),
 ('Empty/whitespace bank entries preserved',word_bank(['',' ','\u00a0'])=='\n \n\u00a0'),
 ('Duplicate JSON keys rejected',rejects(lambda:parse_source_json('{"number":"01","number":1}'))),
 ('String/number not silently conflated',parse_source_json('{"number":"01"}')['number']=='01' and parse_source_json('{"number":1}')['number']==1),
 ('Null versus absence distinguishable',digest({'hint':None})!=digest({})),
 ('Label image syntax rejected',rejects(lambda:word_bank([r'\image{missing}'])))
]
out={'scope':'Original helper-level comparisons only, no actual model/consumer execution','checks':[{'condition':k,'pass':bool(v)} for k,v in checks],'passed':sum(v for k,v in checks),'total':len(checks)}
(S/'standalone_results.json').write_text(json.dumps(out,indent=2),encoding='utf-8');print(json.dumps(out,indent=2));assert all(v for k,v in checks)

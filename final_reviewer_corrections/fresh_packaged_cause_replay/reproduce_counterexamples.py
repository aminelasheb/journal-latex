"""Retained original counterexamples; needs explicitly supplied real contracts."""
from pathlib import Path
import os,json,copy,importlib.util
S=Path(__file__).resolve().parent
spec=importlib.util.spec_from_file_location('original_poc',S/'legacy_converter_for_counterexamples.py');v=importlib.util.module_from_spec(spec);spec.loader.exec_module(v)
legacy,latest=v.load_contracts(Path(os.environ['MALIN_SOURCE_SNAPSHOT']))
F=S/'r2_corrections/interface_validation/synthetic_exercise'
source=json.loads((F/'exercise.json').read_text(encoding='utf-8'));context=json.loads((F/'context.json').read_text(encoding='utf-8'));assets=json.loads((F/'assets.json').read_text(encoding='utf-8'))
for asset in assets.values():asset['path']=str(F/asset['path'])
envelope=v.convert(source,context,assets,legacy,latest);envelope['native_payload']['properties']['autre']='WRONG WORD BANK'
a=v.reverse(envelope)==source
changed=copy.deepcopy(source);changed['properties']['labels'].append(r'\image{missing}')
b=v.convert(changed,context,assets,legacy,latest)
result={'scope':'Two defects reproduced on retained original prototype, not the corrected interface','wrong_bank_still_recovers':a,'missing_label_asset_accepted':not any(x['crop_id']=='missing' for x in b['sidecar']['asset_mapping'])}
(S/'counterexample_replay.json').write_text(json.dumps(result,indent=2),encoding='utf-8');print(json.dumps(result,indent=2));assert a and result['missing_label_asset_accepted']

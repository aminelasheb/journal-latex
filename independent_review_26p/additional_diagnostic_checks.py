"""Additional independent-review diagnostics, not new manuscript results.
Run with the review's Python runtime. Only two deterministic checks execute;
no 24-test suite, provider inference, database, export or rendering execution.
"""
from pathlib import Path
import argparse, copy, hashlib, json, sys

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument('--snapshot', type=Path)
parser.add_argument('--converter', type=Path, default=ROOT / 'recovery/release_candidate/recovery/interface_validation/converter_prototype/converter.py')
parser.add_argument('--fixture', type=Path, default=ROOT / 'recovery/release_candidate/recovery/interface_validation/synthetic_exercise')
parser.add_argument('--dependencies', type=Path, default=ROOT / 'build/deps')
parser.add_argument('--output', type=Path, default=HERE / 'additional_diagnostic_outcomes.json')
args = parser.parse_args()
snapshot = args.snapshot or Path((ROOT / 'recovery/reproducibility/snapshot-path.txt').read_text().strip())
sys.path.insert(0, str(args.dependencies))
import importlib.util
spec = importlib.util.spec_from_file_location('independent_review_converter', args.converter)
converter = importlib.util.module_from_spec(spec)
sys.modules[spec.name] = converter
spec.loader.exec_module(converter)
legacy, latest = converter.load_contracts(snapshot)
source = json.loads((args.fixture / 'exercise.json').read_text(encoding='utf-8'))
context = json.loads((args.fixture / 'context.json').read_text(encoding='utf-8'))
assets = json.loads((args.fixture / 'assets.json').read_text(encoding='utf-8'))
for asset in assets.values():
    asset['path'] = str((args.fixture / asset['path']).resolve())
envelope = converter.convert(source, context, assets, legacy, latest)

changed = copy.deepcopy(envelope)
before = changed['native_payload']['properties']['autre']
changed['native_payload']['properties']['autre'] = 'WRONG WORD BANK'
recovered = converter.reverse(changed)
check1 = {
    'diagnostic': 'Native autre changed while reverse still equals original source',
    'native_autre_before': before,
    'native_autre_after': changed['native_payload']['properties']['autre'],
    'reverse_equals_original_source': recovered == source,
    'recovered_labels': recovered['properties']['labels'],
    'sidecar_labels_unchanged': changed['sidecar']['labels'] == envelope['sidecar']['labels'],
}
mutated = copy.deepcopy(source)
marker = r'\image{missing}'
mutated['properties']['labels'].append(marker)
check2 = {
    'diagnostic': 'Image marker added to labels accepted without corresponding asset',
    'added_label': marker,
    'available_asset_keys': sorted(assets),
    'missing_asset_mapping_present': 'missing' in assets,
}
try:
    converted = converter.convert(mutated, context, assets, legacy, latest)
    check2.update(conversion_accepted=True,
                  native_autre=converted['native_payload']['properties']['autre'],
                  retained_asset_crop_ids=[a['crop_id'] for a in converted['sidecar']['asset_mapping']])
except Exception as exc:
    check2.update(conversion_accepted=False, exception=f'{type(exc).__name__}: {exc}')

paths = {
    'converter': args.converter.resolve(),
    'source_fixture': (args.fixture / 'exercise.json').resolve(),
    'context_fixture': (args.fixture / 'context.json').resolve(),
    'assets_fixture': (args.fixture / 'assets.json').resolve(),
    'legacy_model': snapshot / 'patty/backend/patty/extraction/extracted.py',
    'latest_consumer': snapshot / 'latest/classification/src/exercise_classifier.py',
}
result = {
    'scope': 'Two additional independent AI review diagnostic checks; not new manuscript results.',
    'python_version': sys.version,
    'pydantic_version': __import__('pydantic').__version__,
    'source_snapshot': str(snapshot),
    'inputs': {k: {'path': str(v), 'sha256': hashlib.sha256(v.read_bytes()).hexdigest()} for k, v in paths.items()},
    'checks': [check1, check2],
    'full_24_test_suite_executed': False,
    'provider_database_export_or_rendering_executed': False,
}
args.output.write_text(json.dumps(result, ensure_ascii=False, indent=2), encoding='utf-8')
print(json.dumps({'output': str(args.output), 'checks': result['checks']}, ensure_ascii=False, indent=2))

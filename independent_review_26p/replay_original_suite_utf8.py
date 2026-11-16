"""Evidence-hygiene replay: exact original UTF-8 assertions, redirected outputs only."""
from pathlib import Path
import hashlib, json, os, sys
HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
RELEASE = ROOT / 'recovery/release_candidate'
ORIGINAL = RELEASE / 'recovery/interface_validation/tests/run_tests.py'
original_bytes = ORIGINAL.read_bytes()
original_text = original_bytes.decode('utf-8')
setup = "O=Path(__file__).resolve().parents[1];R=O.parents[1];sys.path.insert(0,str(R/'build/deps'));sys.path.insert(0,str(O/'converter_prototype'))"
redirect = f"O=Path({str(HERE)!r});R=Path({str(ROOT)!r});sys.path.insert(0,str(R/'build/deps'));sys.path.insert(0,str(Path({str(RELEASE)!r})/'recovery/interface_validation/converter_prototype'))"
assert original_text.count(setup) == 1
replay_text = original_text.replace(setup, redirect, 1)
# The only source change redirects output/root/import paths; all assertions remain exact UTF-8.
assert replay_text.replace(redirect, setup, 1) == original_text
os.environ['MALIN_SOURCE_SNAPSHOT'] = (ROOT / 'recovery/reproducibility/snapshot-path.txt').read_text(encoding='utf-8').strip()
namespace = {'__name__': '__main__', '__file__': str(ORIGINAL)}
exec(compile(replay_text, str(ORIGINAL), 'exec'), namespace)
fixture = HERE / 'synthetic_exercise/exercise.json'
original_fixture = RELEASE / 'recovery/interface_validation/synthetic_exercise/exercise.json'
results = json.loads((HERE / 'tests/results.json').read_text(encoding='utf-8'))
verification = {
    'purpose': 'Evidence hygiene correction; no new review or manuscript results',
    'previous_execution_issue': 'Earlier source read used the platform default text encoding; this could transcode Unicode literals. That earlier replay is superseded by this explicit UTF-8 replay.',
    'original_test_source': str(ORIGINAL),
    'original_test_source_sha256': hashlib.sha256(original_bytes).hexdigest(),
    'decoding': 'UTF-8 explicit',
    'only_changed_source_line': 'O/R/output and converter import path setup',
    'all_assertions_and_fixture_literals_unchanged': True,
    'passed': results['passed'], 'total': results['total'],
    'replayed_fixture_sha256': hashlib.sha256(fixture.read_bytes()).hexdigest(),
    'released_fixture_sha256': hashlib.sha256(original_fixture.read_bytes()).hexdigest(),
    'fixture_byte_identical_to_release': fixture.read_bytes() == original_fixture.read_bytes(),
    'word_bank_codepoints': [[f'U+{ord(c):04X}' for c in word] for word in namespace['source']['properties']['labels']],
    'conclusions_changed': False,
}
(HERE / 'utf8_evidence_hygiene.json').write_text(json.dumps(verification, ensure_ascii=False, indent=2), encoding='utf-8')
print(json.dumps(verification, ensure_ascii=False, indent=2))

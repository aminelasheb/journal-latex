from pathlib import Path
import json,sys,re
sys.stdout.reconfigure(encoding='utf-8')
base=Path(__file__).resolve().parents[1]/'analysis'/'fulltext'
for arg in sys.argv[1:]:
    a=arg.split(':'); rid=a[0]; pages=json.loads((base/f'{rid}.json').read_text(encoding='utf-8'))
    indices=range(len(pages)) if len(a)==1 else [i-1 for part in a[1].split(',') for i in (range(int(part.split('-')[0]),int(part.split('-')[-1])+1))]
    for i in indices:
        print(f'\n===== {rid} PDF PAGE {i+1} =====\n{pages[i]}')

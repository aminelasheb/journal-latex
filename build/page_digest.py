from pathlib import Path
import json,re,sys
sys.stdout.reconfigure(encoding='utf-8')
base=Path(__file__).resolve().parents[1]/'analysis'/'fulltext'
pattern=re.compile(r'result|résult|limit|conclu|donn[ée]|dataset|corpus|participant|accuracy|F1|pr[ée]cision|recall|Table|tableau|évalua|evaluat|perspect|expér|méthod|method|propos|train|observ|hypoth',re.I)
for arg in sys.argv[1:]:
    a=arg.split(':'); rid=a[0]; pages=json.loads((base/f'{rid}.json').read_text(encoding='utf-8'))
    indices=range(len(pages)) if len(a)==1 else range(int(a[1].split('-')[0])-1,int(a[1].split('-')[-1]))
    for i in indices:
        t=re.sub(r'\s+',' ',pages[i]); snippets=[]
        for m in pattern.finditer(t):
            s=t[max(0,m.start()-50):min(len(t),m.start()+240)]
            if not any(s[:60] in x for x in snippets): snippets.append(s)
        print(f'{rid} p{i+1}: '+t[:130]+' | '+' | '.join(x[:210] for x in snippets[-2:]))

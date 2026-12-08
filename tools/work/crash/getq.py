import json,re,sys
O=json.load(open('/home/claude/work/gate/gate_ocr_q.json')); X=json.load(open('/home/claude/work/gate/gate_text_q.json'))
D={**O,**X}
def paper(code):
    y=code.split('-',1)[1]
    return {'2017_1':'GATE_EE_2017_Set-1','2017_2':'GATE_EE_2017_Set-2'}.get(y,'GATE_EE_'+y)
def get(code,q):
    d=D.get(paper(code),{})
    s=1; m=re.match(r'S(\d)-Q(\d+)',q)
    if m: s,q=int(m.group(1)),m.group(2)
    from collections import Counter
    cnt=Counter(k.split(':')[0] for k in d)
    big=sorted([int(p) for p,c in cnt.items() if c>=20])
    out=[]
    if len(big)>=s:
        k=f"{big[s-1]}:{q}"
        if k in d: return [(k,d[k])]
    return [(k,v) for k,v in d.items() if k.split(':')[1]==q]
def clean(t): 
    t=re.sub(r'[-]',' ',t); t=re.sub(r'[ \t]+',' ',t); t=re.sub(r'\n\s*\n+','\n',t); return t.strip()
if __name__=='__main__':
    rows=json.load(open('/home/claude/work/r1_rows.json'))
    def onemark(code,q):
        y=int(code[5:9]); n=int(re.sub(r'.*Q','',q)) if 'Q' in q else int(q)
        if y<=2009: return n<=20
        if y<=2021: return n<=25
        return 11<=n<=35
    for s,v in rows.items():
        print(f"\n======== {s} / {v['chapter']}")
        for r in v['rows']:
            code,q=r[0],r[1]
            if not onemark(code,q): continue
            hits=get(code,q)
            for k,h in hits[:2]:
                print(f"\n### {code} {q} [{r[5]}] p{h['page']}\n{clean(h['text'])[:900]}")

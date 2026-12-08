import json,sys,re
O=json.load(open('/home/claude/work/gate/gate_ocr_q.json')); X=json.load(open('/home/claude/work/gate/gate_text_q.json'))
D={**O,**X}
def paper(code):
    y=code.split('-')[1]
    if y=='2017_1': return 'GATE_EE_2017_Set-1'
    if y=='2017_2': return 'GATE_EE_2017_Set-2'
    return 'GATE_EE_'+y
for arg in sys.argv[1:]:
    code,q=arg.split(':')
    s=None
    m=re.match(r'S(\d)-Q(\d+)',q)
    if m: s,q=int(m.group(1)),m.group(2)
    d=D.get(paper(code),{})
    hits=sorted([(int(k.split(':')[0]),k,v) for k,v in d.items() if k.split(':')[1]==q])
    if s:
        # distinct prefixes in order -> sets; keep those whose prefix rank == s among prefixes of GA-excluded? take all and pick by rank
        pre=sorted(set(h[0] for h in hits))
        # each set has GA+EE prefixes; choose the prefix with largest number <= ... heuristic: print all
    for p,k,v in hits:
        t=re.sub(r'\n\s*\n','\n',v['text'].strip())
        print(f"##### {code} {q} [{k}] p{v['page']}\n{t[:1500]}\n")

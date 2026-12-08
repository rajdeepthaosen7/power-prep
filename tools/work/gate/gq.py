import json,sys,re
O=json.load(open('/home/claude/work/gate/gate_ocr_q.json')); X=json.load(open('/home/claude/work/gate/gate_text_q.json'))
D={**O,**X}
def get(paper,q):
    d=D[paper]; out=[]
    for k,v in d.items():
        a,b=k.split(':')
        if b==str(q): out.append((k,v))
    return out
for arg in sys.argv[1:]:
    paper,q=arg.rsplit('/',1)
    for k,v in get(paper,q):
        print(f"##### {paper} {k} page {v['page']}\n{v['text'].strip()}\n")

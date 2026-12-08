import re,glob,os
ROOT="/home/claude/pp-repo/content"
def find(key):
    for f in glob.glob(ROOT+"/**/questions*.yml",recursive=True):
        t=open(f).read()
        if re.search(r"(?m)^- key: %s$"%re.escape(key),t): return f
    raise KeyError(key)
def block(t,key):
    m=re.search(r"(?m)^- key: %s$"%re.escape(key),t)
    n=re.search(r"(?m)^- key: ",t[m.end():])
    e=m.end()+n.start() if n else len(t)
    return m.start(),e
def edit(key,fn):
    f=find(key); t=open(f).read(); s,e=block(t,key)
    b=fn(t[s:e]); open(f,"w").write(t[:s]+b+t[e:])
def set_correct(key,labels):
    def fn(b):
        b=re.sub(r"(?m)^    correct: true\n","",b)
        for L in labels:
            b=re.sub(r"(?m)^(  - label: %s\n    md: .*\n(?:      .*\n)*)"%L, lambda m: m.group(1)+"    correct: true\n", b, count=1)
        return b
    edit(key,fn)
def set_opt(key,L,md):
    def fn(b):
        return re.sub(r"(?m)^(  - label: %s\n    md: ).*$"%L, lambda m: m.group(1)+md, b, count=1)
    edit(key,fn)
def set_stem(key,stem):
    def fn(b):
        return re.sub(r"(?ms)^  stem: \|\n.*?(?=^  \S)", lambda m: "  stem: |\n"+"".join("    "+l+"\n" for l in stem.split("\n"))+"", b, count=1)
    edit(key,fn)
def sub_sol(key,old,new):
    def fn(b):
        assert old in b,(key,old); return b.replace(old,new,1)
    edit(key,fn)
def add_note(key,text):
    def fn(b):
        i=b.index("  solution: |\n")
        rest=b[i:]
        m=re.search(r"(?m)^(?!    |\s*$)",rest[len("  solution: |\n"):])
        end=i+len("  solution: |\n")+(m.start() if m else len(rest)-len("  solution: |\n"))
        body=b[:end].rstrip("\n")+"\n\n"+"".join(("    "+l if l else "")+"\n" for l in text.split("\n"))+("\n" if end<len(b) else "")
        return body+b[end:]
    edit(key,fn)
def set_status(key,st):
    edit(key,lambda b: re.sub(r"(?m)^  status: \S+$","  status: "+st,b,count=1))
def rename(key,new,q=None):
    def fn(b):
        b=b.replace("- key: %s\n"%key,"- key: %s\n"%new,1)
        if q: b=re.sub(r"(?m)^(    q: )'%s'$"%re.escape(q[0]),r"\g<1>'%s'"%q[1],b,count=1)
        return b
    edit(key,fn)
def show(key):
    f=find(key); t=open(f).read(); s,e=block(t,key); print(f); print(t[s:e])

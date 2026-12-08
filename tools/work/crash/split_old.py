import re,json,glob,os
T="/home/claude/work/dump2/txt"
junk=re.compile(r"Papers including section tests.*|.*All India Rank.*|.*gateforum.*|.*gatementor.*|.*Join discussion.*|.*IISc alumni.*",re.I)
def clean(s):
    s="\n".join(l for l in s.split("\n") if not junk.match(l.strip()) and l.strip())
    return s
out={}
for y in [1995,1997,1998,1999,2000,2001,2002]:
    t=open(f"{T}/EE-{y}.txt").read()
    # section 1 ends where "2.1" starts
    m=re.search(r"(?m)^\s*2\.1\s",t); sec=t[:m.start()] if m else t
    parts=re.split(r"(?m)^\s*1\.(\d{1,2})\s",sec)
    for i in range(1,len(parts)-1,2):
        out[f"GATE-{y}|1.{parts[i]}"]=clean(parts[i+1])
for y,n in [(2003,30),(2004,30),(2005,30),(2006,20)]:
    t=open(f"{T}/EE-{y}.txt").read()
    parts=re.split(r"(?m)^\s*(?:Q\.\s*)?(\d{1,2})\.\s",t)
    seen=set()
    for i in range(1,len(parts)-1,2):
        k=int(parts[i])
        if 1<=k<=n and k not in seen and (not seen or k==max(seen)+1):
            seen.add(k); out[f"GATE-{y}|{k}"]=clean(parts[i+1])
json.dump(out,open("/home/claude/work/crash/old1.json","w"),indent=0)
from collections import Counter
print(Counter(k.split('|')[0] for k in out))

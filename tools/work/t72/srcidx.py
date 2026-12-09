import yaml,glob,os,sys,json
R="/home/claude/pp-repo/content"; idx={}
for f in glob.glob(R+"/**/*.yml",recursive=True):
    if "/crash/" in f or "syllabus" in f: continue
    try: d=yaml.safe_load(open(f))
    except Exception as e: continue
    if isinstance(d,dict) and "paper" in d and "questions" in d:
        p=d["paper"]
        for it in d["questions"] or []:
            idx.setdefault(f"{p['source']}|{p.get('q_prefix','')}{it['n']}",[]).append(f"{p['key_prefix']}-q{it['n']}")
    elif isinstance(d,list):
        for it in d:
            if isinstance(it,dict) and "key" in it:
                for s in it.get("sources") or []: idx.setdefault(f"{s['code']}|{s['q']}",[]).append(it["key"])
json.dump(idx,open("/home/claude/work/t72/idx.json","w"))

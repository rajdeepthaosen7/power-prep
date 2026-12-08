import yaml,glob,json,sys,collections
K="/home/claude/work/keys/"
keys={"APGCL-2023":"apgcl1","APDCL-2023":"apdcl1","AEGCL-2023":"aegcl1","APGCLGS-2023":"apgclgs","AEGCLGS-2023":"aegclgs","APDCLGS-2023":"apdclgs","JEPHE-2025":"jephe","UTO-2025":"uto"}
keys={c:{int(k):v for k,v in json.load(open(K+f+".json")).items()} for c,f in keys.items()}
res=collections.defaultdict(list); codes=collections.Counter()
for f in glob.glob("**/questions*.yml",recursive=True):
    for q in yaml.safe_load(open(f)) or []:
        for s in q.get("sources",[]):
            codes[s["code"]]+=1
            if s["code"] in keys:
                try: n=int(str(s["q"]).strip())
                except: res["badq"].append((f,q["key"],s["q"])); continue
                corr=[o["label"] for o in q.get("options",[]) if o.get("correct")]
                off=keys[s["code"]].get(n)
                st="match" if corr==[off] else "MISMATCH"
                res[st].append((f,q["key"],s["code"],n,corr,off,q.get("status")))
print({k:len(v) for k,v in res.items()})
print([c for c in codes if "2023" in c or "GS" in c])
for r in res["MISMATCH"]: print(r)
for r in res["badq"]: print(r)
json.dump(res,open(K+"cmp.json","w"))

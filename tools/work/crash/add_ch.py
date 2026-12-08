"""add dir + topics to a chapter that has none yet. usage: add_ch.py subject slug dir 'slug|name|note' ..."""
import sys,re
subj,slug,d=sys.argv[1:4]; tops=[t.split("|") for t in sys.argv[4:]]
p=f"/home/claude/pp-repo/content/{subj}/chapters.yml"; s=open(p).read()
m=re.search(r"\n  - slug: "+re.escape(slug)+r"\n", s); assert m, slug
blk=f"    dir: {d}\n    topics:\n"+"".join(f'      - {{slug: {a}, name: "{b}", note: {c}}}\n' for a,b,c in tops)
nxt=s.find("\n  - slug:", m.end()); seg=s[m.end():nxt if nxt>0 else len(s)]
assert "    dir:" not in seg, "already has dir"
s=s[:m.end()]+blk+s[m.end():]; open(p,"w").write(s); print("ok",slug)

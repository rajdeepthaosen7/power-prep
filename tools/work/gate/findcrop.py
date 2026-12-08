# findcrop.py IMG WORD HEIGHT_FRACTION OUT : crop from the line containing WORD downwards
import sys,subprocess,csv,io
from PIL import Image
im=Image.open(sys.argv[1]); w=sys.argv[2].lower(); fr=float(sys.argv[3])
tsv=subprocess.run(["tesseract",sys.argv[1],"-","tsv"],capture_output=True).stdout.decode(errors="ignore")
R=list(csv.DictReader(io.StringIO(tsv),delimiter="\t",quoting=csv.QUOTE_NONE))
ys=[int(r["top"]) for r in R if w in (r.get("text") or "").lower()]
y=ys[0]-40 if ys else 0
c=im.crop((0,max(0,y),im.width,min(im.height,y+int(im.height*fr)))); c.thumbnail((1000,1000)); c.save(sys.argv[4]); print(ys[:3],c.size)

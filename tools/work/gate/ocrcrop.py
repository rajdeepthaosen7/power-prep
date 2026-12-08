# crop question n from a scanned GATE page using tesseract word boxes: ocrcrop.py PAPER PAGE N OUT
import sys,subprocess,re,csv,io
from PIL import Image
paper,page,n,out=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]),sys.argv[4]
src=f"{__import__('os').environ.get('GATE_PDF_DIR') or '/home/claude/pp-repo/sources-public/gate-ee'}/{paper}.pdf"
def img(p):
    b=f"/tmp/oc_{paper}_{p}"
    subprocess.run(["pdftoppm","-r","200","-f",str(p),"-l",str(p),"-png","-singlefile",src,b]); return Image.open(b+".png")
def tops(im,k):
    tsv=subprocess.run(["tesseract","-","-","tsv"],input=_png(im),capture_output=True).stdout.decode(errors="ignore")
    R=list(csv.DictReader(io.StringIO(tsv),delimiter="\t",quoting=csv.QUOTE_NONE))
    hits=[]
    for i,r in enumerate(R):
        t=(r.get("text") or "").strip()
        if not t: continue
        x=int(r["left"])
        if x>im.width*0.2: continue
        if re.fullmatch(rf"Q\.?\s?{k}[\.\)]?",t) or (re.fullmatch(r"Q\.?",t) and i+1<len(R) and re.fullmatch(rf"{k}[\.\)]?",(R[i+1].get("text") or "").strip())):
            hits.append(int(r["top"]))
    return hits
def _png(im):
    b=io.BytesIO(); im.save(b,"PNG"); return b.getvalue()
im=img(page); a=tops(im,n); b=tops(im,n+1)
y0=a[0]-15 if a else 0
y1=[y for y in b if y>y0]
if y1: c=im.crop((0,max(0,y0),im.width,y1[0]-5))
else:
    c=im.crop((0,max(0,y0),im.width,im.height))
    im2=img(page+1); b2=tops(im2,n+1)
    if b2:
        c2=im2.crop((0,0,im2.width,b2[0]-5)); cc=Image.new("RGB",(c.width,c.height+c2.height),"white"); cc.paste(c,(0,0)); cc.paste(c2,(0,c.height)); c=cc
c.thumbnail((1000,1400)); c.save(out); print(out,a,b,c.size)

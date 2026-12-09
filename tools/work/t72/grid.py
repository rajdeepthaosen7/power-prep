import sys,subprocess
from PIL import Image,ImageDraw
pdf,page,out=sys.argv[1],sys.argv[2],sys.argv[3]
subprocess.run(["pdftoppm","-r","100","-f",page,"-l",page,"-png","-singlefile",pdf,"/tmp/gridpg"],check=True)
im=Image.open("/tmp/gridpg.png").convert("RGB");d=ImageDraw.Draw(im)
for y in range(0,im.height,50):
    d.line([(0,y),(im.width,y)],fill=(255,0,0) if y%100==0 else (255,180,180));d.text((2,y),str(y),fill=(255,0,0))
for x in range(0,im.width,100):
    d.line([(x,0),(x,im.height)],fill=(0,0,255));d.text((x+2,2),str(x),fill=(0,0,255))
if len(sys.argv)>5: im=im.crop((0,int(sys.argv[4]),im.width,int(sys.argv[5])))
im.save(out)

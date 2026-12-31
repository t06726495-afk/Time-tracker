# stack contact sheets into one picture. usage: pile.py sheetsdir out.png ID...
import sys
from PIL import Image,ImageDraw
D,o=sys.argv[1:3]; ims=[]; w=1150
for i in sys.argv[3:]:
    try: im=Image.open(f'{D}/{i}.png').convert('RGB')
    except Exception: print('no sheet',i); continue
    k=min(w/im.width,820/im.height); im=im.resize((int(im.width*k),int(im.height*k))); d=ImageDraw.Draw(im); d.rectangle((0,0,150,12),fill='red'); d.text((3,0),i,fill='white'); ims.append(im)
cols=[[],[]]; h=[0,0]
for im in ims: c=h.index(min(h)); cols[c].append((im,h[c])); h[c]+=im.height+4
O=Image.new('RGB',(2*w+6,max(h)))
for c in(0,1):
    for im,y in cols[c]: O.paste(im,(c*(w+6),y))
O.save(o); print(o,O.size)

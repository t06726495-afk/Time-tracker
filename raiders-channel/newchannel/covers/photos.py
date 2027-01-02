# photos.py: downloads the six photos (full-size stills YouTube keeps for each public video, 1280x720, no login)
import os,urllib.request,cv2,numpy as np
R=os.environ.get('WORK','.').rstrip('/')+'/lvl/'; os.makedirs(R,exist_ok=True)
P={'c_lnf37':('6dn1FMm766o','maxres2'),'c_lat62':('Jueu3QZR71U', 'maxres2'),'c_car4':('xhGJ2coOuuo', 'maxresdefault'),'c_byo163':('qNRqjHjKL_k','maxresdefault'),'v_slide':('4-_YxQZXuME','maxresdefault'),'c_lnn108':('7W0t-cr0sTc','maxresdefault')}
for n,(v,k) in P.items():
    b=urllib.request.urlopen(urllib.request.Request(f'https://i.ytimg.com/vi/{v}/{k}.jpg',headers={'User-Agent':'Mozilla/5.0'}),timeout=20).read(); cv2.imwrite(R+n+'.png',cv2.imdecode(np.frombuffer(b,np.uint8),1)); print(n)

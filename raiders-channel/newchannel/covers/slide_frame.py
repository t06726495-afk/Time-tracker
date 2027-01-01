from T import *
D=R+'two/ed/clip/pkrep/'; F=sorted(os.listdir(D)); tgt=cv2.resize(cv2.imread(D+F[307]),(160,90),interpolation=cv2.INTER_AREA).astype(np.float32); v=cv2.VideoCapture(R+'two/x/1469141184173916162.mp4'); v.set(0,(34.0-1.0+5.12)*1000); best=(1e9,None)
for _ in range(130):
    ok,f=v.read()
    if not ok: break
    e=float(np.abs(cv2.resize(f,(160,90),interpolation=cv2.INTER_AREA).astype(np.float32)-tgt).mean()); best=min(best,(e,f.copy()),key=lambda z:z[0])
cv2.imwrite('slide_raw.png',best[1]); print('match',round(best[0],2))

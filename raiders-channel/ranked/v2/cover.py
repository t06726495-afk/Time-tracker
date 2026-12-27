# cover.py: vertical cover 1080x1920
from gfx import *
F=np.zeros((H,W,3),np.uint8); Plate(2)(F,0,0,1); P=pattern(2,W,H,ACC[2])[...,None]; F=(F+P*np.array(bgr(ACC[2]),np.float32)*.22).clip(0,255).astype(np.uint8)
S=cutspr('hcut',670,ACC[2],fb=0); blit(F,S,540,960,1,0,1,.5,.5)
blit(F,T('EVERY NFL',fit('EVERY NFL',190,900),WHT,stroke=14),540,330); blit(F,T('ADVANTAGE',fit('ADVANTAGE',210,900),(255,222,0),stroke=14),540,505)
blit(F,T('HE’S ONLY',fit('HE’S ONLY',150,700),WHT,stroke=14),540,1375,1,-3); blit(F,T('#2',430,(255,60,60),stroke=20,sc=WHT),540,1630,1,-3); cv2.imwrite('../../NFL_Ranked_Short_cover.jpg',F,[1,94]); cv2.imwrite('t.jpg',cv2.resize(F,(540,960),interpolation=3))

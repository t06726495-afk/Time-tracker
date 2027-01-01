# coverC.py: one big player, three words that react to the title instead of repeating it (run next to cover.py)
src=open('cover.py').read().split('# A: three stars')[0]; exec(src)
def side(F,a=.62): x=np.clip((1060-np.arange(W))/1060,0,1); F[:]=(F*(1-a*x[None,:,None])).astype(np.uint8)
F=base(3); blit(F,cutspr('clrun',1400,ACC[3],box_=(.16,0,1,.86),solid=1),1440,1392,1,0,1,.5,1)
# a sliver of the old background (orange) was left between the helmet and the shoulder: fill it from the row above
x0,x1,y0,y1=1376,1456,324,352; R=F[y0:y1,x0:x1].astype(np.float32); m=cv2.GaussianBlur(np.clip((R[...,1]-R[...,0]-14)/24,0,1),(0,0),1.2)[...,None]; up=F[y0-6:y0-2,x0:x1].astype(np.float32).mean(0)[None]; F[y0:y1,x0:x1]=(R*(1-m)+up*m).astype(np.uint8)
side(F); big(F,'0',830,64,404,(255,214,60),0,0,26); big(F,'NFL GAMES',262,60,896,WHT,0,0,20); out(F,'coverC.jpg')

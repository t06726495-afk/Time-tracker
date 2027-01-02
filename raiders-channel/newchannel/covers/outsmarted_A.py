from K import *
a,m=load('v_slide.png','m_slide.png'); m=solid(tight(m,.3,.85))
hole=cv2.dilate((m>.05).astype(np.uint8),np.ones((25,25),np.uint8)).astype(F32); hole[212:390,124:530]=1; b=a[:,104:1176]; h=hole[:,104:1176]; TY=604; S=1.5; p=b[:TY].copy(); p=fill(p,h[:TY])
pd=decon(a,m)
def crowd(ox,r0,r1):   # his own sideline, out of focus; further left it repeats the far right part of the same photo (not a mirror) and gets softer
    n=int(TY*S); cw=int(b.shape[1]*S); P=cv2.resize(p,(cw,n),interpolation=cv2.INTER_CUBIC); x0=int(ox+104*S); C=np.zeros((n,W+cw,3),F32); seam=260
    L=P[:,-(x0+seam):] if x0+seam<=cw else cv2.resize(P,(x0+seam,n)); lay=np.zeros((n,W,3),F32); e=min(W,x0+cw); lay[:,x0:e]=P[:,:e-x0]; 
    if e<W: lay[:,e:]=lay[:,e-1:e]
    q=np.clip((xx[:n]-x0)/seam,0,1)[...,None]; q=q*q*(3-2*q); LL=np.zeros((n,W,3),F32); LL[:,:x0+seam]=L; out=LL*(1-q)+lay*q
    near=np.clip((xx[:n]-x0)/900,0,1)[...,None]; return blur(out,r1)*(1-near)+blur(out,r0)*near
def build(tag,t,w,x,base,ox,look,period=False):
    n=int(TY*S); C=crowd(ox,8,22); l=g(C)/255
    if look=='blue': U=(sat(C,.5)*.45+l**1.25*rgb(70,128,255)*.95)*rgb(.62,.80,1.22)*.60
    if look=='nat':  U=con(sat(C,.85),1.12,60)*rgb(.50,.62,.95)*.56
    if look=='deep': U=(sat(C,.75)*.50+l**1.4*rgb(40,110,235)*1.05)*rgb(.55,.82,1.15)*.62
    if look=='mist': U=(sat(C,.55)*.42+l**1.1*rgb(96,150,235)*.80)*rgb(.66,.84,1.12)*.58+rgb(22,44,92)*glow(1330,760,900,430)[:n]*1.25
    G=cv2.warpAffine(b,F32([[S,0,ox+104*S],[0,S,0]]),(W,H),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REFLECT); tc={'blue':(.50,.80,.74),'nat':(.52,.80,.66),'deep':(.34,.72,.78),'mist':(.40,.74,.80)}[look]; T=con(sat(G,.95),1.10,60)*rgb(*tc)*.95
    F=T.copy(); k=np.clip((yy-(TY*S-10))/24,0,1)[...,None]; Z=np.zeros((H,W,3),F32); Z[:n]=U; Z[n:]=U[-1:]; F=Z*(1-k)+T*k
    F=F*(.38+1.05*glow(1400,470,860,640)); F=F*(1-.25*np.clip((420-xx)/700,0,1))[...,None]; F=F*(1-.30*np.clip((130-yy)/300,0,1))[...,None]
    if look=='mist': F=F+(rgb(120,165,255)*glow(40,-40,620,520)*.62+rgb(160,196,255)*glow(60,-30,210,180)*.55)*(1-k)   # a stadium light in the empty corner
    s=fit(t,'ser',w); A=word(t,'ser',s,x,base); ys=np.where(A.max(1)>.5)[0]
    sh=blur((np.roll(A,30,0)*(yy>base-4)),16)*2.; F=F*(1-.62*np.clip(sh,0,1)[...,None]*(yy>base-10)[...,None])
    F=ink(F,A,(255,255,255),(216,224,236),ys[0],ys[-1],.5,26,6); pl=put(sharp(pd,.45,1.2),S,ox,0,rep=cv2.BORDER_REPLICATE); pm=put(m,S,ox,0,True).clip(0,1)
    F=F*(1-.55*blur(np.roll(pm,(8,-14),(0,1)),16)[...,None]*A[...,None]); F=over(F,con(sat(pl,1.06),1.07,105)*1.06,pm); save(grain(F,3.),tag)
if __name__=='__main__':
    build('outsmarted_A','Banned',1212,24,934,388,'mist')

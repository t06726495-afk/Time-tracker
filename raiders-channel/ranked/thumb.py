from plan import *
F=np.empty((H,W,3),np.float32); F[:]=BG
poly=np.int32([[1010,0],[W,0],[W,H],[850,H]]); L=np.zeros((H,W),np.uint8); cv2.fillPoly(L,[poly],255,cv2.LINE_AA); F[:]=F*(1-L[...,None]/255.)+np.float32(RED)*(L[...,None]/255.)
def ol(n,h,o=9):   # cutout with thick white outline + shadow
    im=src(n); w=round(h*im.width/im.height); im=im.resize((w,h),Image.LANCZOS).filter(ImageFilter.UnsharpMask(2,80,2)); P=50; C=Image.new('RGBA',(w+2*P,h+2*P)); C.paste(im,(P,P)); a=np.asarray(C.getchannel('A')); d=cv2.dilate(a,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(2*o+1,2*o+1))); d=cv2.GaussianBlur(d,(0,0),1.2)
    sh=cv2.GaussianBlur(d,(0,0),20)*.45; B=Image.fromarray(sh.astype(np.uint8)); S=Image.new('RGBA',C.size,(0,0,0,0)); S.putalpha(B); W_=Image.new('RGBA',C.size,(255,255,255,0)); W_.putalpha(Image.fromarray(d)); S.alpha_composite(W_); S.alpha_composite(C); return pm(S)
a=ol('stiff',800); blit(F,a,490,H-830/2+30,1,0); b=ol('hill',880); blit(F,b,1500,H-880/2+20,1,0)
def big(t,s,col,edge):
    f=font(s); x0,y0,x1,y1=f.getbbox(t,stroke_width=16); im=Image.new('RGBA',(x1-x0+20,y1-y0+20),(0,0,0,0)); ImageDraw.Draw(im).text((10-x0,10-y0),t,font=f,fill=col+(255,),stroke_width=16,stroke_fill=edge+(255,)); return pm(im)
blit(F,big('SIZE',250,BLK,WHT),400,150); blit(F,big('SPEED?',204,WHT,BLK),1468,150)
blit(F,big('OR',130,RED,WHT),880,250,1,-4)
Image.fromarray(F.clip(0,255).astype(np.uint8)).resize((1280,720),Image.LANCZOS).save('thumb.jpg',quality=93)

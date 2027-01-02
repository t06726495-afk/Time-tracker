# newpp.py: crops real video stills for the edit. name -> (file, x0,y0,x1,y1)
import cv2
Y='../yt/'; N=dict(dc1=('xa5__-uDhrT-_vNs__maxres1',0,150,1280,620),dc2=('xa5__-uDhrT-_vNs__maxres2',0,150,1280,620),dc3=('xa5__-uDhrT-_vNs__maxres3',0,150,1280,620),dc4=('xa5__-uDhrT-_vNs__maxresdefault',0,150,1280,620),
clint1=('cl3__nNO1WVflkB0__maxres1',0,0,1280,720),clint2=('cl3__nNO1WVflkB0__maxres2',0,0,1280,720),clcbs1=('cl3__vu8Axkl38rg__maxres1',0,0,1280,720),clcbs2=('cl3__vu8Axkl38rg__maxres2',0,60,1280,720),clfam=('cl6__TBI3j_Hi0fY__maxres3',0,0,1280,720),clnbc=('cl5__i0lTMuXa07E__maxres2',0,0,1280,720),cltt=('cl4__Dhw7ICx82QA__maxres1',0,96,1280,520),
dubrk=('du4__Wbc7N8BbSnU__maxres1',0,0,1280,720),canz=('du4__Wbc7N8BbSnU__maxres2',0,0,1280,720),dusm=('du4__jNCw_pIH1k0__maxres3',0,0,1280,620),daf1=('da1__Q3MiI8iyd78__maxres1',170,4,1110,712),daf2=('da1__Q3MiI8iyd78__maxres2',170,4,1110,712),daf3=('da1__Q3MiI8iyd78__maxres3',200,4,1130,712),das1=('da1__TNWGKF7mU5U__maxres1',158,4,1120,712),das3=('da1__TNWGKF7mU5U__maxres3',170,4,1120,712),
lahud=('la1__of_wgAaMbr4__maxres3',0,40,1280,590),lalsu=('la1__sm-c2esUp8E__maxres3',0,0,1280,560),lamic1=('xb2__TRnNka9qBmM__maxres1',446,0,846,716),lamic2=('xb2__TRnNka9qBmM__maxres3',446,0,846,716),lalec=('xb2__wQ2brrB6GaY__maxres2',442,0,842,716),lahand=('xb2__HTH3JeZZGMs__maxres3',0,0,1280,720),
pel1=('pe3__ejUbxdkZye4__maxres1',0,110,1280,720),pegrad=('pe2__eoTgcAZfe5A__maxresdefault',0,0,1280,570),peint=('pe2__uxK9NMzmX0Q__maxres2',0,0,1280,570))
for k,(f,x0,y0,x1,y1) in N.items():
    a=cv2.imread(Y+f+'.jpg')[y0:y1,x0:x1]; s=2080/a.shape[1] if a.shape[1]>700 else 2.4; a=cv2.resize(a,None,fx=s,fy=s,interpolation=cv2.INTER_CUBIC); g=cv2.GaussianBlur(a,(0,0),2.2); cv2.imwrite(f'pp/{k}.jpg',cv2.addWeighted(a,1.5,g,-.5,0),[1,93])

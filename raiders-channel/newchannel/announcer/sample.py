# sample.py out.mp4 A=voice:style ...: the real title cards with each announcer on top, so they can be compared in place
import sys,subprocess,numpy as np,scipy.io.wavfile as wf,json,os
from PIL import Image,ImageDraw,ImageFont
from scipy.signal import butter,sosfilt,fftconvolve
FONT='../fonts/Anton.ttf'; SR=48000; V='7_college_stars_who_lost_everything_v3.mp4'; TK=json.load(open(os.path.dirname(os.path.abspath(__file__))+'/takes.json')); TK={a:{int(c):d for c,d in b.items()} for a,b in TK.items()}
CARD={7:31.54,6:102.68,5:184.70,4:262.22,3:334.31,2:453.18,1:548.35}
def ld(p,a=None,d=None,ch=1): 
    x=np.frombuffer(subprocess.run(['ffmpeg','-v','error']+(['-ss',str(a),'-t',str(d)] if a is not None else [])+['-i',p,'-ac',str(ch),'-ar',str(SR),'-f','f32le','-'],capture_output=True).stdout,np.float32).astype(np.float64); return x.reshape(-1,ch) if ch>1 else x
def verb(x,t,wet,lo=250,hi=5000,pre=.0):
    r=np.random.default_rng(3); n=int(t*SR); i=r.normal(size=(n,2))*np.exp(-6.9*np.arange(n)/n)[:,None]; i=sosfilt(butter(2,[lo,hi],'band',fs=SR,output='sos'),i,axis=0); i/=np.sqrt((i**2).sum(0)); y=np.zeros((len(x)+n+int(pre*SR),2)); y[:len(x)]+=x[:,None]
    for c in (0,1): z=fftconvolve(x,i[:,c]); y[int(pre*SR):int(pre*SR)+len(z),c]+=z*wet
    return y
def style(x,s):
    x=sosfilt(butter(2,75,'high',fs=SR,output='sos'),x)
    if s=='deep':   # a little lower and slower, with body: movie trailer
        n=int(len(x)/.93); x=np.interp(np.linspace(0,len(x)-1,n),np.arange(len(x)),x); x=x+.5*sosfilt(butter(2,[90,220],'band',fs=SR,output='sos'),x); y=verb(x,.7,.10)
    elif s=='stadium':   # loudspeakers in a big place
        x=sosfilt(butter(2,[180,5500],'band',fs=SR,output='sos'),x); x=np.tanh(x*6)/6*1.2; y=verb(x,1.3,.30,pre=.03); d=int(.16*SR); z=np.zeros((len(y)+d,2)); z[:len(y)]+=y; z[d:]+=y*.22; y=z
    else: y=verb(x,.35,.05)
    return y/np.sqrt((x[np.abs(x)>.01]**2).mean())*.155
if __name__=='__main__':
    out=sys.argv[1]; P=[]; os.makedirs('seg',exist_ok=True); n=0
    for q in sys.argv[2:]:
        lab,v=q.split('='); v,s=v.split(':')
        for k in [int(c) for c in os.environ.get('ONLY','765')]:
            t0=CARD[k]-(2.0 if k==7 else .12); d=(5.2 if k==7 else 2.0 if k!=1 else 2.42); at=CARD[k]-t0+.20
            b=ld(V,t0,d,2).copy(); N=len(b); x=style(ld(f'out/{v}_{k}_s{TK[v][k]}_name.wav'),s); i=int(at*SR); x=x[:N-i]; g=np.ones(N); ln=len(ld(f'out/{v}_{k}_s{TK[v][k]}_name.wav')); f=int(.05*SR); g[i-f:i]=np.linspace(1,.42,f); g[i:i+ln]=.42; e=min(N,i+ln+4*f); g[i+ln:e]=np.linspace(.42,1,4*f)[:e-i-ln]; b*=g[:,None]; b[i:i+len(x)]+=x; b=np.tanh(b/.9)*.9; f=int(.02*SR); b[:f]*=np.linspace(0,1,f)[:,None]; b[-f:]*=np.linspace(1,0,f)[:,None]
            wf.write(f'seg/{n}.wav',SR,b.astype(np.float32)); im=Image.new('RGBA',(330,96),(0,0,0,0)); D=ImageDraw.Draw(im); D.rounded_rectangle((0,0,329,95),18,fill=(255,200,60,255)); D.text((165,46),f'VOICE {lab}',font=ImageFont.truetype(FONT,54),fill=(15,15,18,255),anchor='mm'); im.save(f'seg/{n}.png')
            P.append((n,t0,d)); n+=1
    import concurrent.futures as cf
    def go(p): n,t0,d=p; subprocess.run(['ffmpeg','-v','error','-y','-ss',str(t0),'-t',str(d),'-i',V,'-i',f'seg/{n}.png','-i',f'seg/{n}.wav','-filter_complex','[0:v][1:v]overlay=W-w-50:46,scale=1280:720,fps=30,format=yuv420p[v]','-map','[v]','-map','2:a','-c:v','libx264','-preset','veryfast','-crf','20','-c:a','aac','-b:a','192k','-ar','48000','-t',str(d),f'seg/{n}.mp4'],check=True)
    list(cf.ThreadPoolExecutor(3).map(go,P)); open('seg/l.txt','w').write(''.join(f"file '{n}.mp4'\n" for n,_,_ in P)); subprocess.run(['ffmpeg','-v','error','-y','-f','concat','-safe','0','-i','seg/l.txt','-c','copy','-movflags','+faststart',out],check=True); print('ok',n)

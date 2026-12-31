# longer song without a gap: play to beat A, jump back to beat B, go on to beat E. usage: longsong.py in.m4a out.m4a beat A B E
import sys,subprocess,numpy as np
f,o=sys.argv[1:3]; bt,A,B,E=map(float,sys.argv[3:7]); sr=48000
x=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f,'-ac','2','-ar',str(sr),'-f','f32le','-'],capture_output=True).stdout,np.float32).reshape(-1,2).astype(float); m=x.mean(1)
a,b=int(A*bt*sr),int(B*bt*sr); w=int(.12*sr); best=(-9,0)
for d in range(-int(.03*sr),int(.03*sr),4):                     # line the two spots up to the sample
    p,q=m[a-w:a+w],m[b+d-w:b+d+w]; best=max(best,(float((p*q).sum()/np.sqrt((p*p).sum()*(q*q).sum())),d))
b+=best[1]; n=int(.03*sr); u=np.linspace(0,1,2*n)[:,None]; same=max(0,best[0]); k=1/np.sqrt((1-u)**2+u**2+2*same*u*(1-u))
g=20*np.log10(np.sqrt((m[a-w:a+w]**2).mean()/(m[b-w:b+w]**2).mean())); y=np.concatenate([x[:a-n],(x[a-n:a+n]*(1-u)+x[b-n:b+n]*u)*k,x[b+n:int(E*bt*sr)+best[1]]])
z=int(.12*sr); y[-z:]*=np.linspace(1,0,z)[:,None]; print('match at the join %.2f, moved %.1f ms, level step %.1f dB, length %.3f s'%(best[0],best[1]/sr*1000,g,len(y)/sr))
subprocess.run(['ffmpeg','-v','error','-y','-f','f32le','-ar',str(sr),'-ac','2','-i','-','-c:a','aac','-b:a','320k',o],input=y.astype(np.float32).tobytes(),check=True)

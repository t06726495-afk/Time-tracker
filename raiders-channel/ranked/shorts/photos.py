# photos.py: name -> (set, index, portrait crop in source pixels)
import json,os
B=os.path.dirname(os.path.abspath(__file__))+'/../'
S={}
for f in 'abcdef': S.update(json.load(open(B+f'yt_{f}.json')))
P=dict(
hA=('sr1',14,(646,2,1278,716)), hB=('sr1',12,(648,2,1278,716)), hC=('bk1',0,(250,40,830,650)), hcat=('bk1',1,(630,190,1030,606)), hspin=('sq1',6,(300,60,880,650)), coach=('sr1',12,(2,10,630,690)), sqsm=('saquon2',10,(290,40,950,700)), sqpt=('saquon2',13,(420,0,1040,570)),
jA=('ml1',10,(430,0,1000,570)), jrug=('rugby',4,(400,50,960,600)), jrug2=('rugby',7,(560,60,960,580)), jk=('rg1',8,(240,10,960,560)), jwh=('mailata',8,(330,20,1010,716)), jsb=('mailata',0,(2,0,584,718)), jhood=('rg1',5,(300,20,1000,716)),
mA=('dk1',4,(215,60,665,700)), mB=('dk1',4,(640,0,1200,700)), mint=('dk1',5,(330,110,800,610)), mwide=('dk2',1,(120,30,640,590)), mface=('dk1',12,(430,0,940,640)), mgrab=('dk1',0,(700,0,1235,700)), mrun=('dk1',14,(150,40,760,680)), mpyl=('dk2',2,(230,10,900,600)))
def path(n): s,i,b=P[n]; return B+S[s]['f'][i],b

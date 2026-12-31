# splice.py: two new lines made out of words Liam already recorded (no new voice credits, his speed never changes)
import numpy as np
import cut
SR,A=cut.SR,cut.A
def piece(a,b,fi=.004,fo=.006,g=1.):
    x=A[int(a*SR):int(b*SR)].copy()*g; n,m=int(fi*SR),int(fo*SR); x[:n]*=np.linspace(0,1,n); x[-m:]*=np.linspace(1,0,m); return x
def lap(x,y,d):   # overlap the end of x with the start of y
    d=int(d*SR); o=np.zeros(len(x)+len(y)-d,np.float32); o[:len(x)]+=x; o[len(x)-d:]+=y; return o
THREE=lambda e=267.985: lap(piece(118.375,118.80,fo=.012),piece(267.552,e,fi=.012,fo=.035),.012)      # "Three weeks" (later) + (Two years) "earlier"
def BUT(k):                                                                                            # "But" + "in September of 2026, before..."
    b={'a':piece(135.155,135.243,fo=.008),'b':np.concatenate([piece(420.365,420.455,fo=.01),np.zeros(int(.035*SR),np.float32)])}[k]
    return b

import numpy as np,scipy.signal as sig,scipy.io.wavfile as wav
from math import pi,sin,cos,sqrt
g=np.random.default_rng(4501)
sr=48000;T=105;n=sr*T
m=np.zeros((n,2),np.float32)
fx=np.zeros_like(m)
def axis(d):return np.arange(round(sr*d))/sr
def bynote(note):return 440*2**((note-69)/12)
def blend(bus,at,x,vol=1,pan=0):
 i=round(at*sr);j=min(len(x),n-i);a=max(0,-i)
 if a>=j:return
 pan=max(-1,min(1,pan));y=x[a:j]*vol
 bus[i+a:i+j,0]+=y*sqrt(.5-.5*pan)
 bus[i+a:i+j,1]+=y*sqrt(.5+.5*pan)
def filt(x,lo,hi,order=2):
 return sig.sosfilt(sig.butter(order,[lo,hi],'bandpass',fs=sr,output='sos'),x)
def noise(t,lo,hi):
 y=filt(g.normal(size=len(t)),lo,hi)
 return y/max(.00001,y.std())
def aa(t,a=.01,r=.05):return np.clip(t/a,0,1)*np.clip((t[-1]-t)/r,0,1)
def ring(t,f,delta=0):
 return np.sin(2*pi*t*f+delta)
def felt(at,note,amp=.11,pan=0,dur=2.1,br=1,bus=m):
 t=axis(dur);f=bynote(note);q=t*2*pi*f
 y=(.73*np.sin(q)+.27*np.sin(q*1.002))*.86*np.exp(-3.6*t/dur)
 for j,k in enumerate([.32,.149,.056,.035,.021]):
  h=2+j
  y+=br*k*np.sin(q*(h+.00024*h*h*h)+.12*j)*np.exp(-(4.6+4*j)*t/dur)
 y+=noise(t,230,3100)*.045*br*np.exp(-79*t)
 blend(bus,at,y*aa(t,.004,.1),amp,pan)
def strings(at,notes,d,power):
 t=axis(d+.75);env=np.sin(np.clip(t/.47,0,1)*1.57)**2*np.clip((d+.68-t)/.84,0,1)
 for i,nt in enumerate(notes):
  f=bynote(nt);z=2*pi*t*f;phase=g.random()*pi
  y=.65*np.sin(z+phase)+.27*np.sin(z*1.0031+.8)+.25*np.sin(z*.996+.2)+.097*np.sin(z*2.002+phase)+.057*np.sin(z*3.002)
  blend(m,at-.136,y*env*(.91+.09*np.sin(5*t+i)),power,[-.42,.28,-.19,.49][i])
def bass(at,note,amp,d=1.98):
 t=axis(d);z=t*2*pi*bynote(note)
 y=(np.sin(z)+.29*np.sin(z*2)+.12*np.sin(z*3))*(.63+.37*np.exp(-3.45*t))*aa(t,.035,.21)
 blend(m,at,y,amp)
def kick(at,amp=.14,d=.44):
 t=axis(d);w=2*pi*(52*t+2.89*(1-np.exp(-38*t)))
 y=(np.sin(w)+.19*np.sin(w*2)+.13*noise(t,400,1250)*np.exp(-51*t))*np.exp(-10.5*t)*aa(t,.001,.14)
 blend(m,at,y,amp)
def box(at,f=433,amp=.1,pan=.1,shimmer=1,bus=fx):
 t=axis(.37);y=np.zeros_like(t)
 for r,b,a in [(1,23,.82),(1.51,37,.24),(2.72,63,.36),(5.43,69,.13)]:
  y+=ring(t,f*r)*np.exp(-b*t/shimmer)*a
 y+=noise(t,600,6200)*.36*np.exp(-126*t)
 blend(bus,at,y*aa(t,.00067,.04),amp,pan)
def tick(at,amp=.02,d=.12,f=5800,pan=0,bus=m):
 t=axis(d);y=noise(t,f*.66,min(f*1.72,18500))*aa(t,.001,.01)*np.exp(-6.51*t/d)
 blend(bus,at,y,amp,pan)
def sw(at,d=.81,amp=.068,p=0,deep=0,peak=.68):
 t=axis(d);at-=d*peak
 for j in range(3):
  q=(t/d);w=np.minimum(q/peak,(1-q)/(1-peak))
  l,h=[(110,724),(870,1870),(2610,6390)][j]
  y=noise(t,l/(1+deep),h/(1+deep))*w**(2.5+1.5*j)*[.84,.32,.15][j]
  blend(fx,at,y,amp,p+(j-1)*.38)
def glide(at,start,end,d,amp=.06,pan=0):
 t=axis(d);y=sig.chirp(t,start,d,end,method='quadratic')
 blend(fx,at,y*np.sin(t*pi/d)**1.64,amp,pan)
def hit(at,f,vol=.21,d=1,pan=0):
 t=axis(d);z=2*pi*(f*t+.544*(1-np.exp(-81*t)))
 y=(np.sin(z)+.31*np.sin(2.12*z)+.17*np.sin(3.74*z))*np.exp(-6.44*t/d)
 y+=.24*noise(t,124,764)*np.exp(-38*t/d)
 blend(fx,at,y*aa(t,.0017,.04),vol,pan)
def metal(at,amp,pan=0,k=1):
 t=axis(.81)
 y=sum(ring(t,f*k)*np.exp(-e*t)*v for f,e,v in [(244,15,.38),(515,12,.41),(913,19,.28),(2279,24,.21),(3384,32,.09)])
 y+=noise(t,540,5312)*.31*np.exp(-101*t)
 blend(fx,at,y*aa(t,.001,.032),amp,pan)
def ding(at,note,amp=.11,pan=0,d=.95):
 t=axis(d);f=bynote(note)
 y=(ring(t,f)+ring(t,2*f+.12)*.28+ring(t,f*3.77)*np.exp(-17*t)*.14+ring(t,f*6.18)*.08*np.exp(-32*t))*np.exp(-5.5*t/d)*aa(t,.002,.19)
 blend(fx,at,y,amp,pan)
def rub(at,d=.64,amp=.022,p=0):
 t=axis(d)
 y=(noise(t,84,2211)*.43+noise(t,521,694)*.34+noise(t,2312,5211)*.18+ring(t,152,.6*np.sin(29*t))*.39)
 blend(fx,at,y*np.sin(pi*t/d)**.83*(.73+.12*np.sin(t*77)+.14*np.cos(t*24)),amp,p)
# Score. D minor with an answering pair of notes that resolves on F.
voicing={
 'd':(38,[50,57,64,65],[62,69,72,76,77]),
 'b':(34,[50,57,60,65],[62,65,69,72,77]),
 'f':(29,[48,53,57,67],[60,65,69,72,79]),
 'c':(36,[48,55,62,64],[60,67,72,74,76]),
 'a':(33,[52,57,62,67],[57,64,67,72,74]),
 'g':(31,[53,58,62,69],[58,62,65,69,74])}
def section(start,seq,power,step,drums,bars=2):
 for i,name in enumerate(seq):
  at=start+i*bars;root,ch,arp=voicing[name]
  strings(at,ch,bars,power*.044)
  bass(at,root,.114*power,bars+.018)
  felt(at,root+12,.121*power,-.22,1.64,.6)
  if step:
   order=[0,2,1,3,2,1,3,2] if i%2==0 else [0,2,1,3,2,4,2,1]
   for j in range(round(bars/step)):
    nt=arp[order[j%8]]
    felt(at+j*step+.007*(j%2),nt,power*[.09,.058,.065,.048,.077,.054,.052,.056][j%8],sin(j*2.6)*.35,1.06,.75)
  if drums:
   for j in range(int(bars/.5)):
    if j%2==0 or drums>.93:kick(at+.5*j,drums*(.161 if j%2==0 else .098))
    if j%2:box(at+.5*j,186,.069*drums,-.21,.6,m);tick(at+.5*j,.026*drums,.22,2211,-.03)
    tick(at+.5*j+.247,.019*drums,.136,6172,.24)
    if drums>.8:tick(at+.5*j+.377,.011,.068,6120,-.27)
def melody(at,entries,power=1):
 for x,n0,d,vol in entries:felt(at+x,n0,vol*power,.09+.11*cos(x),d,.72)
section(0,'d',.79,0,0)
melody(0,[(.02,69,2,.135),(.34,76,1.8,.105),(.62,77,1.23,.118)])
section(3,'gb',.59,0,0)
section(7,'dbfc',.85,.25,.86)
section(15,'bg',.83,.5,.54)
section(19,'dcba',.72,.5,.63)
melody(15,[(.06,74,3,.105),(.8,72,2,.1),(1.5,69,3,.09),(2.4,67,2,.12),(3,69,1.72,.071)])
section(28,'bfdcg',.61,0,0)
melody(28,[(.015,65,2.2,.12),(.24,69,2,.104),(.77,72,2.15,.088),(1.24,69,2,.107),(2,67,2,.105),(2.74,65,2,.085),(3.75,64,1.64,.097),(4.28,62,2.2,.12),(5.37,57,1.3,.084),(6,60,2,.088),(6.53,67,1.74,.098),(7,72,2.3,.114),(7.5,76,2.33,.11),(8.1,74,3.2,.11),(8.78,69,2.1,.104),(9.19,65,2.5,.084),(9.48,62,2.4,.11)])
strings(37.85,[53,57,62,65],1.2,.031)
section(39,'dgbca',.88,.25,1)
section(49,'dgb',.77,.5,.55)
section(55,'fc',.84,.5,.6)
section(59,'dbgc',.83,.25,.82)
section(67,'bfcd',.81,.5,.54)
section(75,'gc',.75,.25,.87)
section(80.6,'d',.85,0,0)
strings(82.4,[57,62,64,69],1.3,.028)
section(83.75,'bcfdg',.84,.25,.79)
section(93.65,'ac',.61,0,0)
section(97.35,'bfc',.65,0,0)
strings(102.57,[48,53,57,60],2.3,.04)
bass(102.57,29,.084,2.45)
melody(93.62,[(0,69,2,.126),(.34,76,1.8,.096),(.62,77,1.68,.099),(1.92,72,1.6,.113),(2.3,67,2.3,.126),(2.85,65,1.33,.088),(3.74,62,2.2,.118),(4,65,2,.103),(4.5,69,2,.119),(5.25,72,2.01,.11),(5.75,69,2.36,.088),(6.22,65,1.91,.09),(7.31,67,2.24,.093),(7.8,64,1.68,.12),(8.97,53,2.4,.113),(9.03,65,2.4,.118),(9.3,72,2.1,.098),(9.52,77,2.03,.09)])
# brief vacuums for the first collision, the question, and the last click
for a,b,c,d,level in [(1.67,1.87,2.61,3.31,.04),(5.21,5.53,6.1,6.96,.32),(25.44,26.22,27.76,28.15,.02),(31.29,31.53,32.32,33.86,.58),(47.51,48.83,49.32,50,.2),(78.19,78.87,80.5,80.69,.03),(82.88,83.48,83.63,84,.11),(92,92.97,93.5,94.43,.02),(95.02,95.33,96.91,97.55,.24)]:
 t0=axis(d-a)+a
 m[round(sr*a):round(sr*a)+len(t0)]*=np.interp(t0,[a,b,c,d],[1,level,level,1])[:,None]
print('music',flush=True)

import ctypes as c,numpy as np, random,subprocess
from scipy.signal import butter,sosfilt
from scipy.io.wavfile import write
R=44100;B=60/172;N=round(R*B*100)
lib=c.CDLL('libfluidsynth.so.3');P=c.c_void_p;I=c.c_int
def fn(n,ret,*args):
 f=getattr(lib,n);f.argtypes=args;f.restype=ret;return f
settings=fn('new_fluid_settings',P)()
for key in [b'synth.reverb.active',b'synth.chorus.active']:fn('fluid_settings_setint',I,P,c.c_char_p,I)(settings,key,0)
s=fn('new_fluid_synth',P,P)(settings)
assert fn('fluid_synth_sfload',I,P,c.c_char_p,I)(s,b'/usr/share/sounds/sf2/TimGM6mb.sf2',1)>0
on=fn('fluid_synth_noteon',I,P,I,I,I);keyoff=fn('fluid_synth_noteoff',I,P,I,I);render=fn('fluid_synth_write_float',I,P,I,P,I,I,P,I,I)
random.seed(72)
def filt(x,f,kind='low'):return sosfilt(butter(2,f,btype=kind,fs=R,output='sos'),x,axis=0)
def stem(notes,prog,ch=0):
 fn('fluid_synth_system_reset',I,P)(s)
 fn('fluid_synth_program_change',I,P,I,I)(s,ch,prog)
 x=np.zeros((N,2),np.float32);events=[]
 for t,d,n,v in notes:
  events.extend([(round(t*B*R),v,n),(round((t+d)*B*R),0,n)])
 a=0
 for b,v,n in sorted(events+[(N,0,0)]):
  if b>a:
   ptr=x.ctypes.data+8*a;render(s,b-a,ptr,0,2,ptr,1,2);a=b
  if v:on(s,ch,n,v)
  else:keyoff(s,ch,n)
 return x.astype(float)
def norm(x):return x/(1e-8+np.sqrt(np.mean(x*x)))
def echo(x,t,g):return np.pad(x[:-int(R*t),::-1],((int(R*t),0),(0,0)))*g
def note(buf,t,d,n,v=110):buf.append((t,d,n,v))
def hit(t,n,v=115):note(dr,t,.22,n,v)
from scipy.signal import fftconvolve
B=60/94;L=round(B*64*R);N=round(80*B*R)
rng=np.random.default_rng(2026)
piano=[];guitar=[];low=[];bow=[];kit=[];rhodes=[]
progression=[(40,[47,54,55,59,64]),(36,[43,52,55,59,64]),(31,[43,50,55,59,62]),(38,[45,50,54,57,64]),(33,[45,52,55,60,64]),(36,[43,52,55,59,64]),(38,[45,50,54,57,62]),(35,[47,51,57,59,66])]
theme=[[(0,76,1.35),(1.5,83,.46),(2,81,.43),(2.5,79,.43),(3,78,.46),(3.5,76,.46)],[(0,79,1.45),(1.5,76,.43),(2,72,.94),(3,74,.9)],[(0,71,.72),(.75,74,.65),(1.5,79,1.44),(3,83,.75)],[(0,81,1.35),(1.5,78,.45),(2,74,1.64)],[(.5,72,.9),(1.5,76,.46),(2,79,1.65)],[(0,76,1.35),(1.5,74,.44),(2,72,1.75)],[(0,69,.91),(1,74,.61),(1.75,78,1.58)],[(0,75,1.35),(1.5,71,1.6)]]
for i in range(16):
 r,c=progression[i%8];t=i*4
 def put(buf,o,n,d,v):note(buf,max(0,t+o+rng.uniform(-.009,.012)),d,n,int(v+rng.integers(-4,4)))
 for j,n in enumerate(c[1:4]):
  put(bow,j*.031,n+12 if j==0 else n,3.94,60)
  put(rhodes,j*.02,n,2.8,62)
 for j,k in enumerate([0,1,2,4,3,2,1,3]):
  if j==6 or i%4==3 and j>4:continue
  put(guitar,j*.5,c[k],.92,76 if j%2==0 else 61)
 for o,n,d in theme[i%8]:
  if i in [12,13,14,15]:n-=12
  put(piano,o,n,d,84 if d>1 else 68)
  if 8<=i<12 and d>1:put(piano,o+.018,n-12,d,58)
 put(low,0,r,2.32,93);put(low,2.5,r,1.23,75)
 if i<14:
  for o in [0,2.5]:put(kit,o,36,.21,94)
  for o in [1,3]:put(kit,o+.015,37,.18,82)
  for j in range(8):put(kit,j*.5,42,.17,58 if j%2 else 39)
def echo(x,d,g):return np.roll(x[:,::-1],round(d*R),axis=0)*g
def track(seq,pr,g,h,l,pan=0,ch=0):
 x=filt(stem(seq,pr,ch),[h,l],'bandpass')
 x[L:]*=np.linspace(1,0,N-L)[:,None];x[:N-L]+=x[L:];x=norm(x[:L])*g
 return x*np.array([1-pan,1+pan])
a=track(piano,0,.095,135,6200)
b=track(guitar,27,.067,115,4300,-.33)
m=a+b+echo(b,.75*B,.31)+echo(a,1.5*B,.125)+track(bow,49,.055,170,3100,.17)+track(rhodes,4,.041,155,3800,.35)
t=np.arange(R*2)/R
for k in range(2):
 h=filt(rng.normal(size=len(t)),[240,5200],'bandpass')*np.exp(-3.3*t)*np.clip((t-.022)*37,0,1)
 y=fftconvolve(m[:,k],h);y[:len(y)-L]+=y[L:];m[:,k]+=.036*norm(y[:L])
m+=track(low,33,.107,34,970)+track(kit,0,.071,42,12100,0,9)
x=.886*np.tanh(m*1.34)
write('Still_Pulse.wav',R,(x*32767).astype('int16'))
subprocess.run(['ffmpeg','-v','error','-y','-i','Still_Pulse.wav','-b:a','192k','output/Still_Pulse.mp3'],check=True)

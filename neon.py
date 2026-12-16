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
R=44100
def arrange(menu):
 global B,N
 B=60/(108 if menu else 90); bars=8 if menu else 16
 N=round(B*4*bars*R); mix=np.zeros((N,2)); drums=mix.copy(); rng=np.random.default_rng(86)
 def delay(a,b,v):return np.roll(a[:,::-1],round(b*B*R),axis=0)*v
 def put(buf,x,p,g,pan=0):
  i=round(p*B*R);idx=(np.arange(len(x))+i)%N
  buf[idx]+=g*x[:,None]*np.sqrt([1-pan,1+pan])
 def tone(p,n,d,g,pan,kind):
  t=np.arange(round(R*B*d))/R;f=440*2**((n-69)/12);ph=2*np.pi*f*t
  e=np.clip(t/(.24 if kind=='pad' else .009),0,1)*np.clip((d*B-t)/(.41 if kind=='pad' else .088),0,1)
  if kind=='pad':
   x=sum(np.sin(ph*(1+u)+np.sin(3.2*t)*.24+v)+.3*np.sin(ph*2*(1+u)+v)+.11*np.sin(3*ph+v) for u,v in [(-.004,.3),(.003,1.4),(0,2.6)])*.43
  elif kind=='bass':x=np.sin(ph)+.43*np.sin(2*ph)+.22*np.sin(3*ph)*np.exp(-t*5)+.11*np.sin(4*ph)
  else:x=np.sin(ph+1.5*np.exp(-9*t)*np.sin(2*ph))*np.exp(-4*t)
  put(mix,x*e,p,g,pan)
 prog=[(33,[52,55,60,64]),(29,[48,52,57,60]),(36,[52,55,59,62]),(31,[50,55,57,59]),(38,[53,57,60,64]),(29,[52,57,60,67]),(33,[52,55,60,64]),(40,[52,56,59,62])]
 if menu:prog=[(28,[52,55,59,66]),(28,[50,55,59,62]),(36,[52,55,59,64]),(38,[54,57,62,64])]*2
 motif=[[(.5,76,.86),(1.5,72,.48),(2,71,1.55)],[(0,69,1.62),(2.5,64,.44),(3,67,.87)],[(0,67,1.42),(1.5,71,.43),(2,74,1.74)],[(1,71,.72),(2,69,1.42)],[(.5,69,.44),(1,72,.78),(2,76,1.42)],[(0,77,1.4),(1.5,76,.4),(2,72,1.8)],[(0,71,.92),(1,69,2.32)],[(.5,68,1.4),(2.5,71,.7),(3.5,64,.43)]]
 guitar=[]
 for bar in range(bars):
  root,ch=prog[bar%8];p=bar*4
  for j,n in enumerate(ch):
   tone(p-.13,n,4.93,.063,[-.72,.48,-.28,.74][j],'pad')
  for o,d,h in ([(0,.68,0),(.75,.58,12),(1.5,.45,0),(2,.7,0),(3,.45,7),(3.5,.43,12)] if menu else [(0,1.42,0),(1.5,.41,12),(2,1.22,0),(3.5,.42,7)]):
   tone(p+o,root+h,d,.154 if h==0 else .083,0,'bass')
  for j in range(8):
   if menu or j in (1,3,6,7):tone(p+.5*j,ch[[0,2,1,3,2,0,1,2][j]]+(12 if menu else 0),.82,.058 if menu else .037,(-1)**j*.47,'bell')
  if not menu:
   for o,n,d in motif[bar%8]:
    guitar.append((p+o+rng.uniform(0,.024),d,n,round(rng.uniform(82,105))))
    if 8<=bar<14 and d>1:guitar.append((p+o+.03,d-.12,ch[1],66))
  if bar in (8,9):continue
  for o in ([0,1,2,3] if menu else [0,2.5] if bar%2==0 else [0,1.75,2.5]):
   t=np.arange(int(.42*R))/R;put(drums,np.tanh(1.6*np.sin(2*np.pi*(49*t+1.88*(1-np.exp(-48*t))))*np.exp(-11*t)),p+o,.275)
  for o in [1,3]:
   t=np.arange(int(.34*R))/R;z=filt(rng.normal(size=len(t)),[920,7500],'bandpass')*.54*np.exp(-14*t)+.57*np.sin(2*np.pi*191*t)*np.exp(-29*t)
   put(drums,z,p+o+.013,.196)
  for j in range(8):
   t=np.arange(int(.18*R))/R;put(drums,filt(rng.normal(size=len(t)),8000,'high')*np.exp(-t*(25 if j%2 else 59)),p+j*.5,.048 if j%2 else .022,(-1)**j*.3)
 if guitar:
  z=filt(stem(guitar,27),[175,5900],'bandpass');z[-3000:]*=np.linspace(1,0,3000)[:,None];z=norm(z)*.063
  mix+=z+delay(z,.75,.36)+delay(z,1.5,.20)+delay(z,2.25,.092)+delay(z,.028,.24)
 mix+=delay(mix,.046,.12)+drums+delay(drums,.104,.061)
 name='Signal_Path' if menu else 'Neon_Silence'
 x=np.tanh(mix*1.49)*.86
 write(name+'.wav',R,(x*32767).astype('int16'))
 subprocess.run(['ffmpeg','-loglevel','error','-y','-i',name+'.wav','-b:a','192k','output/'+name+'.mp3'],check=True)
arrange(False);arrange(True)

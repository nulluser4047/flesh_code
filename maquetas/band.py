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
dr=[];rh=[];bass=[];lead=[];harm=[];strings=[];arp=[];choir=[];brass=[]
# E minor, B dominant turnaround
roots=[40,36,43,38,40,36,38,35,40,40,36,38,40,43,45,35,36,38,40,43,36,38,35,40]
mel=[
[(76,1.45),(83,.5),(81,.5),(79,.5),(78,.5),(76,.5)],
[(79,1.5),(76,.5),(72,1),(74,1)],
[(71,.75),(74,.25),(79,1.5),(81,.5),(83,1)],
[(81,1.5),(78,.5),(74,1),(78,1)],
[(76,.5),(79,.5),(83,1),(88,1.5),(86,.5)],
[(84,1.5),(83,.5),(79,1),(76,1)],
[(78,.5),(79,.5),(81,1),(86,1),(81,1)],
[(83,1.5),(78,.5),(75,1),(71,1)]]
end=[[(84,1.5),(83,.5),(79,1),(76,1)],[(81,1.5),(78,.5),(74,1),(78,1)],[(79,.5),(83,.5),(88,2),(86,1)],[(83,1.5),(79,.5),(74,.5),(79,.5),(81,1)],[(84,1.5),(83,.5),(81,.5),(79,.5),(76,1)],[(78,.5),(81,.5),(86,1.5),(84,.5),(81,1)],[(83,.5),(81,.5),(78,.5),(75,.5),(71,.5),(75,.5),(78,.5),(83,.5)],[(88,4)]]
scale=[i for i in range(40,105) if i%12 in (4,6,7,9,11,0,2)]
for i,r in enumerate(roots):
 t=i*4;minor=r in [40,45];tri=[r,r+(3 if minor else 4),r+7]
 if i in [0,2,4,6,8,12,16,18,20,22,23]:hit(t,49,120)
 if i==23:
  hit(t,36,127);hit(t,57);hit(t,38);grid=[(0,4,r)]
 else:
  for k in range(16):
   if i in [7,15,22] and k>=8:hit(t+k/4,[38,38,50,50,47,45,43,41][k-8],108+k);continue
   if k%2==0 or (i in [4,5,6,12,13,14,18,19,20,21] or k in [3,11] and i!=8):hit(t+k/4,36 if k%2==0 else 35,123 if k%2==0 else 99)
   if k in [4,12]:hit(t+k/4+.012,38,127);hit(t+k/4+.024,40,92)
   if k%2==0:hit(t+k/4,51 if i>=16 else (46 if k%4==0 else 42),89 if k%4==0 else 65)
  if 8<=i<16:
   grid=[(k/4,.19 if k%4 else .39,40 if k%8 else r) for k in [0,2,3,4,6,7,8,10,11,12,14,15]]
   if i%2:grid=grid[:-3]+[(3,.45,r+2),(3.5,.44,r)]
  elif i>=16:grid=[(0,1.43,r),(1.5,.38,r),(2,.87,r),(3,.39,r),(3.5,.2,r),(3.75,.21,r)]
  else:grid=[(0,.92,r),(1,.36,r),(1.5,.19,r),(1.75,.19,r),(2,.94,r),(3,.4,r),(3.5,.39,r)]
 for off,d,n in grid:
  for a in [0,7,12]:note(rh,t+off,d,n+a,124 if d>.4 else 103)
  note(bass,t+off,d,n-12,121)
 for n in tri:
  note(strings,t,3.98 if i<23 else 5.5,n+24,92)
  if i<8 or i>=16:note(choir,t,3.9,n+12,96)
  if i>=16 or i%2==0:note(brass,t,1.35,n+12,112)
 for k in range(0 if i==23 else 16):
  note(arp,t+k*.25,.205,tri[[0,1,2,1][k%4]]+24+(12 if k%8==4 else 0),96)
 if 8<=i<16:continue
 u=t
 for n,d in (mel[i] if i<8 else end[i-16]):
  note(lead,u,d*.985,n,119)
  if i>=4:
   h=scale[scale.index(n)-2] if n in scale else 71
   if r==35 and h%12==2:h+=1
   note(harm,u,d*.97,h,110)
  u+=d
from scipy.signal import fftconvolve,resample_poly,iirpeak,lfilter
rng=np.random.default_rng(2910)
def tm(d):return np.arange(round(d*R))/R
def place(x,y,t):
 i=max(0,round(t*R));l=min(len(y),N-i);x[i:i+l]+=y[:l]
def band(x,fr,q):return lfilter(*iirpeak(fr,q,fs=R),x,axis=0)
def room(x,d,low=160,hi=7300):
 t=tm(d);z=np.zeros_like(x)
 for k in range(2):
  h=filt(rng.normal(size=len(t))*np.exp(-6.3*t/d)*np.clip((t-.012)*65,0,1),[low,hi],'bandpass')
  h/=np.linalg.norm(h)
  z[:,k]=fftconvolve(x[:,k]*.71+x[:,1-k]*.29,h)[:N]
 return norm(z)
def string(n,d,muted,solo,det,slide=0):
 t=tm(d+.055);freq=440*2**((n+det-69)/12)
 vibr=np.maximum(0,np.minimum(1,(t-.105)*5))*.195*np.sin(2*np.pi*rng.uniform(5.1,6.2)*t) if solo else 0
 bend=slide*np.exp(-t/.029)+(.09 if solo else .19)*np.exp(-t/.03)+vibr
 if solo and d>.3:bend-=.72*np.clip((t-d+.04)/.085,0,1)**2
 phase=np.cumsum(2*np.pi*freq/R*2**(bend/12))
 pick=rng.uniform(.085,.19);pickup=.058*2**((n-40)%13/12)
 z=np.zeros_like(t)
 for h in range(1,min(34,int(10500/freq))+1):
  a=np.sin(h*np.pi*pick)*np.sin(h*np.pi*pickup)/h**1.29
  z+=a*np.sin(phase*h*(1+.000012*h*h))*np.exp(-t*((15 if muted else 1.28)+h*(1.8 if muted else .29)+.037*h*h))
 z/=np.max(np.abs(z))+.0001
 z+=.059*filt(rng.normal(size=len(t)),[1550,7500],'bandpass')*np.exp(-t*104)
 return z*np.clip(t/.001,0,1)*np.clip((d+.018-t)/.03,0,1)**2
def amp(x,j,solo=False):
 a=filt(x,105 if solo else 79,'high');a+=.69*band(a,870,1.2)
 a=resample_poly(a,2,1)
 a=np.tanh(a*(6.7 if solo else 5.2)+.11)-.10956
 a=np.tanh(2.05*a+.21*a*a)
 a=resample_poly(a,1,2)
 a=filt(a,83,'high');a=filt(filt(a,4800+j*320),6100)
 a+=.61*band(a,130,1.6)-.49*band(a,440,1.15)+.48*band(a,1540+j*250,2.8)+.52*band(a,2970-j*300,3)-.39*band(a,3850,5)
 return norm(a)
g=np.zeros((N,2))
for j in range(2):
 a=np.zeros(N)
 for pos,d,n,v in rh[::3]:
  muted=d<.43;at=pos*B+rng.uniform(-.006,.006)+j*.009
  for k,h in enumerate([0,7] if muted else [0,7,12]):
   z=string(n+h,d*B,muted,False,rng.normal(0,.032)+.027*(j-.5))
   place(a,z*[1,.77,.55][k]*rng.uniform(.7,.97),at+k*.0029)
 g[:,j]=amp(a,j)
x=.171*g+.021*room(g,.35)
for k,notes in enumerate([lead,harm]):
 a=np.zeros(N);prev=None
 for i,(pos,d,n,v) in enumerate(notes):
  slide=-1.85 if d>1 and (i%3==0 or n==88) else np.clip((prev-n)*.28,-1.55,1.35) if prev else -.65
  z=string(n,d*B,False,True,rng.normal(0,.023),slide)
  place(a,z*rng.uniform(.71,.99),pos*B+rng.uniform(-.004,.005)+k*.009);prev=n
 a=amp(a,k,True)
 z=a[:,None]*np.array([1,.8] if k==0 else [.52,1.12])
 z+=echo(z,B*.75,.218)+echo(z,B*1.5,.105)
 x+=(z+.146*room(z,1.6))*(.127 if k==0 else .086)
def human(notes,time,vel):
 return [(max(0,t+random.uniform(-time,time)),d,n,max(10,min(127,v+random.randint(-vel,vel)))) for t,d,n,v in notes]
b=stem(human(bass,.012,8),34)
x+=.129*norm(filt(b,1050))+.035*norm(filt(np.tanh(norm(b)*2),[280,2200],'bandpass'))
for ns,pr,gain in [(strings,48,.049),(choir,52,.046),(brass,61,.029),(arp,81,.019)]:
 z=norm(filt(stem(human(ns,.02,8),pr),[160,6700],'bandpass'))
 x+=gain*(z+.31*room(z,1.65))
for group,gain in [([35,36],.127),([38,40,41,43,45,47,50],.113),([42,46,49,51,57],.053)]:
 notes=human([a for a in dr if a[2] in group],.011,8)
 z=norm(stem(notes,0,9))
 if 35 in group:
  t=tm(.24)
  for at,d,n,v in notes:
   y=np.sin(2*np.pi*(54*t+1.09*(1-np.exp(-t/.014))))*np.exp(-18*t)*np.minimum(1,t*1000)
   place(z,2.5*y[:,None]*v/126,at*B)
  z=norm(z+.55*band(z,3660,1.5))
 elif 38 in group:
  z=norm(z+.6*band(z,207,1.55));z+=.32*room(z,.79)
 else:
  z=norm(filt(z,520,'high'));z+=.25*room(z,.63,700,10000)
 x+=gain*z
x=filt(x,36,'high')
x=.88*np.tanh(x*1.07);x[-R*2:]*=np.linspace(1,0,R*2)[:,None]
write('band.wav',R,(x*32767).astype('int16'))
subprocess.run(['ffmpeg','-y','-v','error','-i','band.wav','-af','volume=-3dB','-b:a','256k','-metadata','title=Break the Code (Band Mix)','Break_the_Code_Band.mp3'],check=True)

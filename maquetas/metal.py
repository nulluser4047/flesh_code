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
x=np.zeros((N,2))
for j in range(2):
 notes=[(max(0,t+random.uniform(-.006,.007)+j*.023),d,n,v-random.randint(0,7)) for t,d,n,v in rh]
 z=norm(stem(notes,[29,30][j]).mean(1))
 z=filt(np.tanh(1.85*filt(z,90,'high')), [92,5400],'bandpass')
 z+=.42*filt(z,[1050,3100],'bandpass')
 x[:,j]=norm(z)*.162
x+=norm(filt(stem(bass,34),1350))*.132
for ns,pr,g in [(strings,48,.061),(choir,52,.05),(brass,61,.055),(arp,81,.038),(lead,30,.124),(harm,29,.074)]:
 z=norm(filt(stem(ns,pr),[155,6700],'bandpass'))
 if ns is arp:z*=np.array([1,.65]);z+=echo(z,.75*B,.55)
 if ns is lead or ns is harm:
  z=norm(np.tanh(z*.95));z+=echo(z,.75*B,.25)+echo(z,1.5*B,.12)
  z*=np.array([1,.83] if ns is lead else [.66,1])
 x+=z*g
for group,g in [([35,36],.149),([38,40,41,43,45,47,50],.136),([42,46,49,51,57],.067)]:
 z=norm(stem([a for a in dr if a[2] in group],0,9))
 if 38 in group:z+=echo(z,.054,.2)+echo(z,.091,.13)
 x+=g*z
x+=echo(x,.025,.075)
x=.89*np.tanh(x*1.12);x[-R*2:]*=np.linspace(1,0,R*2)[:,None]
write('fc.wav',R,(x*32767).astype('int16'))
subprocess.run(['ffmpeg','-y','-v','error','-i','fc.wav','-b:a','224k','-metadata','title=Break the Code (Demo)','Break_the_Code.mp3'],check=True)

import numpy as np, subprocess
from scipy.signal import butter,sosfilt
from scipy.io.wavfile import write
from pathlib import Path
R=44100;pi=np.pi*2
def filt(x,f,k='low'):return sosfilt(butter(2,f,btype=k,fs=R,output='sos'),x,axis=0)
def time(d):return np.arange(round(d*R))/R
def sin(x):return np.sin(pi*x)
def saw(x):return 2*(x-np.floor(x+.5))
def env(t,a,r):return np.minimum(1,t/a)*np.minimum(1,(t[-1]-t)/r)
def mix(fast):
 rng=np.random.default_rng(83+fast);beat=60/(120 if fast else 102);N=round(96*beat*R)
 drums,bass,pads,lead,arp=[np.zeros((N,2)) for _ in range(5)]
 def add(buf,x,pos,v=1,p=0):
  i=round(pos*beat*R)%N
  if x.ndim==1:x=x[:,None]*np.sqrt([1-p,1+p])
  n=min(N-i,len(x));buf[i:i+n]+=v*x[:n]
  if n<len(x):buf[:len(x)-n]+=v*x[n:]
 def noise(t):return rng.normal(size=len(t))
 t=time(.51)
 kick=np.tanh(2.3*sin(49*t+2.55*(1-np.exp(-t*54))+.21*(1-np.exp(-t*600)))*np.exp(-10*t)+.19*noise(t)*np.exp(-230*t))*env(t,.0006,.065)
 t=time(.48)
 snap=filt(noise(t),[900,10200],'bandpass')
 sn=(sin(188*t+.65*(1-np.exp(-t*75)))+.39*sin(329*t))*np.exp(-22*t)+snap*(.56*np.exp(-17*t)+.17*sum(np.exp(-((t-j)/.006)**2) for j in [.012,.024,.035]))
 room=np.stack([filt(noise(t),[430,5800],'bandpass')*.37+sin(181*t+rng.random())*.052 for _ in range(2)],1)
 sn=np.tanh(sn[:,None]*1.8+room*(env(t,.034,.115)*np.exp(-2.8*t))[:,None])*env(t,.001,.055)[:,None]
 t=time(.32);hat=filt(noise(t),[7600,15800],'bandpass')*env(t,.0005,.06)
 def tom(at,n):
  t=time(.48);add(drums,np.tanh(1.6*sin(n*t+1.8*(1-np.exp(-t*26)))*np.exp(-9*t))*env(t,.002,.09),at,.29,(n-135)/120)
 def voice(n,at,d,kind,gain,pan=0,glide=0):
  f=440*2**((n-69)/12);t=time(d*beat);ph=f*t
  if kind=='b':
   # Octave sequencer with a short filter envelope and steady sub.
   z=.58*sin(ph)+.33*filt(saw(ph)+.5*saw(ph*2.003),480)+.49*filt(saw(ph*1.004)+saw(2*ph),1850)*np.exp(-16*t)
   add(bass,np.tanh(1.95*z)*env(t,.003,.034),at,gain);return
  if kind=='a':
   z=(.52*sin(ph+(.31*np.exp(-18*t))*sin(2*ph))+.42*filt(saw(ph),3000))*env(t,.002,.045)*np.exp(-9*t)
   add(arp,z,at,gain,pan);return
  if kind=='p':
   for side in [-1,1]:
    drift=rng.random();w=ph+.0025*f*sin(t*.27+drift)
    z=sum(saw(w*(1+side*b)+rng.random()) for b in [.001,.004,.007])*.38
    z=filt(z,1550)+.32*filt(z,4200)*np.exp(-4*t)
    add(pads,z*env(t,.065,.32),at,gain,side*.91)
   return
  # Portamento, delayed vibrato and a detuned brass octave.
  w=ph+f*(2**(glide/12)-1)*.037*(1-np.exp(-t/.037))+.00092*f*sin(5.28*t)*np.clip((t-.13)*3,0,1)
  for side in [-1,1]:
   z=.51*saw(w*(1+.0036*side))+.34*saw(w*.5+.03*side)+.24*sin(w)+.23*np.sign(sin(w+.055*sin(t*1.8)))
   z=filt(z,2450)+.26*filt(z,4800)*np.exp(-6*t)
   add(lead,z*env(t,.013,.105)*(.78+.22*np.exp(-5*t)),at,gain,side*.78)
 chords=[(38,[53,57,60,64]),(34,[53,57,62,65]),(29,[48,55,57,60]),(36,[52,55,60,62]),(31,[50,53,57,58]),(34,[53,57,60,62]),(36,[52,55,60,64]),(33,[52,55,61,64])]
 hook=[[(0,69,1.4),(1.5,72,.48),(2,76,.74),(2.75,77,1.25)],[(0,76,.48),(.5,74,2.1),(3,69,.5),(3.5,65,.45)],[(0,67,.72),(.75,69,1.8),(2.75,72,1.2)],[(0,67,2.2),(2.5,64,.49),(3,67,.46),(3.5,69,.46)],[(0,70,1.45),(1.5,74,.73),(2.25,77,1.68)],[(0,81,1.48),(1.5,77,.47),(2,76,.47),(2.5,74,1.43)],[(0,72,1.21),(1.25,67,.72),(2,64,1.46)],[(0,64,.45),(.5,67,.48),(1,69,.9),(2,73,1.49)]]
 if fast:
  chords=[(33,[52,55,60,64]),(29,[48,52,57,60]),(38,[53,57,60,64]),(31,[50,55,59,62]),(33,[52,57,60,67]),(36,[52,55,59,64]),(29,[48,52,57,60]),(40,[52,56,59,62])]
  hook=[[(0,76,.45),(.75,76,.45),(1.5,72,.7),(2.5,69,.48),(3,72,.95)],[(0,76,1.35),(1.5,77,.45),(2,76,.7),(2.75,72,1.12)],[(0,74,.47),(.75,74,.44),(1.5,69,.72),(2.5,65,.45),(3,69,.94)],[(0,71,1.35),(1.5,74,.45),(2,79,1.45)],[(0,81,.72),(.75,79,.45),(1.5,76,1.15),(3,72,.95)],[(0,79,1.48),(1.5,76,.48),(2,74,.7),(2.75,72,1.12)],[(0,69,.7),(.75,72,.47),(1.5,76,.7),(2.25,77,1.42)],[(0,76,1.43),(1.5,71,.44),(2,68,1.53)]]
 for bar in range(24):
  j=bar%8;at=bar*4;root,ch=chords[j];breakdown=8<=bar<12
  for n in ch:voice(n,at-.018,4.64,'p',.108)
  if bar in (0,8,16,20):
   t=time(2.7);add(drums,filt(noise(t),6500,'high')*np.exp(-2*t)*env(t,.005,.4),at,.073,.32)
  if not breakdown:
   for q in ([0,1,2,3] if j!=7 else [0,1,2,2.75]):add(drums,kick,at+q,.58)
   for q in [1,3]:add(drums,sn,at+q+.012,.36)
   for q in range(16):
    if q%2 and bar<16 and not fast:continue
    add(drums,hat*np.exp(-time(.32)*(12 if q%4==2 else 62)),at+q/4,.103 if q%4==2 else .052,(-.28 if q%2 else .24))
  elif j%2: add(drums,sn,at+3,.24)
  if bar in [7,11,15,23]:
   for k,h in enumerate([194,156,122,92]):tom(at+2.5+[0,.5,.75,1.25][k],h)
   t=time(beat*3);add(drums,filt(noise(t),[1000,8500],'bandpass')*(t/t[-1])**3*env(t,.1,.045),at+1,.13)
  for q in range(8):
   if breakdown and q%4:continue
   voice(root+[0,12,0,0,0,12,0,12][q],at+.5*q,1.85 if breakdown else .46,'b',.34 if q%2==0 else .27)
   if not breakdown and (fast or bar>=16) and q in (2,6):voice(root+12,at+.5*q+.25,.20,'b',.17)
  for q in range(16):
   if bar<4 and q%2:continue
   voice(ch[[0,1,2,3,1,2,3,2][q%8]]+12,at+q/4,.37,'a',.147 if 8<=bar<16 else .078,(-.61 if q%2 else .61))
  if bar<8 or bar>=16:
   for k,(off,n,d) in enumerate(hook[j]):
    voice(n,at+off,d+.08,'l',.184,glide=-2 if k==0 else -.35)
    if bar>=16 and d>1:voice(n-12,at+off,d,'l',.078)
  elif bar>=12:
   for off in [.5,1.5,2.75]:
    for n in ch:voice(n,at+off,.69,'p',.129)
 def echo(x,d,g):return np.roll(x[:,::-1],round(d*R),axis=0)*g
 for x in (lead,arp):
  x+=echo(x,.75*beat,.34)+echo(x,1.5*beat,.17)+echo(x,2.25*beat,.085)
 pads=filt(pads,145,'high');pads+=echo(pads,.021,.39)
 duck=(1-.62*np.exp(-((np.arange(N)/R)%beat)*12))[:,None]
 x=drums+duck*(pads+bass+arp)+lead
 x=np.tanh(x*1.48)*.89
 file='Midnight_Circuit' if fast else 'After_Dark'
 write('output/'+file+'.wav',R,(x*32767).astype('int16'))
 subprocess.run(['ffmpeg','-loglevel','error','-y','-i','output/'+file+'.wav','-b:a','192k','output/'+file+'.mp3'],check=True)
 print(file,N/R,np.mean(x*x)**.5)
mix(False);mix(True)

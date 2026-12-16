"""Original synthwave cues for FLESH//CODE, generated from hand-authored note patterns."""
import numpy as np
from scipy.signal import butter, sosfilt
from scipy.io.wavfile import write
from pathlib import Path
import subprocess
SR=44100
rng=np.random.default_rng(7614)
OUT=Path('output')
def hz(n): return 440*2**((n-69)/12)
def env(t, dur, attack=.008, release=.07):
    return np.minimum(1,t/attack)*np.clip((dur-t)/release,0,1)
def osc(t,f,kind='saw',harm=10):
    phase=2*np.pi*f*t
    if kind=='sine': return np.sin(phase)
    if kind=='pulse': return sum(np.sin(phase*k)/k for k in range(1,harm+1,2))*2/np.pi
    return sum((-1)**(k+1)*np.sin(k*phase)/k for k in range(1,harm+1))*2/np.pi
def lp(x,f): return sosfilt(butter(2,f,fs=SR,output='sos'),x)
def hp(x,f): return sosfilt(butter(2,f,fs=SR,btype='highpass',output='sos'),x)
def make(bpm,prog,melody,filename,energetic=False):
    beat=60/bpm; n=round(16*4*beat*SR); mix=np.zeros((n,2)); pad=np.zeros_like(mix); lead=np.zeros_like(mix); drums=np.zeros_like(mix)
    def add(buf,s,pos,gain=1,pan=0):
        pos=round(pos*beat*SR); s=np.asarray(s)*gain
        idx=(np.arange(len(s))+pos)%n
        np.add.at(buf[:,0],idx,s*np.sqrt((1-pan)/2)); np.add.at(buf[:,1],idx,s*np.sqrt((1+pan)/2))
    def synth(note,start,beats,gain,kind='bass',pan=0):
        duration=beats*beat; t=np.arange(round(duration*SR))/SR; f=hz(note)
        if kind=='bass':
            z=.62*osc(t,f,harm=12)+.27*osc(t,f*1.006,harm=9)+.18*np.sin(2*np.pi*f*.5*t)
            z=lp(z,1000 if energetic else 820)*env(t,duration,.009,.055)*(.68+.32*np.exp(-t*9))
            add(mix,z,start,gain,pan)
        elif kind=='arp':
            z=(.6*osc(t,f,'pulse',7)+.35*osc(t,f*1.003,harm=7))*env(t,duration,.006,.07)*np.exp(-t*5)
            z=lp(z,4200)
            add(lead,z,start,gain,pan)
        elif kind=='pad':
            a=env(t,duration,.23,.32)
            z=(osc(t,f*.996,harm=8)+osc(t,f*1.004,harm=8)+.18*np.sin(2*np.pi*f*t))*.42
            z=lp(z,1800)*a*(.9+.1*np.sin(t*3.1))
            add(pad,z,start,gain,pan)
        else:
            phase=2*np.pi*f*t+.14*np.sin(2*np.pi*5.6*t)*(1-np.exp(-t*6))
            z=.48*np.sin(phase)+.25*np.sin(2*phase)+.15*osc(t,f*1.003,harm=7)+.17*osc(t,f*.997,'pulse',7)
            z=lp(z,3400)*env(t,duration,.022,.12)*(.82+.18*np.exp(-t*3))
            add(lead,z,start,gain,pan)
    def drum(kind,start,vel=1,pan=0):
        if kind=='kick':
            t=np.arange(int(.38*SR))/SR; p=2*np.pi*(47*t+103*.022*(1-np.exp(-t/.022)))
            z=np.sin(p)*np.exp(-t*13)+.11*hp(rng.normal(size=len(t)),2500)*np.exp(-t*115)
            z=np.tanh(z*1.5)*env(t,.38,.001,.04); gain=.44
        elif kind=='snare':
            t=np.arange(int(.36*SR))/SR; noise=hp(rng.normal(size=len(t)),1350)
            z=(noise*.46*np.exp(-t*11)+.7*np.sin(2*np.pi*178*t)*np.exp(-t*24)+.24*np.sin(2*np.pi*239*t)*np.exp(-t*29))
            z*=env(t,.36,.001,.06);gain=.24
        elif kind=='clap':
            t=np.arange(int(.18*SR))/SR; z=hp(rng.normal(size=len(t)),1900)
            z*=np.exp(-t*26)*(1+.7*np.sin(2*np.pi*55*t))*.55*env(t,.18,.001,.025);gain=.12
        else:
            d=.23 if kind=='open' else .072
            t=np.arange(int(d*SR))/SR; z=hp(rng.normal(size=len(t)),6500)*np.exp(-t*(15 if kind=='open' else 48))*env(t,d,.001,.018);gain=.10
        add(drums,z,start,gain*vel,pan)
    for bar in range(16):
        root,ch=prog[bar%len(prog)]; pos=bar*4
        for j,note in enumerate(ch): synth(note,pos,4.3,.117,'pad',(-.8,-.25,.35,.78)[j%4])
        # syncopated bass, analogue 8ths and octave lift
        for j in range(8):
            note=root+(12 if j in (3,7) else 0)
            synth(note,pos+j*.5,.40,.27 if j%2==0 else .21,'bass')
        if bar%4==3: synth(root+7,pos+3.75,.20,.18,'bass')
        for j,offset in enumerate((0,2,1,3,2,1,3,1)):
            note=ch[offset%len(ch)]+(12 if j%4==3 else 0)
            synth(note,pos+j*.5,.34,.085 if not energetic else .105,'arp',-.42 if j%2==0 else .42)
        for q in (0,2) if not energetic else (0,1,2,3): drum('kick',pos+q)
        if not energetic and bar%2==1: drum('kick',pos+2.75,.7)
        for q in (1,3): drum('snare',pos+q);drum('clap',pos+q+.018,.8,.35)
        for j in range(8): drum('hat',pos+j*.5,.86 if j%2 else .5,(-.3 if j%2 else .25))
        drum('open',pos+3.5,.53,.42)
        if bar in (7,15):
            for off in [3.25,3.5,3.75]: drum('snare',pos+off,.47)
        if bar>=4 or energetic:
            for off,note,dur in melody[bar%len(melody)]:
                synth(note,pos+off,dur,.135 if not energetic else .119,'lead',-.08)
    # Stereo tape-style echoes and short gated drum room, wrapped to make loop seamless.
    def delay(x,sec,amount,swap=False):
        return np.roll(x[:,::-1] if swap else x,round(sec*SR),axis=0)*amount
    duck=1-.16*np.exp(-((np.arange(n)/SR)%beat)*14)
    mix+=pad*duck[:,None]+delay(pad,.033,.16,True)+delay(pad,.095,.09,True)
    mix+=lead+delay(lead,beat*.75,.24,True)+delay(lead,beat*1.5,.12)+delay(lead,.047,.08,True)
    mix+=drums+delay(drums,.043,.055,True)+delay(drums,.081,.045,True)+delay(drums,.137,.035,True)
    mix=np.tanh(mix*1.22); mix-=mix.mean(axis=0)
    mix*=.88/max(np.max(np.abs(mix)),1e-5)
    # short loop seam blend, silence-free continuous playback
    ramp=np.linspace(0,1,180)[:,None]
    mix[:180]=mix[-180:]*(1-ramp)+mix[:180]*ramp
    wav=Path('output')/(filename+'.wav');mp3=OUT/(filename+'.mp3')
    write(wav,SR,(mix*32767).astype(np.int16))
    subprocess.run(['ffmpeg','-y','-loglevel','error','-i',str(wav),'-c:a','libmp3lame','-b:a','160k',str(mp3)],check=True)
    wav.unlink()
    print(filename,round(n/SR,2),'seconds',mp3.stat().st_size,'bytes')
# F# minor: restrained opening, memorable descending motif.
title=[(42,[54,57,61,64]),(38,[50,57,61,66]),(45,[52,57,61,64]),(40,[52,56,59,66]),(42,[54,57,61,64]),(38,[50,57,61,66]),(47,[54,59,62,66]),(37,[53,56,61,64])]
tm=[[(0,73,1.25),(1.5,69,.45),(2,68,.8),(3,66,.85)],[(.5,69,.85),(1.5,73,1),(3,74,.75)],[(0,76,1.4),(1.75,73,.6),(2.5,69,1.15)],[(0,71,.7),(1,68,.7),(2,66,1.5)],[(0,73,.8),(1,76,.65),(2,78,1.6)],[(0,76,.7),(1,74,.7),(2,73,1.65)],[(0,74,1),(1.5,71,.75),(2.5,66,1)],[(0,68,1.1),(1.5,65,.65),(2.5,68,1.1)]]
make(96,title,tm,'01_System_Awakening',False)
# A minor: brighter and more rhythmically driven for character select.
select=[(45,[57,60,64,67]),(41,[53,57,60,64]),(48,[55,60,64,67]),(43,[55,59,62,67]),(45,[57,60,64,67]),(41,[53,57,60,64]),(50,[57,62,65,69]),(40,[56,59,64,68])]
sm=[[(0,76,.45),(.75,72,.55),(1.5,74,.45),(2,76,.65),(3,79,.7)],[(0,77,.75),(1,76,.4),(1.5,72,.7),(3,69,.7)],[(0,76,.8),(1,79,.45),(1.75,81,.65),(3,79,.55)],[(0,74,.5),(.75,71,.65),(2,74,.8),(3,76,.65)],[(0,81,1),(1.5,79,.45),(2,76,.75),(3,72,.5)],[(0,77,.75),(1,76,.65),(2,72,.65),(3,69,.65)],[(0,74,.8),(1.25,77,.55),(2,81,1.4)],[(0,80,.65),(1,76,.6),(2,71,.5),(3,68,.75)]]
make(116,select,sm,'02_Choose_Your_Protocol',True)

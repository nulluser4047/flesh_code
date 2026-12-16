from pathlib import Path
exec(Path('prelude.py').read_text().split('def echo')[0])
N=3*R
g=stem([(.042*i,5,n,122) for i,n in enumerate([40,47,52,59,64,76])],30)
x=np.tanh(norm(g)*2.1)+.41*norm(stem([(0,.3,36,125),(0,.7,49,115),(.6,.3,41,111)],0,9))
x*=np.linspace(1,0,N)[:,None]**1.6
write('arena/chord.wav',R,(x*30000/np.max(abs(x))).astype('int16'))
subprocess.run(['ffmpeg','-y','-loglevel','error','-i','arena/chord.wav','arena/chord.mp3'],check=True)
Path('arena/chord.wav').unlink()

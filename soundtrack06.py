import re,base64,json
from pathlib import Path
p=Path('output')
s=(p/'FLESH_CODE_Inicio_v05.html').read_text()
music={k:'data:audio/mpeg;base64,'+base64.b64encode((p/(n+'.mp3')).read_bytes()).decode() for k,n in [('title','After_Dark'),('select','Midnight_Circuit')]}
s=re.sub('const musicSources=.*?;\n','const musicSources='+json.dumps(music)+';\n',s)
s=s.replace('System Awakening','After Dark').replace('UI BUILD 0.5','UI BUILD 0.6').replace('Prototype 05','Prototype 06').replace('TRACK_VOLUME=.48','TRACK_VOLUME=.38')
assert s.count('data:audio/mpeg')==2 and 'After Dark' in s
(p/'FLESH_CODE_Inicio_v06.html').write_text(s)

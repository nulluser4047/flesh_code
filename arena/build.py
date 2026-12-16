from pathlib import Path
import json,base64
p=Path('arena')
s=Path('output/FLESH_CODE_Inicio_v081.html').read_text()
s=s.replace('0.8.1','0.16').replace('DEMO // SIN COMBATE','ANDÉN // 03').replace('DEMO // NO COMBAT','PLATFORM // 03')
s=s.replace('Médica','Veterinaria del puerto').replace('Conocimiento médico y tecnología al servicio de la supervivencia.','Ayuda a Bruno a rescatar a los animales del puerto.').replace("'Medic','Medical knowledge and technology in the service of survival.'","'Port veterinarian','Helps Bruno rescue animals at the port.'")
s=s.replace('locked=!locked;choose(index,false);beep(locked?\'confirm\':\'back\');if(locked)flash()', 'duel.start(first??index,first===null?null:index)')
assert 'duel.start' in s
s=s.replace('const wanted=screen;', "if(screen==='vs')return;const wanted=screen;").replace('select:.32','select:.32,battle:.32')
s=s.replace('<body>','<body><style>'+ (p/'style.css').read_text()+'</style>'+ (p/'shell.html').read_text())
def embed(f,m='audio/mpeg'):return 'data:'+m+';base64,'+base64.b64encode(f.read_bytes()).decode()
poses={f.stem:embed(f,'image/webp') for f in Path('arte/sprites16').glob('*.webp') if f.stem!='retrato'}
js="const atlas16="+Path('arte/sprites16/atlas.json').read_text().strip()+";const frames15="+json.dumps(poses)+";const riff15=new Audio('"+embed(p/'chord.mp3')+"');music.battle=new Audio('"+embed(Path('maquetas/Break_the_Code_Band.mp3'))+"');music.battle.loop=true;music.battle.volume=0;\n"
js+='const duel=(()=>{\n'+ '\n'.join((p/(f+'.js')).read_text() for f in ['stage','logic','render','animation','ui'])+'\n})();'
Path('output/FLESH_CODE_v016.html').write_text(s.replace('</script></body>',js+'</script></body>'))
# The GitHub copy loads the same WebP files from the repository.
links={k:'../arte/sprites16/'+k+'.webp' for k in poses}
Path('output/FLESH_CODE_v016_repo.html').write_text(s.replace('</script></body>',js.replace(json.dumps(poses),json.dumps(links))+'</script></body>'))

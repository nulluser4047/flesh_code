from pathlib import Path
import base64, json
p=Path('versiones/FLESH_CODE_Inicio_v03.html')
s=p.read_text()
tracks={name:'data:audio/mpeg;base64,'+base64.b64encode((Path('output')/file).read_bytes()).decode() for name,file in [('title','01_System_Awakening.mp3'),('select','02_Choose_Your_Protocol.mp3')]}
# Preserve visual assets and navigation, replacing only audio functions and adding a small activation hint.
start=s.index("let lang='es',index=0,screen='title',locked=false,sound=false,ac=null;")
end=s.index("$('titleNara').src=",start)
audio="""let lang='es',index=0,screen='title',locked=false,sound=true,ac=null;
const musicSources=__TRACKS__;
const music={};for(const k of Object.keys(musicSources)){const a=new Audio(musicSources[k]);a.loop=true;a.preload='auto';a.volume=0;music[k]=a}
let playing=null, audioReady=false, fadeId=0, playRequest=0;
const TRACK_VOLUME=.48;
function audioUI(){
 const on=sound&&audioReady;
 document.querySelectorAll('.sound').forEach(b=>{
 b.textContent=!sound?'♪ OFF':on?'♪ ON':lang==='es'?'♪ ACTIVAR':'♪ ENABLE';
 b.setAttribute('aria-pressed',String(on));b.setAttribute('aria-label',lang==='es'?'Activar o silenciar música y efectos':'Enable or mute music and effects');
 });
 const hint=$('audioHint');
 if(hint)hint.textContent=!sound?(lang==='es'?'Sonido desactivado':'Sound muted'):on?(lang==='es'?'♫ System Awakening':'♫ System Awakening'):(lang==='es'?'Activa el sonido para escuchar el tema de inicio.':'Enable sound to hear the title theme.');
}
function fadeTo(active){
 const id=++fadeId;const begin=performance.now();const starts=Object.fromEntries(Object.entries(music).map(([k,a])=>[k,a.volume]));
 function frame(now){if(id!==fadeId)return;const t=Math.min(1,(now-begin)/320);for(const [k,a] of Object.entries(music)){const end=k===active&&sound?TRACK_VOLUME:0;a.volume=Math.max(0,Math.min(1,starts[k]+(end-starts[k])*t))}
 if(t<1)requestAnimationFrame(frame);else for(const [k,a] of Object.entries(music)){if(k!==active||!sound){a.pause();a.currentTime=0}}
 } requestAnimationFrame(frame)
}
function beginMusic(){
 if(!sound)return;
 const wanted=screen==='title'?'title':'select';const a=music[wanted];
 if(playing===wanted&&!a.paused){audioReady=true;audioUI();return}
 const request=++playRequest;
 if(playing!==wanted){a.currentTime=0;a.volume=0}
 try{a.play().then(()=>{if(request!==playRequest){if(screen!==wanted||!sound)a.pause();return}if(!sound){a.pause();return}playing=wanted;audioReady=true;audioUI();fadeTo(wanted)}).catch(()=>{if(request===playRequest){audioReady=false;audioUI()}})}catch(e){audioReady=false;audioUI()}
}
function enableAudio(){
 if(!sound)return;
 try{ac??=new (window.AudioContext||window.webkitAudioContext)();if(ac.state==='suspended')ac.resume().catch(()=>{})}catch(e){}
 beginMusic()
}
function toggleAudio(){
 if(sound&&audioReady){sound=false;audioReady=false;++playRequest;fadeTo(null);playing=null;audioUI()}
 else{sound=true;audioUI();enableAudio();beep('toggle')}
}
function toneAt(t,f0,f1,dur,amp,type='triangle'){
 const o=ac.createOscillator(),g=ac.createGain();o.type=type;o.frequency.setValueAtTime(f0,t);o.frequency.exponentialRampToValueAtTime(f1,t+dur);
 g.gain.setValueAtTime(.001,t);g.gain.linearRampToValueAtTime(amp,t+.008);g.gain.exponentialRampToValueAtTime(.001,t+dur);
 o.connect(g).connect(ac.destination);o.start(t);o.stop(t+dur+.01)
}
function beep(kind='navigate'){
 if(!sound)return;
 try{ac??=new (window.AudioContext||window.webkitAudioContext)();if(ac.state==='suspended')ac.resume().catch(()=>{});const t=ac.currentTime+.015;
 if(kind==='start'){[220,329.63,440,659.25].forEach((f,i)=>toneAt(t+i*.055,f,f*1.018,.19,.085,'triangle'));toneAt(t,115,61,.22,.10,'sine')}
 else if(kind==='confirm'){[440,554.37,659.25].forEach((f,i)=>toneAt(t+i*.048,f,f,.19,.075,'triangle'));toneAt(t+.11,880,660,.12,.039,'square')}
 else if(kind==='back'){toneAt(t,550,250,.115,.07,'triangle');toneAt(t+.045,280,140,.13,.06,'sine')}
 else if(kind==='toggle'){toneAt(t,440,620,.12,.07,'triangle')}
 else {toneAt(t,480,700,.058,.065,'square');toneAt(t+.033,760,570,.09,.045,'triangle')}
 }catch(e){}
}
window.addEventListener('pointerdown',e=>{if(sound&&!e.target.closest('.sound'))enableAudio()},{capture:true,passive:true});
window.addEventListener('keydown',e=>{if(sound&&!e.target.closest?.('.sound'))enableAudio()},{capture:true});
""".replace('__TRACKS__',json.dumps(tracks,separators=(',',':')))
s=s[:start]+audio+s[end:]
s=s.replace("choose(i);beep()","choose(i);beep('navigate')")
s=s.replace("flash();beep(660)","flash();beep('start');beginMusic()")
s=s.replace("flash();beep(300)","flash();beep('back');beginMusic()")
s=s.replace("beep(locked?850:320)","beep(locked?'confirm':'back')")
s=s.replace("beep(300)","beep('back')")
a=s.index("document.querySelectorAll('.sound').forEach(b=>b.onclick=")
b=s.index("window.addEventListener('keydown',e=>",a)
s=s[:a]+"""document.querySelectorAll('.sound').forEach(b=>b.onclick=toggleAudio);
"""+s[b:]
s=s.replace("renderText();beep()","renderText();audioUI();beep('navigate')")
s=s.replace("choose(0,false);","choose(0,false);audioUI();beginMusic();")
s=s.replace("♪ OFF</button>","♪ ACTIVAR</button>")
s=s.replace('<div class="hint" data-t="startHint">O toca para comenzar</div>','<div class="hint" data-t="startHint">O toca para comenzar</div><div class="hint" id="audioHint" role="status"></div>')
s=s.replace("UI BUILD 0.3","UI BUILD 0.4").replace("Prototype 03","Prototype 04")
s=s.replace('PROTOTIPO DE INTERFAZ / 001','PROTOTIPO DE INTERFAZ / 001') # retained screen copy
out=Path('output')/'FLESH_CODE_Inicio_v04.html';out.write_text(s)
print(out, out.stat().st_size)

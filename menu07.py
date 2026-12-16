import base64,json,re
from pathlib import Path
p=Path('output')
s=(p/'FLESH_CODE_Inicio_v06.html').read_text()
tracks={k:'data:audio/mpeg;base64,'+base64.b64encode(Path(n).read_bytes()).decode() for k,n in [('title','maquetas/Break_the_Code_Band.mp3'),('menu','output/Signal_Path.mp3'),('select','output/Neon_Silence.mp3')]}
s=re.sub('const musicSources=.*?;\n','const musicSources='+json.dumps(tracks)+';\n',s)
s=s.replace('After Dark','Break the Code').replace('UI BUILD 0.6','UI BUILD 0.7').replace('Prototype 06','Prototype 07').replace("const wanted=screen==='title'?'title':'select'","const wanted=screen").replace('active==="select"','active==="menu"').replace('TRACK_VOLUME:0','({title:.35,menu:.45,select:.41})[k]:0')
s=s.replace('if(playing===wanted&&!a.paused){audioReady=true;audioUI();return}',"if(playing===wanted&&!a.paused){++playRequest;audioReady=true;audioUI();if(a.volume===0)fadeTo(wanted);return}").replace('if(sound&&!e.target.closest(\'.sound,#start\'))enableAudio()', "if(sound&&!audioReady&&!e.target.closest('button'))enableAudio()")
s=s.replace('</style>','''#menuScreen{--ink:#ff3969;background:radial-gradient(ellipse at 76% 48%,color-mix(in srgb,var(--ink) 27%,#070a15),transparent 62%)}
.modes{flex:1;position:relative;display:flex;align-items:center;overflow:hidden;padding:4vh 8vw}
.modecopy{position:relative;width:min(46vw,600px);z-index:2}
.modecopy h1{font:italic 1000 clamp(32px,4.4vw,80px)/1 Arial;letter-spacing:-.062em;margin:0 0 4vh;text-transform:uppercase}
#choices{display:grid;gap:clamp(6px,1.4vh,18px)}
.pick{position:relative;text-align:left;font:italic 900 clamp(20px,2.25vw,42px)/1 Arial;letter-spacing:-.035em;text-transform:uppercase;background:linear-gradient(100deg,#1d273e,#101627cc);border:0;border-left:5px solid #61718f;padding:clamp(13px,2.45vh,32px) 6%;transform:skewX(-9deg);transition:.16s}
.pick[aria-pressed=true]{background:linear-gradient(102deg,var(--ink),color-mix(in srgb,var(--ink) 62%,#131123));border-color:white;transform:skewX(-9deg) translateX(3%);box-shadow:0 0 36px #0006}
.pick[aria-pressed=true]:after{content:"";position:absolute;right:5%;top:29%;width:4px;height:42%;background:white;box-shadow:9px 0 white;transform:skew(-12deg)}
#modeImage{position:absolute;right:0;top:0;width:53%;height:100%;object-fit:cover;object-position:50% 33%;mask-image:linear-gradient(105deg,transparent 12%,black 48%);opacity:.91}
#modeInfo{min-height:2.6em;color:#dae5f8;font-size:clamp(15px,1.2vw,20px);margin:3vh 0 1.2vh;line-height:1.35}
#modeBack{padding:10px 18px}#modeLabel{color:var(--cyan);font:bold 14px monospace;text-transform:uppercase;margin-bottom:8px}
#menuScreen .footer{gap:10px;flex-wrap:wrap}
@media(max-width:760px) and (orientation:portrait){.modes{align-items:end;padding:23vh 7vw 3vh}.modecopy{width:100%}#modeImage{width:100%;height:56%;mask-image:linear-gradient(black 18%,transparent 96%);object-position:50% 26%}.modecopy h1{text-shadow:1px 3px 12px black;margin-bottom:2vh}.pick{padding:15px}.topbar{padding-inline:12px}.topbar .mini{padding:8px}.topbar .tag[data-t=mode]{display:none}}
@media(max-height:540px){.modes{padding:10px 6vw}.modecopy h1{font-size:26px;margin-bottom:10px}.pick{padding:8px 15px;font-size:18px}#modeInfo{font-size:13px;min-height:1em;margin:8px 0}#modeBack{padding:5px 11px}}
</style>''')
header=s.split('id="selectScreen"')[1].split('<header')[1].split('</header>')[0]
header=re.sub('<span class="tag" data-t="mode">.*?</span>','',header)
s=s.replace('</main>', '''<section id="menuScreen" class="screen"><div class="gridbg"></div><header'''+header+'''</header><div class="modes"><img alt="" id="modeImage"><div class="modecopy"><h1 id="modeHeading"></h1><div id="choices"></div><p id="modeInfo" aria-live="polite"></p><button class="secondary" id="modeBack" data-t="back"></button></div></div><footer class="footer"><span class="desktopkeys" id="modeKeys"></span><span class="led" data-t="demo"></span></footer></section></main>''').replace('<div class="sectionhead">','<div class="sectionhead"><div><div id="modeLabel"></div>').replace('</h1><span class="counter"','</h1></div><span class="counter"')
a=s.index('function show(s)');b=s.index('function renderText()',a)
s=s[:a]+"""let mode=0,first=null;
const modes=[
 [0,'Historia','Story','Elige al protagonista de tu historia.','Choose the protagonist of your story.'],
 [5,'Combate local','Local versus','Dos jugadores en el mismo dispositivo.','Two players on one device.'],
 [1,'Contra CPU','Versus CPU','Elige quién se enfrentará a la máquina.','Pick your fighter to face the computer.'],
 [3,'Entrenamiento','Training','Elige con quién practicar movimientos y combos.','Pick a fighter to practice moves and combos.']];
const es=()=>lang==='es';
function drawMenu(){
 const a=modes[mode],c=chars[a[0]];
 $('modeHeading').textContent=es()?'Modo de juego':'Game mode';
 $('modeKeys').textContent=es()?'↑ ↓  Elegir    ·    ENTER  Aceptar    ·    ESC  Atrás':'↑ ↓  Choose    ·    ENTER  Accept    ·    ESC  Back';
 $('modeInfo').textContent=a[es()?3:4];
 $('menuScreen').style.setProperty('--ink',['#e41f53','#a041ce','#0085a9','#b84f18'][mode]);
 const img=$('modeImage');if(img.dataset.mode!==String(mode)){img.src=assets[a[0]].portrait;img.dataset.mode=mode;if(!matchMedia('(prefers-reduced-motion: reduce)').matches)img.animate?.([{opacity:.28,transform:'translateX(3%)'},{opacity:.91,transform:'none'}],{duration:240})}
 Array.from($('choices').children).forEach((b,i)=>{b.textContent=modes[i][es()?1:2];b.setAttribute('aria-pressed',i===mode?'true':'false')});
}
function highlight(i){i=(i+4)%4;if(mode!==i){mode=i;drawMenu();beep()}}
modes.forEach((a,i)=>{let b=document.createElement('button');b.className='pick';b.onpointerenter=e=>{if(e.pointerType==='mouse'&&screen==='menu'&&e.movementX+Math.abs(e.movementY)!==0)highlight(i)};b.onclick=()=>{mode=i;show('select')};$('choices').append(b)});
function show(s){
 const prev=screen;screen=s;locked=false;first=null;
 for(const k of ['title','menu','select'])$(k+'Screen').classList.toggle('active',k===s);
 document.activeElement?.blur?.();
 if(s==='select')choose(index);else renderText();
 flash();const start=prev==='title';stingUntil=performance.now()+(start?570:0);beep(start?'start':s==='select'?'confirm':'back');beginMusic();window.scrollTo(0,0)
}
"""+s[b:]
s=s.replace("$('desc').textContent=chars[index][lang][1]}", """$('desc').textContent=chars[index][lang][1];drawMenu();
 const two=mode===1,second=first!==null;
 $('modeLabel').textContent=modes[mode][es()?1:2]+(second?' · '+(es()?'J1':'P1')+' '+chars[first].name:'');
 document.querySelector('.stagehead b').textContent=(es()?'JUGADOR ':'PLAYER ')+(second?'02':'01');
 document.querySelector('[data-t=mode]').textContent=two?(es()?'2 JUGADORES':'2 PLAYERS'):dict[lang].mode;
 if(two&&!locked)$('confirm').textContent=(es()?'ELEGIR J':'PICK P')+(second?'2':'1');
 if(two&&locked)$('confirmnote').textContent=chars[first].name+' VS '+chars[index].name+(es()?' · FIN DE LA DEMO':' · END OF DEMO');
}""")
a=s.index('function confirm()');b=s.index("$('confirm').onclick",a)
s=s[:a]+"""function confirm(){if(screen!=='select')return;
 if(mode===1&&first===null){first=index;choose(index+1);beep('confirm');flash();return}
 locked=!locked;choose(index,false);beep(locked?'confirm':'back');if(locked)flash()}
function back(){if(locked){locked=false;choose(index,false);beep('back')}else if(first!==null){let old=first;first=null;choose(old);beep('back')}else show('menu')}
$('start').onclick=()=>show('menu');$('modeBack').onclick=()=>show('title');"""+s[b:]
s=s.replace("screen==='title'?show('select'):confirm();return}if(screen!=='select')return;", """screen==='title'?show('menu'):screen==='menu'?show('select'):confirm();return}
if(screen==='menu'){const dir={ArrowUp:-1,ArrowLeft:-1,ArrowDown:1,ArrowRight:1,w:-1,s:1}[e.key];if(dir){e.preventDefault();highlight(mode+dir)}if(e.key==='Escape'){e.preventDefault();show('title')}return}if(screen!=='select')return;""")
s=s.replace("if(e.target.closest('button')", "if(e.target.matches('.pick:focus-visible,.mini:focus-visible,#modeBack:focus-visible,#back:focus-visible,.fighter:focus-visible')&&e.target.matches(':focus')){e.preventDefault();e.target.click();return}if(e.target.closest('button')")
s=s.replace("if(dir){e.preventDefault();highlight", "if(dir){document.activeElement?.blur?.();e.preventDefault();highlight").replace("if(e.key in offsets){e.preventDefault();","if(e.key in offsets){document.activeElement?.blur?.();e.preventDefault();")
s=s.replace('b.onclick=toggleAudio','b.onclick=()=>{toggleAudio();b.blur()}').replace("b.onclick=()=>{lang=","b.onclick=()=>{b.blur();lang=")
(p/'FLESH_CODE_Inicio_v07.html').write_text(s)

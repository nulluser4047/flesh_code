const root15=$('arena15'),sheet=$('sheet15'),skip=$('skip15');
let lines15=[],action15=null;
function dialogue(a,b){
 const own=[
 ['Tengo un tren que alcanzar.','I have a train to catch.'],
 ['Por favor, permanezca inmóvil.','Please remain still.'],
 ['Sé cuánto tiempo te queda.','I know how much time you have left.'],
 ['[Las garras raspan el metal.]','[Claws scrape across metal.]'],
 ['Hoy vuelven todos a casa.','Everyone goes home today.'],
 ['Conozco el punto débil de ese sistema.','I know the weak spot in that system.']
 ];
 const duos={
 '02':[['Mis piernas son tuyas. Los pasos son míos.','You made my legs. I choose where I go.'],['¿Y si cierro todas las salidas?','What if I seal every exit?']],
 '25':[['Te regalé dos siglos, Bruno.','I gave you two centuries, Bruno.'],['Y todavía me acuerdo de quién eras.','And I still remember who you were.']],
 '34':[['[Cobre le muestra las correas rotas.]','[Cobre shows her the torn straps.]'],['Tranquilo. Soy yo. Mira mis manos.','Easy. It’s me. Look at my hands.']],
 '01':[['Abre la reja. Ya viene mi tren.','Open the gate. My train is coming.'],['Sus piernas no figuran en el registro.','Your legs are not on file.']],
 '05':[['¿También vas a detenerme?','Are you going to stop me too?'],['Voy a ver si puedes pasar sin mi ayuda.','Let’s see if you can get past me.']],
 '23':[['Todavía llevas mi placa.','You still wear my tag.'],['[El metal se dobla entre sus garras.]','[Metal bends between his claws.]']],
 '24':[['¿Cuántos salvaste en el puerto?','How many did you save at the port?'],['Los suficientes para saber lo que hiciste.','Enough to know what you did.']],
 '12':[['Orden contradictoria. ¿A quién obedezco?','Conflicting orders. Who do I obey?'],['Reconoce mi voz.','Recognize my voice.']]
 };
 return (duos[''+a+b]||duos[''+b+a]?.slice().reverse()||[own[a],own[b]]).map(s=>s[es()?0:1])
}
function fx(f,d,noise=false){
 if(!sound||!ac)return;
 let t=ac.currentTime,v=ac.createGain(),o=ac.createOscillator();o.type='triangle';o.frequency.setValueAtTime(f*2,t);o.frequency.exponentialRampToValueAtTime(38,t+d);o.connect(v);v.gain.setValueAtTime(.29,t);v.gain.exponentialRampToValueAtTime(.0001,t+d);v.connect(ac.destination);o.start(t);o.stop(t+d);
 if(noise){let n=ac.createBufferSource(),b=ac.createBuffer(1,Math.ceil(ac.sampleRate*d),ac.sampleRate);let arr=b.getChannelData(0);for(let i=0;i<arr.length;i++)arr[i]=Math.random()-.5;n.buffer=b;n.connect(v);n.start()}
}
function hints(){
 const one=tr('J1  A D mover · W ×2 doble salto · S agachar · J K puños · U I patadas · L guardia · O especial','P1  A D move · W ×2 double jump · S crouch · J K punch · U I kick · L guard · O special');
 const two=tr('J2  ← → mover · ↑ ×2 doble salto · ↓ agachar · 1 2 puños · 4 5 patadas · 3 guardia · 6 especial','P2  ← → move · ↑ ×2 double jump · ↓ crouch · 1 2 punch · 4 5 kick · 3 guard · 6 special');
 return one+(mode===1?'\n'+two:'')
}
function updateSound(){ $('mute15').textContent=sound?'♪ ON':'♪ OFF' }

// Nara — Ghost in the System. Narrative scenes are advanced explicitly.
const naraStory=()=>mode===0&&team[0]?.id===0;
const scriptNara=[
[
['Narrador','Capítulo I — Último tren. La lluvia llevaba tres días cayendo. En su apartamento, Nara despertó con un dolor que no pertenecía a ninguna parte de su cuerpo.','Chapter I — Last train. Rain had fallen for three days. In her apartment, Nara woke with a pain that belonged to no part of her body.'],
['Nara','No solicité ninguna actualización.','I never requested an update.'],
['???','Nara. No permitas que reinicien tus implantes. Andén 03. Último tren.','Nara. Do not let them reset your implants. Platform 03. Last train.'],
['Nara','Genial. Ahora también escucho voces.','Great. Now I hear voices too.'],
['Narrador','Veinte minutos después, en el andén.','Twenty minutes later, on the platform.'],
['LAR-3','Ciudadana, sus implantes presentan una firma no autorizada. Permanezca inmóvil.','Citizen, your implants carry an unauthorized signature. Remain still.'],
['Nara','Tengo un tren que alcanzar.','I have a train to catch.'],
['LAR-3','Protocolo de inmovilización activado.','Immobilization protocol activated.'],
['Nara','Claro. Tenía que ser por las malas.','Of course. The hard way.']
],[
['Narrador','Capítulo II — Carne y metal. Nara encuentra un mercado clandestino bajo la estación.','Chapter II — Flesh and metal. Nara finds a black market beneath the station.'],
['Nyx','Llegas tarde. La red acaba de borrar tu expediente.','You are late. The network just erased your file.'],
['Nara','¿Tú me llamaste?','Did you call me?'],
['Nyx','No. Pero sé quién puede rastrear esa señal.','No. But I know who can trace that signal.'],
['Dr. Voss','Tus implantes contienen un canal de control remoto. No eres la única.','Your implants contain a remote control channel. You are not the only one.'],
['Echo','Yo también escucho esa voz. ¿Eso significa que estoy averiada?','I hear that voice too. Does that mean I am broken?'],
['Bruno','K-09 está rastreando este sector. Antes de salir, necesito saber si puedes defenderte.','K-09 is tracking this sector. Before we leave, I need to know you can defend yourself.'],
['Nara','¿Una prueba? Bien. No me hagas perder el tiempo.','A test? Fine. Do not waste my time.']
],[
['Narrador','Capítulo III — Memoria residual. Una puerta se abre en un laboratorio abandonado.','Chapter III — Residual memory. A door opens in an abandoned laboratory.'],
['Elías','Sabía que llegarías.','I knew you would come.'],
['Nara','¿Qué sabes de mis piernas?','What do you know about my legs?'],
['Elías','Mucho más de lo que recuerdas.','Much more than you remember.'],
['Nara','Entonces empieza a hablar.','Then start talking.'],
['Elías','Primero, demuestra que puedes elegir por ti misma.','First, prove you can choose for yourself.']
]];
const afterNara=[
[['LAR-3','Error. La orden de detención no procede de la autoridad registrada.','Error. The detention order does not originate from the registered authority.'],['Nara','Entonces abre la puerta. Y guarda una copia de esa orden.','Then open the gate. And keep a copy of that order.']],
[['Bruno','Bien. Ahora sé que puedo contar contigo.','Good. Now I know I can count on you.'],['Echo','La voz ha vuelto. Dice tu nombre.','The voice is back. It says your name.'],['Nyx','Encontré el origen. Te envío las coordenadas.','I found the source. Sending coordinates.']],
[['Elías','Interesante. El canal no respondió a mi orden.','Interesting. The channel did not respond to my command.'],['Nara','No soy propiedad de nadie.','I belong to no one.'],['Narrador','La señal se corta. En la pantalla aparece un archivo fechado dos siglos atrás. Continuará.','The signal cuts out. A file dated two centuries ago appears on the screen. To be continued.']]
];
let storyIndex=0;
function narrative(rows,done){
 const overlay=document.createElement('div');overlay.id='naraNovel';overlay.style.cssText='position:absolute;inset:0;z-index:30;background:linear-gradient(0deg,#100622 0%,#100622e8 28%,#10062222 75%),var(--city) center/cover;color:#f4eaff;display:flex;flex-direction:column;justify-content:flex-end;padding:4%;box-sizing:border-box;gap:12px';
 const art=document.createElement('img');art.style.cssText='position:absolute;right:5%;top:4%;height:52%;max-width:70%;object-fit:contain;filter:drop-shadow(0 0 22px #a94aff);pointer-events:none';overlay.append(art);
 const box=document.createElement('div');box.style.cssText='position:relative;background:#140b2aee;border-left:4px solid #a96aff;padding:clamp(8px,2vw,20px);min-height:70px;max-height:43%;overflow:auto;white-space:normal;font-size:clamp(12px,2.1vw,22px)';const name=document.createElement('strong'),line=document.createElement('p');name.style.color='#05f2db';box.append(name,line);overlay.append(box);
 const nav=document.createElement('div');nav.style.cssText='display:flex;gap:12px;justify-content:flex-end';const back=document.createElement('button'),next=document.createElement('button'),exit=document.createElement('button');back.textContent=tr('Atrás','Back');next.textContent=tr('Continuar ↵','Continue ↵');exit.textContent=tr('Salir','Exit');nav.append(exit,back,next);overlay.append(nav);$('ring15').append(overlay);
 storyIndex=0;document.activeElement?.blur();paused=true;keys.clear();pressed.clear();phase='novel';skip.hidden=true;sheet.hidden=true;
 const draw=()=>{let [who,sp,en]=rows[storyIndex];name.textContent=who==='Narrador'?tr('Narrador','Narrator'):who;line.textContent=es()?sp:en;let id={'Nara':0,'LAR-3':1,'Elías':2,'Bruno':5}[who];art.hidden=id===undefined;if(id!==undefined)art.src=faces[id].src;back.disabled=storyIndex===0;next.textContent=(storyIndex+1)+' / '+rows.length+' · '+tr('Continuar ↵','Continue ↵')};
 const advance=()=>{if(!overlay.isConnected)return;if(++storyIndex<rows.length){draw();return}overlay.remove();paused=false;done();prevFrame=performance.now();cancelAnimationFrame(raf);raf=requestAnimationFrame(loop15)};
 next.onclick=advance;back.onclick=()=>{if(storyIndex>0){storyIndex--;draw()}};exit.onclick=()=>{overlay.remove();leave()};overlay.storyAdvance=advance;draw();
}

function present(){
 reset();paused=false;screen=phase='vs';sheet.hidden=true;skip.hidden=false;$('pause15').hidden=true;
 lines15=dialogue(...team.map(a=>a.id));
 if(naraStory()){++playRequest;playing=null;fadeTo(null);riff15.pause();$('info15').textContent=tr('HISTORIA DE NARA // CAPÍTULO ','NARA STORY // CHAPTER ')+(chapter+1)+' / 3';updateSound();narrative(scriptNara[chapter],fight);return}
 $('info15').textContent=mode===0?tr('HISTORIA   //   DUELO ','STORY   //   DUEL ')+(chapter+1)+' / 3':modes[mode][es()?1:2].toUpperCase();
 $('leave15').textContent=tr('Volver','Back');skip.firstElementChild.textContent=tr('Saltar  ↵','Skip  ↵');
 ++playRequest;playing=null;fadeTo(null);updateSound();riff15.pause();riff15.currentTime=0;
 riff15.muted=!sound;if(sound){riff15.volume=.52;riff15.play().catch(()=>{})}
}
function start(a,b){
 if(!city)buildStation();root15.animate([{opacity:0},{opacity:1}],{duration:280});
 route=mode===0?[[1,5,2],[0,4,2],[3,0,5],[1,5,2],[3,1,2],[1,0,2]][a]:[b??(mode===3?(a===2?0:2):(a+1+Math.floor(Math.random()*5))%6)];
 chapter=0;team=[fighter(a,0),fighter(route[0],1)];root15.hidden=false;gameRoot.inert=true;document.activeElement?.blur();present();prevFrame=performance.now();raf=requestAnimationFrame(loop15)
}
function fight(){
 reset();paused=false;sheet.hidden=skip.hidden=true;$('pause15').hidden=false;$('pause15').textContent=tr('Pausa','Pause')+' [P]';
 if(phase==="vs")canvas.animate([{opacity:0},{opacity:1}],{duration:380});phase='ready';screen='battle';riff15.pause();beginMusic();$('info15').textContent=hints();fx(300,.21)
}
function loop15(now){
 let delta=Math.max(0,Math.min(.32,(now-prevFrame)/1000));prevFrame=now;
 while(delta>0){let dt=Math.min(1/120,delta);tick(dt);delta-=dt}
 render15();if(!root15.hidden&&!paused)raf=requestAnimationFrame(loop15)
}
function leave(){
 $('naraNovel')?.remove();cancelAnimationFrame(raf);riff15.pause();keys.clear();pressed.clear();paused=false;phase='';root15.hidden=true;gameRoot.inert=false;index=team[0].id;show('select')
}
function panel(title,desc,go,fn){
 paused=true;keys.clear();pressed.clear();sheet.hidden=false;
 sheet.querySelector('h2').textContent=title;$('guide15').textContent=desc;$('go15').textContent=go+'  ↵';$('return15').textContent=tr('Elegir personaje','Character select')+'  [Esc]';
 action15=()=>{sheet.hidden=true;paused=false;fn();prevFrame=performance.now();cancelAnimationFrame(raf);raf=requestAnimationFrame(loop15)}
}
function summary(){
 if(naraStory()){const victory=win===0; narrative(victory?afterNara[chapter]:[['Nara','No puedo rendirme ahora. Tengo que volver a intentarlo.','I cannot give up now. I have to try again.']],()=>{if(!victory){fight();return}if(chapter<2){team[1]=fighter(route[++chapter],1);present()}else{phase='end';panel(tr('Continuará','To be continued'),tr('Fin de la primera parte','End of part one'),tr('Volver','Return'),leave)}});return}
 const story=mode===0&&win===0,more=story&&chapter<2;
 let title=win<0?tr('Empate','Draw'):mode===3?tr('Fin de práctica','Practice over'):tr('Gana ','Winner · ')+chars[team[win].id].name+(mode===1?' · P'+(win+1):'');
 let end=tr('El tren parte. La reja queda abierta.','The train leaves. The gate stays open.');
 panel(title,story?(more?tr('Siguiente rival · ','Next opponent · ')+chars[route[chapter+1]].name:end):team[0].hp+'  /  '+team[1].hp,more?tr('Continuar','Continue'):tr('Revancha','Rematch'),()=>{
 if(more){team[1]=fighter(route[++chapter],1);present()}
 else {if(story){chapter=0;team[1]=fighter(route[0],1)}fight()}
 })
}
function pause15(){
 if(paused||!['live','ready'].includes(phase))return;
 cancelAnimationFrame(raf);panel(tr('Pausa','Paused'),hints()+'\n'+tr('Agáchate y pulsa una patada para atacar bajo. El especial requiere la barra inferior llena.','Crouch and kick to attack low. Specials require a full gauge.'),tr('Continuar','Resume'),()=>{})
}
$('go15').onclick=()=>action15();$('return15').onclick=$('leave15').onclick=leave;
$('pause15').onclick=pause15;skip.firstElementChild.onclick=fight;
$('mute15').onclick=()=>{if(screen==='vs'){sound=!sound;riff15.muted=!sound;audioUI()}else toggleAudio();updateSound()};
function key15(e){
 if(root15.hidden)return;
 e.preventDefault();e.stopImmediatePropagation();
 let k=e.code.replace(/^Numpad([1-6])$/,'Digit$1');
 if(!keys.has(k))pressed.add(k);keys.add(k);
 if(e.repeat)return;
 if(phase==='novel'){const n=$('naraNovel');if(k==='Enter'){if(n?.contains(e.target)&&e.target.tagName==='BUTTON')e.target.click();else n?.storyAdvance()}if(k==='Escape'){n?.remove();leave()}return}
 if(k==='Escape'){if(paused||phase==='vs'||phase==='end')leave();else pause15();return}
 if(paused){if(k==='Enter'||k==='KeyP')action15();return}
 if(phase==='vs'&&k==='Enter')fight();else if(k==='KeyP')pause15()
}
window.addEventListener('keydown',key15,true);
window.addEventListener('keyup',e=>keys.delete(e.code.replace(/^Numpad([1-6])$/,'Digit$1')));
window.addEventListener('blur',()=>{keys.clear();pressed.clear();if(!root15.hidden)pause15()});
for(let [i,s] of ['←','→','↑','↓','J','K','U','I','L','O'].entries()){
 let b=document.createElement('button'),k=bindings[0][i];b.textContent=s;
 b.onpointerdown=e=>{e.preventDefault();b.setPointerCapture(e.pointerId);keys.add(k);pressed.add(k)};
 b.onlostpointercapture=()=>keys.delete(k);$('pad15').append(b)
}
return {start}

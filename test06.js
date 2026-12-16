const fs=require('fs'),vm=require('vm'),assert=require('assert');
let html=fs.readFileSync('output/FLESH_CODE_Inicio_v06.html','utf8'),code=html.split('<script>')[1].split('</script>')[0];
class El {constructor(){this.children=[];this.style={setProperty(){}};this.dataset={};this.listeners={};this.classList={set:new Set(),toggle:(c,v)=>v?this.classList.set.add(c):this.classList.set.delete(c),add:c=>this.classList.set.add(c),remove:c=>this.classList.set.delete(c)};this.offsetWidth=100} setAttribute(k,v){this[k]=v}append(x){this.children.push(x)}querySelector(){return new El()}addEventListener(k,v){this.listeners[k]=v}closest(){return null}}
const els={},buttons=[new El(),new El()],langs=[new El(),new El()];
const doc={getElementById(id){return els[id]??=new El()},querySelectorAll(s){return s==='.sound'?buttons:s==='.lang'?langs:[]},querySelector(){return new El()},createElement(){return new El()},documentElement:new El()};
let gestures=false, tones=0, time=0, frames=[], events={};
class FakeAudio {constructor(src){this.src=src;this.paused=true;this.currentTime=0;this.volume=0}play(){if(!gestures)return Promise.reject(new Error('autoplay blocked'));this.paused=false;return Promise.resolve()} pause(){this.paused=true}}
class Context{constructor(){this.currentTime=0;this.state='running';this.destination={}}createOscillator(){return {frequency:{setValueAtTime(){},exponentialRampToValueAtTime(){}},connect(x){return x},start(){tones++},stop(){}}}createGain(){return {gain:{setValueAtTime(){},linearRampToValueAtTime(){},exponentialRampToValueAtTime(){}},connect(x){return x}}}}
const sandbox={document:doc,Audio:FakeAudio,window:{AudioContext:Context,addEventListener(k,v){(events[k]??=[]).push(v)},scrollTo(){}},performance:{now(){return time}},requestAnimationFrame(f){frames.push(f)},console};
vm.createContext(sandbox);vm.runInContext(code,sandbox);
const ev=s=>vm.runInContext(s,sandbox);const flush=()=>new Promise(setImmediate);
function advance(){for(let step=0;step<12;step++){time+=100;let batch=frames;frames=[];batch.forEach(f=>f(time))}}
(async()=>{
 await flush();assert.strictEqual(ev('audioReady'),false);
 gestures=true;buttons[0].onclick();await flush();advance();assert.equal(ev('playing'),'title');assert.equal(ev('music.title.volume'),.38);assert.equal(ev('music.title.paused'),false);
 let baseline=tones;els.start.onclick();assert(tones-baseline===18);await flush();advance();assert.equal(ev('playing'),'select');assert.equal(ev('music.title.paused'),true);assert.equal(ev('music.select.paused'),false);assert(tones>=4);
 let old=tones;els.roster.children[2].listeners.click();assert.equal(ev('index'),2);assert(tones>old);
 old=tones;els.confirm.onclick();assert.equal(ev('locked'),true);assert(tones>old);
 buttons[1].onclick();advance();assert.equal(ev('sound'),false);assert.equal(ev('music.select.paused'),true);
 buttons[1].onclick();await flush();advance();assert.equal(ev('playing'),'select');assert.equal(ev('sound'),true);
 els.back.onclick();els.back.onclick();await flush();advance();assert.equal(ev('screen'),'title');assert.equal(ev('playing'),'title');assert.equal(ev('music.select.paused'),true);
 console.log('PASS: autoplay fallback, title, Enter, selection, navigation and confirm SFX, mute/unmute, return and crossfade; mocked browser APIs.');
})().catch(e=>{console.error(e);process.exitCode=1});

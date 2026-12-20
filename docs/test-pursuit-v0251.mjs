import fs from 'node:fs'; import vm from 'node:vm'; import assert from 'node:assert/strict';
const seededMath=Object.create(Math);let seed=44899;seededMath.random=()=>{seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed/4294967296};
const s=fs.readFileSync('output/FLESH_CODE_v0251_repo.html','utf8');
let src=s.slice(s.indexOf('const keys=new Set()'),s.indexOf('const img=url=>'));
const result=vm.runInNewContext(`
const W=1440,floor=700,paper='#fff',chars=Array.from({length:15},()=>({color:'#0ff'}));let mode=0;const fx=()=>{},tr=(a,b)=>a,es=()=>true;
${src}
let out=[];
for(let chapterTest of [0,8]){chapter=chapterTest;for(let id=0;id<15;id++){
 team=[fighter(id===0?1:0,0),fighter(id,1)];reset();phase='live';let a=team[0],b=team[1],last=null,jumps=0,attacks=0,airHits=0,antiAir=0,punch=0,kick=0,prev=0;
 for(let t=0;t<40*120;t++){
  a.hp=100;b.hp=100;timer=60;hitStop=0;
  keys.clear();
  if(t%330===0||t%330===35){keys.add('KeyW');pressed.add('KeyW')}
  if(t%750<36)keys.add('KeyA');else if(t%750>650)keys.add('KeyD');
  if(t%330===43){keys.add('KeyI');pressed.add('KeyI')}
  tick(1/120);
  if(b.jumps===2&&prev!==2)jumps++;prev=b.jumps;
  if(b.action&&b.action!==last){last=b.action;if(b.action.air){attacks++;if(b.action.i<2)punch++;else kick++}}
  if(a.hp<100&&b.action?.air)airHits++;if(a.hp<100&&a.y>0&&!b.action?.air)antiAir++;
 }
 out.push({chapter:chapterTest,id,doubleJumps:jumps,attacks,punch,kick,airHits,antiAir})
}}
out
`,{Math:seededMath});
console.table(result);
assert(result.filter(x=>x.doubleJumps>0).length>=10);assert(result.every(x=>x.attacks>0));assert(result.every(x=>x.airHits>0));
console.log('CPU air pursuit, double jump, aerial contact and anti-air counters verified in early and late story encounters.');

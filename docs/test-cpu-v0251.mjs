import fs from 'node:fs';import vm from 'node:vm';import assert from 'node:assert/strict';
const seededMath=Object.create(Math);let seed=44899;seededMath.random=()=>{seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed/4294967296};
const src=fs.readFileSync('output/FLESH_CODE_v0251_repo.html','utf8');
const physics=src.slice(src.indexOf('const keys=new Set()'),src.indexOf('const img=url=>'));
const runs=vm.runInNewContext(`
const W=1440,floor=700,paper='#fff',chars=Array.from({length:15},(_,i)=>({color:'#0ff'}));let mode=0;const fx=()=>{},tr=(a,b)=>a; const es=()=>true;
${physics}
function test(){
 const out=[];
 for(let id=0;id<15;id++){
  mode=0;chapter=4;team=[fighter(id===0?1:0,0),fighter(id,1)];reset();phase='live';
  let a=team[0],b=team[1],lastAction=null,jumps=0,punch=0,kick=0,hit=0,combo=0,second=0,landings=0,prevJ=0;
  // Stationary player with unlimited health: observe 30 seconds of CPU behavior, without changing gameplay code.
  for(let t=0;t<30*120;t++){
   a.hp=100;b.hp=100;timer=60;hitStop=0;
   tick(1/120);
   if(b.jumps===1&&prevJ===0)jumps++;
   if(b.jumps===2&&prevJ===1)second++;
   if(b.jumps===0&&prevJ>0)landings++;
   prevJ=b.jumps;
   if(b.action&&b.action!==lastAction){if(b.action.air){if(b.action.i<2)punch++;else kick++}lastAction=b.action}
   if(a.hp<100&&b.action?.air)hit++;
   combo=Math.max(combo,b.combo);
  }
  out.push({id,jumps,punch,kick,hit,second,landings,combo})
 }
 return out
}
test()
`,{Math:seededMath});
console.table(runs);
for(const r of runs){assert(r.jumps>=3,`no jumps id ${r.id}`);assert(r.punch+r.kick>=3,`no aerial attacks id ${r.id}`);assert(r.hit>=1,`no aerial hits id ${r.id}`)}
assert(runs.every(r=>r.punch>0&&r.kick>0),'some fighter never attempted one attack type');
console.log('All 15 fighters jump, punch and kick in the air, land, and make contact.');

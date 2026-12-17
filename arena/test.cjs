const fs=require('fs'),assert=require('assert');
let finished=false,mode=1;
function fx(){}
const floor=700,W=1440,rand=()=>.5,paper='white',tr=a=>a;
eval(fs.readFileSync('arena/logic.js','utf8')+`
function fight(){reset();paused=false;phase="live"} function summary(){finished=true;paused=true}
const run=n=>{for(let i=0;i<n;i++)tick(1/120)};
team=[fighter(2,0),fighter(0,1)];
const init=(d=161)=>{fight();team[0].x=410;team[1].x=410+d};
for(let i=0;i<5;i++){
 init();team[0].energy=100;pressed.add(bindings[0][i===4?9:4+i]);run(70);assert.equal(team[1].hp,100-moves[i][4]);
 init();keys.add('Digit3');team[0].energy=100;pressed.add(bindings[0][i===4?9:4+i]);run(70);assert.equal(team[1].hp,i===4?96:100)
}
init();keys.add('ArrowDown');pressed.add('KeyJ');run(38);assert.equal(team[1].hp,100);
init();pressed.add('KeyW');run(30);assert(team[0].y>100);run(100);assert.equal(team[0].y,0);
init();keys.add('KeyD');keys.add('KeyK');run(2400);assert.equal(win,0);assert(finished);
fight();assert.equal(team[1].hp,100);assert.equal(timer,60);assert.equal(paused,false);
run(7300);assert.equal(win,-1);
mode=2;fight();run(8000);assert.equal(win,1);
mode=3;fight();run(8000);assert.equal(timer,60);assert.equal(team[0].hp,100);
console.log('OK')
`)
const atlas16=require('../arte/sprites16/atlas.json'),frames15={},img=x=>x;
eval(fs.readFileSync('arena/logic.js','utf8')+fs.readFileSync('arena/animation.js','utf8')+`
for(let id=0;id<6;id++){
 const a=fighter(id,0);
 phase='live';
 assert.equal(poseOf(a),0);
 for(let i=0;i<4;i++){
 a.action={i,t:moves[i][1]};
 assert.equal(poseOf(a),6+i)
 }
 a.action=null;a.run=1;
 for(let i=0;i<4;i++){a.stride=i*83;assert.equal(poseOf(a),12+i)}
}
for(let [name,frames] of Object.entries(atlas16)){
 let [W,H]=name.startsWith('pasos')?[1448,1086]:[1086,1448];
 assert.equal(frames.length,12);
 for(let [x,y,w,h] of frames)assert(x>=0&&y>=0&&x+w<=W&&y+h<=H&&h>200&&w>100)
}
console.log('96 sprites OK')
`)

const kickAtlas=require('../arte/patadas/atlas.json');
mode=1;
eval(fs.readFileSync('arena/logic.js','utf8')+fs.readFileSync('arena/kicks.js','utf8')+`
function run(n){while(n--)tick(1/120)}
for(let side of [0,1]){
 const [,,jump,down,,,short,long]=bindings[side];
 for(const [k,m] of [[short,5],[long,6]]){
 team=[fighter(0,0),fighter(2,1)];reset();phase='live';team[0].x=410;team[1].x=550;
 keys.add(down);pressed.add(k);run(2);assert.equal(team[side].action.i,m);
 run(44);assert.equal(team[1-side].hp,100-moves[m][4]);
 }
 reset();phase='live';const a=team[side];keys.add(jump);pressed.add(jump);run(26);assert.equal(a.jumps,1);
 pressed.add(jump);run(15);assert.equal(a.jumps,2);let v=a.v;pressed.add(jump);run(1);assert(a.v<v);run(22);assert(a.y>220);run(130);assert.equal(a.jumps,0);assert.equal(a.y,0)
}
assert.equal(Object.keys(kickAtlas).length,8);
for(const [name,arr] of Object.entries(kickAtlas)){assert.equal(arr.length,9);for(const [x,y,w,h,p] of arr){let b=name.startsWith("baja");assert(x>=0&&y>=0&&x+w<=(b?1536:1254)&&y+h<=(b?1024:1254)&&p>0&&p<w)}}
console.log('OK 72 frames, double jump and low attacks')
`)

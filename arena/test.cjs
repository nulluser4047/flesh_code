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

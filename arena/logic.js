const keys=new Set(),pressed=new Set(),bindings=[
 ['KeyA','KeyD','KeyW','KeyS','KeyJ','KeyK','KeyU','KeyI','KeyL','KeyO'],
 ['ArrowLeft','ArrowRight','ArrowUp','ArrowDown','Digit1','Digit2','Digit4','Digit5','Digit3','Digit6']
];
// reach, startup, active, recovery, damage, knockback
const moves=[[202,.07,.1,.2,6,22],[266,.17,.12,.32,13,56],[224,.1,.12,.22,8,36],[308,.24,.14,.37,17,86],[580,.28,.18,.45,28,155],[204,.09,.11,.19,7,28],[302,.19,.125,.305,14,102]];
let team=[],phase='',timer=60,age=0,clock15=0,hitStop=0,shake=0,sparks=[],result='',route=[],chapter=0,win=-1,prevFrame=0,raf=0,aiDelay=0,decision=[],paused=false;
function fighter(id,side){return {id,side,x:side?1080:360,y:0,v:0,dir:side?-1:1,hp:100,energy:mode===3?100:0,stun:0,block:0,guard:false,low:false,jumps:0,airRing:0,stride:332,land:0,run:0,action:null,combo:0,chain:0,push:0}}
function reset(){
 team=team.map((a,i)=>fighter(a.id,i));timer=60;age=clock15=shake=hitStop=aiDelay=0;decision=[];sparks=[];win=-1;result='';keys.clear();pressed.clear()
}
function cpu(a,b,dt){
 let d=Math.abs(a.x-b.x);aiDelay-=dt;
 if(aiDelay<=0){
 aiDelay=.13+Math.random()*.17;decision=[];
 const chance=Math.random(),toward=a.x<b.x?1:0;
 if(b.low&&d<258&&chance<.46)decision=[3,7];
 else if(b.action&&chance<.33)decision=[8];
 else if(a.energy>=100&&d<555&&chance<.66)decision=[9];
 else if(d>238)decision=[toward,...(d>390&&chance<.12?[2]:[])];
 else if(chance<.16)decision=[1-toward];
 else if(chance<.31)decision=[8];
 else decision=[d>198?7:4+Math.floor(Math.random()*4)]
 }
 return decision
}
function step(a,b,dt){
 a.land=Math.max(0,a.land-dt);a.run=0;
 const bot=a.side&&mode!==1, input=bot?(mode===3?[]:cpu(a,b,dt)):bindings[a.side].map((k,i)=>keys.has(k)||pressed.has(k)?i:-1);
 a.stun=Math.max(0,a.stun-dt);a.block=Math.max(0,a.block-dt);
 a.chain-=dt;if(a.chain<=0)a.combo=0;
 a.x+=a.push*dt;a.push*=Math.exp(-13*dt);
 if(!a.action)a.dir=a.x<b.x?1:-1;
 if(a.action){a.action.t+=dt;const m=moves[a.action.i];if(a.action.t>m[1]+m[2]+m[3])a.action=null}
 a.guard=false;a.low=!!a.action?.low;
 a.airRing=Math.max(0,a.airRing-dt);
 const jumpTap=bot?input.includes(2)&&!a.y:pressed.has(bindings[a.side][2]);
 if(jumpTap&&a.y>0&&a.jumps===1&&!a.stun){
  a.jumps=2;a.v=Math.sqrt(2*2260*Math.max(0,274-a.y));
  a.airRing=.25;a.ringX=a.x;a.ringY=a.y;fx(390,.13)
 }
 if(a.action&&!a.low&&!a.stun&&a.action.t>moves[a.action.i][1]+moves[a.action.i][2])a.x+=(+input.includes(1)-input.includes(0))*dt*211;
 if(!a.stun&&!a.action){
 a.low=input.includes(3)&&!a.y;
 a.guard=input.includes(8)&&!a.y;
 if(!a.guard&&!a.block){
 let dx=+input.includes(1)-input.includes(0);
 if(jumpTap&&!a.y&&!a.low){a.jumps=1;a.v=887;fx(210,.09)}
 if(!a.low){a.x+=dx*dt*[405,370,350,315,390,360][a.id];if(dx){a.run=dx;a.stride=(a.stride+332+dx*a.dir*dt*[405,370,350,315,390,360][a.id])%332}}
 let m=input.includes(9)&&a.energy>=100?4:input.find(k=>k>=4&&k<8);
 if(m!=null){
 let i=input.includes(9)&&a.energy>=100?4:m-4;
 if(a.low&&(i===2||i===3))i+=3;
 a.action={i,t:0,done:false,low:i>=5};if(i===4)a.energy=0;fx(i===4?450:135+i*28,.13)
 }
 }
 }
 const airborne=a.y>0;a.v-=2260*dt;a.y=Math.max(0,a.y+a.v*dt);if(!a.y){a.v=0;a.jumps=0;if(airborne)a.land=.075};
 if(mode===3)a.energy=Math.min(100,a.energy+dt*30)
}
function connect(a,b){
 let z=a.action;if(!z||z.done)return;
 let [reach,start,span,,damage,push]=moves[z.i],d=(b.x-a.x)*a.dir;
 if(z.t<start||z.t>start+span||d>reach||d<0)return;
 if(z.low&&b.y>54)return;
 if(z.i!==4&&(Math.abs(a.y-b.y)>130||(b.low&&!a.low&&z.i<2)))return;
 z.done=true;let guarded=b.guard||b.block>0;
 if(guarded){damage=z.i===4?4:0;b.block=.16;push*=.35}
 else{b.action=null;b.stun=z.i===4?.52:.21+damage*.008;a.combo++;a.chain=.92}
 b.hp=Math.max(0,b.hp-damage);b.push=a.dir*push*13;
 a.energy=Math.min(100,a.energy+(z.i===4?0:guarded?6:19));b.energy=Math.min(100,b.energy+damage*1.4);
 hitStop=guarded?.025:.05+damage*.0017;shake=guarded?3:5+damage*.33;
 fx(guarded?550:87,.19,true);
 for(let i=0;i<24;i++){let angle=Math.random()*6.28,s=190+Math.random()*680;
 sparks.push({x:b.x-a.dir*57,y:floor-b.y-(z.low?38:b.low?109:z.i===2?128:z.i===3?288:z.i===0?248:209),vx:Math.cos(angle)*s,vy:Math.sin(angle)*s,life:.14+Math.random()*.21,c:guarded?'#aeeaff':i%2?paper:'#be81ff'})}
}
function tick(dt){
 if(paused)return;
 if(hitStop>0){hitStop-=dt;return}
 age+=dt;clock15+=dt;shake=Math.max(0,shake-dt*56);
 for(const p of sparks){p.life-=dt;p.x+=p.vx*dt;p.y+=p.vy*dt;p.vy+=dt*1130}
 sparks=sparks.filter(p=>p.life>0);
 if(phase==='vs'){if(age>6.4)fight();return}
 if(phase==='ready'){if(age>=1.65){phase='live';age=0}return}
 if(phase==='end'){if(age>1.45)summary();return}
 if(phase!=='live')return;
 if(mode!==3)timer=Math.max(0,timer-dt);
 const [a,b]=team;
 step(a,b,dt);step(b,a,dt);pressed.clear();
 const left=a.x<=b.x?a:b,right=left===a?b:a;
 if(Math.abs(a.y-b.y)<122&&right.x-left.x<137){
 let mid=Math.max(151,Math.min(W-151,(left.x+right.x)/2));left.x=mid-69;right.x=mid+69
 }
 for(const p of team)p.x=Math.min(W-82,Math.max(82,p.x));
 connect(a,b);connect(b,a);
 if(!timer||!a.hp||!b.hp){
 win=a.hp===b.hp?-1:+(a.hp<b.hp);
 result=!timer?tr('TIEMPO','TIME UP'):'K.O.';
 phase='end';age=0;fx(65,.6,true)
 }
}

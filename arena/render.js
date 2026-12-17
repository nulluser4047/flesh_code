const img=url=>{const i=new Image();i.src=url;return i};
const faces=assets.map(c=>img(c.portrait));
const ready=i=>i.complete&&i.naturalWidth;
const ease=x=>1-(1-Math.min(1,Math.max(0,x)))**4;
function vs(){
 rect(0,0,W,H,'#09051f');
 team.forEach(({id},i)=>{
 const k=ease((age-.28-.27*i)/.82),c=i?'#fc58d8':red;
 g.save();g.translate((i?1:-1)*(1-k)*920,0);
 poly(c,...(i?[807,70,1440,70,1440,712,638,712]:[0,70,780,70,610,712,0,712]));g.clip();
 const pic=faces[id];g.save();g.translate(i?1080:360,321);if(i)g.scale(-1,1);
 if(ready(pic)){let w=860+age*8,h=w*pic.height/pic.width;g.drawImage(pic,-w/2,-h*.42,w,h)}
 g.restore();
 rect(0,280,W,436,grad(280,440,'#08061000','#09081168','#0e062c','#0e062c'));
 label(chars[id].name.toUpperCase(),i?1374:67,575,87,paper,i?'right':'left',true,526);
 rect(i?887:66,598,486,5,c);
 if(age>.97+i*.44)label(lines15[i],i?1374:66,655,34,paper,i?'right':'left',false,535);
 g.restore()
 });
 if(age>1){
 g.save();g.translate(720,366);let z=1+1.8*(1-ease((age-1)/.38));g.scale(z,z);
 poly(red,-86,67,86,-141,38,23,-97,143);label('VS',0,77,222,ink,'center',true);label('VS',0,65,222,paper,'center',true);g.restore()
 }
 label(tr('ANDÉN 03','PLATFORM 03'),720,46,30);
 rect(0,707,W*age/6.4,5,red);
 if(age>6)rect(0,0,W,H,'rgba(0,0,0,'+((age-6)/.4)+')')
}
function strike(a,z){
 const [reach,start,span]=moves[z.i],t=z.t;
 let k=Math.min(1,t/start),r=(reach-51)*ease(k);
 g.save();g.translate(0,-(z.i===2?88:z.i===3?218:214));
 let c=chars[a.id].color;
 if(t<start&&z.i===4){oval(71,0,14+15*k,14+15*k,c);oval(71,0,12*k,12*k,paper)}
 if(t>=start*.68&&t<start+span+.085){
 g.globalAlpha=Math.max(0,Math.min(1,(start+span+.085-t)*12));
 if(z.i===4){
 for(let j=0;j<3;j++){g.rotate(.05*(j-1));poly(c,43,-26,reach,-52+j*12,reach-28,22,43,30);poly(paper,43,-12,reach,0,43,9)}
 }else if(z.i<2){
 g.globalAlpha*=.32;
 poly(c,22,-18,r,-34,r+23,-3,r,21,19,9);poly(paper,26,0,r,-17,r+12,-4,r,9)
 for(let j=0;j<3;j++)line(-4,-42+j*31,r-10,-47+j*34,c,3)
 }else{
 g.globalAlpha*=.5;g.beginPath();g.moveTo(16,76);g.quadraticCurveTo(r,42,r+8,-112);g.quadraticCurveTo(r+38,32,16,76);g.fillStyle=c;g.fill();
 line(37,67,r,-19,paper,9);line(79,65,r+22,-71,c,4)
 }
 }
 g.restore()
}
function hud(){
 for(const a of team){
 const i=a.side,c=i?'#ff52d8':red;
 g.save();if(i){g.translate(W,0);g.scale(-1,1)}
 poly('#0b062af2',26,18,654,18,627,102,26,102);rect(38,61,588,27,'#332558');g.save();g.shadowColor=c;g.shadowBlur=12;rect(38,61,588*a.hp/100,27,grad(61,27,c,i?'#a82de4':'#058ad4'));g.restore();rect(38,61,588*a.hp/100,4,paper);
 rect(39,96,408,10,'#281e4d');rect(39,96,408*a.energy/100,10,a.energy>=100?'#75ff6a':'#a969ff');
 for(let x=1;x<5;x++)rect(39+x*81,96,4,10,ink)
 g.restore();
 label(chars[a.id].name.toUpperCase(),i?1400:40,51,35,paper,i?'right':'left',true);
 label(String(a.hp),i?817:623,51,28,paper,i?'left':'right');
 if(a.energy>=100)label(tr('ESPECIAL','SPECIAL'),i?1400:40,137,26,'#75ff6a',i?'right':'left',true);
 if(a.combo>=2)label(a.combo+' HITS',i?1404:36,315,56,paper,i?'right':'left',true)
 }
 poly(ink,643,0,797,0,766,117,674,117);
 label(mode===3?'∞':String(Math.ceil(timer)).padStart(2,'0'),720,85,78);
 if(phase==='ready'||phase==='end'){
 rect(0,329,W,144,'#120631d9');label(phase==='end'?result:age<.97?tr('¿LISTO?','READY?'):tr('¡LUCHA!','FIGHT!'),720,445,122,age<.97?paper:red,'center',true)
 }
}
function render15(){
 if(phase==='vs'){vs();return}
 g.save();if(shake>0)g.translate(shake*Math.sin(clock15*91),shake*Math.cos(clock15*139));
 station(clock15);team.filter(a=>!a.action).forEach(sprite);team.filter(a=>a.action).forEach(sprite);
 for(let p of sparks)line(p.x,p.y,p.x-p.vx*.045,p.y-p.vy*.045,p.c,5);
 g.restore();hud()
}

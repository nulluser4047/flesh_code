const sheets=Object.fromEntries(Object.entries(frames15).map(([name,url])=>[name,img(url)]));
const actors=['nara','lar-3','elias','cobre','ines','bruno'];
const stand=[354,327,353,400,356,365];
// Each atlas is packed individually. Positions are measured from the support foot.
const pivots=[
 [.50,.50,.49,.49,.48,.50,.43,.42,.23,.33,.60,.50],
 [.50,.50,.49,.49,.48,.50,.43,.42,.22,.29,.60,.50],
 [.50,.50,.49,.49,.48,.50,.48,.42,.32,.32,.60,.50],
 [.50,.50,.49,.49,.48,.50,.43,.42,.34,.38,.60,.50],
 [.54,.50,.49,.55,.48,.55,.49,.43,.36,.40,.58,.58],
 [.50,.50,.49,.49,.48,.50,.46,.42,.31,.31,.60,.50]
];
function poseOf(a){
 if(phase==='end')return a.hp===0?10:win===a.side?11:0;
 if(a.stun)return 10;
 if(a.block||a.guard)return 5;
 if(a.action){
 const {i,t}=a.action,[,start,hold,recover]=moves[i];
 if(t<start*.70)return [5,0,0,8,5][i];
 if(t<start+hold+recover*.28)return [6,7,8,9,7][i];
 if(t<start+hold+recover*.60)return [0,6,0,8,6][i];
 return a.y?4:0
 }
 if(a.y)return a.v < -470?2:4;
 if(a.low||a.land>0)return 3;
 if(a.run&&a.run*a.dir<0&&Math.floor(a.stride/83)%4===2)return 1;
 if(a.run)return 12+(Math.floor(a.stride/83)%4);
 if(phase==='ready'&&age<.55)return 5;
 return 0
}
function sprite(a){
 if(a.airRing>0){let u=1-a.airRing/.25;
 g.save();g.globalAlpha=1-u;g.beginPath();g.ellipse(a.ringX,floor-a.ringY,36+92*u,8+15*u,0,0,2*Math.PI);g.lineWidth=6*(1-u);g.strokeStyle=paper;g.stroke();g.restore()}
 if(phase!=='end'&&a.action&&kickFrames[a.action.i]&&kickSprite(a))return;
 const n=poseOf(a),id=a.id,walking=n>=12,name=actors[id];
 const sheet=walking?'pasos'+(1+Math.floor(id/3)):name;
 const [x,y,w,h]=atlas16[sheet][walking?id%3*4+n-12:n],pic=sheets[sheet];
 if(!ready(pic))return;
 const dead=phase==='end'&&!a.hp, z=phase==='end'?null:a.action;
 const scale=stand[id]/(walking?350:atlas16[name][0][3]);
 const pivot=walking?[.54,.54,.57,.56,.63,.61][id]:pivots[id][n];
 const lift=a.y?Math.min(a.y*.29,33):0;
 g.save();g.translate(a.x,floor);g.scale(a.dir,1);
 oval(0,0,(id===3?142:111)-a.y*.24,15,'#08051499');
 g.translate(0,-a.y-lift);
 if(dead){let t=ease(age/.48);g.translate(0,-71*t);g.rotate(-1.44*t)}
 if(a.side&&id===team[0].id)g.filter='hue-rotate(155deg)';
 if(a.stun>.12&&Math.floor(a.stun*26)%2)g.filter='brightness(2.2)';
 const dx=-pivot*w*scale,dy=-h*scale;
 g.drawImage(pic,x,y,w,h,dx,dy,w*scale,h*scale);g.filter='none';
 if(z)strike(a,z);
 if(a.guard||a.block){
 g.beginPath();g.ellipse(27,-160,99,172,0,-1.38,1.38);g.strokeStyle='#a1eeff';g.lineWidth=a.block?14:5;g.stroke();g.fillStyle='#7cdfff35';g.fill()
 }
 g.restore();
 if(!dead)playerTag(a,Math.max(h*scale,n===3?0:stand[id]),lift)
}

// Times in seconds, measured from the first input. Extension spans the active interval.
const kickFrames={
 2:[[0,0],[.034,1],[.073,2],[.10,6],[.22,2],[.26,7],[.32,1],[.365,8],[.419,0]],
 3:[[0,0],[.065,1],[.121,3],[.188,4],[.24,5],[.38,4],[.431,3],[.51,7],[.583,1],[.655,8],[.72,0]],
 5:[[0,0],[.09,1],[.20,0]],
 6:[[0,0],[.092,1],[.19,2],[.315,1],[.41,0]]
};
function kickFrame(z){
 const list=kickFrames[z.i];
 for(let k=list.length-1;k>=0;k--)if(z.t>=list[k][0])return list[k][1];
 return 0
}
function kickSprite(a){
 const z=a.action,id=a.id,low=z.i>=5,n=kickFrame(z);
 const name=low?'baja'+(1+Math.floor(id/3)):actors[id];
 const [x,y,w,h,heel]=kickAtlas[name][low?id%3*3+n:n];
 const pic=sheets['kick-'+name];
 if(!ready(pic))return false;
 const height=stand[id]*(low?[.61,.60,.61,.68,.65,.61][id]:1);
 const scale=height/kickAtlas[name][low?id%3*3:0][3];
 const lift=Math.min(a.y*.29,33);
 g.save();g.translate(a.x,floor);g.scale(a.dir,1);
 oval(0,0,(id===3?142:111)-a.y*.24,15,'#08051499');
 g.translate(0,-a.y-lift);
 if(a.side&&id===team[0].id)g.filter='hue-rotate(155deg)';
 // Pivot around the planted heel. Do not stretch a limb between drawings.
 const anchor=low?-57:-[48,49,39,58,36,45][id];
 g.drawImage(pic,x,y,w,h,anchor-heel*scale,-h*scale,w*scale,h*scale);
 g.filter='none';
 const [,start,span]=moves[z.i];
 if(z.t>=start&&z.t<start+span){
 const trail=(1-(z.t-start)/span)*.55;
 g.globalAlpha=trail;const end=anchor+(w-heel)*scale,level=low?37:z.i===3?height*.79:height*.37;
 g.beginPath();g.moveTo(end-90,-level+42);g.quadraticCurveTo(end-28,-level+32,end,-level);
 g.quadraticCurveTo(end-12,-level+38,end-90,-level+42);g.fillStyle=chars[id].color;g.fill()
 }
 g.restore();playerTag(a,height,lift);return true
}
function playerTag(a,height,lift){
 const top=Math.max(145,floor-a.y-lift-height-14);
 label(a.side?(mode===1?'P2':mode===3?'BOT':'CPU'):'P1',a.x,top,22,paper);
 poly(a.side?'#ff52d8':red,a.x-9,top+5,a.x+9,top+5,a.x,top+15)
}

const canvas=$('field15'),ctx=canvas.getContext('2d'),W=1440,H=810,floor=700,ink='#080524',paper='#f2f5ff',red='#05f2db';
let g=ctx,seed=79;
const rand=()=> (seed=seed*16807%2147483647)/2147483647;
const tr=(a,b)=>es()?a:b;
function rect(x,y,w,h,c){g.fillStyle=c;g.fillRect(x,y,w,h)}
function poly(c,...p){g.fillStyle=c;g.beginPath();for(let i=0;i<p.length;i+=2)g.lineTo(p[i],p[i+1]);g.closePath();g.fill()}
function line(x,y,u,v,c,w=2){g.beginPath();g.moveTo(x,y);g.lineTo(u,v);g.strokeStyle=c;g.lineWidth=w;g.stroke()}
function oval(x,y,w,h,c){g.fillStyle=c;g.beginPath();g.ellipse(x,y,w,h,0,0,7);g.fill()}
function label(s,x,y,size,c=paper,align='center',slant=false,max=1400){
 g.save();g.translate(x,y);if(slant)g.transform(1,0,-.18,1,0,0);g.font='700 '+size+'px Barlow,sans-serif';g.textAlign=align;g.fillStyle=c;g.fillText(s,0,0,max);g.restore()
}
function grad(y,h,...colors){let a=g.createLinearGradient(0,y,0,y+h);colors.forEach((c,i)=>a.addColorStop(i/(colors.length-1),c));return a}
function layer(fn){let a=document.createElement('canvas');a.width=W;a.height=H;g=a.getContext('2d');fn();g=ctx;return a}
let city;
const nightImage=new Image();
nightImage.src=getComputedStyle(document.documentElement).getPropertyValue('--city').trim().slice(5,-2);
function buildStation(){city=nightImage}
function station(t){
 rect(0,0,W,H,ink);
 if(city.complete&&city.naturalWidth)g.drawImage(city,0,0,W,H);
 rect(0,0,W,H,grad(0,H,'#070420bb','#0a052022','#10033268','#09082a35'));
 // The elevated train passes behind the station pillars.
 const x=1500-(t%12)*766;
 if(x>-3000){
 g.save();g.beginPath();g.rect(162,155,1255,97);g.clip();
 for(let k=0;k<7;k++){
 const l=x+415*k;if(l>W||l< -420)continue;
 poly('#100d36',l,240,l+59,177,l+410,177,l+410,244,l,244);
 rect(l+54,184,355,4,'#ae5aff');rect(l+20,228,390,3,'#05f2db');
 for(let j=0;j<9;j++)rect(l+63+37*j,195,31,23,grad(195,23,'#7453ed','#6cefff'));
 }
 g.restore()
 }
 for(let i=0;i<143;i++){let x=(i*839-t*65%1500+1500)%1500,y=(i*71+t*(590+i%8*39))%830;line(x,y,x-2,y+16,'#c8ceff38',1)}
 for(let i=0;i<20;i++){let f=(t+i*.37)%1;g.beginPath();g.ellipse((i*557)%1440,627+i*47%177,17*f,3*f,0,0,Math.PI*2);g.strokeStyle='rgba(134,224,255,'+(.36*(1-f))+')';g.lineWidth=1;g.stroke()}
}

const canvas=$('field15'),ctx=canvas.getContext('2d'),W=1440,H=810,floor=700,ink='#100e18',paper='#fff0d6',red='#ff4326';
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
let city,deck;
function buildStation(){
 seed=79;
 city=layer(()=>{
 rect(0,0,W,H,grad(0,550,'#37253b','#bc4850','#ff9356','#ffdda0'));
 oval(871,312,155,155,'#ffe7aa');
 for(let i=0;i<90;i++)rect(rand()*W,130+rand()*290,rand()*245,rand()*4,'#ffaf764d')
 for(let i=0;i<11;i++)rect(690,316+i*12,365,i*.9,'#ff9452aa')
 for(let j=0;j<3;j++){
 const col=['#b45253','#713747','#362138'][j];
 for(let x=-10;x<W;){
 let w=32+rand()*108,y=225+j*91+rand()*145-110*Math.abs(x-800)/800;
 rect(x,y,w,610-y,col);rect(x,y,5,610-y,'#ff995677');rect(x+w*.22,y-12,w*.45,13,col);
 line(x+w*.4,y-70,x+w*.4,y,col,3);rect(x+w*.4-2,y-71,5,4,'#ffd194');
 for(let u=9;u<w-6;u+=12)for(let v=y+8;v<590;v+=13)if(rand()<.39)rect(x+u,v,6,rand()*6+1,rand()<.62?'#ffaf74aa':'#28182e55');
 if(rand()<.45)rect(x+w-16,y+12,6,57,'#ff4932');x+=w+rand()*16
 }}
 for(let x of [214,1140]){rect(x,130,20,430,'#2e1c2c');rect(x-49,172,124,9,ink)}
 for(let k=0;k<4;k++){g.beginPath();g.moveTo(-10,166+k*12);g.quadraticCurveTo(695,390+k*14,1450,121+k*4);g.strokeStyle=ink;g.lineWidth=k+1;g.stroke()}
 for(let y=0;y<600;y+=5)for(let x=y%2*3;x<W;x+=6)rect(x,y,1.4,1.4,'#160d2144')
 });
 deck=layer(()=>{
 rect(0,0,W,114,ink);rect(0,113,W,12,'#422636');rect(0,127,W,5,ink)
 for(let x of [0,1370]){
 rect(x,0,70,620,ink);rect(x+12,0,9,613,'#523345');
 for(let y=224;y<580;y+=56)poly('#c14327',x,y,x+70,y+32,x+70,y+55,x,y+23)
 }
 for(let x of [0,1440]){let d=x?-1:1;poly(ink,x,103,x+340*d,103,x,340);line(x,360,x+330*d,130,ink,8);line(x,367,x+300*d,157,red,3)}
 for(let x of [300,920]){rect(x,115,220,8,'#ffdbc2');rect(x,123,220,45,grad(123,45,'#ffbc7666','#ff993300'))}
 rect(0,584,W,55,ink);rect(0,523,W,9,ink);
 for(let x=0;x<W;x+=96)rect(x,527,6,76,ink)
 rect(0,607,W,203,grad(607,203,'#713943','#342335','#1a1423'));
 for(let i=-12;i<=12;i++)line(720+i*72,607,720+i*186,810,'#110f1c',3)
 for(let y of [611,636,684,762]){rect(0,y,W,4,'#100d1b');rect(0,y+4,W,2,'#cf76604d')}
 for(let i=0;i<1000;i++){let x=rand()*W;rect(x,609+rand()*200,rand()*70,rand()*3,Math.abs(x-830)<174?'#ff845535':'#ffb18614')}
 for(let x=-40;x<W;x+=47)poly('#ea5938',x,612,x+31,612,x+17,625,x-14,625)
 rect(0,734,W,4,'#ea59389a');rect(0,742,W,2,'#ea593880');
 })
}
function station(t){
 g.drawImage(city,0,0);
 const train=1510-((t+1)%13)*602;
 if(train>-3900)for(let j=0;j<7;j++){
 let x=train+530*j;if(x>1440||x<-530)continue;
 rect(x,351,525,211,'#261b2b');rect(x,358,525,8,red);rect(x,464,525,13,'#8d3439');
 for(let i=0;i<8;i++)rect(x+9+i*65,385,53,61,grad(385,61,'#cb5651','#ffce89'));
 rect(x+216,373,91,165,'#492736');rect(x+223,385,77,62,'#ffad65');rect(x+259,374,5,164,ink)
 }
 g.drawImage(deck,0,0);
 rect(77,168,223,88,ink);rect(77,168,8,88,red);label('03',99,233,68,paper,'left');label(tr('ANDÉN','PLATFORM'),175,202,23,paper,'left');label('>>>',175,238,36,red,'left');
 for(let i=0;i<105;i++){let x=((i*431+t*(28+i%20))%1500)-30,y=(i*73+t*(31+i%21))%810;line(x,y,x+3+i%6,y-2,'#ffd592aa',1+i%2)}
}

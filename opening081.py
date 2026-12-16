from pathlib import Path
import re,base64,json
p=Path('output')
s=(p/'FLESH_CODE_Inicio_v07.html').read_text()
def data(f):return base64.b64encode(Path(f).read_bytes()).decode()
src=json.loads(re.search(r'const musicSources=(.*?);\n',s)[1])
src['select']='data:audio/mpeg;base64,'+data('output/Still_Pulse.mp3')
s=re.sub('const musicSources=.*?;\n','const musicSources='+json.dumps(src)+';\n',s).replace('Prototype 07','FLESH//CODE'.replace('FLESH//CODE','0.8.1')).replace('UI BUILD 0.7','0.8.1').replace('select:.41','select:.32')
letters={
'F':'M0 17L17 0H94L80 23H29V40H77L63 61H29V95L0 110Z',
'L':'M0 0H29V77H90L75 100H0Z',
'E':'M0 0H94L80 22H28V39H79L66 59H28V78H92L78 100H0Z',
'S':'M19 0H101L85 23H28V37L89 46V81L70 100H-9L6 77H60V64L0 55V19Z',
'H':'M0 0H29V39H61V0H90V100H61V61H29V100H0Z',
'C':'M18 0H99L83 23H30V77H96L80 100H0V18Z',
'O':'M18 0H95V82L77 100H0V18ZM29 23V77H65V23Z',
'D':'M0 0H75L96 21V80L76 100H0ZM29 23V77H59L66 70V30L59 23Z'}
logo='<svg viewBox="0 0 1010 164" aria-hidden="true" fill="currentColor" fill-rule="evenodd"><g transform="translate(40 32) skewX(-13)">'
for l,x in zip('FLESHCODE',[0,92,177,270,370,559,656,759,863]):
 logo+=f'<path transform="translate({x} 0)" d="{letters[l]}"/>'
logo+='''<path class="slashes" fill="#ff3921" d="M452 128L507 -18L534 -28L481 116ZM490 131L545 -18L575 -31L519 117Z"/></g></svg>'''
s=s.replace('<body>','''<body><div id="opening" aria-label="FLESH//CODE"><div>'''+logo+'''</div></div>
<svg width="0" height="0" style="position:absolute" aria-hidden="true"><defs>
<filter id="ink" color-interpolation-filters="sRGB"><feColorMatrix type="saturate" values="0"/><feComponentTransfer><feFuncR type="table" tableValues=".025 .035 .15 .78 .99 1 1 1"/><feFuncG type="table" tableValues=".025 .024 .024 .085 .20 .43 .77 .93"/><feFuncB type="table" tableValues=".025 .024 .022 .03 .08 .25 .61 .8"/></feComponentTransfer></filter>
<filter id="paper" color-interpolation-filters="sRGB"><feColorMatrix type="saturate" values="0"/><feComponentTransfer><feFuncR type="table" tableValues=".03 .04 .09 .44 .82 .99 1"/><feFuncG type="table" tableValues=".025 .03 .06 .35 .72 .91 .96"/><feFuncB type="table" tableValues=".02 .03 .06 .29 .59 .8 .88"/></feComponentTransfer></filter></defs></svg>''')
s=re.sub('<h1 class="logo">.*?</h1>','<h1 class="logo" aria-label="FLESH//CODE">'+logo+'</h1>',s)
s=s.replace('<div class="mark">FLESH<b>//</b>CODE</div>','<div class="mark" aria-label="FLESH//CODE">'+logo+'</div>')
s=s.replace('assets[0].body','assets[0].portrait').replace('assets[2].body','assets[2].portrait')
s=s.replace('START · ENTER','START').replace('class="key">↵','class="key">ENTER')
s=s.replace('Activa el sonido para escuchar el tema de inicio.','♪  Activar música').replace('Enable sound to hear the title theme.','♪  Enable music')
s=s.replace('<div class="hint" id="audioHint" role="status"></div>','<button class="hint" id="audioHint"></button>')
s=s.replace("if(e.target.matches('.pick:focus-visible", "if(e.target.matches('#audioHint:focus-visible,.pick:focus-visible")
s=s.replace("if(sound&&!audioReady&&!e.target.closest('button'))","if(sound&&!audioReady&&!e.target.closest('button,#opening'))")
s=s.replace("if(sound&&e.key!=='Enter'", "if(!document.getElementById('opening')&&sound&&e.key!=='Enter'")
s=s.replace("choose(0,false);audioUI();beginMusic();", """choose(0,false);audioUI();
$('audioHint').onclick=()=>{toggleAudio();$('audioHint').blur()};
const opening=$('opening'), gameRoot=$('game');
gameRoot.inert=true;
function enterTitle(){if(!opening.isConnected)return;opening.remove();gameRoot.inert=false;gameRoot.classList.add('revealed');beginMusic()}
opening.addEventListener('click',enterTitle);
window.addEventListener('keydown',e=>{if(opening.isConnected&&['Enter','Escape',' '].includes(e.key)){e.preventDefault();e.stopImmediatePropagation();enterTitle()}},true);
setTimeout(enterTitle,matchMedia('(prefers-reduced-motion: reduce)').matches?1100:6850);""")
s=s.replace("const prev=screen;screen=s;", "const prev=screen;screen=s;document.body.classList.remove('p2');")
s=s.replace("const two=mode===1,second=first!==null;","const two=mode===1,second=first!==null;document.body.classList.toggle('p2',second);")
s=s.replace('</style>',"""@font-face{font-family:Barlow;src:url(data:font/ttf;base64,"""+data('BarlowCondensed_700Bold.ttf')+""") format('truetype');font-weight:100 1000;font-display:swap}
:root{--white:#fff1da;--cyan:#ff5236;--pink:#ff3921;--accent:#ff4a2d!important;--bg:#080706}
body,#game{background:#090807}body{font-family:Barlow,sans-serif}#opening{position:fixed;inset:0;background:black;color:var(--white);z-index:1000;display:grid;place-items:center;cursor:pointer;animation:exitInk 6.85s both;overflow:hidden}
#opening div{width:min(77vw,126vh);animation:print 6.85s both}
#opening svg,.mark svg,.logo svg{display:block;width:100%}
@keyframes print{0%,14%{opacity:0;clip-path:inset(49% 0 51%)}17%{opacity:1;clip-path:inset(45% 0);transform:scaleX(1.12)}21%{clip-path:inset(0);transform:scaleX(.99)}25%,40%{opacity:1;clip-path:inset(0);transform:scale(1)}96%,100%{opacity:0;transform:scale(1.045)}}
@keyframes exitInk{0%,98%{opacity:1}100%{opacity:0}}
#game[inert]{visibility:hidden}
.scan,.gridbg,.slants,.track,.eyebrow,#titleScreen .tag,#titleScreen .footer,.hint[data-t],.slice:nth-child(3),.giantnum,.fighter small,.counter,#code{display:none}
#titleScreen{background:#090807;overflow:hidden;display:none}
#titleScreen.active{display:flex}
#titleScreen .topbar{position:absolute;right:0;top:0;border:none}
.topbar,.footer{border-color:#fff0d632;color:#d6cbb9}
.mark{width:clamp(132px,16vw,260px)}
.mini,.secondary{background:#090807ec;color:var(--white);border:1px solid #f5e5d068;font:700 14px Barlow;letter-spacing:.09em}
.titlewrap{display:block;min-height:max(100dvh,460px);padding:0}
.titleart{inset:0 0 42%;background:#ff3921;z-index:0;clip-path:polygon(0 0,100% 0,100% 91%,0 100%)}
.titleart:after{background:radial-gradient(circle,#10090055 .8px,transparent 1.1px) 0 0/4px 4px,linear-gradient(0deg,#090807 0%,transparent 23%,transparent 90%,#08040450)}
.slice,.slice:nth-child(1),.slice:nth-child(2){transform:none;inset:0 auto 0 0;width:57%;border:0;background:#090807;clip-path:polygon(0 0,100% 0,77% 100%,0 100%)}
.slice:nth-child(2){left:auto;right:0;width:55%;clip-path:polygon(23% 0,100% 0,100% 100%,0 100%)}
.slice img,.slice:nth-child(2) img{width:128%;height:100%;bottom:auto;top:0;left:-11%;transform:none;object-fit:cover;object-position:50% 18%;filter:url(#ink);animation:none}
.slice:nth-child(2) img{transform:scaleX(-1);object-position:50% 11%;filter:url(#paper)}
.revealed .titleart{animation:unfold .65s cubic-bezier(.2,.7,.1,1) both}
@keyframes unfold{from{transform:scaleY(.04);opacity:0}to{transform:scaleY(1);opacity:1}}
.titlecopy{position:absolute;top:54%;left:50%;width:100%;transform:translate(-50%,-50%);text-align:center;height:0}
.logo{width:min(85vw,140vh);margin:0 auto;transform:translateY(-50%);filter:drop-shadow(0 5px 0 #090807) drop-shadow(0 -3px 1px #090807);position:absolute;left:0;right:0}
.sub{margin:auto;padding:0 12px;max-width:none;color:#ddcfba;font:700 clamp(13px,1.32vw,22px) Barlow;letter-spacing:.24em;position:absolute;top:min(7.6vw,12vh);width:100%}
.start,.start:hover{position:absolute;left:50%;transform:translateX(-50%);top:24vh;margin:0;clip-path:polygon(5% 0,100% 0,95% 100%,0 100%);padding:10px 42px;white-space:nowrap;background:#ff3e22;color:#0a0806;font:700 clamp(21px,3.8vh,38px)/1.2 Barlow;letter-spacing:.13em;animation:none;transition:background .2s}
.start:hover,.start:focus-visible{background:var(--white)}
.key{font:700 13px Barlow;letter-spacing:.08em;border-radius:3px}
#audioHint{display:block;position:absolute;top:calc(24vh + clamp(51px,5vh,64px) + 12px);left:50%;transform:translateX(-50%);margin:0;padding:7px 13px;border:none;background:none;color:#f1e2cd;font:700 16px Barlow;white-space:nowrap;letter-spacing:.08em}
#menuScreen{background:#0b0908}
#modeImage{filter:url(#ink);mask-image:linear-gradient(105deg,transparent 12%,black 39%);object-position:50% 26%}
.modecopy h1,.sectionhead h1,.pick,.stageinfo h2,.fighter span,.primary{font-family:Barlow;font-style:normal;letter-spacing:.01em}
.modecopy h1{font-size:clamp(36px,6vw,108px);line-height:.93}
.pick{border:0;border-bottom:1px solid #eadbc648;transform:none;background:#0d0b099c;color:#eedeca;font-size:clamp(23px,3vw,48px);padding:1.65vh 4%}
.pick[aria-pressed=true]{background:#ff4024;transform:translateX(2%);color:#090807;clip-path:polygon(0 0,100% 0,95% 100%,0 100%)}
.pick[aria-pressed=true]:after{background:#090807;box-shadow:9px 0 #090807;right:9%}
#modeInfo,.stageinfo p{color:#eddfcd;font:16px/1.35 Arial,sans-serif}
.stage{background:linear-gradient(116deg,#23120e 0 21%,#b02919 21% 23%,#170f0d 23% 26%,#ab2a18 26%);border:0}
.ghost{filter:grayscale(1);mix-blend-mode:multiply;opacity:.54;width:100%;height:100%}
.stageinfo{background:linear-gradient(transparent,#090807ed 65%);padding-top:90px}
.stagehead b{background:#080706;color:var(--white);border:none;font:700 16px Barlow}
.fighter{background:#13110f;border:none}
.fighter img{filter:grayscale(1) sepia(.27) brightness(.83);transform:scale(1.12)}
.fighter.selected img,.fighter:hover img{transform:scale(1.12)}
.fighter.selected{box-shadow:0 0 0 3px #ff3e22;border:none}
.fighter:after{background:linear-gradient(transparent 55%,#090807 100%)}
.fighter span{font-size:clamp(14px,1.55vw,23px);color:#fff5e6}
.p2 .fighter.selected:before{content:'P2'}
.primary,.secondary{font-size:16px}.primary{background:#ff4326}
.footer,.stageinfo .confirmnote,.tag{font:700 14px Barlow;letter-spacing:.07em}
@media(max-aspect-ratio:4/5){.slice img,.slice:nth-child(2) img{width:100%;left:0;object-position:61% 40%}.slice:nth-child(2) img{object-position:59% 36%}.titleart{bottom:43%}.logo{width:97vw}.sub{top:12vw;font-size:14px;letter-spacing:.12em}.start{top:20vh}#audioHint{top:calc(20vh + 62px)}.stageinfo{padding-top:40px}.stageinfo p{font-size:13px}.pick{font-size:24px}.mark{width:32vw}}
@media(max-height:550px){.titlewrap{min-height:max(100dvh,340px)}.start{top:23vh;font-size:19px;padding:6px 26px}#audioHint{top:calc(23vh + 37px);font-size:14px}.sub{top:11.5vh;font-size:12px}.modecopy h1{font-size:28px}.pick{font-size:19px}.primary,.secondary{padding:6px;font-size:13px}.stageinfo p,#modeInfo{font-size:13px}.stageinfo{padding-top:32px}.footer{font-size:11px}}
@media(prefers-reduced-motion:reduce){#opening div{clip-path:none}}
</style>""")
(p/'FLESH_CODE_Inicio_v081.html').write_text(s)

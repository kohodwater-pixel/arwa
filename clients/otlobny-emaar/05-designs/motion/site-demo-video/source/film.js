// Deterministic film: render(t) sets every property from t alone. Preview: open index.html (plays in real time); ?t=12.3 freezes a frame.
const $=id=>document.getElementById(id),cl=(x,a=0,b=1)=>Math.min(b,Math.max(a,x)),lerp=(a,b,k)=>a+(b-a)*k;
const P=(t,a,b)=>cl((t-a)/(b-a)),out=k=>1-Math.pow(1-k,4),io=k=>k<.5?4*k*k*k:1-Math.pow(-2*k+2,3)/2;
const order=[...new Set(LINES.map(l=>l.scene))];
const SC=order.map((n,i)=>({n,s:i?LINES.find(l=>l.scene===n).start-LEAD:0}));
const TOTAL=LINES[LINES.length-1].end+TAIL;SC.forEach((s,i)=>{s.e=i<SC.length-1?SC[i+1].s:TOTAL;s.d=s.e-s.s});
window.FILM={total:TOTAL,scenes:SC};
const A='assets/site/',CY=905,el=(h,p)=>{const d=document.createElement('div');d.innerHTML=h;const e=d.firstElementChild;p.appendChild(e);return e};
const HEADER='<img class="hdr" src="'+A+'header.png" style="width:412px">';
// --- phone window: crop c={x,y,w,h} in page css px is shown in a box of W px width
class Phone{constructor(p,pages){this.w=el('<div class="win"></div>',p);this.pg={};
  for(const n of pages){const im=n==='home'?`<img src="${A}home_a.png" style="top:78px;width:412px"><img src="${A}home_q.png" style="top:6324px;width:412px">`:`<img src="${A}${n}.png" style="top:78px;width:412px">`;
    this.pg[n]=el(`<div class="page">${im}<div class="hl" style="opacity:0"></div></div>`,this.w)}
  this.h=el(HEADER,this.w)}
  set({W,c,cy=CY,hdr=1,op=1,dy=0,z=1,page,next,push=0}){const s=W/c.w,H=c.h*s;this.s=s;this.c=c;this.x=540-W/2;this.y=cy-H/2+dy;
    Object.assign(this.w.style,{width:W+'px',height:H+'px',left:this.x+'px',top:this.y+'px',opacity:op,transform:`scale(${z})`,borderRadius:'34px',visibility:op>0?'visible':'hidden'});
    for(const n in this.pg){const on=n===page?-push*.3:n===next&&push>0?1-push:null,e=this.pg[n];e.style.visibility=on===null?'hidden':'inherit';
      if(on!==null){const k=n===next?{x:0,y:c.ny??0}:c;e.style.transform=`translate(${(-k.x*s)-on*412*s}px,${-k.y*s}px) scale(${s})`;e.style.zIndex=n===next?2:1;e.style.filter=n===page&&push?`brightness(${1-push*.5})`:'none'}}
    this.h.style.transform=`translateY(${-(1-hdr)*90*s}px) scale(${s})`;this.h.style.zIndex=3}
  pt(x,y){return[this.x+(x-this.c.x)*this.s,this.y+(y-this.c.y)*this.s]}
  hl(n,b,o){const e=this.pg[n].querySelector('.hl');Object.assign(e.style,{left:b[0]+'px',top:b[1]+'px',width:b[2]+'px',height:b[3]+'px',opacity:o})}}
// --- wide window: the site's own hero video running behind its own hero text
const FR={hero1:194,hero2:151},IM={};
class Wide{constructor(p,v){this.v=v;this.w=el('<div class="win"></div>',p);
  this.p=el(`<div class="page"><canvas width="1600" height="1320" style="top:88px;width:800px;height:660px"></canvas><img src="${A}wide_hero.png" style="top:88px;width:800px"><img src="${A}wide_intro.png" style="top:748px;width:800px"></div>`,this.w);
  this.cx=this.p.querySelector('canvas').getContext('2d');this.h=el(`<img class="hdr" src="${A}wide_header.png" style="width:800px">`,this.w)}
  set({W,h,y,cy=CY,op=1,dy=0,z=1,ft}){const s=W/800,H=h*s;Object.assign(this.w.style,{width:W+'px',height:H+'px',left:540-W/2+'px',top:cy-H/2+dy+'px',opacity:op,transform:`scale(${z})`,borderRadius:'30px',visibility:op>0?'visible':'hidden'});
    if(op<=0)return;this.p.style.transform=`translateY(${-y*s}px) scale(${s})`;this.h.style.transform=`scale(${s})`;
    const im=IM[this.v][cl(Math.floor(ft*30),0,FR[this.v]-1)],r=1320/im.height,w=im.width*r;this.cx.drawImage(im,(1600-w)/2,0,w,1320)}}
// --- build
const root=$('scenes'),G={};
for(const s of SC){const g=el('<div class="abs" style="inset:0"></div>',root);G[s.n]=g;
  g.H=el(`<div class="head" style="top:${s.n==='end'?300:112}px${s.n==='intro'?';font-size:98px':''}">${HEADS[s.n].map(x=>`<div class="ln"><div>${x}</div></div>`).join('')}</div>`,g);
  if(s.n==='intro'||s.n==='end')g.L=el(`<img class="abs" src="assets/otlobny-emaar_logo_wordmark-reversed_ar_v01.svg">`,g);
  if(s.n==='hero')g.W=new Wide(g,'hero1');
  if(['maintenance','cleaning','contracting','workforce'].includes(s.n))g.P=new Phone(g,['home',s.n]);
  if(s.n==='cleaning')g.W=new Wide(g,'hero2');
  if(s.n==='more')g.P=new Phone(g,['home']);
  if(s.n==='end'){g.U=el('<div id="url">otlobny.net</div>',g);g.P=new Phone(g,['home'])}}
const PH=590,PW=650; // phone window: 412x590 css px at 650 px wide
const full=(y,ny)=>({x:0,y,w:412,h:PH,ny}),mix=(a,b,k)=>({x:lerp(a.x,b.x,k),y:lerp(a.y,b.y,k),w:lerp(a.w,b.w,k),h:lerp(a.h,b.h,k),ny:b.ny??a.ny});
const cur={};function cursor(x,y,o,tap){cur.x=x;cur.y=y;cur.o=o;cur.tap=tap}
function service(g,s,u,i,mode){const C=MAP.home.cards[i],b=C.box,ph=g.P,d=s.d,sl=s.n==='cleaning'?.62:1;const T=x=>x*d*sl; // fractions of the scene
  const y0=b[1]-760,y1=b[1]-195,en=out(P(u,.05,.65)),scroll=lerp(y0,y1,io(P(u,.1,T(.27))));
  const card={x:b[0],y:b[1],w:b[2],h:b[3]},tapT=T(.53),pu=io(P(u,mode==='card'?tapT+.38:tapT+.12,mode==='card'?tapT+.88:tapT+.62));
  let c=full(scroll,0),W=PW,hdr=1;
  if(mode==='card'){const k=io(P(u,T(.27),T(.40)))*(1-io(P(u,tapT+.02,tapT+.5)));c=mix(c,card,k);W=lerp(PW,960,k);hdr=1-cl(k*2)}
  const ds=io(P(u,tapT+.9,d*sl-.2));let ny=lerp(0,mode==='card'?150:130,ds);
  let page='home',next=s.n,push=pu;
  if(pu>=1){page=s.n;next=null;push=0;c=full(ny);
    if(mode!=='card'){const box=mode==='steps'?{x:12,y:78+598,w:388,h:270}:{x:12,y:78+333,w:388,h:268};const k=io(P(u,tapT+.95,tapT+1.75));c=mix(full(0),box,k);W=lerp(PW,960,k);hdr=1-cl(k*2)}}
  c.ny=0;
  const ex=s.n==='cleaning'?P(u,d*.62-.1,d*.62+.25):P(u,d-.3,d);
  ph.set({W,c,hdr,page,next,push,op:cl(en*1.4)*(1-ex),dy:(1-en)*220-ex*60,z:lerp(.94,1,en)});
  const near=P(u,T(.36),T(.40));ph.hl('home',b,near);
  const a=C.a,tx=a[0]+a[2]-48,ty=a[1]+a[3]*.55;const[px,py]=ph.pt(tx,ty),k=io(P(u,T(.30),T(.48)));
  cursor(lerp(930,px,k),lerp(1500,py,k),P(u,T(.30),T(.36))*(1-P(u,tapT+.1,tapT+.3)),(u-tapT))}
function render(t){t=cl(t,0,TOTAL-.001);cur.o=0;
  $('g1').style.transform=`translate(${-520+160*Math.sin(t*.21)}px,${620+120*Math.cos(t*.17)}px)`;
  $('g2').style.transform=`translate(${480+150*Math.cos(t*.19)}px,${1180+110*Math.sin(t*.23)}px)`;
  $('g1').style.left=$('g2').style.left='0';$('g1').style.top=$('g2').style.top='0';
  for(const s of SC){const g=G[s.n],u=t-s.s,on=t>=s.s&&t<s.e;g.style.visibility=on?'visible':'hidden';g.style.display=on?'block':'none';if(!on)continue;
    const last=s.n==='end',ex=last?0:P(u,s.d-.3,s.d);
    [...g.H.children].forEach((l,i)=>{const k=out(P(u,.08+i*.12,.68+i*.12));l.firstChild.style.transform=`translateY(${(1-k)*112-io(ex)*112}%)`});
    if(s.n==='intro'){const k=out(P(u,.15,1.0)),w=lerp(560,760,k)+u*7;Object.assign(g.L.style,{width:w+'px',left:540-w/2+'px',top:CY-w*.405/2-ex*50+'px',opacity:P(u,.15,.6)*(1-ex)})}
    if(s.n==='hero'){const k=out(P(u,.05,.7));g.W.set({W:1000,h:486,y:lerp(262,640,io(P(u,s.d*.5,s.d*.74))),cy:CY,op:cl(k*1.4)*(1-ex),dy:(1-k)*220-ex*60,z:lerp(.94,1,k),ft:u})}
    if(s.n==='maintenance')service(g,s,u,0,'card');
    if(s.n==='cleaning'){service(g,s,u,1,'card');const a=s.d*.62,k=out(P(u,a+.05,a+.65));g.W.set({W:1000,h:486,y:262,op:cl(k*1.4)*(1-ex),dy:(1-k)*220-ex*60,z:lerp(.94,1,k),ft:(u-a)+.25})}
    if(s.n==='contracting')service(g,s,u,2,'steps');
    if(s.n==='workforce')service(g,s,u,3,'perks');
    if(s.n==='more'){const k=out(P(u,.05,.65)),C=MAP.home.cards,stops=[4,5,8].map(i=>C[i].box[1]-195);let y=C[3].box[1]-195;
      [[.06,.20],[.36,.50],[.64,.82]].forEach(([a,b],i)=>y=lerp(y,Math.min(stops[i],MAP.home.a[1]-PH),io(P(u,a*s.d,b*s.d))));
      g.P.set({W:PW,c:full(y),page:'home',op:cl(k*1.4)*(1-ex),dy:(1-k)*220-ex*60,z:lerp(.94,1,k)})}
    if(last){const k=out(P(u,.05,.8));Object.assign(g.L.style,{width:'420px',left:'330px',top:108+(1-k)*30+'px',opacity:P(u,.05,.5)});
      const q=out(P(u,.35,.95));g.U.style.top='478px';g.U.style.opacity=P(u,.35,.7);g.U.style.transform=`translateX(-50%) scale(${lerp(.8,1,q)})`;
      const w=out(P(u,.15,.9)),B=MAP.home.els['.hero .button'],tp=1.75;
      // the jump between hero and form passes only over sections that loaded (the projects photos are skipped)
      const k2=P(u,tp+.15,tp+.95),yy=k2<.5?lerp(226,226+900,Math.pow(k2*2,2.2)):lerp(6324-64-90,6324-64,out(k2*2-1));
      g.P.set({W:PW,c:{x:0,y:yy,w:412,h:475},cy:1010,page:'home',op:cl(w*1.4),dy:(1-w)*260,z:lerp(.95,1,w)});
      const bl=Math.max(0,1-Math.abs(k2-.5)*4);g.P.pg.home.style.filter=bl>0?`blur(${(bl*9).toFixed(2)}px)`:'none';
      const[px,py]=g.P.pt(B[0]+B[2]*.45,B[1]+B[3]*.6),m=io(P(u,.9,tp-.15));cursor(lerp(930,px,m),lerp(1560,py,m),P(u,.9,1.15)*(1-P(u,tp+.1,tp+.3)),u-tp)}}
  // cursor + tap
  const c=$('cur'),r=$('rip'),tp=cur.tap??-1,pr=cur.o?1-.16*(P(tp,-.1,0)-P(tp,0,.16)):1;c.style.opacity=cur.o;c.style.transform=`translate(${cur.x-10}px,${cur.y-4}px) scale(${pr})`;
  const rk=P(tp,0,.45);r.style.opacity=rk>0&&rk<1?1-rk:0;r.style.transform=`translate(${cur.x-75}px,${cur.y-75}px) scale(${lerp(.2,1.15,out(rk))})`;
  caption(t)}
let capId=-1;const wt=w=>w.replace(/[^\u0621-\u064Aa-z]/g,'').length+1.5;
function caption(t){const pill=$('pill');const l=LINES.find((l,i)=>t>=l.start-.12&&t<(LINES[i+1]&&LINES[i+1].scene===l.scene?LINES[i+1].start-.12:l.scene==='end'?TOTAL:l.end+.18));
  if(!l){pill.style.opacity=0;return}
  if(capId!==l.id){capId=l.id;pill.innerHTML=l.text.split(' ').map(w=>/[a-z]/.test(w)?`<span dir="ltr">${w}</span>`:`<span>${w}</span>`).join(' ')}
  const first=LINES.find(x=>x.scene===l.scene).id===l.id,lastL=![...LINES].some(x=>x.scene===l.scene&&x.id>l.id);
  pill.style.opacity=(first?P(t,l.start-.12,l.start+.08):1)*(lastL&&l.scene!=='end'?1-P(t,l.end+.03,l.end+.18):1);
  const sp=[...pill.children],tot=sp.reduce((a,s)=>a+wt(s.textContent),0);let a=l.start;
  for(const s of sp){const d=(l.end-l.start)*wt(s.textContent)/tot;s.style.color=t<a?'':t<a+d?'#7BE3A3':'#fff';a+=d}}
window.ready=(async()=>{await document.fonts.load('700 50px Tajawal','ا');await document.fonts.load('800 50px Tajawal','ا');
  await Promise.all([...document.images].map(i=>i.decode()));
  for(const k in FR)IM[k]=await Promise.all([...Array(FR[k])].map(async(_,i)=>{const im=new Image();im.src=`assets/${k}/${String(i+1).padStart(3,'0')}.jpg`;await im.decode();return im}));
  const q=new URLSearchParams(location.search);if(q.has('t'))render(+q.get('t'));else if(!q.has('render')){const z=performance.now();(function f(){render(((performance.now()-z)/1000)%TOTAL);requestAnimationFrame(f)})()}else render(0);return TOTAL})();

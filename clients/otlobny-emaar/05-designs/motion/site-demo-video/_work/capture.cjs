// Captures the live site otlobny.net (mobile 412 px @3x, tablet 800 px @2x). Run: NODE_PATH=$(npm root -g) node capture.cjs
const {chromium}=require('playwright'),fs=require('fs'),path=require('path');
const out=path.join(__dirname,'../source/assets/site');
const settle=async p=>{await p.evaluate(async()=>{for(let y=0;y<document.documentElement.scrollHeight;y+=400){scrollTo(0,y);await new Promise(r=>setTimeout(r,120))}scrollTo(0,0);await document.fonts.ready});await p.waitForTimeout(700)};
// the floating chat button and the sticky header are handled separately
const css='.chat-fab,.chat{display:none!important}.site-header{position:static!important}*{transition:none!important;animation:none!important}';
(async()=>{const b=await chromium.launch(),m={};
 const c=await b.newContext({viewport:{width:412,height:860},deviceScaleFactor:3,isMobile:true,hasTouch:true,locale:'ar-SA'});const p=await c.newPage();
 const shot=async(name)=>{await p.addStyleTag({content:css});await settle(p);
  m[name]=await p.evaluate(()=>{const o={h:document.documentElement.scrollHeight,cards:[],els:{}};const r=e=>{const q=e.getBoundingClientRect();return[q.left,q.top+scrollY,q.width,q.height].map(v=>+v.toFixed(1))};
   document.querySelectorAll('.service-card').forEach(e=>o.cards.push({box:r(e),a:r(e.querySelector('a'))}));
   for(const s of['.site-header','.hero','.hero .button','#services','#projects','#partners','#quote','.quote-form','.quote-form button','.service-page','.service-page .button','footer','h1','.eyebrow'])
    {const e=document.querySelector(s);if(e)o.els[s]=r(e)}
   o.bad=[...document.images].filter(i=>!i.naturalWidth).map(i=>i.src);return o});
  return m[name].h};
 await p.goto('https://otlobny.net/',{waitUntil:'load'});let h=await shot('home');
 await p.screenshot({path:out+'/header.png',fullPage:true,clip:{x:0,y:0,width:412,height:78}});
 const E=m.home.els;const top=78,end=Math.ceil(E['#projects'][1]);
 await p.screenshot({path:out+'/home_a.png',fullPage:true,clip:{x:0,y:top,width:412,height:end-top}});m.home.a=[top,end];
 const q=Math.floor(E['#quote'][1]);await p.screenshot({path:out+'/home_q.png',fullPage:true,clip:{x:0,y:q,width:412,height:h-q}});m.home.q=[q,h];
 for(const s of['maintenance','cleaning','contracting','workforce']){await p.goto('https://otlobny.net/?service='+s,{waitUntil:'load'});const hh=await shot(s);await p.screenshot({path:`${out}/${s}.png`,fullPage:true,clip:{x:0,y:78,width:412,height:hh-78}})}
 const c2=await b.newContext({viewport:{width:800,height:900},deviceScaleFactor:2,locale:'ar-SA'});const w=await c2.newPage();
 await w.goto('https://otlobny.net/',{waitUntil:'load'});await w.addStyleTag({content:css});await w.waitForTimeout(1500);
 m.wide=await w.evaluate(()=>{const r=e=>{const q=e.getBoundingClientRect();return[q.left,q.top+scrollY,q.width,q.height]};return{header:r(document.querySelector('.site-header')),hero:r(document.querySelector('.hero')),eyebrow:r(document.querySelector('.hero .eyebrow')),h1:r(document.querySelector('.hero h1')),btn:r(document.querySelector('.hero .button'))}});
 await w.screenshot({path:out+'/wide_header.png',fullPage:true,clip:{x:0,y:0,width:800,height:m.wide.header[3]}});
 await w.screenshot({path:out+'/wide_intro.png',fullPage:true,clip:{x:0,y:748,width:800,height:420}});
 await w.addStyleTag({content:'.hero video{display:none!important}html,body,.hero,main{background:transparent!important}'});
 const H=m.wide.hero;await w.screenshot({path:out+'/wide_hero.png',fullPage:true,omitBackground:true,clip:{x:0,y:H[1],width:800,height:H[3]}});
 m.cyan=await w.evaluate(()=>getComputedStyle(document.documentElement).getPropertyValue('--cyan'));
 fs.writeFileSync(out+'/map.json',JSON.stringify(m,null,1));console.log(JSON.stringify(m));await b.close()})()

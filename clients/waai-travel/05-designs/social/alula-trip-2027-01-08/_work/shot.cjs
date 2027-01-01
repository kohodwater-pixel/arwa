const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();const n=process.cwd()+'/waai-travel_trip-post_alula_ar_v01';
for(const s of [1,2]){const c=await b.newContext({viewport:{width:1080,height:1350},deviceScaleFactor:s});const p=await c.newPage();await p.goto('file://'+n+'.html');await p.evaluate(()=>document.fonts.ready);
if(s==1)console.log(await p.evaluate(()=>JSON.stringify([...document.querySelectorAll('h1,.date,.lab,.m,img')].map(e=>{const r=document.createRange();r.selectNodeContents(e);const q=(e.tagName=='IMG'?e:r).getBoundingClientRect();return [e.className,q.x|0,q.y|0,q.right|0,q.bottom|0]}))+document.fonts.check('900 20px Cairo')));
await p.screenshot({path:n+(s==2?'@2x':'')+'.png'})}await b.close()})()

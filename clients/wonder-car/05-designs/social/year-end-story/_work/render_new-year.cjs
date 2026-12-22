const {chromium}=require('playwright'),path=require('path');(async()=>{const b=await chromium.launch(),d=path.resolve(__dirname,'../..');
for(const f0 of ['year-end-story/wonder-car_year-end-story_all-packages#_ar_v03','year-end-wash-polish/wonder-car_year-end-story_wash-polish#_ar_v01'])for(const v of ['','-light']){let t=[];for(const n of ['','_new-year'])for(const s of n?[1,2]:[1]){
const f=d+'/'+f0.replace('#',v+n),p=await b.newPage({viewport:{width:1080,height:1920},deviceScaleFactor:s});p.on('requestfailed',r=>console.log('FAILED',r.url()));await p.goto('file://'+f+'.html');await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(300);
if(s==1)t.push(await p.evaluate(()=>{document.querySelectorAll('.scene text').forEach(e=>e.dataset.y=1);return [...document.querySelectorAll('.story>div')].map(e=>e.innerText).join('|')}));
if(n)await p.screenshot({path:f+(s==2?'@2x':'')+'.png'});await p.close()}console.log(f0,v,'text same as original:',t[0]===t[1])}await b.close()})()

const {chromium}=require('playwright'),path=require('path');(async()=>{const b=await chromium.launch(),d=path.resolve(__dirname,'..');
for(const v of ['','-light'])for(const s of [1,2]){const p=await b.newPage({viewport:{width:1080,height:1920},deviceScaleFactor:s});p.on('requestfailed',r=>console.log('FAILED',r.url()));
const f=d+`/wonder-car_year-end-story_wash-polish${v}_ar_v01`;await p.goto('file://'+f+'.html');await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(300);if(s==1)console.log(JSON.stringify(await p.evaluate(()=>document.body.innerText)));
await p.screenshot({path:f+(s==2?'@2x':'')+'.png'});await p.close()}await b.close()})()

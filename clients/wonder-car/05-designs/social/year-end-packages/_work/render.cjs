const {chromium}=require('playwright'),path=require('path');(async()=>{const b=await chromium.launch(),d=path.resolve(__dirname,'..');
for(const n of ['thermal','economy','silver','gold','diamond'])for(const s of [1,2]){const p=await b.newPage({viewport:{width:1080,height:1350},deviceScaleFactor:s});
p.on('requestfailed',r=>console.log('FAILED',r.url()));
const f=d+`/wonder-car_year-end-package_${n}_ar_v01`;await p.goto('file://'+f+'.html');await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(300);await p.screenshot({path:f+(s==2?'@2x':'')+'.png'});await p.close()}await b.close()})()

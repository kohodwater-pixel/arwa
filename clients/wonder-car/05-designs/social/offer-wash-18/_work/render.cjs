const {chromium}=require('playwright');const path=require('path');
(async()=>{const b=await chromium.launch();const dir=path.resolve(__dirname,'..');
for(const v of process.argv.slice(2)){
 for(const s of [1,2]){
  const p=await b.newPage({viewport:{width:1080,height:1350},deviceScaleFactor:s});
  await p.goto('file://'+dir+`/wonder-car_offer-post_${v}_ar_v01.html`);
  await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(400);
  const out= s==1? `${dir}/wonder-car_offer-post_${v}_ar_v01.png` : `${dir}/wonder-car_offer-post_${v}_ar_v01@2x.png`;
  await p.screenshot({path:out,clip:{x:0,y:0,width:1080,height:1350}});await p.close();
 }}
await b.close();})();

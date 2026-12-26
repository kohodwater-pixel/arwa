const {chromium}=require('playwright');const path=require('path');
(async()=>{const b=await chromium.launch();for(const sc of [1,2]){const p=await b.newPage({viewport:{width:1080,height:1920},deviceScaleFactor:sc});
await p.goto('file://'+path.resolve(__dirname,'../wonder-car_story_clean-background_v01.html'));await p.waitForTimeout(800);
await p.screenshot({path:path.resolve(__dirname,'../wonder-car_story_clean-background_v01'+(sc==2?'@2x':'')+'.png')});}await b.close();})();

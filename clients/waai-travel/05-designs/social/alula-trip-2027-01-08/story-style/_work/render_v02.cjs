const {chromium}=require('playwright');const path=require('path');const n='waai-travel_trip-story_alula_ar_v02';
(async()=>{const b=await chromium.launch();for(const sc of [1,2]){const p=await b.newPage({viewport:{width:1080,height:1920},deviceScaleFactor:sc});
await p.goto('file://'+path.resolve(__dirname,'..',n+'.html'));await p.waitForTimeout(1200);
await p.screenshot({path:path.resolve(__dirname,'..',n+(sc==2?'@2x':'')+'.png')});}await b.close();})();

const {chromium}=require('playwright'),path=require('path');(async()=>{const b=await chromium.launch(),d=path.resolve(__dirname,'..');
const F=v=>d+`/wonder-car_story-offer_template-${v}_ar_v01`;
const open=async(v,s)=>{const p=await b.newPage({viewport:{width:1080,height:1920},deviceScaleFactor:s});p.on('requestfailed',r=>console.log('FAILED',r.url()));await p.goto('file://'+F(v)+'.html');await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(300);return p};
for(const v of ['empty','year-end-headline'])for(const s of [1,2]){const p=await open(v,s);if(s==1)console.log(v,'text:',JSON.stringify(await p.evaluate(()=>document.body.innerText.trim())));await p.screenshot({path:F(v)+(s==2?'@2x':'')+'.png'})}
// INTERNAL overflow test only, dummy filler
for(const three of [0,1]){const p=await open('empty',1);const r=await p.evaluate(three=>{const t=(i,h)=>document.getElementById(i).innerHTML=h;
t('headline','<span>'+(three?'نص تجريبي<br>نص تجريبي طويل<br>نص تجريبي':'نص تجريبي<br>للاختبار فقط')+'</span>');if(three)document.getElementById('headline').classList.add('three');
t('tag','نص تجريبي');t('offer-title','نص تجريبي');t('offer-sub','<span>سطر تجريبي للاختبار<br>سطر تجريبي للاختبار</span>');t('discount','00%');t('package-title','عنوان تجريبي');
for(let i=1;i<9;i++)t('row-'+i,'بند تجريبي للاختبار وهو طويل');for(let i=1;i<4;i++){t(`price-${i}-label`,'فئة تجريبية');t(`price-${i}-value`,'0000')}
t('badge','<span>نص<br>تجريبي</span>');t('contacts','<span>0000000000<br>0000000000<br>0000000000</span>');
const h=document.getElementById('headline');h.innerHTML='<span>'+h.innerHTML+'</span>';
const out=[];for(const e of document.querySelectorAll('[id]')){if(e.closest('svg'))continue;const g=document.createRange();g.selectNodeContents(e);const a=g.getBoundingClientRect(),q=(e.className=='row-text'?e.closest('.row'):e).getBoundingClientRect();if(a.left<q.left-1||a.right>q.right+1||a.top<q.top-1||a.bottom>q.bottom+1)out.push([e.id,Math.round(a.width),Math.round(a.height),Math.round(q.width),Math.round(q.height)])}return out},three);
console.log('overflow',JSON.stringify(r));await p.screenshot({path:__dirname+`/INTERNAL-TEST_dummy-text_${three?3:2}-lines.png`})}
await b.close()})()

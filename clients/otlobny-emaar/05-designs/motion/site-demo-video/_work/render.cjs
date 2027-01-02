// NODE_PATH=$(npm root -g) node render.cjs <framesDir> [t1,t2,...]  — all frames (4 workers) or test stills
const {chromium}=require('playwright'),path=require('path'),fs=require('fs');
(async()=>{const out=process.argv[2],ts=process.argv[3]&&process.argv[3].split(',').map(Number);fs.mkdirSync(out,{recursive:true});
 const N=ts?1:4,b=await Promise.all([...Array(N)].map(()=>chromium.launch()));const url='file://'+path.join(__dirname,'../source/index.html')+'?render';
 await Promise.all(b.map(async(br,i)=>{const p=await br.newPage({viewport:{width:1080,height:1920}});p.on('pageerror',e=>console.log('ERR',e.message));p.on('requestfailed',r=>console.log('FAIL',r.url()));
  await p.goto(url);const T=await p.evaluate(()=>window.ready);const n=Math.round(T*30);if(!i)console.log('total',T,'frames',n,JSON.stringify(await p.evaluate(()=>FILM.scenes)));
  const list=ts?ts.map(t=>Math.round(t*30)):[...Array(n).keys()].slice(Math.floor(i*n/N),Math.floor((i+1)*n/N));
  for(const f of list){await p.evaluate(t=>render(t),f/30);await p.screenshot({path:`${out}/${String(f).padStart(5,'0')}.jpg`,type:'jpeg',quality:96})}await br.close()}))})()

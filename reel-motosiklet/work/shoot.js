const {chromium}=require('playwright');const path=require('path');
(async()=>{const [mode,...ts]=process.argv.slice(2);
const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1920},deviceScaleFactor:1});
await p.goto('file://'+path.resolve(__dirname,'index.html'));await p.evaluate(()=>window.ready);
const fs=require('fs');
if(mode==='stills'){for(const t of ts){await p.evaluate(t=>render(+t),t);await p.screenshot({path:`stills/t${t}.jpg`,type:'jpeg',quality:80})}}
else{fs.mkdirSync('frames',{recursive:true});const N=+(process.env.N||600);for(let f=+(process.env.START||0);f<N;f++){await p.evaluate(t=>render(t),f/30);await p.screenshot({path:`frames/f${String(f).padStart(4,'0')}.jpg`,type:'jpeg',quality:94})}}
await b.close()})();

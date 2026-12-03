const {chromium}=require('playwright');const fs=require('fs');const http=require('http');const path=require('path');
const types={'.html':'text/html','.js':'text/javascript','.png':'image/png'};
const srv=http.createServer((q,r)=>{const f=path.join(__dirname,decodeURIComponent(q.url.split('?')[0]));fs.readFile(f,(e,d)=>{if(e){r.writeHead(404);r.end();return}r.writeHead(200,{'Content-Type':types[path.extname(f)]||'application/octet-stream'});r.end(d)})}).listen(0);
(async()=>{const port=srv.address().port;const [mode,...ts]=process.argv.slice(2);
const b=await chromium.launch({args:['--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']});
const p=await b.newPage({viewport:{width:1080,height:1920},deviceScaleFactor:1});
p.on('console',m=>console.log('console:',m.text()));p.on('pageerror',e=>console.log('ERR',e.message));
await p.goto(`http://localhost:${port}/index.html`);await p.waitForFunction(()=>window.ready,null,{timeout:120000});
if(mode==='stills'){fs.mkdirSync('stills',{recursive:true});for(const t of ts){await p.evaluate(t=>render(+t),t);await p.screenshot({path:`stills/t${t}.jpg`,type:'jpeg',quality:80})}}
else{fs.mkdirSync('frames',{recursive:true});const [a,bb]=[+(ts[0]||0),+(ts[1]||540)];const t0=Date.now();
 for(let f=a;f<bb;f++){await p.evaluate(t=>render(t),f/30);await p.screenshot({path:`frames/f${String(f).padStart(4,'0')}.jpg`,type:'jpeg',quality:93});if(f%30==0)console.log('frame',f,((Date.now()-t0)/1000).toFixed(0)+'s')}}
await b.close();srv.close()})();

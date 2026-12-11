const {chromium}=require('/opt/node22/lib/node_modules/playwright');
const http=require('http'),fs=require('fs'),path=require('path');
const srv=http.createServer((q,r)=>{const f=path.join('/tmp/work/site',q.url.split('?')[0].split('#')[0]==='/'?'index.html':q.url.split('#')[0]);try{r.end(fs.readFileSync(f))}catch(e){r.statusCode=404;r.end()}}).listen(8765);
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1280,height:900}});
const errs=[];p.on('pageerror',e=>errs.push(e.message));p.on('console',m=>{if(m.type()==='error')errs.push(m.text())});
for(const t of ['empresas','kpis','radar','mapa','acionista']){await p.goto('http://localhost:8765/#'+t);await p.waitForTimeout(600);await p.screenshot({path:`/tmp/work/${t}.png`,fullPage:true});}
await p.setViewportSize({width:390,height:800});await p.goto('http://localhost:8765/#mapa');await p.waitForTimeout(500);await p.screenshot({path:'/tmp/work/mob.png',fullPage:true});
console.log('errs',errs);await b.close();srv.close();})();

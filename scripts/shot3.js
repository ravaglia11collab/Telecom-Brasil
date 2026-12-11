const {chromium}=require('/opt/node22/lib/node_modules/playwright');
const http=require('http'),fs=require('fs'),path=require('path');
const srv=http.createServer((q,r)=>{let u=q.url.split('?')[0].split('#')[0];if(u==='/')u='/index.html';try{r.end(fs.readFileSync(path.join('/tmp/work/site',u)))}catch(e){r.statusCode=404;r.end()}}).listen(8766);
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1280,height:900}});
const errs=[];p.on('pageerror',e=>errs.push(e.message));p.on('console',m=>{if(m.type()==='error')errs.push(m.text())});
for(const t of ['empresas','valuation','mercado','qualidade','noticias','mudancas']){await p.goto('http://localhost:8766/#'+t);await p.waitForTimeout(1000);await p.screenshot({path:`/tmp/work/v3_${t}.png`,fullPage:true});}
console.log("pre",errs);await p.goto('http://localhost:8766/#mapa');await p.waitForTimeout(3000);
await p.screenshot({path:'/tmp/work/v3_map0.png'});console.log('mid',errs);await p.click('[data-s="c"]');await p.waitForTimeout(1000);await p.screenshot({path:'/tmp/work/v3_mapc.png'});
await p.selectOption('#ufsel','SP');await p.waitForTimeout(800);await p.click('#cv',{position:{x:200,y:200}});await p.waitForTimeout(400);await p.screenshot({path:'/tmp/work/v3_mapcsp.png',fullPage:true});
console.log('errs',errs);await b.close();srv.close();})();

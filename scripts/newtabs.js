/* ---------- Múltiplos ---------- */
const pxEdit={};
function valuation(){
  const V=D.mult,C=Object.keys(V.cos);
  const calc=c=>{const o=V.cos[c],px=pxEdit[c]??o.px,mc=px*o.sh;return {px,mc,pl:mc/o.ll,ev:(mc+o.nd)/o.ebitda,eval:(mc+o.ndx)/o.ebitdaal,dy:o.div/mc*100,fcf:o.fcf/mc*100}};
  const M=[['pl','P/L (lucro 12 meses)','x'],['ev','EV/EBITDA com arrendamentos','x'],['eval','EV/EBITDA sem arrendamentos (EBITDA-AL)','x'],['dy','Dividend yield 2026','%'],['fcf','FCF yield','%']];
  const R=Object.fromEntries(C.map(c=>[c,calc(c)]));
  const P=$('#p-valuation');
  P.innerHTML=`<div class="wrap"><h2>Vivo negocia com prêmio sobre a TIM no lucro; a TIM paga mais yield</h2>
  <p class="sub">Múltiplos sobre os últimos 12 meses (4T25 a 3T26) com preço de fechamento de ${esc(V.asof)}. Mude o preço para simular: tudo recalcula.</p>
  <div class="ctl">${C.map(c=>`<label style="color:${col(c)};font-weight:700">${c} R$ <input type="number" step="0.01" min="0" data-px="${c}" value="${(pxEdit[c]??V.cos[c].px).toFixed(2)}" style="width:7em"></label>`).join('')}<button class="btn" id="pxreset">Voltar ao preço de ${esc(V.asof)}</button></div>
  ${legend(C)}
  <div class="g2">${M.map(([k,l,u])=>`<div><h3 id="mult-${k}">${esc(l)}</h3><div class="fig sm" id="mf-${k}"></div></div>`).join('')}
   <div><h3>Valor de mercado e dívida (R$ bi)</h3><div class="scroll"><table><thead><tr><th></th>${C.map(c=>`<th>${c}</th>`).join('')}</tr></thead><tbody>
   <tr><td>Preço (R$)</td>${C.map(c=>`<td>${nf(R[c].px,2)}</td>`).join('')}</tr>
   <tr><td>Valor de mercado</td>${C.map(c=>`<td>${nf(R[c].mc/1000,1)}</td>`).join('')}</tr>
   <tr><td>Dívida líquida c/ arrendamentos</td>${C.map(c=>`<td>${nf(V.cos[c].nd/1000,1)}</td>`).join('')}</tr>
   <tr><td>Dívida líquida s/ arrendamentos</td>${C.map(c=>`<td>${nf(V.cos[c].ndx/1000,1)}</td>`).join('')}</tr>
   <tr><td>EBITDA 12m</td>${C.map(c=>`<td>${nf(V.cos[c].ebitda/1000,1)}</td>`).join('')}</tr>
   <tr><td>EBITDA-AL 12m (aprox.)</td>${C.map(c=>`<td>${nf(V.cos[c].ebitdaal/1000,1)}</td>`).join('')}</tr>
   <tr><td>Lucro 12m</td>${C.map(c=>`<td>${nf(V.cos[c].ll/1000,1)}</td>`).join('')}</tr></tbody></table></div></div></div>
  <details open><summary>Como cada número foi calculado</summary>${C.map(c=>`<h3 style="font-size:17px;margin-top:10px">${c}</h3><ul class="note">${V.cos[c].n.map(x=>`<li>${esc(x)}</li>`).join('')}</ul>`).join('')}<p class="note">${esc(V.fwd)}</p></details>
  ${srcBlock(V.srcs)}</div>`;
  M.forEach(([k,l,u])=>barChart($('#mf-'+k),{cats:C,series:[{n:l,c:'var(--Outros)',v:C.map(c=>R[c][k])}].map(se=>se),yfmt:v=>u==='x'?nf(v,0)+'x':nf(v,0)+'%',tfmt:v=>u==='x'?nf(v,1)+'x':pct(v)}));
  C.forEach((c,i)=>M.forEach(([k])=>{const r=$('#mf-'+k+' svg').querySelectorAll('rect')[i];if(r)r.setAttribute('fill',col(c))}));
  P.querySelectorAll('[data-px]').forEach(inp=>inp.onchange=()=>{const v=parseFloat(inp.value);if(v>0){pxEdit[inp.dataset.px]=v;valuation()}});
  $('#pxreset').onclick=()=>{for(const k in pxEdit)delete pxEdit[k];valuation()};
}

/* ---------- Mercado: portabilidade, planos, MVNOs ---------- */
let planF='Todos';
function mercado(){
  const Pt=D.port,PL=D.plans,MV=A.mvno,x=MV.months.map(mlab);
  const ops=Object.keys(Pt.net),ytd=Object.entries(Pt.ytd);
  const mxY=Math.max(...ytd.map(r=>Math.abs(r[1])));
  const rows=PL.rows.filter(r=>planF==='Todos'||r[1]===planF).sort((a,b)=>a[3]-b[3]);
  const mxP=Math.max(...PL.rows.map(r=>r[3]));
  const phN=['Surf','Brisanet','Algar','Vero','Unifique','Telecall'],m2N=['Datora','Surf','Algar','Telecall','Next Level','1NCE'];
  $('#p-mercado').innerHTML=`<div class="wrap"><h2>A TIM perdeu 1,2 milhão de linhas na portabilidade em 2026; a Claro ganhou 738 mil</h2>
  <p class="sub">Saldo de portabilidade numérica móvel (linhas recebidas menos perdidas). ${esc(Pt.mkt)}</p>
  <div class="g2"><div><h3 id="port-ytd">Saldo acumulado jan–set/2026 (mil linhas)</h3>
   <div class="bars" style="margin-top:10px">${ytd.map(([o,v])=>`<div class="bar"><span>${esc(o.split(' (')[0])}</span><span class="tr" style="justify-content:${v<0?'flex-end':'flex-start'}"><i style="width:${Math.abs(v)/mxY*100}%;background:${col(o.startsWith('Regionais')?'Brisanet':o)}"></i></span><em>${v>0?'+':''}${nf(v)} mil</em></div>`).join('')}</div>
   <p class="note">Regionais = Brisanet, Unifique e Surf somadas. Vivo: +84 mil em jan–jul, +5 mil em set; agosto não publicado.</p></div>
  <div><h3 id="port-mes">Saldo por período (mil linhas)</h3>${legend(ops)}<div class="fig sm" id="pt1"></div></div></div>
  <ol class="note">${Pt.notes.map(n=>`<li>${esc(n)}</li>`).join('')}</ol>${srcBlock(Pt.srcs)}
  <h2 style="margin-top:40px" id="planos">Planos: TIM é a mais barata no controle; Vivo cobra mais no pós, com conteúdo junto</h2>
  <p class="sub">Preço de vitrine em ${esc(PL.city)}, coletado em ${esc(PL.asof)}. Barra = R$ por mês; ao lado, quanto custa cada GB.</p>
  <div class="ctl"><div class="seg" role="group" aria-label="Tipo de plano">${['Todos','Controle','Pós'].map(t=>`<button data-pf="${t}" aria-pressed="${t===planF}">${t}</button>`).join('')}</div></div>
  <div class="bars">${rows.map(r=>`<div class="bar" style="grid-template-columns:minmax(0,17em) minmax(0,1fr) 9.5em"><span><b style="color:${col(r[0])}">${r[0]}</b> ${esc(r[2])}</span><span class="tr"><i style="width:${r[3]/mxP*100}%;background:${col(r[0])}"></i></span><em>R$ ${nf(r[3],2)} · ${nf(r[3]/r[4],2)}/GB</em></div>`).join('')}</div>
  <ul class="note">${PL.notes.map(n=>`<li>${esc(n)}</li>`).join('')}</ul>${srcBlock(PL.srcs)}
  <h2 style="margin-top:40px" id="mvnos">MVNOs e regionais: Surf lidera as virtuais; Brisanet já passa de 1,2 milhão de linhas</h2>
  <p class="sub">Linhas por empresa na base da Anatel, jan/2021 a ${mlab(A.lastm)}. A NuCel (Nubank) e outras marcas que usam a licença de uma grande aparecem dentro dessa grande, por isso não estão aqui; muitas marcas virtuais (como Correios Celular) rodam sobre a Surf.</p>
  <div class="g2"><div><h3 id="mvno-ph">Telefones (mil linhas)</h3>${legend(phN)}<div class="fig" id="mv1"></div></div>
  <div><h3 id="mvno-m2m">M2M e IoT (mil linhas)</h3>${legend(m2N)}<div class="fig" id="mv2"></div></div></div>
  <p class="note">Algar e Brisanet têm rede própria (não são MVNO), mas competem no mesmo espaço regional.</p>
  ${srcBlock(['anaDA','nucel'])}</div>`;
  const P=$('#p-mercado');
  P.querySelectorAll('[data-pf]').forEach(b=>b.onclick=()=>{planF=b.dataset.pf;mercado()});
  barChart($('#pt1'),{cats:Pt.months,series:ops.map(o=>({n:o,v:Pt.net[o]})),yfmt:v=>nf(v),tfmt:v=>(v>0?'+':'')+nf(v)+' mil'});
  const pal=n=>({'1NCE':'var(--Desktop)','Next Level':'var(--Starlink)'}[n]);
  lineChart($('#mv1'),{x,series:phN.map(n=>({n,v:MV.ph[n].map(v=>v/1e3)})),yMin:0,yfmt:v=>nf(v),tfmt:v=>nf(v)+' mil'});
  lineChart($('#mv2'),{x,series:m2N.map(n=>({n,v:MV.m2m[n].map(v=>v/1e3)})),yMin:0,yfmt:v=>nf(v),tfmt:v=>nf(v)+' mil'});
}

/* ---------- Qualidade e cobertura ---------- */
let qSvc='m';
function qualidade(){
  const Rc=A.rec,B=['Vivo','Claro','TIM'],base=qSvc==='m'?A.mov:A.bl;
  const accOf=(o,mo)=>{const i=base.months.indexOf(mo);if(i<0)return null;return qSvc==='m'?base.ph[o][i]:base.t[o][i]};
  const months=Rc.months.filter(mo=>base.months.includes(mo));
  const ops=qSvc==='m'?B:[...B,'Oi/Nio'];
  const ser=ops.map(o=>({n:o,v:months.map(mo=>{const a=accOf(o,mo),r=(Rc[qSvc][o]||[])[Rc.months.indexOf(mo)];return a&&r!=null?r/a*1e5:null})}));
  const roll=ser.map(se=>({n:se.n,v:se.v.map((_,i)=>{if(i<2)return null;const w=se.v.slice(i-2,i+1);return w.some(v=>v==null)?null:w.reduce((a,b)=>a+b,0)/3})}));
  const cob=A.cob.nat,snaps=Object.keys(cob).sort();
  const last=ser.map(se=>se.v.at(-1));
  $('#p-qualidade').innerHTML=`<div class="wrap"><h2>Reclamações por cliente caíram desde 2021; na cobertura 5G, a TIM chegou a mais cidades</h2>
  <p class="sub">Reclamações registradas na Anatel por 100 mil acessos, média móvel de 3 meses. Normalizar pelo tamanho da base é o que permite comparar operadoras de portes diferentes.</p>
  <div class="ctl"><div class="seg" role="group" aria-label="Serviço"><button data-q="m" aria-pressed="${qSvc==='m'}">Móvel (pós + pré)</button><button data-q="b" aria-pressed="${qSvc==='b'}">Banda larga</button></div></div>
  ${legend(ops)}<h3 id="rec-taxa">Reclamações por 100 mil acessos por mês</h3><div class="fig tall" id="q1"></div>
  <p class="note">Último mês com base de acessos: ${mlab(months.at(-1))}. ${ops.map((o,i)=>`${o} ${nf(last[i],0)}`).join(' · ')}.</p>
  <h3 style="margin-top:24px" id="rec-temas">O que mais gera reclamação em 2026 (${qSvc==='m'?'móvel':'banda larga'})</h3>
  <div class="g2">${B.map(o=>{const t=Rc.top[qSvc+'|'+o]||[],mx=t.length?t[0][1]:1;return `<div><h3 style="font-size:17px;color:${col(o)}">${o}</h3><div class="bars">${t.map(([a,v])=>`<div class="bar" style="grid-template-columns:minmax(0,14em) minmax(0,1fr) 5em"><span>${esc(a)}</span><span class="tr"><i style="width:${v/mx*100}%;background:${col(o)}"></i></span><em>${nf(v/1e3,1)} mil</em></div>`).join('')}</div></div>`}).join('')}</div>
  <p class="note">Acumulado de jan a ${mlab(Rc.months.at(-1))}. Inclui só os registros classificados como reclamação.</p>
  ${srcBlock(['anaRec','anaDA'])}
  <h2 style="margin-top:40px" id="cobertura">Cobertura: 4G está em quase todo lugar; 5G cobre cerca de 70% da população</h2>
  <p class="sub">% dos moradores cobertos, ponderado pela população de cada município, em cada levantamento da Anatel. O número abaixo de cada barra é a quantidade de municípios com algum 5G.</p>
  ${legend(['Todas',...B].map(o=>o))}
  <div class="g2"><div><h3 id="cob-5g">5G, % da população coberta</h3><div class="fig" id="q2"></div></div><div><h3 id="cob-4g">4G, % da população coberta</h3><div class="fig" id="q3"></div></div></div>
  <div class="scroll"><table><thead><tr><th>Municípios com 5G</th>${snaps.map(s=>`<th>${mlab(s)}</th>`).join('')}</tr></thead><tbody>${['Todas','VIVO','CLARO','TIM'].map(o=>`<tr><td>${o==='Todas'?'Qualquer operadora':o[0]+o.slice(1).toLowerCase()}</td>${snaps.map(s=>`<td>${cob[s][o]&&cob[s][o]['5G']?nf(cob[s][o]['5G'][1]):'—'}</td>`).join('')}</tr>`).join('')}</tbody></table></div>
  <p class="note">"Todas" = qualquer operadora. A queda da Vivo entre dez/24 e set/25 está assim na base da Anatel e precisa ser conferida (pode ser mudança de método ou de declaração). O mapa por município tem a camada "Cobertura 5G".</p>
  ${srcBlock(['anaCob'])}</div>`;
  $('#p-qualidade').querySelectorAll('[data-q]').forEach(b=>b.onclick=()=>{qSvc=b.dataset.q;qualidade()});
  lineChart($('#q1'),{x:months.map(mlab),series:roll,yMin:0,yfmt:v=>nf(v),tfmt:v=>nf(v,1)});
  const cs=(t)=>[['Todas','Todas'],['Vivo','VIVO'],['Claro','CLARO'],['TIM','TIM']].map(([n,k])=>({n,v:snaps.map(s=>cob[s][k]&&cob[s][k][t]?cob[s][k][t][0]:null)}));
  barChart($('#q2'),{cats:snaps.map(mlab),series:cs('5G'),yfmt:v=>nf(v,0)+'%',tfmt:v=>pct(v)});
  barChart($('#q3'),{cats:snaps.map(mlab),series:cs('4G'),yfmt:v=>nf(v,0)+'%',tfmt:v=>pct(v)});
}

/* ---------- Notícias ---------- */
let nF='Todas';
function noticias(){
  const N=D.news,cos=['Todas',...new Set(N.map(n=>n[4]))];
  const list=N.filter(n=>nF==='Todas'||n[4]===nF);
  $('#p-noticias').innerHTML=`<div class="wrap"><h2>Notícias do setor: regulação de espectro e resultados do 3T26 dominam</h2>
  <p class="sub">Seleção de manchetes de fontes abertas, mais recentes primeiro. Atualizada junto com os dados do site.</p>
  <div class="ctl"><div class="seg" role="group" aria-label="Empresa">${cos.map(c=>`<button data-n="${esc(c)}" aria-pressed="${c===nF}">${esc(c)}</button>`).join('')}</div></div>
  <ol style="list-style:none;padding:0;margin:0">${list.map(n=>`<li style="display:grid;grid-template-columns:6.5em minmax(0,1fr);gap:12px;padding:12px 0;border-bottom:1px solid var(--line)"><span class="note" style="margin:0">${esc(n[0].split('-').reverse().join('/'))}<br><b style="color:${col(n[4])}">${esc(n[4])}</b></span><span><a href="${esc(n[2])}" target="_blank" rel="noopener" style="font-size:18px">${esc(n[1])}</a><br><span class="note">${esc(n[3])} · ${esc(new URL(n[2]).hostname.replace('www.',''))}</span></span></li>`).join('')}</ol>
  <p class="note">Quer acompanhar um tema ou fonte específica? Comente aqui que eu incluo.</p></div>`;
  $('#p-noticias').querySelectorAll('[data-n]').forEach(b=>b.onclick=()=>{nF=b.dataset.n;noticias()});
}


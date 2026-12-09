const {test,expect}=require('./fixtures');
const {execFileSync}=require('node:child_process');
const NOW=new Date('2026-12-08T17:00:00Z');
async function metrics(page,{real=true,net='instagram',data={}}={}){
 await page.clock.setFixedTime(NOW);
 await page.addInitScript(({real,net,data})=>{
  window.__coReal=real;
  if(real){
   window.__coNets={[net]:'ok'};
   window.__coMotor={ok:true,metricas:{[net]:data},estadoMetricas:()=>({summary:'Lectura simulada',empty:'',stale:false})};
  }
 },{real,net,data});
 if(process.env.CO_METRICS_BASELINE==='1')await page.route('**/Metricas.dc.html',r=>r.fulfill({contentType:'text/html',body:execFileSync('git',['show','5324c1b:plataforma/v2/Metricas.dc.html'],{encoding:'utf8'})}));
 await page.route('**/qa-metrics.html',r=>r.fulfill({contentType:'text/html',body:'<!doctype html><html><head><script defer src="./support.js"></script></head><body><x-dc><dc-import name="Metricas"></dc-import></x-dc><script type="text/x-dc" data-dc-script>class Component extends DCLogic { renderVals() { return {}; } }</script></body></html>'}));
 await page.goto('/qa-metrics.html');
 const view=page.locator('[data-sc-name="Metricas"]');
 await expect(view.getByRole('heading',{name:/Métricas/})).toBeVisible();
 return view;
}
const card=(view,label)=>view.getByText(label,{exact:true}).locator('xpath=ancestor::div[1]').first();
test('T8-followers-only-uses-reading-dates-and-explains-unknowns',async({page,qa})=>{
 const view=await metrics(page,{data:{al:Date.parse('2026-12-07T17:00:00Z'),fuente:'navegador',seguidores:4321,totales:{publicaciones:12}}});
 await expect(card(view,'Seguidores')).toContainText('4.321');
 await expect(card(view,'Ganados')).toContainText('—');
 await expect(view).toContainText('Aún no tengo todos los números de seguidores');
 await expect(view).toContainText('Aún no tengo todos los números de guardados y compartidos');
 await expect(view).toContainText('8 de nov');await expect(view).toContainText('7 de dic');
 await expect(view).not.toContainText('27 de oct');await expect(view).not.toContainText('25 de nov');
 await expect(view).not.toContainText('Promedio 0');
 expect(qa.pageErrors).toEqual([]);
});
test('T8-youtube-complete-keeps-measured-zero-and-period',async({page,qa})=>{
 const view=await metrics(page,{net:'youtube',data:{al:Date.parse('2026-12-05T17:00:00Z'),fuente:'navegador',seguidores:1234,totales:{seguidores_ganados:80,seguidores_perdidos:10,guardados:0,compartidos:12,vistas:9876,alcance:300,publicaciones:2},serie:Array.from({length:30},(_,i)=>({fecha:new Date(Date.UTC(2026,10,6+i)).toISOString().slice(0,10),seguidores_ganados:0}))}});
 await expect(view).toContainText(/YouTube sumó\s+80\s+seguidores nuevos, se fueron\s+10\s+y el neto fue\s+70/);
 await expect(view).toContainText(/juntaron\s+0\s+me gusta y\s+12\s+compartidos/);
 await expect(card(view,'Guardados').locator(':scope > span').nth(1)).toHaveText('0');
 await expect(card(view,'Vistas')).toContainText('6 de nov – 5 de dic');
 await expect(view).toContainText('Promedio 0 al día');
 expect(qa.pageErrors).toEqual([]);
});
test('T8-all-null-falls-back-to-today-without-invented-zeros',async({page,qa})=>{
 const view=await metrics(page,{data:{al:null,seguidores:null,totales:{seguidores_ganados:null,seguidores_perdidos:null,guardados:null,compartidos:null,vistas:null,alcance:null},serie:[{seguidores_ganados:null}],publicaciones:[{titulo:'Publicación sintética',formato:'reel',metricas:{vistas:null,guardados:null,compartidos:null}}]}});
 for(const label of ['Seguidores','Ganados','Guardados','Compartidos','Vistas','Alcance'])await expect(card(view,label).first()).toContainText('—');
 await expect(view).toContainText('9 de nov');await expect(view).toContainText('8 de dic');
 await expect(view).not.toContainText(/sumó\s+0|neto fue\s+0|Promedio 0/);
 await expect(view.locator('[title="0 seguidores"]')).toHaveCount(0);
 expect(qa.pageErrors).toEqual([]);
});
test('T8-demo-keeps-original-dates-and-values',async({page,qa})=>{
 const view=await metrics(page,{real:false});
 await expect(view).toContainText('27 de oct – 25 de nov');
 await expect(view).toContainText('18.420');
 await expect(view).not.toContainText('Aún no tengo todos los números');
 expect(qa.pageErrors).toEqual([]);
});
test('T8-sparse-series-respects-dates-across-new-year',async({page,qa})=>{
 const view=await metrics(page,{data:{al:Date.parse('2026-01-03T17:00:00Z'),serie:[{fecha:'2026-01-03',seguidores_ganados:0},{fecha:'2025-12-05',seguidores_ganados:4},{fecha:'2025-12-04',seguidores_ganados:999}]}});
 await expect(view).toContainText('5 de dic');await expect(view).toContainText('3 de ene');
 await expect(view.locator('[title="Sin dato"]')).toHaveCount(28);
 await expect(view.locator('[title="4 seguidores"]')).toHaveCount(1);
 await expect(view.locator('[title="0 seguidores"]')).toHaveCount(1);
 await expect(view.locator('[title="999 seguidores"]')).toHaveCount(0);
 await expect(view).toContainText('Promedio 2 por día medido');
 expect(qa.pageErrors).toEqual([]);
});

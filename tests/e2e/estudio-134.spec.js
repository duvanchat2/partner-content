const { test, expect } = require('./fixtures');
const path=require('node:path');
const HOUR=3600000;
const order=(id,estado='curso',extra={})=>({id,agente:'editor',estado,texto:`Edita <datos_archivo>${id}.mp4</datos_archivo>`,creado:new Date().toISOString(),...extra});
const preview=(pid,extra={})=>({pid,n:1,formato:'reel',titulo:pid,preview:'/_blob/preview-test',aprobacion:'pendiente',...extra});
async function studio(page,{editor={},pedidos=[],piezas=[]}={}){
 await page.route('**/_blob/preview-test',r=>r.fulfill({contentType:'video/mp4',path:path.join(__dirname,'vendor/preview-test.mp4')}));
 await page.addInitScript(({editor,pedidos,piezas})=>{
  window.__coReal=true;
  window.__coMotor={vivo:{estado:{items:{editor}}},pedidos,piezas};
 },{editor,pedidos,piezas});
 await page.route('**/qa-studio.html',r=>r.fulfill({contentType:'text/html',body:'<!doctype html><html><head><script defer src="./support.js"></script></head><body><x-dc><dc-import name="Estudio de video"></dc-import></x-dc><script type="text/x-dc" data-dc-script>class Component extends DCLogic { renderVals() { return {}; } }</script></body></html>'}));
 await page.goto('/qa-studio.html');
 const view=page.locator('[data-sc-name="Estudio de video"]');
 await expect(view.getByRole('heading',{name:'Estudio de video',exact:true})).toBeVisible();
 return view;
}
test('T7-idle-editor-hides-46h-old-unlinked-steps',async({page,qa})=>{
 const view=await studio(page,{editor:{estado:'libre',at:Date.now()-46*HOUR,hecho:8,total:8,pasos:Array.from({length:8},(_,i)=>({t:`Paso viejo ${i}`}))}});
 await expect(view.getByRole('region',{name:'Progreso del Editor'})).toContainText('Último trabajo hace 2 días');
 await expect(view).not.toContainText('Paso viejo');await expect(view).not.toContainText(/\d+ de \d+ pasos/);
 expect(qa.pageErrors).toEqual([]);
});
test('T7-current-editor-keeps-each-orders-steps-separate',async({page,qa})=>{
 const view=await studio(page,{pedidos:[order('clip-a'),order('clip-b')],editor:{estado:'trabajando',at:Date.now()-3*60000,hecho:2,total:4,pasos:[{pedido:'clip-a',t:'Paso exclusivo A'},{pedido:'clip-b',t:'Paso exclusivo B'},{t:'Paso sin vínculo'}]}});
 const a=view.getByRole('region',{name:'Video clip-a.mp4',exact:true}),b=view.getByRole('region',{name:'Video clip-b.mp4',exact:true});
 await expect(a).toContainText('Paso exclusivo A');await expect(a).not.toContainText('Paso exclusivo B');
 await expect(b).toContainText('Paso exclusivo B');await expect(b).not.toContainText('Paso exclusivo A');
 await expect(view).not.toContainText('Paso sin vínculo');
 await expect(view.getByRole('region',{name:'Progreso del Editor'})).toContainText('2 de 4 pasos');
 expect(qa.pageErrors).toEqual([]);
});
for(const [label,at] of [['stale',()=>Date.now()-2*HOUR],['missing',()=>undefined]])test('T7-working-editor-'+label+'-timestamp-is-idle',async({page,qa})=>{
 const view=await studio(page,{editor:{estado:'trabajando',at:at(),hecho:1,total:8,pasos:[{t:'Paso que no debe aparecer'}]}});
 const editor=view.getByRole('region',{name:'Progreso del Editor'});
 await expect(editor).not.toContainText('está trabajando');await expect(editor).not.toContainText('de 8 pasos');
 await expect(editor).not.toContainText('Paso que no debe aparecer');
 await expect(editor).toContainText(label==='stale'?'El Editor está libre':'El Editor aún no ha trabajado');
 expect(qa.pageErrors).toEqual([]);
});
test('T7-errors-completed-without-preview-and-piece-linking',async({page,qa})=>{
 const view=await studio(page,{pedidos:[order('clip-error','error',{respuesta:'No se pudo procesar el archivo sintético.'}),order('clip-vacio','hecho'),order('clip-id','hecho'),order('clip-campo','hecho')],piezas:[preview('clip-id-1'),preview('preview-explicita',{pedido:'clip-campo',n:2}),preview('sin-pedido',{n:3})]});
 await expect(view.getByRole('region',{name:'Video clip-error.mp4',exact:true})).toContainText('No se pudo procesar el archivo sintético.');
 await expect(view.getByRole('region',{name:'Video clip-vacio.mp4',exact:true})).toContainText('Este pedido no dejó una vista previa');
 await expect(view.getByRole('region',{name:'Video clip-id.mp4',exact:true}).getByRole('article')).toContainText('clip-id-1');
 await expect(view.getByRole('region',{name:'Video clip-campo.mp4',exact:true}).getByRole('article')).toContainText('preview-explicita');
 const others=view.getByRole('region',{name:'Otros videos',exact:true});
 await expect(others.getByRole('article')).toHaveCount(1);await expect(others).toContainText('sin-pedido');
 expect(qa.pageErrors).toEqual([]);
});
test('T7-upload-controls-status-and-alert-have-accessible-names',async({page,qa})=>{
 const view=await studio(page);
 await page.evaluate(()=>{window.__coMotor.subirVideo=async()=>new Promise(resolve=>window.__finishUpload=resolve);});
 const choose=view.getByRole('button',{name:'Subir video corto',exact:true});
 const chooserEvent=page.waitForEvent('filechooser');await choose.click();
 await (await chooserEvent).setFiles({name:'clip.mp4',mimeType:'video/mp4',buffer:Buffer.from('synthetic')});
 await expect(view.getByRole('button',{name:'Subiendo…',exact:true})).toBeDisabled();
 await expect(view.getByRole('status',{name:'Estado de subida',exact:true})).toContainText('Subiendo');
 await page.evaluate(()=>window.__finishUpload());
 await expect(view.getByRole('status',{name:'Estado de subida',exact:true})).toContainText('Pedido enviado');
 await expect(choose).toBeEnabled();
 await page.evaluate(()=>{window.__coMotor.subirVideo=async()=>{throw Error('Máximo 20 MB');};});
 await view.getByLabel('Elegir video',{exact:true}).setInputFiles({name:'grande.mp4',mimeType:'video/mp4',buffer:Buffer.from('synthetic')});
 await expect(view.getByRole('alert',{name:'Error de subida',exact:true})).toContainText('20 MB');
 expect(qa.pageErrors).toEqual([]);
});

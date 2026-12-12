const { test, expect, CP, client } = require('./fixtures');
const path = require('node:path');
async function assets(page,mode='hold') {
 await page.evaluate(mode=>{const use=window.claude.use;window.__uploadCalls=0;window.claude.use=async name=>name==='assets'?{upload:async file=>{
  window.__uploadCalls++;if(mode==='fail')throw Error('UPLOAD_FAILED');
  if(mode==='hold')await new Promise(r=>window.__finishUpload=r);
  return {id:'preview-test'};
 }}:use(name);},mode);
}
const file={name:'clip.mp4',mimeType:'video/mp4',buffer:Buffer.from('synthetic-video')};
// 0.3.39: la subida directa del Estudio se quitó; los adjuntos del chat se prueban en crudos-0339.spec.js
test('T2-late-preview-progress-approve-and-changes',async({page,qa})=>{
 await page.route('**/_blob/preview-test',r=>r.fulfill({contentType:'video/mp4',path:path.join(__dirname,'vendor/preview-test.mp4')}));
 await qa.boot({docs:{[CP]:client(),[CP+'/piezas/script']:{titulo:'Solo guion',formato:'reel',aprobacion:'pendiente'}}});await qa.go('estudio');
 await expect(page.locator('[data-sc-name="Estudio de video"]')).not.toContainText('Solo guion');
 await qa.put(CP+'/pedidos/qa-video',{agente:'editor',estado:'curso',texto:'Edita <datos_archivo>clip.mp4</datos_archivo>',creado:new Date().toISOString()});
 await qa.put(CP+'/vivo/estado',{items:{editor:{estado:'trabajando',at:Date.now(),hecho:2,total:4,pasos:[{pedido:'qa-video',t:'Subtítulos reales'}]}}});
 await expect(page.locator('body')).toContainText('Subtítulos reales');await expect(page.locator('body')).toContainText('2 de 4');
 const piece={titulo:'Vista propia',pedido:'qa-video',formato:'reel',preview:'/_blob/preview-test',aprobacion:'pendiente',origen:'oficina',version:1};
 await qa.put(CP+'/piezas/video',piece);
 await page.locator('[data-abrir-editor="video"]').click();
 const card=page.getByRole('dialog',{name:'Vista propia'});
 await expect(card.locator('video')).toHaveAttribute('src','/_blob/preview-test');
 await card.locator('video').evaluate(async v=>{v.muted=true;await v.play();});
 await card.getByRole('button',{name:'Aprobar y programar',exact:true}).click();
 await expect.poll(()=>page.evaluate(cp=>window.__qa.data[cp+'/piezas/video'].aprobacion,CP)).toBe('aprobado');
 await qa.put(CP+'/piezas/video',piece);
 await card.getByText('O escríbele al Editor').click();
 await card.getByLabel('Cambios para Vista propia').fill('Corta el comienzo');
 await card.getByRole('button',{name:'Pedir cambios'}).click();
 await expect.poll(()=>page.evaluate(cp=>window.__qa.data[cp+'/piezas/video'].aprobacion,CP)).toBe('cambios');
 expect(await page.evaluate(cp=>window.__qa.data[cp+'/piezas/video'].nota,CP)).toBe('Corta el comienzo');
 expect(await page.evaluate(()=>window.__qa.samples.length)).toBe(0);
 expect(qa.pageErrors).toEqual([]);
});
test('T2-database-failure-does-not-confirm-approval',async({page,qa})=>{
 const piece={titulo:'Vista protegida',formato:'reel',preview:'/_blob/preview-test',aprobacion:'pendiente',origen:'oficina'};
 await qa.boot({docs:{[CP]:client(),[CP+'/piezas/video']:piece}});await qa.go('estudio');
 await page.evaluate(cp=>window.__qa.fail(cp+'/piezas/video'),CP);
 await page.locator('[data-abrir-editor="video"]').click();
 await page.getByRole('dialog',{name:'Vista protegida'}).getByRole('button',{name:'Aprobar y programar',exact:true}).click();
 await expect(page.getByRole('alert',{name:'Error al guardar decisión'})).toContainText('No se pudo guardar');
 expect(await page.evaluate(cp=>window.__qa.data[cp+'/piezas/video'].aprobacion,CP)).toBe('pendiente');
});

test('T2-demo-keeps-video-studio',async({page,qa})=>{
 await qa.boot({real:false});await qa.go('estudio');
 await expect(page.locator('[data-sc-name="Estudio de video"]')).toContainText('Un día en el consultorio');
 await expect(page.locator('[data-sc-name="Estudio de video"]')).not.toContainText('hasta 20 MB');
 expect(qa.pageErrors).toEqual([]);
});

test('T9-editar-el-ultimo-video-de-crudos-sin-subir-nada',async({page,qa})=>{
 await qa.boot();await qa.go('estudio');
 await page.locator('[data-crudos]').click();
 await expect(page.getByRole('status',{name:'Pedido de Crudos'})).toContainText('Pedido enviado');
 await expect.poll(()=>page.evaluate(cp=>Object.keys(window.__qa.data).filter(k=>k.startsWith(cp+'/pedidos/')).map(k=>window.__qa.data[k]).filter(p=>p.agente==='editor'&&p.origen_video==='crudos').length,CP)).toBe(1);
 expect(await page.evaluate(()=>window.__uploadCalls||0)).toBe(0);
 expect(qa.pageErrors).toEqual([]);
});

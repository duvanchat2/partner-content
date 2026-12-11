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
test('T2-upload-waits-for-storage-before-queueing-editor',async({page,qa})=>{
 await qa.boot();await qa.go('estudio');await assets(page);
 await page.getByLabel('Elegir video').setInputFiles(file);
 await expect(page.getByRole('status',{name:'Estado de subida'})).toContainText('Subiendo');
 expect(await page.evaluate(cp=>Object.keys(window.__qa.data).filter(k=>k.startsWith(cp+'/pedidos/')).length,CP)).toBe(0);
 await page.evaluate(()=>window.__finishUpload());
 await expect(page.getByRole('status',{name:'Estado de subida'})).toContainText('Pedido enviado');
 await expect(page.getByRole('region',{name:'Video clip.mp4',exact:true})).toContainText('Esperando al Editor');
 const pedidos=await page.evaluate(cp=>Object.entries(window.__qa.data).filter(([k])=>k.startsWith(cp+'/pedidos/')).map(([,v])=>v),CP);
 expect(pedidos).toHaveLength(1);expect(pedidos[0]).toMatchObject({agente:'editor',destino:'oficina',estado:'nuevo',cadena:['director']});
 expect(pedidos[0].texto).toContain('Adjuntos:\n/_blob/preview-test');
});
test('T2-upload-failure-does-not-create-pedido',async({page,qa})=>{
 await qa.boot();await qa.go('estudio');await assets(page,'fail');await page.getByLabel('Elegir video').setInputFiles(file);
 await expect(page.getByRole('alert',{name:'Error de subida'})).toContainText('No se pudo subir');
 expect(await page.evaluate(cp=>Object.keys(window.__qa.data).filter(k=>k.startsWith(cp+'/pedidos/')).length,CP)).toBe(0);
});
test('T2-large-file-is-not-uploaded-and-explains-the-folder',async({page,qa})=>{
 await qa.boot();await qa.go('estudio');await assets(page,'ok');
 await page.getByLabel('Elegir video').evaluate(el=>{const f=new File(['x'],'big.mp4',{type:'video/mp4'});Object.defineProperty(f,'size',{value:21*1024*1024});const dt=new DataTransfer();dt.items.add(f);el.files=dt.files;el.dispatchEvent(new Event('change',{bubbles:true}));});
 const g=page.getByRole('status',{name:'Video grande'});
 await expect(g).toContainText('pesa 21 MB');
 await expect(g).toContainText('CONTENIDO/Crudos');
 await expect(g).toContainText('Editar mi último video de Crudos');
 await expect(page.getByRole('alert',{name:'Error de subida'})).toHaveCount(0);
 expect(await page.evaluate(()=>window.__uploadCalls)).toBe(0);
});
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
 await card.getByRole('button',{name:'Aprobar',exact:true}).click();
 await expect.poll(()=>page.evaluate(cp=>window.__qa.data[cp+'/piezas/video'].aprobacion,CP)).toBe('aprobado');
 await qa.put(CP+'/piezas/video',piece);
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
 await page.getByRole('dialog',{name:'Vista protegida'}).getByRole('button',{name:'Aprobar',exact:true}).click();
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

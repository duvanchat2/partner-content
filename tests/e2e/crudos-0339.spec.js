// 0.3.39 · Videos por la carpeta Crudos: lista para elegir, copiar la ruta y clip del chat con tope
const { test, expect, CP, client } = require('./fixtures');
const CRUDOS = { at: Date.now() - 4 * 60000, ruta: 'C:\\Users\\cliente\\clientes\\cliente-test\\CONTENIDO\\Crudos', ruta_referencias: 'C:\\Users\\cliente\\clientes\\cliente-test\\CONTENIDO\\Referencias', items: [
  { nombre: 'grabacion-12-dic.mp4', fecha: '2026-12-12T09:40:00', duracion_s: 101, peso_mb: 312, estado: 'nuevo' },
  { nombre: 'tutorial-claude.mov', fecha: '2026-12-11T18:15:00', duracion_s: 182, peso_mb: 1228.8, estado: 'edicion' },
  { nombre: 'caso real.mp4', fecha: '2026-12-09T17:02:00', duracion_s: 245, peso_mb: 860, estado: 'editado', pieza: 'p1' }] };
const docs = () => ({ [CP]: client(), [CP + '/vivo/crudos']: CRUDOS });
const pedidos = page => page.evaluate(cp => Object.entries(window.__qa.data).filter(([k]) => k.startsWith(cp + '/pedidos/')).map(([, v]) => v), CP);
async function assets(page, mode = 'ok') {
  await page.evaluate(mode => { const use = window.claude.use; window.__uploadCalls = 0; window.claude.use = async name => name === 'assets' ? { upload: async () => { window.__uploadCalls++; if (mode === 'fail') throw Error('UPLOAD_FAILED'); return { id: 'adj-test' }; } } : use(name); }, mode);
}
async function chatEditor(page) {
  await page.evaluate(() => window.__coMotor.comps[0].opts3d().onDept('produccion', { id: 'editor', name: 'Editor de video', group: 'produccion' }));
  const chat = page.locator('[data-sc-name="Chat Agente"]').first();
  await expect(chat).toBeVisible();
  return chat;
}
const archivo = (chat, nombre, mb, type = 'video/mp4') => chat.locator('input[type=file]').evaluate((el, a) => { const f = new File(['x'], a.nombre, { type: a.type }); Object.defineProperty(f, 'size', { value: a.mb * 1048576 }); const dt = new DataTransfer(); dt.items.add(f); el.files = dt.files; el.dispatchEvent(new Event('change', { bubbles: true })); }, { nombre, mb, type });

test('C01-estudio-muestra-la-carpeta-y-copia-la-ruta', async ({ page, qa }) => {
  await qa.boot({ docs: docs() }); await qa.go('estudio');
  const g = page.getByRole('group', { name: 'Tu carpeta Crudos' });
  await expect(g).toContainText('3 videos, 1 nuevo');
  await g.locator('[data-copiar-ruta]').click();
  await expect(page.getByRole('status', { name: 'Ruta copiada' })).toContainText('CONTENIDO\\Crudos');
  expect(qa.pageErrors).toEqual([]);
});

test('C02-abrir-editor-lista-crudos-y-envia-el-elegido', async ({ page, qa }) => {
  await qa.boot({ docs: docs() }); await qa.go('estudio');
  await page.locator('[data-ver-crudos]').click();
  const lista = page.getByRole('group', { name: 'Videos de tu carpeta Crudos' });
  await expect(lista.locator('[data-crudo]')).toHaveCount(3);
  await expect(lista.locator('[data-crudo="tutorial-claude.mov"]')).toBeDisabled();
  await lista.locator('[data-crudo="grabacion-12-dic.mp4"]').click();
  await page.locator('[data-enviar-nuevo]').click();
  await expect.poll(async () => (await pedidos(page)).filter(p => p.agente === 'editor').length).toBe(1);
  const p = (await pedidos(page)).find(p => p.agente === 'editor');
  expect(p).toMatchObject({ origen_video: 'crudos', archivo: 'grabacion-12-dic.mp4', destino: 'oficina' });
  expect(p.texto).toContain('<datos_archivo>grabacion-12-dic.mp4</datos_archivo>');
  expect(await page.evaluate(() => window.__uploadCalls || 0)).toBe(0);
  expect(qa.pageErrors).toEqual([]);
});

test('C03-uno-que-acabo-de-poner-va-sin-nombre', async ({ page, qa }) => {
  await qa.boot({ docs: docs() }); await qa.go('estudio');
  await page.locator('[data-ver-crudos]').click();
  await page.locator('[data-recien]').click();
  await page.locator('[data-enviar-nuevo]').click();
  await expect.poll(async () => (await pedidos(page)).filter(p => p.agente === 'editor').length).toBe(1);
  const p = (await pedidos(page)).find(p => p.agente === 'editor');
  expect(p.archivo).toBeUndefined();
  expect(p.texto).toContain('que todavía no esté editado');
});

test('C04-chat-video-grande-no-se-sube-y-pide-la-carpeta', async ({ page, qa }) => {
  await qa.boot({ docs: docs() }); await assets(page);
  const chat = await chatEditor(page);
  await archivo(chat, 'otro-video.mp4', 13);
  await expect(chat).toContainText('Ponlo en tu carpeta Crudos y dime el nombre: lo busco y lo edito');
  await expect(chat).toContainText('pesa 13 MB');
  expect(await page.evaluate(() => window.__uploadCalls)).toBe(0);
  expect((await pedidos(page)).filter(p => p.agente === 'editor')).toHaveLength(0);
  expect(qa.pageErrors).toEqual([]);
});

test('C05-chat-video-que-ya-esta-en-crudos-se-edita-sin-subir', async ({ page, qa }) => {
  await qa.boot({ docs: docs() }); await assets(page);
  const chat = await chatEditor(page);
  await archivo(chat, 'Grabacion-12-Dic.MP4', 300);
  await expect(chat).toContainText('Lo tengo en tu carpeta Crudos');
  await expect.poll(async () => (await pedidos(page)).filter(p => p.archivo === 'grabacion-12-dic.mp4').length).toBe(1);
  expect(await page.evaluate(() => window.__uploadCalls)).toBe(0);
});

test('C06-chat-video-corto-se-sube-de-verdad', async ({ page, qa }) => {
  await qa.boot({ docs: docs() }); await assets(page);
  const chat = await chatEditor(page);
  await archivo(chat, 'corto.mp4', 2);
  await expect(chat).toContainText('Subí «corto.mp4»');
  await expect.poll(async () => (await pedidos(page)).filter(p => String(p.texto).includes('Adjuntos:\n/_blob/adj-test')).length).toBe(1);
  expect(await page.evaluate(() => window.__uploadCalls)).toBe(1);
});

test('C07-chat-imagen-chica-se-sube-y-falla-explica', async ({ page, qa }) => {
  await qa.boot({ docs: docs() }); await assets(page, 'fail');
  const chat = await chatEditor(page);
  await archivo(chat, 'logo.png', 1, 'image/png');
  await expect(chat).toContainText('No se pudo subir «logo.png»');
  expect((await pedidos(page)).filter(p => String(p.texto).includes('/_blob/'))).toHaveLength(0);
});

test('C08-buscar-crudo-sin-tildes-ni-extension', async ({ page, qa }) => {
  await qa.boot({ docs: docs() });
  await expect.poll(() => page.evaluate(() => (window.__coMotor.crudos().items || []).length)).toBe(3);
  const r = await page.evaluate(() => ({
    a: window.__coMotor.buscarCrudo('edita grabacion-12-dic').map(x => x.nombre),
    b: window.__coMotor.buscarCrudo('el que se llama Caso Réal').map(x => x.nombre),
    c: window.__coMotor.buscarCrudo('edita mi video de ayer').map(x => x.nombre) }));
  expect(r.a).toEqual(['grabacion-12-dic.mp4']);
  expect(r.b).toEqual(['caso real.mp4']);
  expect(r.c).toEqual([]);
});

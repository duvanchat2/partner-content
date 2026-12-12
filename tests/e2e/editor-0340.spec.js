// 0.3.40 · Editor completo con videos reales (maqueta aprobada): pistas, versiones, música, duración y «Quedarme aquí»
const { test, expect, CP, client } = require('./fixtures');
const PISTAS = { duracion_s: 45, tramos: [[0, 12], [12.4, 30], [30.4, 45]], subtitulos: [[0, 2.4, 'Automatiza'], [2.4, 4.8, 'tus reels'], [12.2, 14.6, 'abre Cloud']], musica: 'lofi.mp3', musica_disponibles: ['lofi.mp3', 'pulso.mp3'], etapas: [['content_cut', 'Cortó 2 pausas'], ['closed_caption', '3 subtítulos'], ['music_note', 'lofi.mp3']] };
const pieza = (extra = {}) => ({ id: 'v1', titulo: 'Clip de prueba', formato: 'reel', aprobacion: 'pendiente', creado: new Date().toISOString(), texto: 'x', preview: '/_blob/abc2', duracion_s: 45, version: 2, pistas: PISTAS,
  versiones: [{ version: 1, preview: '/_blob/abc1', resumen: 'Primera edición' }, { version: 2, preview: '/_blob/abc2', resumen: 'Quité de 0:31 a 0:38' }], ...extra });
async function abrir(page, qa, extra) {
  await qa.boot({ docs: { [CP]: client(), [CP + '/piezas/v1']: pieza(extra) } });
  await qa.go('estudio');
  await page.locator('[data-abrir-editor="v1"]').click();
  const card = page.getByRole('dialog', { name: 'Clip de prueba' });
  const ed = card.getByRole('region', { name: 'Editar a mano Clip de prueba' });
  await expect(ed).toBeVisible();
  return { card, ed };
}
const pedidos = page => page.evaluate(cp => Object.entries(window.__qa.data).filter(([k]) => k.startsWith(cp + '/pedidos/')).map(([, v]) => v), CP);

test('E01-muestra-etapas-herramientas-pistas-y-cambios-pedidos', async ({ page, qa }) => {
  const { card, ed } = await abrir(page, qa);
  await expect(ed.getByRole('list', { name: 'Lo que hizo el Editor' })).toContainText('Cortó 2 pausas');
  await expect(ed.getByRole('tablist', { name: 'Herramientas' }).getByRole('tab')).toHaveCount(6);
  await expect(ed.getByRole('slider', { name: 'Línea de tiempo de Clip de prueba' })).toBeVisible();
  await expect(ed).toContainText('Cambios pedidos');
  await expect(ed).toContainText('En la versión 2 ya se aplicó');
  await expect(card.getByRole('group', { name: 'Versiones' }).getByRole('button')).toHaveCount(2);
  expect(qa.pageErrors).toEqual([]);
});

test('E02-subtitulos-de-la-lista-musica-y-duracion-van-al-editor', async ({ page, qa }) => {
  const { ed } = await abrir(page, qa);
  await ed.getByRole('tab', { name: 'Subtítulos' }).click();
  await ed.getByRole('list', { name: 'Subtítulos' }).getByRole('listitem').filter({ hasText: 'abre Cloud' }).click();
  await ed.getByRole('textbox', { name: 'Debe decir', exact: true }).fill('abre Claude');
  await ed.getByRole('button', { name: /^Corregir subtítulo en/ }).click();
  await ed.getByRole('tab', { name: 'Música' }).click();
  await ed.locator('[data-musica="pulso.mp3"]').click();
  await ed.getByRole('tab', { name: 'Duración' }).click();
  await ed.locator('[data-duracion="30"]').click();
  const items = ed.getByRole('list', { name: 'Cambios por enviar' }).getByRole('listitem');
  await expect(items).toHaveCount(3);
  await expect(ed.getByRole('button', { name: /^Aprobar/ })).toBeDisabled();
  await ed.locator('[data-enviar-cambios]').click();
  await expect.poll(async () => (await pedidos(page)).filter(p => p.pieza === 'v1').length).toBe(1);
  const p = (await pedidos(page)).find(p => p.pieza === 'v1');
  expect(p.cambios.map(c => c.tipo).sort()).toEqual(['duracion', 'musica', 'subtitulo']);
  expect(p.cambios.find(c => c.tipo === 'musica').archivo).toBe('pulso.mp3');
  expect(p.cambios.find(c => c.tipo === 'subtitulo')).toMatchObject({ de: 'abre Cloud', a: 'abre Claude' });
  expect(qa.pageErrors).toEqual([]);
});

test('E03-version-anterior-bloquea-las-herramientas', async ({ page, qa }) => {
  const { card, ed } = await abrir(page, qa);
  await card.getByRole('group', { name: 'Versiones' }).getByRole('button', { name: /^Versión 1/ }).click();
  await expect(ed).toContainText('Estás viendo la versión 1');
  await expect(ed.getByRole('tablist', { name: 'Herramientas' })).toHaveCount(0);
  await ed.getByRole('button', { name: 'Ir a la versión 2' }).click();
  await expect(ed.getByRole('tablist', { name: 'Herramientas' })).toBeVisible();
});

test('E04-sin-pistas-sigue-funcionando', async ({ page, qa }) => {
  const { ed } = await abrir(page, qa, { pistas: undefined, versiones: undefined, version: 1 });
  await ed.getByRole('tab', { name: 'Subtítulos' }).click();
  await expect(ed).toContainText('La lista de subtítulos llega con la próxima edición');
  await ed.getByRole('tab', { name: 'Música' }).click();
  await expect(ed).toContainText('Tu plantilla todavía no tiene canciones cargadas');
  expect(qa.pageErrors).toEqual([]);
});

test('E05-quedarme-aqui-espera-y-avisa-listo-sin-saltar', async ({ page, qa }) => {
  await qa.boot({ docs: { [CP]: client(), [CP + '/vivo/crudos']: { at: Date.now(), ruta: 'C:/x/Crudos', items: [{ nombre: 'nuevo.mp4', fecha: '2026-12-12T09:00:00', estado: 'nuevo' }] } } });
  await qa.go('estudio');
  await page.locator('[data-ver-crudos]').click();
  await page.locator('[data-crudo="nuevo.mp4"]').click();
  await page.locator('[data-enviar-nuevo]').click();
  await page.locator('[data-quedarme]').click();
  const dlg = page.getByRole('dialog', { name: 'Tu video nuevo' });
  await expect(dlg).toContainText('Esperando al Editor');
  const id = (await pedidos(page)).find(p => p.archivo === 'nuevo.mp4');
  await page.evaluate(({ cp }) => { const k = Object.keys(window.__qa.data).find(k => k.startsWith(cp + '/pedidos/')); const pid = k.split('/').pop(); window.__qa.put(cp + '/piezas/' + pid + '-1', { titulo: 'Clip nuevo', formato: 'reel', aprobacion: 'pendiente', preview: '/_blob/n1', pedido: pid, version: 1, creado: new Date().toISOString() }); window.__qa.put(k, { ...window.__qa.data[k], estado: 'hecho' }); }, { cp: CP });
  await expect(dlg.getByRole('status', { name: 'Video listo' })).toContainText('¡Listo!');
  await dlg.locator('[data-revisar-ahora]').click();
  await expect(page.getByRole('dialog', { name: 'Clip nuevo' })).toBeVisible();
  expect(id).toBeTruthy();
});

// 0.3.34 B · «Ya lo grabé» manda al Editor por el video más reciente de Crudos y aviso «sin cupo de Claude».
const { test, expect, CP, client } = require('./fixtures');
const PIEZA = { titulo: 'Pieza propia', formato: 'reel', texto: 'Guion propio', aprobacion: 'aprobado' };
const LIMITE = 'Llegaste al límite de uso de Claude. Tu pedido no se perdió: vuelve a escribírmelo cuando se renueve.';
// El sample rechaza como lo hace Claude al llegar al límite de uso (solo cuando window.__sinCupo está activo)
const conLimite = page => page.addInitScript(() => {
  let c; Object.defineProperty(window, 'claude', { configurable: true, get() { return c; }, set(v) {
    const use = v.use; v.use = async n => { const r = await use(n); if (n !== 'sample') return r; return async (p, o) => { if (window.__sinCupo) throw { code: 'rate_limited', message: 'usage limit' }; return r(p, o); }; }; c = v; } });
});
const pedidosEditor = page => page.evaluate(cp => Object.entries(window.__qa.data).filter(([k, v]) => k.startsWith(cp + '/pedidos/') && v.agente === 'editor').map(([, v]) => v), CP);

test('ya-lo-grabe-pide-al-editor-el-video-de-crudos', async ({ page, qa }) => {
  await qa.boot({ docs: { [CP]: client(), [CP + '/piezas/p1']: PIEZA } });
  await qa.go('porhacer');
  await expect(page.locator('[data-ayuda-crudos]')).toContainText('copia el video a CONTENIDO/Crudos en tu PC');
  await page.getByRole('button', { name: /Ya lo grabé/i }).first().click();
  await expect.poll(() => page.evaluate(cp => window.__qa.data[cp + '/piezas/p1'].grabado, CP)).toBe(true);
  await expect.poll(async () => (await pedidosEditor(page)).length).toBe(1);
  const [p] = await pedidosEditor(page);
  expect(p.origen_video).toBe('crudos');
  expect(p.destino).toBe('oficina');
  await expect(page.locator('body')).toContainText('el Editor toma tu video más reciente de CONTENIDO/Crudos en la próxima ronda');
  await expect(page.locator('body')).toContainText('/creator-os:ronda');
  expect(qa.pageErrors).toEqual([]);
});

test('ya-lo-grabe-si-falla-el-pedido-no-pierde-lo-marcado', async ({ page, qa }) => {
  await qa.boot({ docs: { [CP]: client(), [CP + '/piezas/p1']: PIEZA } });
  await qa.go('porhacer');
  await page.evaluate(() => { window.__coMotor.editarCrudo = () => Promise.reject(new Error('No pude enviar el pedido. Revisa la conexión e inténtalo otra vez.')); });
  await page.getByRole('button', { name: /Ya lo grabé/i }).first().click();
  await expect(page.locator('body')).toContainText('No pude enviar el pedido');
  expect(await page.evaluate(cp => window.__qa.data[cp + '/piezas/p1'].grabado, CP)).toBe(true);
  expect(await pedidosEditor(page)).toHaveLength(0);
  expect(qa.pageErrors).toEqual([]);
});

test('franja-sin-cupo-y-se-quita-con-una-ronda-nueva', async ({ page, qa }) => {
  const at = Date.now() - 5 * 60000;
  await qa.boot({ docs: { [CP]: client(), [CP + '/vivo/resumen']: { at: at - 60000, sin_cupo: { at } } } });
  const status = page.getByTestId('office-status');
  await expect(status.getByTestId('office-level')).toHaveText('Sin cupo');
  await expect(status).toContainText('Llegaste al límite de uso de Claude');
  await qa.put(CP + '/vivo/resumen', { at: Date.now(), sin_cupo: { at } });
  await expect(status.getByTestId('office-level')).toHaveText('Activa');
  await expect(status).toContainText('Tu oficina está encendida');
  expect(qa.pageErrors).toEqual([]);
});

test('chat-avisa-el-limite-de-uso', async ({ page, qa }) => {
  await conLimite(page);
  await qa.boot();
  await page.evaluate(() => { window.__sinCupo = true; });
  await qa.send('Quiero ideas');
  await expect(page.locator('body')).toContainText(LIMITE);
  await expect(page.locator('body')).not.toContainText('Se me cruzaron los cables');
  // el evento co-cupo repinta la franja
  await qa.go('edificio');
  await expect(page.getByTestId('office-level')).toHaveText('Sin cupo');
  expect(qa.pageErrors).toEqual([]);
});

test('chat-con-otro-fallo-sigue-igual', async ({ page, qa }) => {
  await qa.boot();
  await page.evaluate(() => window.__qa.sampleMode('reject'));
  await qa.send('Quiero ideas');
  await expect(page.locator('body')).toContainText('Se me cruzaron los cables');
  await expect(page.locator('body')).not.toContainText('Llegaste al límite de uso');
});

test('demo-sin-cambios', async ({ page, qa }) => {
  await qa.boot({ real: false });
  await qa.go('porhacer');
  await expect(page.locator('[data-ayuda-crudos]')).toHaveCount(0);
  await page.getByRole('button', { name: /Ya lo grabé/i }).first().click();
  await expect(page.locator('body')).toContainText('Mándame el video por aquí');
  await expect(page.locator('body')).not.toContainText('CONTENIDO/Crudos en la próxima ronda');
  expect(await page.evaluate(() => Object.keys(window.__qa.data).some(k => k.includes('/pedidos/')))).toBe(false);
  expect(qa.pageErrors).toEqual([]);
});

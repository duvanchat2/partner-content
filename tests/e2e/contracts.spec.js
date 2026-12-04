const { test, expect, CP, client } = require('./fixtures');

test('V05-template-poster-does-not-request-literal-expression', async ({ page, qa }) => {
  await qa.boot({ real: false });
  await qa.go('porhacer'); await page.getByRole('button', { name: /^Ver la referencia:/ }).first().click();
  await expect(page.locator('video').last()).toHaveAttribute('poster', /posters\/demo-/);
  await page.waitForTimeout(500);
  expect(qa.failedRequests.filter(r => decodeURIComponent(r.url).includes('{{'))).toEqual([]);
});

test('V01-reject-only-selected-card-persists', async ({ page, qa }) => {
  const docs = { [CP]: client() };
  for (const id of ['one', 'two']) docs[CP + '/piezas/' + id] = { titulo: 'Tarjeta ' + id, formato: 'reel', texto: 'Texto propio', aprobacion: 'pendiente' };
  await qa.boot({ docs }); await qa.go('bandeja');
  await expect(page.getByRole('alertdialog')).toHaveCount(0);
  await page.locator('article').filter({ hasText: 'Tarjeta one' }).getByRole('button', { name: /Rechazar/ }).click();
  await expect(page.getByRole('alertdialog', { name: 'Confirmar rechazo' })).toHaveCount(1);
  await page.getByRole('button', { name: 'Sí, rechazar', exact: true }).click();
  await expect.poll(() => page.evaluate(cp => window.__qa.data[cp + '/piezas/one'].aprobacion, CP)).toBe('descartada');
  expect(await page.evaluate(cp => window.__qa.data[cp + '/piezas/two'].aprobacion, CP)).toBe('pendiente');
});

test('V02-api-and-browser-network-transitions', async ({ page, qa }) => {
  const c = client(); c.meta_conectar = 'https://metaos.kennypartnerclub.com/creatoros-meta/meta/connect?cid=cliente-test';
  await qa.boot({ docs: { [CP]: c } }); await qa.go('redes');
  await page.evaluate(() => { window.__opened = []; window.open = u => window.__opened.push(u); });
  await page.locator('[data-main="instagram"]').click();
  await expect.poll(() => page.evaluate(() => window.__opened.length)).toBe(1);
  expect(await page.evaluate(() => window.__opened[0])).toBe(c.meta_conectar);
  await page.locator('[data-main="tiktok"]').click();
  await expect.poll(() => page.evaluate(cp => window.__qa.data[cp].redes?.tiktok?.estado, CP)).toBe('conectando');
  expect(await page.evaluate(cp => window.__qa.data[cp].redes.tiktok.fuente, CP)).toBe('navegador');
  await qa.put(CP, { ...c, redes: { tiktok: { estado: 'conectada', fuente: 'navegador', cuenta: '@cuenta_sintetica', at: Date.now() } } });
  await expect(page.locator('body')).toContainText('@cuenta_sintetica');
});

test('V03-agent-sheet-late-real-steps', async ({ page, qa }) => {
  await qa.boot();
  // Call the same callback used by the 3D raycast; pixel hit-testing is not asserted.
  await page.evaluate(() => window.__coMotor.comps[0].opts3d().onAgent({ id: 'editor', name: 'Editor', group: 'produccion' }));
  await qa.put(CP + '/vivo/estado', { items: { editor: { estado: 'trabajando', tarea: 'Editar pieza propia', hecho: 0, total: 1, at: Date.now(), pasos: [{ t: 'Paso real exclusivo' }] } } });
  await expect(page.locator('body')).toContainText('Paso real exclusivo');
});

test('V04-piece-content-is-text-not-html', async ({ page, qa }) => {
  const html = '<img src=x onerror="window.__injected=true">';
  await qa.boot({ docs: { [CP]: client(), [CP + '/piezas/injection']: { titulo: html, formato: 'reel', texto: html, aprobacion: 'pendiente' } } });
  await qa.go('bandeja');
  await expect(page.locator('body')).toContainText(html);
  expect(await page.evaluate(() => window.__injected)).toBeUndefined();
  expect(await page.locator('img[onerror]').count()).toBe(0);
});

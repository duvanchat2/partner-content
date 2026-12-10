// 0.3.26 · Conectar una red por el navegador: el cliente real sabe cuánto tarda y cómo no esperar.
const { test, expect, CP, client } = require('./fixtures');
const redes = { instagram: { estado: 'conectando', fuente: 'navegador' } };

test('conectar-red-real-explica-ronda-y-copia-comando', async ({ page, qa, context, baseURL }) => {
  await context.grantPermissions(['clipboard-read', 'clipboard-write'], { origin: baseURL });
  await qa.boot({ docs: { [CP]: { ...client(), redes, ronda: { intervalo_min: 20, activa: true } } } });
  await qa.go('redes');
  const host = page.locator('[data-sc-name="Mis redes"]').first();
  await expect(host).toContainText('Tu oficina abre Instagram en la próxima ronda (máximo 20 min)');
  await expect(host).toContainText('/creator-os:conectar');
  const copiar = host.locator('[data-copiar="instagram"]');
  await expect(copiar).toBeVisible();
  await copiar.click();
  await expect(copiar).toHaveText(/Copiado/);
  expect(await page.evaluate(() => navigator.clipboard.readText())).toBe('/creator-os:conectar');
  expect(qa.pageErrors).toEqual([]);
});

test('conectar-red-sin-intervalo-usa-30-y-red-sin-conectar-no-muestra-comando', async ({ page, qa }) => {
  await qa.boot({ docs: { [CP]: { ...client(), redes: { ...redes, tiktok: { estado: 'sin_conectar' } } } } });
  await qa.go('redes');
  const host = page.locator('[data-sc-name="Mis redes"]').first();
  await expect(host).toContainText('(máximo 30 min)');
  await expect(host.locator('[data-copiar]')).toHaveCount(1);
});

test('demo-sigue-diciendo-abriendo', async ({ page, qa }) => {
  await qa.boot({ real: false });
  await qa.go('redes');
  const host = page.locator('[data-sc-name="Mis redes"]').first();
  await expect(host.locator('[data-copiar]')).toHaveCount(0);
});

test('tocar-conectar-tiktok-avisa-el-comando-y-no-la-extension', async ({ page, qa }) => {
  await qa.boot({ docs: { [CP]: { ...client(), redes: {} } } });
  await qa.go('redes');
  await page.evaluate(() => { window.__av = []; window.addEventListener('co-aviso', e => window.__av.push(e.detail.texto)); });
  await page.locator('[data-main="tiktok"]').click();
  await expect.poll(() => page.evaluate(() => window.__av.join(' '))).toContain('/creator-os:conectar');
  const t = await page.evaluate(() => window.__av.join(' '));
  expect(t).toContain('TikTok se abre en el navegador de Claude');
  expect(t).not.toContain('extensión');
});

test('conectada-sin-numeros-tras-un-intento-ofrece-leerlos-ya', async ({ page, qa, context, baseURL }) => {
  await context.grantPermissions(['clipboard-read', 'clipboard-write'], { origin: baseURL });
  await qa.boot({ docs: { [CP]: { ...client(), redes: { instagram: { estado: 'conectada', cuenta: '@prueba', fuente: 'navegador', metricasIntentoAt: Date.now() - 3600000 } } } } });
  await qa.go('redes');
  const host = page.locator('[data-sc-name="Mis redes"]').first();
  await expect(host).toContainText('Todavía no pude leer tus números');
  await host.locator('[data-copiar="instagram"]').click();
  expect(await page.evaluate(() => navigator.clipboard.readText())).toBe('/creator-os:conectar instagram');
});

test('conectada-sin-intento-dice-leyendo', async ({ page, qa }) => {
  await qa.boot({ docs: { [CP]: { ...client(), redes: { instagram: { estado: 'conectada', cuenta: '@prueba', fuente: 'navegador' } } } } });
  await qa.go('redes');
  const host = page.locator('[data-sc-name="Mis redes"]').first();
  await expect(host).toContainText('Leyendo tus números');
  await expect(host.locator('[data-copiar]')).toHaveCount(0);
});

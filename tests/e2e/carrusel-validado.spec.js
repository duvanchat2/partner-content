// 0.3.35 · Carrusel con idea validada: la tarjeta Carrusel muestra de dónde salió la idea (solo enlaces https de redes).
const { test, expect, CP, client } = require('./fixtures');
const ahora = () => new Date().toISOString();
const pz = (id, extra) => ({ id, titulo: id, aprobacion: 'pendiente', version: 1, origen: 'oficina', creado: ahora(), formato: 'carrusel', texto: 'Lámina 1: Gancho\nLámina 2: Idea\nLámina 3: Comenta SISTEMA', ...extra });
const docs = () => ({
  [CP]: client(),
  [CP + '/piezas/r1']: pz('r1', { titulo: 'Carrusel con referencia', referencia: { url: 'https://www.instagram.com/p/abc/', cuenta: '@otro', guardados: 2300 } }),
  [CP + '/piezas/r2']: pz('r2', { titulo: 'Carrusel con enlace raro', referencia: { url: 'javascript:alert(1)', cuenta: '@malo', guardados: 10 } }),
  [CP + '/piezas/r3']: pz('r3', { titulo: 'Carrusel con http', referencia: { url: 'http://www.instagram.com/p/xyz/', guardados: 10 } }),
  [CP + '/piezas/r4']: pz('r4', { titulo: 'Carrusel de otro sitio', referencia: { url: 'https://ejemplo.com/p/1', guardados: 10 } }),
  [CP + '/piezas/r5']: pz('r5', { titulo: 'Carrusel sin referencia' }),
});
const tarjeta = (page, t) => page.locator('[data-formato="carrusel"]').filter({ hasText: t });

test('carrusel-con-referencia-muestra-la-linea-y-el-enlace', async ({ page, qa }) => {
  await qa.boot({ docs: docs() });
  await qa.go('bandeja');
  const c = tarjeta(page, 'Carrusel con referencia');
  await expect(c).toContainText('Inspirado en un carrusel validado');
  await expect(c).toContainText('@otro');
  await expect(c).toContainText('2,3 mil guardados');
  const a = c.getByRole('link', { name: /Ver original/ });
  await expect(a).toHaveAttribute('href', 'https://www.instagram.com/p/abc/');
  await expect(a).toHaveAttribute('target', '_blank');
  await expect(a).toHaveAttribute('rel', /noopener/);
  expect(qa.pageErrors).toEqual([]);
});

test('referencia-no-permitida-no-se-muestra', async ({ page, qa }) => {
  await qa.boot({ docs: docs() });
  await qa.go('bandeja');
  for (const t of ['Carrusel con enlace raro', 'Carrusel con http', 'Carrusel de otro sitio', 'Carrusel sin referencia']) {
    const c = tarjeta(page, t);
    await expect(c).toBeVisible();
    await expect(c).not.toContainText('Inspirado en un carrusel validado');
    await expect(c.getByRole('link')).toHaveCount(0);
  }
  await expect(page.locator('[data-referencia]')).toHaveCount(1);
  await expect(page.locator('a[href^="javascript"], a[href^="http:"]')).toHaveCount(0);
});

test('chip-carrusel-con-idea-validada-en-el-arranque', async ({ page, qa }) => {
  await qa.boot();
  await page.evaluate(() => window.__qa.setPlan([]));
  await qa.send('Hola');
  const g = page.getByRole('group', { name: 'Sugerencias para continuar', exact: true });
  await expect(g).toBeVisible({ timeout: 30000 });
  await expect(g.getByRole('button', { name: /Carrusel con idea validada/ })).toBeVisible();
});

test('boton-de-la-bandeja-pide-el-carrusel-con-idea-validada', async ({ page, qa }) => {
  await qa.boot(); await qa.go('bandeja');
  await page.locator('[data-carrusel-validado]').click();
  await expect(page.locator('body')).toContainText('El equipo busca una idea que ya funcionó');
  await expect.poll(() => page.evaluate(() => (window.__qa.samples || []).some(s => /carrusel con una idea validada/.test(JSON.stringify(s))) || Object.values(window.__qa.data).some(v => v && /carrusel con una idea validada/.test(String(v.texto || ''))))).toBe(true);
  expect(qa.pageErrors).toEqual([]);
});

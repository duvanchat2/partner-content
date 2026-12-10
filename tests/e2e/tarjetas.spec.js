// 0.3.31 · Fase C: tarjetas de Bandeja por formato (Guion, Video, Carrusel) y filtros por formato.
const { test, expect, CP, client } = require('./fixtures');
const ahora = () => new Date().toISOString();
const pz = (id, extra) => ({ id, titulo: id, aprobacion: 'pendiente', version: 1, origen: 'director', creado: ahora(), ...extra });
const docs = () => ({
  [CP]: client(),
  [CP + '/piezas/g1']: pz('g1', { titulo: 'Cómo automatizar tu workflow', formato: 'reel', texto: '**Gancho (0-5s):** ¿Sientes que pierdes horas publicando?\n**Cuerpo:** 3 herramientas clave para ahorrar tiempo.\nPaso 1, paso 2 y paso 3.\n**Cierre (CTA):** Comenta WORKFLOW y te lo envío.' }),
  [CP + '/piezas/v1']: pz('v1', { titulo: 'El truco secreto de Claude Code', formato: 'reel', texto: 'Clip editado', preview: '/_blob/abc123', duracion_s: 45, proporcion: '9:16' }),
  [CP + '/piezas/c1']: pz('c1', { titulo: 'Sistemas de IA que ya deberías tener', formato: 'carrusel', texto: 'Lámina 1: Introducción\nLámina 2: Automatiza tus guiones\nLámina 3: Edita con IA\nLámina 4: Programa todo\nLámina 5: Comenta SISTEMA' }),
  [CP + '/piezas/h1']: pz('h1', { titulo: 'Historia del lunes', formato: 'historia', texto: 'Una historia corta sin bloques marcados para ver el texto plano.' }),
});
const tarjeta = (page, f, t) => page.locator(`[data-formato="${f}"]`).filter({ hasText: t });

test('cada-formato-tiene-su-tarjeta', async ({ page, qa }) => {
  await qa.boot({ docs: docs() });
  await qa.go('bandeja');
  const g = tarjeta(page, 'guion', 'Cómo automatizar');
  await expect(g).toContainText('Guion • Por aprobar');
  await expect(g).toContainText('Gancho (0-5s)');
  await expect(g).toContainText('Cierre (CTA)');
  await expect(g).toContainText(/≈ \d+:\d\d min · \d+ palabras/);
  await expect(g).not.toContainText('**');
  const v = tarjeta(page, 'video', 'El truco secreto');
  await expect(v).toContainText('Video • Por revisar');
  await expect(v).toContainText('0:45');
  await expect(v).toContainText('9:16');
  const c = tarjeta(page, 'carrusel', 'Sistemas de IA');
  await expect(c).toContainText('Lámina 1/5');
  await expect(c).toContainText('Introducción');
  await c.getByRole('button', { name: 'Ver lámina 3' }).click();
  await expect(c).toContainText('Lámina 3/5');
  await expect(c).toContainText('Edita con IA');
  await expect(page.getByRole('dialog')).toHaveCount(0); // elegir lámina no abre la vista previa
  await expect(tarjeta(page, 'guion', 'Historia del lunes')).toContainText('Una historia corta sin bloques'); // historia → Guion
  expect(qa.pageErrors).toEqual([]);
});

test('filtros-por-formato-con-contadores', async ({ page, qa }) => {
  await qa.boot({ docs: docs() });
  await qa.go('bandeja');
  const f = page.locator('[data-filtro-formato]');
  await expect(f.locator('[data-fmt="todo"]')).toContainText('4');
  await expect(f.locator('[data-fmt="guion"]')).toContainText('2');
  await expect(f.locator('[data-fmt="video"]')).toContainText('1');
  await expect(f.locator('[data-fmt="carrusel"]')).toContainText('1');
  await f.locator('[data-fmt="video"]').click();
  await expect(page.locator('[data-formato]')).toHaveCount(1);
  await expect(page.locator('[data-formato="video"]')).toBeVisible();
  await f.locator('[data-fmt="todo"]').click();
  await expect(page.locator('[data-formato]')).toHaveCount(4);
});

test('aprobar-desde-la-tarjeta-nueva-sigue-funcionando', async ({ page, qa }) => {
  await qa.boot({ docs: docs() });
  await qa.go('bandeja');
  const art = page.locator('article').filter({ has: page.locator('[data-formato="carrusel"]') });
  await art.getByRole('button', { name: /Aprobar/ }).first().click();
  await expect.poll(() => page.evaluate(cp => window.__qa.data[cp + '/piezas/c1'].aprobacion, CP)).toBe('aprobado');
});

test('en-movil-las-tarjetas-no-desbordan', async ({ page, qa }) => {
  await page.setViewportSize({ width: 390, height: 844 });
  await qa.boot({ docs: docs() });
  await qa.go('bandeja');
  await expect(page.locator('[data-formato="carrusel"]')).toBeVisible();
  expect(await page.evaluate(() => document.documentElement.scrollWidth - innerWidth)).toBeLessThanOrEqual(0);
  await qa.capture('tarjetas-movil');
});

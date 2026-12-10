// 0.3.35 · E2: la propuesta de estilo propio (pieza tipo "estilo") en la Bandeja.
const { test, expect, CP, client } = require('./fixtures');
const ahora = () => new Date().toISOString();
const docs = () => ({
  [CP]: client(),
  [CP + '/piezas/e1']: { id: 'e1', tipo: 'estilo', formato: 'reel', titulo: 'Tu estilo nuevo: subtítulos grandes al centro', texto: 'Vista previa con tu estilo nuevo', preview: '/_blob/x', plantilla_propuesta: 'estilo/propuesta-1.yaml', aprobacion: 'pendiente', version: 1, origen: 'oficina', creado: ahora() },
  [CP + '/piezas/v1']: { id: 'v1', formato: 'reel', titulo: 'Un clip normal', texto: 'Clip editado', preview: '/_blob/abc123', aprobacion: 'pendiente', version: 1, origen: 'oficina', creado: ahora() },
});
const tarjeta = (page, t) => page.locator('[data-formato]').filter({ hasText: t });

test('la-propuesta-de-estilo-se-ve-como-estilo', async ({ page, qa }) => {
  await qa.boot({ docs: docs() });
  await qa.go('bandeja');
  const e = tarjeta(page, 'Tu estilo nuevo');
  await expect(e).toContainText('Estilo • Por aprobar');
  await expect(e).toContainText('Si lo apruebas, tus próximos videos saldrán con este estilo');
  const v = tarjeta(page, 'Un clip normal');
  await expect(v).toContainText('Video • Por revisar');
  await expect(v).not.toContainText('Si lo apruebas');
  expect(qa.pageErrors).toEqual([]);
});

test('aprobar-la-propuesta-de-estilo', async ({ page, qa }) => {
  await qa.boot({ docs: docs() });
  await qa.go('bandeja');
  const art = page.locator('article').filter({ has: tarjeta(page, 'Tu estilo nuevo') });
  await art.getByRole('button', { name: /Aprobar/ }).first().click();
  await expect.poll(() => page.evaluate(cp => window.__qa.data[cp + '/piezas/e1'].aprobacion, CP)).toBe('aprobado');
  expect(qa.pageErrors).toEqual([]);
});

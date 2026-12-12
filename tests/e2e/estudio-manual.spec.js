const { test, expect, CP, client } = require('./fixtures');
// 0.3.34 A · editor manual real del Estudio de video (línea de tiempo, recortes, notas, subtítulos → pedido al Editor)
const pieza = () => ({ id: 'v1', titulo: 'Clip de prueba', formato: 'reel', aprobacion: 'pendiente', creado: new Date().toISOString(), texto: 'x', preview: '/_blob/abc', duracion_s: 45 });
async function abrir(page, qa) {
  await qa.boot({ docs: { [CP]: client(), [CP + '/piezas/v1']: pieza() } });
  await qa.go('estudio');
  // 0.3.36: el editor se abre a pantalla completa desde la tarjeta del video
  await page.locator('[data-abrir-editor="v1"]').click();
  const card = page.getByRole('dialog', { name: 'Clip de prueba' });
  const ed = card.getByRole('region', { name: 'Editar a mano Clip de prueba' });
  await expect(ed).toBeVisible();
  return { card, ed, slider: ed.getByRole('slider', { name: 'Línea de tiempo de Clip de prueba' }), cursor: ed.locator('[data-cursor]') };
}
async function ir(slider, s) { // toca la línea de tiempo en el segundo s (de 45)
  const b = await slider.boundingBox();
  await slider.click({ position: { x: b.width * s / 45, y: b.height / 2 } });
}
const lista = ed => ed.getByRole('list', { name: 'Cambios por enviar' }).getByRole('listitem');
// 0.3.40: las herramientas van en pestañas (Comentar aquí, Recortar, Quitar parte, Subtítulos, Música, Duración)
const tab = (ed, n) => ed.getByRole('tab', { name: n }).click();

test('A-linea-de-tiempo-usa-duracion-y-teclado', async ({ page, qa }) => {
  const { slider, cursor } = await abrir(page, qa);
  await expect(cursor).toHaveText('0:00 / 0:45');
  await ir(slider, 12.4);
  await expect(cursor).toHaveText('0:12 / 0:45');
  await slider.focus();
  await page.keyboard.press('ArrowRight'); await page.keyboard.press('ArrowRight');
  await expect(cursor).toHaveText('0:14 / 0:45');
  await page.keyboard.press('ArrowLeft');
  await expect(cursor).toHaveText('0:13 / 0:45');
  await page.keyboard.press('End');
  await expect(slider).toHaveAttribute('aria-valuetext', '0:45 de 0:45');
  expect(qa.pageErrors).toEqual([]);
});

test('A-arma-cambios-quita-uno-y-envia-al-editor', async ({ page, qa }) => {
  const { ed, slider, cursor } = await abrir(page, qa);
  const enviar = ed.locator('[data-enviar-cambios]');
  await expect(enviar).toBeDisabled();
  await expect(enviar).toHaveAccessibleName('Enviar cambios al Editor (0)');
  // Recortar: inicio en 0:02, fin en 0:40
  await tab(ed, 'Recortar');
  await ir(slider, 2.3); await expect(cursor).toHaveText('0:02 / 0:45');
  await ed.getByRole('button', { name: /^Marcar inicio aquí/ }).click();
  await ir(slider, 40.3); await expect(cursor).toHaveText('0:40 / 0:45');
  await ed.getByRole('button', { name: /^Marcar fin aquí/ }).click();
  // Quitar de 0:12 a 0:14
  await tab(ed, 'Quitar parte');
  await ir(slider, 12.3); await ed.getByRole('button', { name: /^Quitar desde aquí/ }).click();
  await slider.focus(); await page.keyboard.press('ArrowRight'); await page.keyboard.press('ArrowRight');
  await expect(cursor).toHaveText('0:14 / 0:45');
  await ed.getByRole('button', { name: /^Quitar hasta aquí/ }).click();
  // Nota en 0:04
  await tab(ed, 'Comentar aquí');
  await ir(slider, 4.3);
  await ed.getByRole('textbox', { name: /^Nota para el segundo/ }).fill('corta antes aquí');
  await ed.getByRole('button', { name: /^Agregar nota/ }).click();
  // Subtítulo en 0:08
  await tab(ed, 'Subtítulos');
  await ir(slider, 8.3);
  await ed.getByRole('textbox', { name: 'Dice', exact: true }).fill('Cloud');
  await ed.getByRole('textbox', { name: 'Debe decir', exact: true }).fill('Claude');
  await ed.getByRole('button', { name: /^Corregir subtítulo en/ }).click();
  // Una nota de más que luego se quita
  await tab(ed, 'Comentar aquí');
  await ir(slider, 30.3);
  await ed.getByRole('textbox', { name: /^Nota para el segundo/ }).fill('esta sobra');
  await ed.getByRole('button', { name: /^Agregar nota/ }).click();

  const items = lista(ed);
  await expect(items).toHaveCount(5);
  await expect(items).toHaveText([/Dejar solo de 0:02 a 0:40/, /0:04: corta antes aquí/, /Subtítulo en 0:08: «Cloud» → «Claude»/, /Quitar de 0:12 a 0:14/, /0:30: esta sobra/]);
  await ed.getByRole('button', { name: 'Quitar cambio: 0:30: esta sobra' }).click();
  await expect(items).toHaveCount(4);
  await expect(enviar).toHaveAccessibleName('Enviar cambios al Editor (4)');

  await enviar.click();
  await expect(ed.getByRole('status', { name: 'Cambios enviados' })).toContainText('El Editor hará la versión 2');
  const pedidos = await page.evaluate(cp => Object.entries(window.__qa.data).filter(([k]) => k.startsWith(cp + '/pedidos/')).map(([, v]) => v), CP);
  const p = pedidos.filter(x => x.agente === 'editor' && x.pieza === 'v1');
  expect(p).toHaveLength(1);
  expect(p[0]).toMatchObject({ estado: 'nuevo', destino: 'oficina' });
  const tipos = p[0].cambios.map(c => c.tipo);
  expect(tipos).toEqual(['recortar', 'nota', 'subtitulo', 'quitar']);
  const [rec, nota, sub, quitar] = p[0].cambios;
  expect(rec.desde).toBeCloseTo(2.3, 0); expect(rec.hasta).toBeCloseTo(40.3, 0);
  expect(nota).toMatchObject({ texto: 'corta antes aquí' }); expect(Math.floor(nota.en)).toBe(4);
  expect(sub).toMatchObject({ de: 'Cloud', a: 'Claude' }); expect(Math.floor(sub.en)).toBe(8);
  expect(Math.floor(quitar.desde)).toBe(12); expect(Math.floor(quitar.hasta)).toBe(14);
  await expect.poll(() => page.evaluate(cp => window.__qa.data[cp + '/piezas/v1'].aprobacion, CP)).toBe('cambios');
  await expect(lista(ed)).toHaveCount(0);
  await expect(enviar).toBeDisabled();
  expect(qa.pageErrors).toEqual([]);
});

test('A-error-al-enviar-se-explica-y-no-pierde-los-cambios', async ({ page, qa }) => {
  const { ed, slider } = await abrir(page, qa);
  await ir(slider, 5.3);
  await ed.getByRole('textbox', { name: /^Nota para el segundo/ }).fill('más rápido');
  await ed.getByRole('button', { name: /^Agregar nota/ }).click();
  await page.evaluate(() => { window.__coMotor.pedirCambiosVideo = async () => { throw new Error('Sin conexión con tu plataforma.'); }; });
  await ed.locator('[data-enviar-cambios]').click();
  await expect(ed.getByRole('alert', { name: 'Error al enviar cambios' })).toContainText('No se pudieron enviar los cambios');
  await expect(lista(ed)).toHaveCount(1);
  await expect(ed.locator('[data-enviar-cambios]')).toBeEnabled();
  expect(await page.evaluate(cp => window.__qa.data[cp + '/piezas/v1'].aprobacion, CP)).toBe('pendiente');
});

test('A-quitar-pide-desde-antes-de-hasta', async ({ page, qa }) => {
  const { ed, slider } = await abrir(page, qa);
  await tab(ed, 'Quitar parte');
  await ir(slider, 20.3);
  await ed.getByRole('button', { name: /^Quitar desde aquí/ }).click();
  await ir(slider, 10.3);
  await ed.getByRole('button', { name: /^Quitar hasta aquí/ }).click();
  await expect(ed.getByRole('status', { name: 'Aviso del editor' })).toContainText('Avanza el video');
  await expect(lista(ed)).toHaveCount(0);
});

test('A-movil-390-sin-desbordar', async ({ page, qa }) => {
  await page.setViewportSize({ width: 390, height: 844 });
  const { ed, slider, cursor } = await abrir(page, qa);
  await ed.scrollIntoViewIfNeeded();
  await ir(slider, 9.3);
  await expect(cursor).toHaveText('0:09 / 0:45');
  await tab(ed, 'Subtítulos');
  await ed.getByRole('textbox', { name: 'Dice', exact: true }).fill('Cloud');
  await ed.getByRole('textbox', { name: 'Debe decir', exact: true }).fill('Claude');
  await ed.getByRole('button', { name: /^Corregir subtítulo en/ }).click();
  await expect(lista(ed)).toHaveCount(1);
  expect(await page.evaluate(() => document.documentElement.scrollWidth - innerWidth)).toBeLessThanOrEqual(0);
  const box = await ed.boundingBox();
  expect(box.x).toBeGreaterThanOrEqual(0); expect(box.x + box.width).toBeLessThanOrEqual(390);
  for (const b of await ed.getByRole('button').all()) { const r = await b.boundingBox(); expect(r.height).toBeGreaterThanOrEqual(44); expect(r.x + r.width).toBeLessThanOrEqual(390); }
  expect(qa.pageErrors).toEqual([]);
});

test('A-la-demo-no-tiene-editor-manual-real', async ({ page, qa }) => {
  await qa.boot({ real: false }); await qa.go('estudio');
  const view = page.locator('[data-sc-name="Estudio de video"]');
  await expect(view).toContainText('Un día en el consultorio');
  await expect(view.locator('[data-co-ed]')).toHaveCount(0);
  await expect(view.locator('[data-enviar-cambios]')).toHaveCount(0);
  expect(qa.pageErrors).toEqual([]);
});

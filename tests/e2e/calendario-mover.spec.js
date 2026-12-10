// 0.3.34 C: mover publicaciones en el Calendario (arrastrar en escritorio, «Cambiar fecha» con teclado/móvil)
const { test, expect, CP, client } = require('./fixtures');
const pad = n => String(n).padStart(2, '0');
const ymd = d => `${d.getFullYear()}-${pad(d.getMonth() + 1)}-${pad(d.getDate())}`;
const dia = n => { const d = new Date(); d.setHours(0, 0, 0, 0); d.setDate(d.getDate() + n); return d; };
const items = (p1 = {}) => [
  { pieza_id: 'p1', titulo: 'Reel uno', formato: 'reel', fecha: ymd(dia(1)), hora: '19:00', estado: 'programado', red: 'instagram', ...p1 },
  { pieza_id: 'p2', titulo: 'Ya salió', formato: 'reel', fecha: ymd(dia(-1)), hora: '10:00', estado: 'publicado', red: 'instagram' },
];
const docs = p1 => ({ [CP]: client(), [CP + '/vivo/calendario']: { items: items(p1) } });
const host = page => page.locator('[data-sc-name="Calendario"]').first();
const row = (page, id) => page.evaluate(([CP, id]) => (window.__qa.data[CP + '/vivo/calendario'].items || []).find(x => x.pieza_id === id), [CP, id]);
const abrir = async (page, id) => {
  await page.evaluate(id => window.dispatchEvent(new CustomEvent('co-cal-q', { detail: { type: 'open', id } })), id);
};
async function verEnMes(page, fecha) {
  await host(page).getByRole('button', { name: 'Mes', exact: true }).click();
  const [y, m] = fecha.split('-').map(Number), hoy = new Date();
  const saltos = (y - hoy.getFullYear()) * 12 + (m - 1 - hoy.getMonth());
  for (let i = 0; i < saltos; i++) await host(page).getByRole('button', { name: 'Siguiente', exact: true }).click();
  return host(page).locator(`[data-dia="${fecha}"]`);
}

test('M01-cambiar-fecha-guarda-y-se-ve-en-el-nuevo-dia', async ({ page, qa }) => {
  await qa.boot({ docs: docs() }); await qa.go('calendario');
  await abrir(page, 'p1');
  const btn = host(page).getByRole('button', { name: 'Cambiar fecha de Reel uno' });
  await expect(btn).toBeVisible(); await btn.click();
  const nueva = ymd(dia(3));
  await expect(host(page).getByLabel('Nuevo día')).toBeFocused();
  await host(page).getByLabel('Nuevo día').fill(nueva);
  await host(page).getByLabel('Nueva hora').fill('08:30');
  await host(page).getByRole('button', { name: 'Guardar', exact: true }).click();
  await expect.poll(async () => { const r = await row(page, 'p1'); return r && `${r.fecha} ${r.hora} ${!!r.movida}`; }).toBe(`${nueva} 08:30 true`);
  await expect(host(page).getByRole('group', { name: 'Cambiar fecha' })).toHaveCount(0);
  const p2 = await row(page, 'p2'); expect(p2.fecha).toBe(ymd(dia(-1)));
  await host(page).getByRole('button', { name: 'Cerrar', exact: true }).first().click();
  const celda = await verEnMes(page, nueva);
  await expect(celda).toHaveAttribute('aria-label', /, 1 piezas$/);
  if (ymd(dia(1)).slice(0, 7) === nueva.slice(0, 7)) await expect(host(page).locator(`[data-dia="${ymd(dia(1))}"]`)).toHaveAttribute('aria-label', /, 0 piezas$/);
});

test('M02-lo-publicado-no-ofrece-mover', async ({ page, qa }) => {
  await qa.boot({ docs: docs() }); await qa.go('calendario');
  await abrir(page, 'p2');
  await expect(host(page).getByText('Ya salió').first()).toBeVisible();
  await expect(host(page).getByRole('button', { name: /Cambiar fecha/ })).toHaveCount(0);
  // Si está en la semana visible, intentar arrastrarlo no lo mueve
  const card = host(page).locator('[data-thumb="p2"][role="button"]');
  if (await card.count()) {
    await host(page).getByRole('button', { name: 'Cerrar', exact: true }).first().click();
    const b = await card.boundingBox();
    await page.mouse.move(b.x + b.width / 2, b.y + b.height / 2); await page.mouse.down();
    await page.mouse.move(b.x + b.width * 1.6, b.y + b.height / 2, { steps: 8 }); await page.mouse.up();
    await expect(host(page)).toContainText('Ya se publicó, no se puede mover');
  }
  await page.waitForTimeout(300);
  expect((await row(page, 'p2')).fecha).toBe(ymd(dia(-1)));
  expect(await page.evaluate(() => window.__qa.writes.filter(w => w.path.endsWith('/vivo/calendario')).length)).toBe(0);
});

test('M03-arrastrar-en-escritorio-mueve-de-dia-y-conserva-la-hora', async ({ page, qa }) => {
  // Martes de la semana que viene: siempre hay un miércoles a la derecha en la misma semana
  const hoy = dia(0), lunes = new Date(hoy); lunes.setDate(hoy.getDate() - ((hoy.getDay() + 6) % 7) + 7);
  const martes = new Date(lunes); martes.setDate(lunes.getDate() + 1);
  const miercoles = new Date(lunes); miercoles.setDate(lunes.getDate() + 2);
  await qa.boot({ docs: docs({ fecha: ymd(martes), hora: '19:15' }) }); await qa.go('calendario');
  await host(page).getByRole('button', { name: 'Siguiente', exact: true }).click();
  const card = host(page).locator('[data-thumb="p1"][role="button"]');
  await expect(card).toBeVisible();
  // A las 7 pm la tarjeta queda bajo la barra fija del chat (abajo): se trae al centro, como haría una persona
  await card.evaluate(el => el.scrollIntoView({ block: 'center' })); await page.waitForTimeout(300);
  const b = await card.boundingBox(), paso = b.width + 8;
  await page.mouse.move(b.x + b.width / 2, b.y + b.height / 2); await page.mouse.down();
  await page.mouse.move(b.x + b.width / 2 + paso, b.y + b.height / 2 + 3, { steps: 12 });
  await page.mouse.up();
  await expect.poll(async () => { const r = await row(page, 'p1'); return `${r.fecha} ${r.hora}`; }).toBe(`${ymd(miercoles)} 19:15`);
  // Optimista y luego confirmado: la tarjeta queda en la columna del miércoles
  // la tarjeta se desliza a su columna nueva con una animación: se espera a que llegue
  await expect.poll(async () => Math.abs((await card.boundingBox()).x - (b.x + paso)), { timeout: 5000 }).toBeLessThan(6);
  await expect(card).toHaveAttribute('aria-label', /miércoles/);
});

test('M04-si-falla-vuelve-a-su-lugar-y-muestra-el-error', async ({ page, qa }) => {
  await qa.boot({ docs: docs() }); await qa.go('calendario');
  await page.evaluate(CP => window.__qa.fail(CP + '/vivo/calendario'), CP);
  await abrir(page, 'p1');
  await host(page).getByRole('button', { name: 'Cambiar fecha de Reel uno' }).click();
  await host(page).getByLabel('Nuevo día').fill(ymd(dia(4)));
  await host(page).getByRole('button', { name: 'Guardar', exact: true }).click();
  await expect(host(page).getByRole('alert')).toContainText('No se pudo mover «Reel uno». Revisa tu conexión e inténtalo de nuevo.');
  expect((await row(page, 'p1')).fecha).toBe(ymd(dia(1)));
  const d = dia(1);
  await expect(host(page).getByRole('group', { name: 'Cambiar fecha' })).toBeVisible();
  // El detalle muestra la fecha original otra vez
  const corto = ['Dom', 'Lun', 'Mar', 'Mié', 'Jue', 'Vie', 'Sáb'][d.getDay()];
  await expect(host(page)).toContainText(`${corto} ${d.getDate()}`);
});

test('M05-movil-390-cambiar-fecha-sin-desbordar', async ({ page, qa }) => {
  await page.setViewportSize({ width: 390, height: 844 });
  await qa.boot({ docs: docs() }); await qa.go('calendario');
  await abrir(page, 'p1');
  const btn = host(page).getByRole('button', { name: 'Cambiar fecha de Reel uno' });
  await btn.scrollIntoViewIfNeeded(); await btn.click();
  const fecha = host(page).getByLabel('Nuevo día'), hora = host(page).getByLabel('Nueva hora');
  await expect(fecha).toBeVisible();
  for (const el of [btn, host(page).getByRole('button', { name: 'Guardar', exact: true }), host(page).getByRole('button', { name: 'Cancelar', exact: true }), fecha, hora]) {
    const b = await el.boundingBox(); expect(b.height).toBeGreaterThanOrEqual(44); expect(b.x).toBeGreaterThanOrEqual(0); expect(b.x + b.width).toBeLessThanOrEqual(390);
  }
  expect(await page.evaluate(() => document.documentElement.scrollWidth)).toBeLessThanOrEqual(390);
  await fecha.fill(ymd(dia(2))); await hora.fill('11:00');
  await host(page).getByRole('button', { name: 'Guardar', exact: true }).click();
  await expect.poll(async () => { const r = await row(page, 'p1'); return `${r.fecha} ${r.hora}`; }).toBe(`${ymd(dia(2))} 11:00`);
  expect(await page.evaluate(() => document.documentElement.scrollWidth)).toBeLessThanOrEqual(390);
});

test('M06-demo-mueve-en-local-sin-escribir', async ({ page, qa }) => {
  await qa.boot({ real: false }); await qa.go('calendario');
  const card = host(page).locator('[data-thumb][role="button"]').filter({ hasText: /Programado|Listo|Program./ }).first();
  await card.click();
  await host(page).getByRole('button', { name: /^Cambiar fecha de / }).click();
  await host(page).getByLabel('Nuevo día').fill('2026-11-30');
  await host(page).getByLabel('Nueva hora').fill('10:00');
  await host(page).getByRole('button', { name: 'Guardar', exact: true }).click();
  // El aviso dura 3 s; lo estable es el detalle, que ya muestra el nuevo día
  await expect(host(page).getByRole('group', { name: 'Cambiar fecha' })).toHaveCount(0);
  await expect(host(page)).toContainText('Lun 30 nov');
  await host(page).getByRole('button', { name: 'Siguiente', exact: true }).click();
  await expect(host(page).locator('[data-thumb][role="button"]').filter({ hasText: '10:00 am' }).first()).toHaveAttribute('aria-label', /lunes 10:00 am/);
  expect(await page.evaluate(() => window.__qa.writes.filter(w => /calendario/.test(w.path)).length)).toBe(0);
});

// 0.3.31 · Fase B: notificaciones en Bandeja, acciones por aviso, limpieza y sonido.
const { test, expect, CP, client } = require('./fixtures');
const act = (items) => ({ [CP + '/vivo/actividad']: { items } });
const lista = page => page.locator('[data-notificaciones]');
const campana = page => page.getByRole('button', { name: /^Notificaciones/ }).first();

test('la-campana-lleva-a-bandeja-notificaciones-y-copia-el-comando', async ({ page, qa, context, baseURL }) => {
  await context.grantPermissions(['clipboard-read', 'clipboard-write'], { origin: baseURL });
  await qa.boot({ docs: { [CP]: client(), ...act([{ id: 'a1', texto: 'Para conectar TikTok, escribe /creator-os:conectar tiktok en Claude Code: se abre ahí mismo y entras tú a tu cuenta', agente: 'Gerente de redes', at: Date.now() }]) } });
  await expect(campana(page)).toHaveAttribute('aria-label', 'Notificaciones: 1 sin leer');
  await campana(page).click();
  await expect(lista(page)).toBeVisible();
  const it = lista(page).locator('[data-notif="act-a1"]');
  await expect(it).toContainText('Para conectar TikTok');
  await it.getByRole('button', { name: 'Copiar comando' }).click();
  expect(await page.evaluate(() => navigator.clipboard.readText())).toBe('/creator-os:conectar tiktok');
  await expect(page.locator('body')).toContainText('Pégalo en Claude Code');
  await expect(campana(page)).toHaveAttribute('aria-label', 'Notificaciones'); // quedó leída: la campana limpia
  expect(qa.pageErrors).toEqual([]);
});

test('version-nueva-y-cuenta-por-confirmar-traen-su-accion', async ({ page, qa }) => {
  await qa.boot({ docs: { [CP]: { ...client(), plantilla_version: '0.3.30', redes: { instagram: { estado: 'conectada', cuenta: '@prueba', fuente: 'navegador', confirmada: false } } }, [CP + '/vivo/resumen']: { at: Date.now(), actualizacion: { version: '0.3.31', at: Date.now() } } } });
  await campana(page).click();
  await expect(lista(page).locator('[data-notif^="upd-"]').getByRole('button', { name: 'Copiar comando' })).toBeVisible();
  const cuenta = lista(page).locator('[data-notif^="cuenta-instagram"]');
  await expect(cuenta).toContainText('¿@prueba es tu cuenta de Instagram?');
  await expect(cuenta.getByRole('button', { name: 'Revisar' })).toBeVisible();
  await cuenta.getByRole('button', { name: 'Aprobar cuenta' }).click();
  await expect.poll(() => page.evaluate(cp => window.__qa.data[cp].redes.instagram.confirmada, CP)).toBe(true);
  await expect(cuenta).toHaveCount(0);
});

test('eliminar-limpiar-deshacer-y-recordar-al-recargar', async ({ page, qa }) => {
  const items = [{ id: 'b1', texto: 'Revisé tus videos: no había ninguno en Crudos', agente: 'Editor', at: Date.now() - 60000 }, { id: 'b2', texto: 'Hice el respaldo diario', agente: 'Tu oficina', at: Date.now() }];
  await qa.boot({ docs: { [CP]: client(), ...act(items) } });
  await campana(page).click();
  await lista(page).locator('[data-notif="act-b1"]').getByRole('button', { name: 'Eliminar notificación' }).click();
  await expect(lista(page).locator('[data-notif="act-b1"]')).toHaveCount(0);
  await page.reload(); await page.waitForFunction(() => window.__coMotor?.ok);
  await campana(page).click();
  await expect(lista(page).locator('[data-notif="act-b2"]')).toBeVisible();
  await expect(lista(page).locator('[data-notif="act-b1"]')).toHaveCount(0); // lo eliminado no vuelve
  await page.getByRole('button', { name: 'Marcar todas como leídas' }).click();
  await expect(campana(page)).toHaveAttribute('aria-label', 'Notificaciones');
  await page.locator('[data-limpiar]').click();
  await expect(lista(page)).toContainText('No tienes notificaciones');
  await page.getByRole('button', { name: /Deshacer/ }).click();
  await expect(lista(page).locator('[data-notif="act-b2"]')).toBeVisible();
  expect(qa.pageErrors).toEqual([]);
});

test('suena-con-avisos-nuevos-en-vivo-y-se-puede-silenciar', async ({ page, qa }) => {
  await qa.boot({ docs: { [CP]: client(), ...act([{ id: 'c0', texto: 'Ya estaba', agente: 'Tu oficina', at: Date.now() - 60000 }]) } });
  await page.waitForTimeout(2000);
  expect(await page.evaluate(() => window.__coSonidos || 0)).toBe(0); // lo que ya estaba al abrir no suena
  await qa.put(CP + '/vivo/actividad', { items: [{ id: 'c0', texto: 'Ya estaba', at: Date.now() - 60000 }, { id: 'c1', texto: 'Conecté tu Instagram como @prueba', agente: 'Gerente de redes', at: Date.now() }] });
  await expect.poll(() => page.evaluate(() => window.__coSonidos || 0)).toBe(1);
  await campana(page).click();
  const sw = page.locator('[data-sonido]');
  await expect(sw).toHaveAttribute('aria-checked', 'true');
  await sw.click();
  await expect(sw).toHaveAttribute('aria-checked', 'false');
  await qa.put(CP + '/vivo/actividad', { items: [{ id: 'c2', texto: 'Hice el respaldo diario', at: Date.now() }] });
  await expect(lista(page).locator('[data-notif="act-c2"]')).toBeVisible();
  expect(await page.evaluate(() => window.__coSonidos)).toBe(1);
});

test('en-movil-la-campana-tambien-lleva-a-notificaciones', async ({ page, qa }) => {
  await page.setViewportSize({ width: 390, height: 844 });
  await qa.boot({ docs: { [CP]: client(), ...act([{ id: 'd1', texto: 'No pude leer tus números de Instagram: abre el panel del navegador', agente: 'Analizador', at: Date.now() }]) } });
  await campana(page).click();
  await expect(lista(page).locator('[data-notif="act-d1"]').getByRole('button', { name: 'Reintentar' })).toBeVisible();
  expect(await page.evaluate(() => document.documentElement.scrollWidth - innerWidth)).toBeLessThanOrEqual(0);
});

// 0.3.27 · Aviso de versión nueva en la campana y «Recargar» cuando la plataforma se actualiza abierta.
const { test, expect, CP, client } = require('./fixtures');
const avisos = page => page.evaluate(() => (window.__coAvisos.items || []).map(x => x.id + '|' + x.title + '|' + (x.detail || '')));

test('version-nueva-avisa-en-la-campana-con-el-comando', async ({ page, qa }) => {
  await qa.boot({ docs: { [CP]: { ...client(), plantilla_version: '0.3.26' }, [CP + '/vivo/resumen']: { at: Date.now(), actualizacion: { version: '0.3.27', at: Date.now() } } } });
  await expect.poll(() => avisos(page)).toContainEqual(expect.stringContaining('upd-0.3.27|Hay una versión nueva de Creator OS (0.3.27)|Para ponerla, escribe /creator-os:actualizar'));
  await expect(page.getByTestId('aviso-recargar')).toHaveCount(0);
  expect(qa.pageErrors).toEqual([]);
});

test('misma-version-no-avisa', async ({ page, qa }) => {
  await qa.boot({ docs: { [CP]: { ...client(), plantilla_version: '0.3.27' }, [CP + '/vivo/resumen']: { at: Date.now(), actualizacion: { version: '0.3.27', at: Date.now() } } } });
  await page.waitForTimeout(500);
  expect((await avisos(page)).some(x => x.startsWith('upd-'))).toBe(false);
});

test('plataforma-abierta-al-actualizar-pide-recargar', async ({ page, qa }) => {
  await qa.boot({ docs: { [CP]: { ...client(), plantilla_version: '0.3.26' }, [CP + '/vivo/resumen']: { at: Date.now(), actualizacion: { version: '0.3.27', at: Date.now() } } } });
  await expect(page.getByTestId('aviso-recargar')).toHaveCount(0);
  await expect.poll(() => avisos(page)).toContainEqual(expect.stringContaining('upd-0.3.27'));
  await qa.put(CP, { ...client(), plantilla_version: '0.3.27' });
  const ban = page.getByTestId('aviso-recargar');
  await expect(ban).toBeVisible();
  await expect(ban).toContainText('Tu plataforma se actualizó');
  await expect.poll(async () => (await avisos(page)).some(x => x.startsWith('upd-'))).toBe(false);
  await Promise.all([page.waitForEvent('load'), ban.getByRole('button', { name: 'Recargar' }).click()]);
  await expect(page.locator('body')).toContainText('Mi edificio');
  expect(qa.pageErrors).toEqual([]);
});

test('ayuda-explica-como-actualizar-y-la-app', async ({ page, qa }) => {
  await qa.boot();
  await qa.go('ayuda');
  await expect(page.locator('body')).toContainText('¿Cómo actualizo Creator OS?');
  await expect(page.locator('body')).toContainText('¿La app de mi escritorio se actualiza sola?');
});

test('demo-no-pide-recargar', async ({ page, qa }) => {
  await qa.boot({ real: false });
  await expect(page.getByTestId('aviso-recargar')).toHaveCount(0);
});

test('actividad-de-la-oficina-al-abrir-llega-a-la-campana', async ({ page, qa }) => {
  await qa.boot({ docs: { [CP]: client(), [CP + '/vivo/actividad']: { items: [{ id: 'x1', texto: 'Conecté tu Instagram como @prueba', agente: 'Gerente de redes', at: Date.now() }] } } });
  await expect.poll(() => avisos(page)).toContainEqual(expect.stringContaining('act-x1|Conecté tu Instagram como @prueba'));
});

// 0.3.41 · Editor por capas: versión del estilo y «Volver al anterior» (Director de edición)
const { test, expect, CP, client } = require('./fixtures');
const pedidos = page => page.evaluate(cp => Object.entries(window.__qa.data).filter(([k]) => k.startsWith(cp + '/pedidos/')).map(([, v]) => v), CP);

test('S01-estilo-con-version-y-volver-al-anterior', async ({ page, qa }) => {
  await qa.boot({ docs: { [CP]: { ...client(), estilo: { plantilla: 'estilo/plantilla.yaml', version: 2, nombre: 'Serif fina con rótulos de hora', historial: [{ version: 1, at: '2026-12-10T10:00:00Z', resumen: 'Estilo base' }] } } } });
  await qa.go('estudio');
  const linea = page.getByRole('group', { name: 'Tu estilo de edición' });
  await expect(linea).toContainText('Serif fina con rótulos de hora');
  await expect(linea).toContainText('versión 2');
  await linea.locator('[data-volver-estilo]').click();
  await expect(linea).toContainText('vuelven al estilo anterior');
  await expect.poll(async () => (await pedidos(page)).filter(p => p.agente === 'estilo' && p.accion === 'volver').length).toBe(1);
  expect(qa.pageErrors).toEqual([]);
});

test('S02-sin-historial-no-ofrece-volver', async ({ page, qa }) => {
  await qa.boot({ docs: { [CP]: { ...client(), estilo: { plantilla: 'estilo/plantilla.yaml', version: 1 } } } });
  await qa.go('estudio');
  await expect(page.locator('[data-volver-estilo]')).toHaveCount(0);
});

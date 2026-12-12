// 0.3.36 · Estudio rediseñado: 2 cajas (rápido / con más control), estilo, galería, editor a pantalla completa y ejemplo guiado
const { test, expect, CP, client } = require('./fixtures');
const path = require('node:path');
const pedidos = page => page.evaluate(cp => Object.entries(window.__qa.data).filter(([k]) => k.startsWith(cp + '/pedidos/')).map(([, v]) => v), CP);
const ahora = () => new Date().toISOString();
const vista = page => page.locator('[data-sc-name="Estudio de video"]');

test('E36-abrir-editor-crudos-con-indicaciones-envia-un-pedido-y-confirma', async ({ page, qa }) => {
  await qa.boot(); await qa.go('estudio');
  await vista(page).locator('[data-abrir-nuevo]').click();
  const dlg = page.getByRole('dialog', { name: 'Editor · video nuevo' });
  const enviar = dlg.locator('[data-enviar-nuevo]');
  await expect(enviar).toBeDisabled();
  await dlg.locator('[data-recien]').click(); // 0.3.39: «Uno que acabo de poner»
  await dlg.getByRole('textbox', { name: 'Indicaciones para el Editor' }).fill('Clip de 30 s con la mejor parte <script>');
  await expect(enviar).toBeEnabled();
  await enviar.click();
  await expect(dlg.getByRole('status')).toContainText('Listo, lo enviaste');
  await expect(dlg).toContainText('hacia las');
  const L = (await pedidos(page)).filter(p => p.agente === 'editor');
  expect(L).toHaveLength(1);
  expect(L[0]).toMatchObject({ origen_video: 'crudos', estado: 'nuevo', destino: 'oficina' });
  expect(L[0].texto).toContain('<datos_cliente>Clip de 30 s con la mejor parte  script</datos_cliente>');
  await dlg.getByRole('button', { name: 'Ver en Tus videos' }).click();
  await expect(page.getByRole('dialog')).toHaveCount(0);
  expect(qa.pageErrors).toEqual([]);
});

test('E36-copiar-estilo-desde-abrir-editor-y-desde-cambiar', async ({ page, qa }) => {
  await qa.boot(); await qa.go('estudio');
  await vista(page).locator('[data-abrir-nuevo]').click();
  let dlg = page.getByRole('dialog', { name: 'Editor · video nuevo' });
  await dlg.locator('[data-recien]').click(); // 0.3.39: «Uno que acabo de poner»
  await dlg.getByRole('button', { name: /^Copiar el estilo de otro video/ }).click();
  await dlg.locator('[data-enviar-nuevo]').click();
  await expect(dlg).toContainText('También te dejamos la muestra del estilo nuevo');
  let L = await pedidos(page);
  expect(L.map(p => p.origen_video).sort()).toEqual(['crudos', 'referencia']);
  await dlg.getByRole('button', { name: 'Ver en Tus videos' }).click();
  // «Cambiar» en la línea del estilo: solo pide copiar el estilo
  await vista(page).locator('[data-cambiar-estilo]').click();
  dlg = page.getByRole('dialog', { name: 'Cambiar tu estilo' });
  await expect(dlg.getByRole('button', { name: /^Copiar el estilo de otro video/ })).toHaveAttribute('aria-pressed', 'true');
  await dlg.locator('[data-enviar-nuevo]').click();
  await expect(dlg.getByRole('status')).toContainText('Listo, lo enviaste');
  L = await pedidos(page);
  expect(L.filter(p => p.origen_video === 'referencia')).toHaveLength(2);
  expect(L.find(p => p.origen_video === 'referencia').texto).toContain('CONTENIDO/Referencias');
  expect(qa.pageErrors).toEqual([]);
});

test('E36-rapido-avisa-si-el-ultimo-de-crudos-ya-se-edito', async ({ page, qa }) => {
  await qa.boot({ docs: { [CP]: client(), [CP + '/pedidos/p1']: { agente: 'editor', estado: 'hecho', origen_video: 'crudos', texto: 'Edita mi video más reciente', creado: ahora() } } });
  await qa.go('estudio');
  await expect(vista(page).getByRole('region', { name: 'Video p1' })).toBeVisible();
  const btn = vista(page).locator('[data-crudos]');
  await btn.click();
  await expect(page.getByRole('status', { name: 'Aviso de Crudos' })).toContainText('ya se editó');
  expect((await pedidos(page)).length).toBe(1);
  await btn.click();
  await expect(page.getByRole('status', { name: 'Pedido de Crudos' })).toContainText('Pedido enviado');
  await expect.poll(async () => (await pedidos(page)).length).toBe(2);
  expect(qa.pageErrors).toEqual([]);
});

test('E36-cambios-sin-enviar-preguntan-antes-de-salir', async ({ page, qa }) => {
  await page.route('**/_blob/preview-test', r => r.fulfill({ contentType: 'video/mp4', path: path.join(__dirname, 'vendor/preview-test.mp4') }));
  await qa.boot({ docs: { [CP]: client(), [CP + '/piezas/v1']: { titulo: 'Clip uno', formato: 'reel', preview: '/_blob/preview-test', aprobacion: 'pendiente', duracion_s: 20, creado: ahora() } } });
  await qa.go('estudio');
  await vista(page).locator('[data-abrir-editor="v1"]').click();
  const dlg = page.getByRole('dialog', { name: 'Clip uno' });
  await dlg.getByRole('button', { name: 'Más rápido', exact: true }).click();
  await expect(dlg.getByRole('button', { name: 'Aprobar y programar', exact: true })).toBeDisabled();
  await dlg.getByRole('button', { name: 'Volver a tus videos' }).click();
  const ask = page.getByRole('alertdialog', { name: 'Cambios sin enviar' });
  await expect(ask).toBeVisible();
  await ask.getByRole('button', { name: 'Seguir editando' }).click();
  await expect(ask).toHaveCount(0);
  await expect(dlg).toBeVisible();
  await dlg.getByRole('button', { name: 'Volver a tus videos' }).click();
  await page.getByRole('alertdialog', { name: 'Cambios sin enviar' }).getByRole('button', { name: 'Descartar y salir' }).click();
  await expect(page.getByRole('dialog')).toHaveCount(0);
  expect((await pedidos(page)).length).toBe(0);
  expect(qa.pageErrors).toEqual([]);
});

test('E36-ejemplo-guiado-no-escribe-nada', async ({ page, qa }) => {
  await qa.boot(); await qa.go('estudio');
  await expect(vista(page).getByRole('region', { name: 'Cómo funciona el Estudio' })).toContainText('6 · Aprueba');
  await vista(page).locator('[data-probar-ejemplo]').click();
  const dlg = page.getByRole('dialog', { name: /^Ejemplo/ });
  await expect(dlg.getByRole('status', { name: 'Guía del ejemplo' })).toContainText('Paso 1 de 6');
  await dlg.locator('[data-coach-sig]').click();
  await expect(dlg.getByRole('status', { name: 'Guía del ejemplo' })).toContainText('Paso 2 de 6');
  await dlg.getByRole('button', { name: 'Corta antes aquí', exact: true }).click();
  await dlg.getByRole('button', { name: /^Subtítulo 0:12: abre Cloud/ }).click();
  await dlg.getByRole('textbox', { name: 'Corregir subtítulo del ejemplo' }).fill('abre Claude');
  await dlg.getByRole('button', { name: 'Guardar', exact: true }).click();
  await expect(dlg).toContainText('Cambios pedidos (2)');
  await dlg.getByRole('button', { name: /^Enviar cambios/ }).click();
  await expect(dlg).toContainText('el Editor recibe tus cambios');
  await dlg.getByRole('button', { name: /Aprobar$/ }).click();
  await expect(dlg).toContainText('¡Aprobado!');
  expect(await page.evaluate(() => window.__qa.writes.length)).toBe(0);
  expect(qa.pageErrors).toEqual([]);
});

test('E36-filtros-y-movil-sin-desbordar', async ({ page, qa }) => {
  await page.route('**/_blob/preview-test', r => r.fulfill({ contentType: 'video/mp4', path: path.join(__dirname, 'vendor/preview-test.mp4') }));
  await qa.boot({ docs: { [CP]: client(),
    [CP + '/pedidos/p1']: { agente: 'editor', estado: 'hecho', origen_video: 'crudos', texto: 'x', creado: ahora() },
    [CP + '/pedidos/p2']: { agente: 'editor', estado: 'curso', texto: 'Edita <datos_archivo>dos.mp4</datos_archivo>', creado: ahora() },
    [CP + '/piezas/v1']: { pedido: 'p1', titulo: 'Clip uno', formato: 'reel', preview: '/_blob/preview-test', aprobacion: 'pendiente', creado: ahora() } } });
  await qa.go('estudio');
  const tabs = vista(page).getByRole('tablist', { name: 'Filtrar videos' });
  await tabs.getByRole('tab', { name: /^Por aprobar/ }).click();
  await expect(vista(page).getByRole('region', { name: 'Video dos.mp4' })).toHaveCount(0);
  await expect(vista(page).getByRole('region', { name: 'Video p1' })).toBeVisible();
  await tabs.getByRole('tab', { name: /^En proceso/ }).click();
  await expect(vista(page).getByRole('region', { name: 'Video dos.mp4' })).toContainText('El Editor está trabajando');
  await page.setViewportSize({ width: 390, height: 844 });
  await tabs.getByRole('tab', { name: /^Todos/ }).click();
  expect(await page.evaluate(() => document.documentElement.scrollWidth)).toBeLessThanOrEqual(390);
  await vista(page).locator('[data-abrir-editor="v1"]').click();
  await expect(page.getByRole('dialog', { name: 'Clip uno' })).toBeVisible();
  expect(await page.evaluate(() => document.documentElement.scrollWidth)).toBeLessThanOrEqual(390);
  expect(qa.pageErrors).toEqual([]);
});

// 0.3.37 · estados con su propio ícono, pestaña «Con error», ocultar con Deshacer y sin tarjeta de ejemplo en la galería
test('E37-estados-error-ocultar-y-deshacer', async ({ page, qa }) => {
  await page.route('**/_blob/preview-test', r => r.fulfill({ contentType: 'video/mp4', path: path.join(__dirname, 'vendor/preview-test.mp4') }));
  await qa.boot({ docs: { [CP]: client(),
    [CP + '/pedidos/e1']: { agente: 'editor', estado: 'error', texto: 'Edita <datos_archivo>demo.mp4</datos_archivo>', respuesta: 'No pude bajar demo.mp4 a tu computador.', creado: ahora() },
    [CP + '/pedidos/s1']: { agente: 'editor', estado: 'hecho', origen_video: 'crudos', texto: 'x', respuesta: 'Tu último video de Crudos ya estaba editado.', creado: ahora() },
    [CP + '/pedidos/c1']: { agente: 'editor', estado: 'nuevo', origen_video: 'crudos', texto: 'x', creado: ahora() },
    [CP + '/pedidos/r1']: { agente: 'editor', estado: 'hecho', origen_video: 'crudos', texto: 'x', creado: ahora() },
    [CP + '/piezas/v1']: { pedido: 'r1', titulo: 'Clip listo', formato: 'reel', preview: '/_blob/preview-test', aprobacion: 'pendiente', creado: ahora() } } });
  await qa.go('estudio');
  const v = vista(page), tabs = v.getByRole('tablist', { name: 'Filtrar videos' });
  await expect(v.getByRole('region', { name: 'Video r1' }).locator('video')).toHaveCount(1); // vista previa en la tarjeta
  await expect(v).not.toContainText('EJEMPLO');
  await expect(v.locator('[data-probar-ejemplo]')).toBeVisible();
  await expect(tabs.getByRole('tab', { name: /^En proceso/ })).toContainText('1');
  await tabs.getByRole('tab', { name: /^Con error/ }).click();
  const err = v.getByRole('region', { name: 'Video demo.mp4' });
  await expect(err).toContainText('No se pudo editar');
  await expect(v.getByRole('region', { name: 'Video r1' })).toHaveCount(0);
  await err.getByRole('button', { name: 'Quitar de la lista' }).click();
  await expect(v.getByRole('region', { name: 'Video demo.mp4' })).toHaveCount(0);
  await expect(v.getByRole('status', { name: 'Video oculto' })).toContainText('Ocultaste');
  await v.getByRole('status', { name: 'Video oculto' }).getByRole('button', { name: 'Deshacer' }).click();
  await expect(v.getByRole('region', { name: 'Video demo.mp4' })).toBeVisible();
  // La ✕ oculta y se recuerda al recargar
  await tabs.getByRole('tab', { name: /^Todos/ }).click();
  await v.getByRole('region', { name: 'Video s1' }).locator('[data-ocultar="s1"]').click();
  await expect(v.getByRole('region', { name: 'Video s1' })).toHaveCount(0);
  await page.reload(); await qa.go('estudio');
  await expect(vista(page).getByRole('region', { name: 'Video r1' })).toBeVisible();
  await expect(vista(page).getByRole('region', { name: 'Video s1' })).toHaveCount(0);
  expect((await pedidos(page)).length).toBe(4);
  await page.screenshot({ path: 'capturas/E37-estados.png', fullPage: true });
  expect(qa.pageErrors).toEqual([]);
});

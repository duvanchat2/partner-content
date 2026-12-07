const { test, expect, CP, SCREENS, client } = require('./fixtures');

test('01-demo-all-screens', async ({ page, qa }) => {
  test.setTimeout(300000);
  await qa.boot({ real: false });
  for (const screen of SCREENS) { await qa.go(screen); await qa.capture('01-demo-' + screen); }
  await qa.go('bandeja');
  await expect(page.locator('body')).toContainText('blanqueamiento');
  await qa.go('porhacer'); await page.getByRole('button', { name: /^Ver la referencia:/ }).first().click();
  await expect(page.locator('video').last()).toHaveAttribute('poster', /posters\/demo-/);
  await qa.capture('01-demo-reference');
  expect(qa.pageErrors).toEqual([]);
  expect(qa.failedRequests).toEqual([]);
  expect(qa.consoleErrors).toEqual([]);
});

test('02-real-empty-all-screens', async ({ page, qa }) => {
  test.setTimeout(300000);
  await qa.boot();
  for (const screen of SCREENS) {
    await qa.go(screen); await qa.capture('02-real-' + screen);
    const text = await page.locator('body').innerText();
    expect.soft(text, screen).not.toMatch(/Laura|Mauricio|@dralaura|@dentistamx|18[., ]420|blanqueamiento|26 de nov/i);
    const src = await page.locator('img[src],video[src],source[src]').evaluateAll(els => els.map(e => e.getAttribute('src')).filter(Boolean));
    expect.soft(src.filter(x => /demo[-.]|posters\/demo/.test(x)), screen).toEqual([]);
  }
  expect(qa.pageErrors).toEqual([]);
});

test('03-piece-lifecycle-and-stable-identity', async ({ page, qa }) => {
  await qa.boot(); await qa.send('dame 3 ideas de reels');
  await expect.poll(() => page.evaluate(cp => Object.keys(window.__qa.data).filter(k => k.startsWith(cp + '/piezas/')).length, CP)).toBe(3);
  const ids = await page.evaluate(() => window.__coMotor.piezas.map(p => [p.pid, p.n]));
  await page.evaluate(() => window.__qa.reorder());
  expect(await page.evaluate(() => window.__coMotor.piezas.map(p => [p.pid, p.n]).sort())).toEqual(ids.sort());
  await qa.go('bandeja');
  await expect(page.getByText('Formación práctica', { exact: true }).first()).toBeVisible();
  const p = await page.evaluate(() => window.__coMotor.piezas.find(p => p.titulo === 'Formación práctica'));
  await page.locator('article').filter({ hasText: 'Formación práctica' }).getByRole('button', { name: /Pedir cambios/i }).click();
  await page.locator('[data-chg-input]').fill('Más claro');
  await page.locator('[data-chg-input]').press('Enter');
  await expect.poll(() => page.evaluate(p => window.__qa.data[p]?.version, CP + '/piezas/' + p.pid)).toBe(2);
  await expect.poll(() => page.evaluate(p => window.__qa.data[p]?.aprobacion, CP + '/piezas/' + p.pid)).toBe('pendiente');
  await page.locator('article').filter({ hasText: 'Formación práctica' }).getByRole('button', { name: /check Aprobar$/ }).click();
  await expect.poll(() => page.evaluate(() => window.__coMotor.comps[0].state.listo.length)).toBe(1);
  await qa.go('porhacer');
  await page.getByRole('button', { name: /Ya lo grabé/i }).first().click();
  await expect.poll(() => page.evaluate(p => window.__qa.data[p]?.grabado, CP + '/piezas/' + p.pid)).toBe(true);
  const writes = await page.evaluate(() => window.__qa.writes);
  expect(writes.some(w => w.value?.aprobacion === 'cambios')).toBe(true);
  expect(writes.some(w => w.value?.version === 2)).toBe(true);
  expect(writes.some(w => w.value?.grabado === true)).toBe(true);
  expect(qa.pageErrors).toEqual([]);
});

test('04-chat-learning-double-send-and-timeout', async ({ page, qa }) => {
  await qa.boot(); await qa.send('no uses emojis');
  await expect(page.locator('body')).toContainText('Anotado');
  await expect.poll(() => page.evaluate(cp => window.__qa.data[cp].aprendido.length, CP)).toBe(1);
  await page.evaluate(() => window.__qa.sampleMode('hang'));
  await page.clock.install();
  await qa.send('primer pedido'); await qa.send('segundo pedido');
  await expect(page.locator('body')).toContainText(/Espera|espera|termin/i);
  expect(await page.evaluate(() => window.__qa.samples.filter(p => /<pedido>\s*segundo pedido\s*<\/pedido>/.test(p)).length)).toBe(0);
  await page.clock.fastForward(91000);
  await expect(page.locator('body')).toContainText('Se me cruzaron los cables');
  await expect.poll(() => page.evaluate(() => window.__coMotor.comps[0].state.dirTyping)).toBe(false);
});

const measured = () => ({ instagram: { seguidores: 1234, al: Date.now(), totales: { guardados: 77, compartidos: null, vistas: 9876, alcance: null }, serie: [], publicaciones: [{ titulo: 'Taller publicado', formato: 'reel', permalink: 'https://www.instagram.com/p/prueba-publicacion/', publicado_en: new Date().toISOString(), metricas: { likes: 42, vistas: 9876, guardados: null, compartidos: 8 }, evaluacion: { estado: 'ganador', motivo: 'Resultado observado' } }] } });
test('05-late-data-all-projections', async ({ page, qa }) => {
  test.setTimeout(300000); // Multiple screens/timers under software WebGL on the local PC.
  const c = client(); c.redes = { instagram: { estado: 'conectada', cuenta: '@marca_test' } };
  await qa.boot({ docs: { [CP]: c } }); await qa.go('cerebro');
  await page.waitForTimeout(3000);
  await qa.put(CP, { ...c, cerebro: { vende: 'Formación sintética', avatar: 'Estudiantes de prueba' } });
  await page.getByRole('button', { name: 'Identidad', exact: true }).click();
  await expect(page.locator('body')).toContainText('Formación sintética');
  await qa.capture('05-late-brain');
  await qa.go('calendario'); await page.waitForTimeout(3000);
  const today = await page.evaluate(() => { const d = new Date(); return `${d.getFullYear()}-${String(d.getMonth()+1).padStart(2,'0')}-${String(d.getDate()).padStart(2,'0')}`; });
  await qa.put(CP + '/vivo/calendario', { items: [{ pieza_id: 'calendar-test', titulo: 'Agenda real de prueba', red: 'instagram', formato: 'reel', fecha: today, hora: '12:00', estado: 'programado' }] });
  await expect(page.getByRole('button', { name: /Agenda real de prueba/ })).toBeVisible(); await qa.capture('05-late-calendar');
  await qa.go('metricas'); await page.waitForTimeout(3000); await qa.put(CP + '/vivo/metricas', measured());
  await expect(page.locator('body')).toContainText('77'); await expect(page.locator('body')).toContainText('—'); await qa.capture('05-late-metrics');
  await qa.go('edificio'); await page.waitForTimeout(3000);
  await qa.put(CP + '/vivo/estado', { items: { editor: { estado: 'curso', tarea: 'Trabajando en prueba', hecho: 0, total: 1, at: Date.now() } } });
  await expect.poll(() => page.evaluate(() => window.__coMotor.comps[0].state.floors.produccion.on)).toBe(true);
  await expect(page.locator('body')).toContainText('Trabajando en prueba');
});

test('06-calendar-count-updates-on-piece-snapshot', async ({ page, qa }) => {
  await qa.boot(); await qa.go('calendario');
  await qa.put(CP + '/piezas/new', { titulo: 'Nueva pendiente', formato: 'reel', aprobacion: 'pendiente', texto: 'Texto completo' });
  await expect(page.locator('body')).toContainText(/1\s*por aprobar/i);
});

test('07-winners-real-null-and-permalink', async ({ page, qa }) => {
  const c = client(); c.redes = { instagram: { estado: 'conectada', cuenta: '@marca_test' } };
  await qa.boot({ docs: { [CP]: c, [CP + '/vivo/metricas']: measured() } });
  await qa.go('ganadores');
  await expect(page.locator('body')).toContainText('Taller publicado');
  await page.getByRole('button', { name: /Ver detalles/i }).first().click();
  await expect.soft(page.locator('body')).toContainText('—');
  await expect.soft(page.locator('body')).toContainText(/9[., ]?876/);
  await page.evaluate(() => { window.__opened = []; window.open = url => { window.__opened.push(url); return null; }; });
  await page.getByRole('button', { name: /Ver la publicación en/ }).first().click();
  expect(await page.evaluate(() => window.__opened)).toEqual(['https://www.instagram.com/p/prueba-publicacion/']);
});

test('08-brain-forget-undo-and-edit', async ({ page, qa }) => {
  test.setTimeout(300000); // Multiple screens/timers under software WebGL on the local PC.
  const c = client(); c.cerebro = { vende: 'Talleres', avatar: 'Personas que estudian' }; c.aprendido = [{ t: 'Regla sintética', zona: 'voz' }];
  await qa.boot({ docs: { [CP]: c } }); await qa.go('cerebro');
  await expect(page.locator('body')).toContainText(/11\s*%/);
  await page.getByRole('button', { name: 'Identidad', exact: true }).click();
  await expect(page.locator('body')).toContainText('Talleres');
  await page.getByRole('button', { name: 'Lo que aprendí', exact: true }).click();
  await page.getByRole('button', { name: 'Olvidar', exact: true }).click();
  await page.getByRole('button', { name: 'Deshacer', exact: true }).click();
  await page.waitForTimeout(5200);
  expect(await page.evaluate(cp => window.__qa.data[cp].aprendido.length, CP)).toBe(1);
  await page.getByRole('button', { name: 'Editar', exact: true }).click();
  await page.locator('[data-edit-input]').fill('Regla editada'); await page.locator('[data-edit-input]').press('Enter');
  await expect.poll(() => page.evaluate(cp => window.__qa.data[cp].aprendido[0].t, CP)).toBe('Regla editada');
  await page.getByRole('button', { name: 'Olvidar', exact: true }).click(); await page.waitForTimeout(5200);
  expect(await page.evaluate(cp => window.__qa.data[cp].aprendido.length, CP)).toBe(0);
});

test('09-meta-invalid-links', async ({ page, qa }) => {
  await qa.boot(); await qa.go('redes');
  await page.evaluate(() => { window.__opened = []; window.open = url => { window.__opened.push(url); return null; }; });
  for (const link of ['', 'https://evil.example/meta/connect?cid=cliente-test', 'https://metaos.kennypartnerclub.com/creatoros-meta/meta/connect?cid=otro']) {
    await qa.put(CP, { ...client(), meta_conectar: link });
    await expect.poll(() => page.evaluate(() => window.__coMotor.c.meta_conectar)).toBe(link);
    await page.locator('[data-main="instagram"]').click();
    await expect.poll(() => page.evaluate(cp => window.__qa.data[cp].redes?.instagram?.estado, CP)).toBe('conectando');
    expect(await page.evaluate(cp => window.__qa.data[cp].redes.instagram.fuente, CP)).toBe('navegador');
    await page.locator('[data-main="instagram"]').click();
    await expect.poll(() => page.evaluate(cp => window.__qa.data[cp].redes.instagram.estado, CP)).toBe('sin_conectar');
  }
  expect(await page.evaluate(() => window.__opened)).toEqual([]);
});

test('10-floors-expire', async ({ page, qa }) => {
  await qa.boot();
  await qa.put(CP + '/vivo/estado', { items: { editor: { estado: 'curso', tarea: 'Trabajando en prueba', total: 1, hecho: 0, at: Date.now() } } });
  await expect.poll(() => page.evaluate(() => window.__coMotor.comps[0].state.floors.produccion.on)).toBe(true);
  await qa.put(CP + '/vivo/estado', { items: { editor: { estado: 'curso', tarea: 'Trabajo viejo', total: 1, hecho: 0, at: Date.now() - 46 * 60000 } } });
  await expect.poll(() => page.evaluate(() => window.__coMotor.comps[0].state.floors.produccion.on)).toBe(false);
});

test('11-webgl-recovery-and-navigation', async ({ page, qa }) => {
  await qa.boot(); await page.waitForFunction(() => !!window.__coMotor.comps[0].h3d);
  await page.evaluate(() => { window.__old3d = window.__coMotor.comps[0].h3d; window.__old3d.r.domElement.dispatchEvent(new Event('webglcontextlost', { cancelable: true })); });
  await page.waitForFunction(() => window.__coMotor.comps[0].h3d && window.__coMotor.comps[0].h3d !== window.__old3d);
  await qa.go('bandeja'); await qa.go('edificio');
  await page.waitForFunction(() => !!window.__coMotor.comps[0].h3d);
  expect(await page.locator('canvas').count()).toBeLessThan(5);
  expect(qa.pageErrors).toEqual([]);
});

test('12-speed-and-renderer-budget', async ({ page, qa }, info) => {
  await page.emulateMedia({ reducedMotion: 'no-preference' });
  const t = Date.now(); await qa.boot(); const usable = Date.now() - t;
  await page.waitForFunction(() => !!window.__coMotor.comps[0].h3d); const three = Date.now() - t;
  const cdp = await page.context().newCDPSession(page); await cdp.send('Performance.enable');
  const before = await cdp.send('Performance.getMetrics'); await page.waitForTimeout(3000); const after = await cdp.send('Performance.getMetrics');
  const renderer = await page.evaluate(() => { const h = window.__coMotor.comps[0].h3d; return { memory: h.r.info.memory, render: h.r.info.render, canvases: document.querySelectorAll('canvas').length }; });
  const babel = await page.evaluate(() => window.__qaPerf.babel);
  const babelLoaded = await page.evaluate(() => !!window.Babel);
  const perf = { usableMs: usable, threeMs: three, babelLoaded, babel, babelMs: babel.reduce((n, x) => n + x.ms, 0), before, after, renderer, environment: 'headless Chromium; SwiftShader; fonts omitted; localhost; mock Claude' };
  require('node:fs').writeFileSync(require('node:path').join(__dirname, 'evidencia/performance-v3.json'), JSON.stringify(perf, null, 2));
  await info.attach('performance', { body: JSON.stringify(perf, null, 2), contentType: 'application/json' });
  // Observation, not a production SLA: GPU/Claude host are not represented here.
  expect(Number.isFinite(usable) && usable > 0).toBe(true);
  await page.emulateMedia({ reducedMotion: 'reduce' });
});

test('13-mobile-all-screens', async ({ page, qa }) => {
  test.setTimeout(300000);
  await page.setViewportSize({ width: 390, height: 844 }); await qa.boot();
  for (const screen of SCREENS) {
    await qa.go(screen); await qa.capture('13-mobile-' + screen);
    expect.soft(await page.evaluate(() => document.documentElement.scrollWidth), screen).toBeLessThanOrEqual(390);
  }
});

test('15-real-approved-piece-has-no-demo-poster', async ({ page, qa }) => {
  await qa.boot({ docs: { [CP]: client(), [CP + '/piezas/p1']: { titulo: 'Pieza propia', formato: 'reel', texto: 'Guion propio', aprobacion: 'aprobado' } } });
  await qa.go('porhacer');
  await expect(page.locator('body')).toContainText('Pieza propia');
  expect(await page.locator('img[src*="posters/demo"]').count()).toBe(0);
});

test('16-recording-write-failure-does-not-mark-done', async ({ page, qa }) => {
  await qa.boot({ docs: { [CP]: client(), [CP + '/piezas/p1']: { titulo: 'Pieza propia', formato: 'reel', texto: 'Guion propio', aprobacion: 'aprobado' } } });
  await qa.go('porhacer'); await page.evaluate(() => window.__qa.fail('*'));
  await page.getByRole('button', { name: /Ya lo grabé/i }).first().click();
  await expect(page.locator('body')).toContainText('No se pudo guardar');
  expect(await page.evaluate(() => window.__coMotor.comps[0].state.ideas.find(p => p.pid === 'p1').col)).not.toBe('listo');
  expect(await page.evaluate(cp => !!window.__qa.data[cp + '/piezas/p1'].grabado, CP)).toBe(false);
});

test('17-winners-invalid-permalink-does-not-open', async ({ page, qa }) => {
  const metrics = measured(); metrics.instagram.publicaciones[0].permalink = 'javascript:alert(1)';
  const c = client(); c.redes = { instagram: { estado: 'conectada' } };
  await qa.boot({ docs: { [CP]: c, [CP + '/vivo/metricas']: metrics } }); await qa.go('ganadores');
  await page.evaluate(() => { window.__opened = []; window.open = url => window.__opened.push(url); });
  await page.getByRole('button', { name: /Ver la publicación en/ }).click();
  await expect(page.locator('body')).toContainText('no tiene un enlace válido');
  expect(await page.evaluate(() => window.__opened)).toEqual([]);
});

test('18-real-missing-client-does-not-show-demo', async ({ page, qa }) => {
  await qa.boot({ docs: {} }); await qa.go('bandeja');
  await expect(page.locator('body')).not.toContainText(/blanqueamiento|Laura|Mauricio/i);
  expect(await page.evaluate(() => window.__coMotor.comps[0].state.aprobar.length)).toBe(0);
});

test('19-three-materials-are-disposed-on-navigation', async ({ page, qa }) => {
  await qa.boot(); await page.waitForFunction(() => !!window.__coMotor.comps[0].h3d);
  await page.evaluate(() => {
    const materials = new Set();
    window.__coMotor.comps[0].h3d.scene.traverse(o => { for (const m of Array.isArray(o.material) ? o.material : [o.material]) if (m) materials.add(m); });
    window.__disposal = { total: materials.size, disposed: 0 };
    for (const m of materials) m.addEventListener('dispose', () => window.__disposal.disposed++);
  });
  await qa.go('bandeja');
  const counts = await page.evaluate(() => window.__disposal);
  expect(counts.total).toBeGreaterThan(0); expect(counts.disposed).toBe(counts.total);
});

test('20-rewrite-sample-failure-is-visible', async ({ page, qa }) => {
  await qa.boot({ docs: { [CP]: client(), [CP + '/piezas/p1']: { titulo: 'Pieza propia', formato: 'reel', texto: 'Guion propio', aprobacion: 'pendiente' } } });
  await qa.go('bandeja'); await page.evaluate(() => window.__qa.sampleMode('reject'));
  await page.getByRole('button', { name: /Pedir cambios/i }).click();
  await page.locator('[data-chg-input]').fill('Hacerlo más claro'); await page.locator('[data-chg-input]').press('Enter');
  await expect(page.locator('body')).toContainText('No pude rehacer la pieza');
  expect(await page.evaluate(cp => window.__qa.data[cp + '/piezas/p1'].aprobacion, CP)).toBe('cambios');
});

test('21-real-reference-does-not-load-demo-video', async ({ page, qa }) => {
  await qa.boot({ docs: { [CP]: client(), [CP + '/piezas/p1']: { titulo: 'Pieza propia', formato: 'reel', texto: 'Guion propio', aprobacion: 'aprobado' } } });
  await qa.go('porhacer'); await page.getByRole('button', { name: /^Ver la referencia:/ }).first().click();
  await expect(page.locator('video').last()).toBeVisible(); await page.waitForTimeout(500);
  expect((await page.locator('video').last().getAttribute('src')) || '').not.toMatch(/demo\.mp4/);
});

test('14-approval-failure-is-visible-and-not-success', async ({ page, qa }) => {
  await qa.boot({ docs: { [CP]: client(), [CP + '/piezas/p1']: { titulo: 'Pieza de prueba', formato: 'reel', texto: 'Contenido de prueba', aprobacion: 'pendiente' } } });
  await qa.go('bandeja'); await page.evaluate(() => window.__qa.fail('*'));
  await page.getByRole('button', { name: /check Aprobar$/ }).first().click();
  await expect(page.locator('body')).toContainText('No se pudo guardar');
  expect(await page.evaluate(cp => window.__qa.data[cp + '/piezas/p1'].aprobacion, CP)).toBe('pendiente');
  await expect(page.locator('body')).not.toContainText('Aprobado · queda listo');
});

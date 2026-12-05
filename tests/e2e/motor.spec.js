const { test, expect, CP, client } = require('./fixtures');
const catalog = require('../../plugin/equipo/equipo.json');
const piece = () => ({ id: 'p1', titulo: 'Pieza propia', formato: 'reel', texto: 'Guion propio', aprobacion: 'pendiente', version: 1 });
const docs = () => ({ [CP]: client(), [CP + '/piezas/p1']: piece() });

for (const mode of ['reject', 'hang']) test(`M01-set-succeeds-when-update-${mode}`, async ({ page, qa }) => {
  await qa.engine({ docs: docs() });
  await page.evaluate(mode => window.__qa.operationMode('update', mode), mode);
  await page.evaluate(() => window.__coMotor.marcarPieza('p1', { aprobacion: 'aprobado' }));
  await page.evaluate(() => window.__qa.reorder());
  expect(await page.evaluate(() => window.__comp.state.listo.length)).toBe(1);
  expect(await page.evaluate(() => window.__qa.attempts.map(x => x.op))).toEqual(['set']);
  expect(await page.evaluate(cp => window.__qa.data[cp + '/piezas/p1'].aprobacion, CP)).toBe('aprobado');
});

test('M02-update-fallback-after-set-error', async ({ page, qa }) => {
  await qa.engine({ docs: docs() }); await page.evaluate(() => window.__qa.operationMode('set', 'reject'));
  await page.evaluate(() => window.__coMotor.marcarPieza('p1', { aprobacion: 'aprobado' }));
  expect(await page.evaluate(() => window.__qa.attempts.map(x => x.op))).toEqual(['set', 'update']);
  expect(await page.evaluate(cp => window.__qa.data[cp + '/piezas/p1'].aprobacion, CP)).toBe('aprobado');
});

test('M03-both-write-errors-are-visible', async ({ page, qa }) => {
  await qa.engine({ docs: docs() }); await page.evaluate(() => window.__qa.fail('*'));
  await page.evaluate(() => window.__coMotor.marcarPieza('p1', { aprobacion: 'aprobado' }).catch(() => {}));
  expect(await page.evaluate(() => window.__avisos.join(' '))).toContain('No se pudo guardar');
  expect(await page.evaluate(cp => window.__qa.data[cp + '/piezas/p1'].aprobacion, CP)).toBe('pendiente');
});

test('M04-hung-update-times-out-after-set-error', async ({ page, qa }) => {
  await qa.engine({ docs: docs() }); await page.clock.install();
  await page.evaluate(() => {
    window.__qa.operationMode('set', 'reject'); window.__qa.operationMode('update', 'hang');
    window.__coMotor.marcarPieza('p1', { aprobacion: 'aprobado' }).catch(e => { window.__writeError = e.code; });
  });
  await expect.poll(() => page.evaluate(() => window.__qa.attempts.some(a => a.op === 'update'))).toBe(true);
  await page.clock.fastForward(12500);
  await expect.poll(() => page.evaluate(() => window.__writeError)).toBe('timeout');
  expect(await page.evaluate(() => window.__avisos.join(' '))).toContain('No se pudo guardar');
  expect(await page.evaluate(() => window.__qa.writes.length)).toBe(0);
});

test('M05-two-hung-attempts-have-a-24-second-bound', async ({ page, qa }) => {
  await qa.engine({ docs: docs() }); await page.clock.install();
  await page.evaluate(() => {
    window.__qa.operationMode('set', 'hang'); window.__qa.operationMode('update', 'hang');
    window.__coMotor.marcarPieza('p1', { aprobacion: 'aprobado' }).catch(e => { window.__writeError = e.code; });
  });
  await page.clock.fastForward(12500);
  expect(await page.evaluate(() => window.__writeError)).toBeUndefined();
  expect(await page.evaluate(() => window.__qa.attempts.map(x => x.op))).toEqual(['set', 'update']);
  await page.clock.fastForward(12500);
  await expect.poll(() => page.evaluate(() => window.__writeError)).toBe('timeout');
});

for (const shape of ['ref', 'path']) test(`M06-snapshot-without-id-uses-${shape}`, async ({ page, qa }) => {
  const seed = docs(); delete seed[CP + '/piezas/p1'].id;
  await qa.engine({ docs: seed }); await page.evaluate(shape => window.__qa.snapshotShape(shape), shape);
  expect(await page.evaluate(() => window.__coMotor.piezas[0].pid)).toBe('p1');
  await page.evaluate(() => window.__coMotor.marcarPieza(window.__coMotor.piezas[0].n, { aprobacion: 'aprobado' }));
  expect(await page.evaluate(() => window.__qa.writes.at(-1).path)).toBe(CP + '/piezas/p1');
});

// Desde 0.3.10 el Referenciador va a la oficina (necesita mirar Instagram): lo cubre P02 en prueba9.spec.js
for (const id of ['analista', 'comunidad']) test(`M07-office-flag-keeps-${id}-in-browser`, async ({ page, qa }) => {
  const c = client(); c.equipo = catalog;
  await qa.engine({ docs: { [CP]: c } });
  await page.evaluate(id => { window.__qa.setPlan([{ agente: id, instruccion: 'Revisa los datos de prueba' }]); window.__coMotor.reply(window.__comp, 'Revisa mi cuenta'); }, id);
  await expect.poll(() => page.evaluate(cp => Object.entries(window.__qa.data)
    .filter(([path]) => path.startsWith(cp + '/pedidos/'))
    .map(([, value]) => [value.agente, value.estado]), CP)).toEqual([[id, 'hecho'], ['director', 'hecho']]);
  expect(await page.evaluate(cp => window.__qa.writes.some(w =>
    w.path.startsWith(cp + '/pedidos/') && w.value?.destino === 'oficina'), CP)).toBe(false);
});

test('M08-designer-produces-pieces-and-rewrites-with-the-same-agent', async ({ page, qa }) => {
  const c = client(); c.equipo = catalog;
  await qa.engine({ docs: { [CP]: c } });
  await page.evaluate(() => { window.__qa.setPlan([{ agente: 'disenador', instruccion: 'Diseña tres piezas' }]); window.__coMotor.reply(window.__comp, 'Diseña piezas para formación'); });
  await expect.poll(() => page.evaluate(() => window.__coMotor.piezas.length)).toBe(3);
  expect(await page.evaluate(() => window.__coMotor.piezas.every(p => p.formato === 'estatica'))).toBe(true);
  const p = await page.evaluate(() => ({ pid: window.__coMotor.piezas[0].pid, title: window.__coMotor.piezas[0].titulo }));
  await page.evaluate(() => window.__coMotor.rehacer(window.__coMotor.piezas[0].n, 'Más claro'));
  expect(await page.evaluate(() => window.__qa.samples.at(-1))).toContain(catalog.find(a => a.id === 'disenador').sys);
  expect(await page.evaluate(path => window.__qa.data[path].version, CP + '/piezas/' + p.pid)).toBe(2);
  expect(await page.evaluate(path => window.__qa.data[path].titulo, CP + '/piezas/' + p.pid)).toBe(p.title);
});

test('M09-colliding-card-ids-stay-stable-after-snapshot-reorder', async ({ page, qa }) => {
  await qa.engine({ docs: { [CP]: client(), [CP + '/piezas/paaB']: { ...piece(), id: 'paaB' }, [CP + '/piezas/paba']: { ...piece(), id: 'paba' } } });
  const before = await page.evaluate(() => Object.fromEntries(window.__coMotor.piezas.map(p => [p.pid, p.n])));
  expect(new Set(Object.values(before)).size).toBe(2);
  await page.evaluate(() => window.__qa.reorder());
  expect(await page.evaluate(() => Object.fromEntries(window.__coMotor.piezas.map(p => [p.pid, p.n])))).toEqual(before);
  await page.evaluate(n => window.__coMotor.marcarPieza(n, { aprobacion: 'aprobado' }), before.paaB);
  expect(await page.evaluate(cp => window.__qa.data[cp + '/piezas/paaB'].aprobacion, CP)).toBe('aprobado');
});

test('M10-already-learned-and-no-emojis', async ({ page, qa }) => {
  const c = client(); c.aprendido = [{ t: 'No usar emojis.' }];
  await qa.engine({ docs: { [CP]: c }, sampleMode: 'already' });
  await page.evaluate(() => window.__coMotor.reply(window.__comp, 'no uses emojis'));
  await expect.poll(() => page.evaluate(() => window.__comp.state.chat.map(m => m.text).join(' '))).toContain('Eso ya lo tengo anotado');
  expect(await page.evaluate(cp => window.__qa.data[cp].aprendido.length, CP)).toBe(1);
  await page.evaluate(() => window.__coMotor.reply(window.__comp, 'Dame tres ideas'));
  await expect.poll(() => page.evaluate(() => window.__coMotor.piezas.length)).toBe(3);
  await expect.poll(() => page.evaluate(() => window.__comp.state.dirTyping)).toBe(false);
  expect(await page.evaluate(() => window.__comp.state.chat.filter(m => m.dir).map(m => m.text).join(' '))).not.toMatch(/[\u{1F000}-\u{1FAFF}]/u);
});

test('M11-piece-text-does-not-repeat-its-title', async ({ page, qa }) => {
  await qa.engine({ docs: { [CP]: client() } });
  await page.evaluate(() => window.__coMotor.reply(window.__comp, 'dame 3 ideas'));
  await expect.poll(() => page.evaluate(() => window.__coMotor.piezas.length)).toBe(3);
  const P = await page.evaluate(() => window.__coMotor.piezas.map(p => ({ titulo: p.titulo, texto: p.texto })));
  for (const p of P) {
    expect(p.texto.split('\n')[0].trim()).not.toBe(p.titulo);
    expect(p.texto).toMatch(/^Gancho para /);
  }
});

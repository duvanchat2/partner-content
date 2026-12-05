// Arreglos de la prueba 9 (0.3.10): piezas «REEL n», avisos, agente nombrado, Calidad, PM y Gerente de redes
const { test, expect, CP, client } = require('./fixtures');
const catalog = require('../../plugin/equipo/equipo.json');

const conEquipo = (extra = {}) => { const c = client(); c.equipo = catalog; return { [CP]: c, ...extra }; };
const pedidos = (page) => page.evaluate(cp => Object.entries(window.__qa.data)
  .filter(([p]) => p.startsWith(cp + '/pedidos/')).map(([, v]) => v), CP);

test('P01-reel-n-pieces-and-leading-notice', async ({ page, qa }) => {
  await qa.engine({ docs: conEquipo() });
  await page.evaluate(() => {
    window.__qa.setPlan([{ agente: 'guion', instruccion: 'Escribe dos reels' }]);
    window.__qa.custom = p => p.startsWith('Eres el Guionista') ? 'Faltan tres datos: la palabra del CTA.\n\nREEL 1: Sistemas de IA\nGancho (0-3 s): si respondes a mano pierdes clientes.\nCierre con pregunta.\n\nREEL 2: Herramientas reales\nGancho (0-3 s): pagas por lo que no usas.\nCierre con pregunta.\nEntregué: dos guiones de reel' : null;
    window.__coMotor.reply(window.__comp, 'dame 2 ideas de reels');
  });
  await expect.poll(() => page.evaluate(() => window.__coMotor.piezas.length)).toBe(2);
  const P = await page.evaluate(() => window.__coMotor.piezas.map(p => ({ titulo: p.titulo, texto: p.texto })).sort((a, b) => a.titulo.localeCompare(b.titulo)));
  expect(P.map(p => p.titulo)).toEqual(['Herramientas reales', 'Sistemas de IA']);
  for (const p of P) {
    expect(p.texto).toMatch(/^Gancho \(0-3 s\)/);
    expect(p.texto).toContain('Nota del equipo: Faltan tres datos');
    expect(p.texto).not.toMatch(/Entregué/);
  }
});

test('P02-named-agent-is-used-even-with-empty-plan', async ({ page, qa }) => {
  await qa.engine({ docs: conEquipo() });
  await page.evaluate(() => { window.__qa.setPlan([]); window.__coMotor.reply(window.__comp, 'Pídele al Referenciador 2 referentes de mi nicho en Instagram'); });
  await expect.poll(async () => (await pedidos(page)).map(p => [p.agente, p.destino, p.estado])).toEqual([['referentes', 'oficina', 'nuevo']]);
});

test('P03-quality-rejection-creates-no-piece', async ({ page, qa }) => {
  await qa.engine({ docs: conEquipo() });
  await page.evaluate(() => {
    window.__qa.setPlan([{ agente: 'carruseles', instruccion: 'Carrusel de 5 láminas' }, { agente: 'calidad', instruccion: 'Revisa' }]);
    window.__qa.custom = p => p.startsWith('Eres el Jefe de Calidad') ? 'RECHAZADO: la lámina 4 no dice qué herramienta es.\nEntregué: el veredicto' : (p.includes('carrusel') && !p.startsWith('Eres el Director') ? 'Lámina 1 (gancho): Dejé de probar IA.\nLámina 2: La primera.\nEntregué: el texto del carrusel' : null);
    window.__coMotor.reply(window.__comp, 'Hazme un carrusel de 5 láminas');
  });
  await expect.poll(async () => (await pedidos(page)).filter(p => p.estado === 'hecho').length).toBe(3);
  expect(await page.evaluate(() => window.__coMotor.piezas.length)).toBe(0);
  expect(await page.evaluate(() => window.__qa.samples.at(-1))).toContain('lo rechazó');
});

test('P04-quality-corrections-travel-with-the-piece', async ({ page, qa }) => {
  await qa.engine({ docs: conEquipo() });
  await page.evaluate(() => {
    window.__qa.setPlan([{ agente: 'disenador', instruccion: 'Portada' }, { agente: 'calidad', instruccion: 'Revisa' }]);
    window.__qa.custom = p => p.startsWith('Eres el Jefe de Calidad') ? 'CORREGIR: cambia el titular por «Tu cliente no espera».\nEntregué: el veredicto' : null;
    window.__coMotor.reply(window.__comp, 'Pídele al Diseñador una portada');
  });
  await expect.poll(() => page.evaluate(() => window.__coMotor.piezas.length)).toBeGreaterThan(0);
  const textos = await page.evaluate(() => window.__coMotor.piezas.map(p => p.texto));
  for (const t of textos) expect(t).toContain('Cambios que pidió el Jefe de Calidad (todavía sin aplicar):\nCORREGIR: cambia el titular');
  expect(await page.evaluate(() => window.__qa.samples.at(-1))).toContain('pidió cambios');
});

test('P05-social-manager-goes-to-the-office', async ({ page, qa }) => {
  await qa.engine({ docs: conEquipo() });
  await page.evaluate(() => { window.__qa.setPlan([{ agente: 'redes', instruccion: 'Programa la pieza aprobada' }]); window.__coMotor.reply(window.__comp, 'Programa para el jueves la pieza que aprobé'); });
  await expect.poll(async () => (await pedidos(page)).map(p => [p.agente, p.destino, p.estado])).toEqual([['redes', 'oficina', 'nuevo']]);
  expect(await page.evaluate(() => window.__qa.samples.some(s => s.startsWith('Eres el Gerente')))).toBe(false);
});

test('P06-project-manager-sees-the-inbox', async ({ page, qa }) => {
  await qa.engine({ docs: conEquipo({ [CP + '/piezas/p1']: { id: 'p1', titulo: 'Pieza por aprobar', formato: 'reel', texto: 'Guion', aprobacion: 'pendiente', version: 1 } }) });
  await expect.poll(() => page.evaluate(() => window.__coMotor.piezas.length)).toBe(1);
  await page.evaluate(() => { window.__qa.setPlan([{ agente: 'pm', instruccion: 'Resume la semana' }]); window.__coMotor.reply(window.__comp, '¿En qué va todo esta semana?'); });
  await expect.poll(() => page.evaluate(() => window.__qa.samples.some(s => s.startsWith('Eres el Project manager')))).toBe(true);
  const pm = await page.evaluate(() => window.__qa.samples.find(s => s.startsWith('Eres el Project manager')));
  expect(pm).toContain('Piezas en la plataforma (1)');
  expect(pm).toContain('Pieza por aprobar (reel) · pendiente');
});

test('P07-same-agent-twice-in-a-row-runs-once', async ({ page, qa }) => {
  await qa.engine({ docs: conEquipo() });
  await page.evaluate(() => { window.__qa.setPlan([{ agente: 'viralidad', instruccion: 'Formatos' }, { agente: 'viralidad', instruccion: 'Adáptalos' }]); window.__coMotor.reply(window.__comp, '¿Qué formatos están pegando?'); });
  await expect.poll(async () => (await pedidos(page)).filter(p => p.estado === 'hecho').map(p => p.agente).sort()).toEqual(['director', 'viralidad']);
});

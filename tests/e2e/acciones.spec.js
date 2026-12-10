// 0.3.31 · Fase D: acciones rápidas bajo una respuesta del Director con contenido.
const { test, expect, CP } = require('./fixtures');
const GUION = '¡Claro! Aquí tienes una idea de guion con gancho fuerte:\n\n📌 **Idea:** El secreto para programar 30 Reels en 1 hora\n• **Gancho (0-5s):** ¿Pasas 4 horas editando un Reel de 15 segundos?\n• **Cuerpo (5-30s):** Paso 1: guiones con Claude. Paso 2: subtítulos. Paso 3: programa todo.\n• **Cierre (30-45s):** Comenta REEL y te paso mi plantilla.';
const acc = page => page.getByRole('group', { name: 'Acciones rápidas', exact: true });
const chip = (page, k) => acc(page).locator(`[data-accion-chat="${k}"]`);
const planes = page => page.evaluate(() => window.__qa.samples.filter(p => p.includes('Responde SOLO JSON')));
const piezas = page => page.evaluate(cp => Object.keys(window.__qa.data).filter(k => k.startsWith(cp + '/piezas/')).map(k => window.__qa.data[k]), CP);
async function conGuion(page, qa, extra = { tipo: 'contenido' }) {
  await qa.boot();
  await page.evaluate(([r, e]) => { window.__qa.setPlan([]); window.__qa.setResp({ respuesta: r, ...e }); }, [GUION, extra]);
  await qa.send('Dame una idea de guion sobre cómo automatizar reels con IA');
  await expect(acc(page)).toBeVisible({ timeout: 30000 });
}

test('contenido-trae-5-acciones-y-negritas-sin-asteriscos', async ({ page, qa }) => {
  await conGuion(page, qa);
  expect(await acc(page).locator('button').evaluateAll(b => b.map(x => x.dataset.accionChat))).toEqual(['bandeja', 'porhacer', 'cambios', 'mas', 'regenerar']);
  await expect(page.getByRole('group', { name: 'Sugerencias para continuar' })).toHaveCount(0);
  const negrita = page.locator('span', { hasText: 'Gancho (0-5s):' }).first();
  await expect(negrita).toHaveCSS('font-weight', '700');
  await expect(page.locator('body')).not.toContainText('**Gancho');
  expect(qa.pageErrors).toEqual([]);
});

test('enviar-a-bandeja-y-luego-aprobar-es-la-misma-pieza', async ({ page, qa }) => {
  await conGuion(page, qa);
  await chip(page, 'bandeja').click();
  await expect(chip(page, 'bandeja')).toContainText('✓ En Bandeja');
  await expect.poll(async () => (await piezas(page)).length).toBe(1);
  expect((await piezas(page))[0].aprobacion).toBe('pendiente');
  await chip(page, 'porhacer').click();
  await expect(chip(page, 'porhacer')).toContainText('✓ En Por hacer');
  await expect.poll(async () => (await piezas(page))[0].aprobacion).toBe('aprobado');
  expect((await piezas(page)).length).toBe(1);
});

test('aprobar-directo-crea-la-pieza-aprobada', async ({ page, qa }) => {
  await conGuion(page, qa);
  await chip(page, 'porhacer').click();
  await expect.poll(async () => (await piezas(page)).map(p => p.aprobacion)).toEqual(['aprobado']);
  const p = (await piezas(page))[0];
  expect(p.texto).not.toContain('**');
  expect(p.formato).toBe('reel');
});

test('pedir-cambios-manda-la-propuesta-como-contexto', async ({ page, qa }) => {
  await conGuion(page, qa);
  const antes = (await planes(page)).length, apr = await page.evaluate(() => window.__qa.samples.filter(p => p.includes('agente de aprendizaje')).length);
  await chip(page, 'cambios').click();
  const input = page.getByRole('textbox', { name: 'Mensaje para el Director', exact: true });
  await expect(input).toHaveValue('Cambia de este guion: ');
  await expect(page.locator('[data-cambio]')).toBeVisible();
  await input.fill('Cambia de este guion: hazlo más corto');
  await input.press('Enter');
  await expect.poll(async () => (await planes(page)).length).toBeGreaterThan(antes);
  const ult = (await planes(page)).pop();
  expect(ult).toContain('hazlo más corto');
  expect(ult).toContain('<<<PROPUESTA');
  await expect(page.locator('[data-cambio]')).toHaveCount(0);
  expect(await page.evaluate(() => window.__qa.samples.filter(p => p.includes('agente de aprendizaje')).length)).toBe(apr);
});

test('regenerar-y-mas-sugerencias-piden-otro-enfoque', async ({ page, qa }) => {
  await conGuion(page, qa);
  const antes = (await planes(page)).length;
  await chip(page, 'regenerar').click();
  await expect.poll(async () => (await planes(page)).length).toBeGreaterThan(antes);
  const ult = (await planes(page)).pop();
  expect(ult).toContain('enfoque distinto');
  expect(ult).toContain('<<<ANTERIOR');
  expect(ult).toContain('cómo automatizar reels con IA'); // el pedido original
  await expect(page.locator('body')).toContainText('Regenerar');
  await expect(acc(page)).toBeVisible({ timeout: 30000 });
  const n2 = (await planes(page)).length;
  await chip(page, 'mas').click();
  await expect.poll(async () => (await planes(page)).length).toBeGreaterThan(n2);
  expect((await planes(page)).pop()).toContain('3 alternativas distintas');
});

test('charla-no-trae-acciones-sino-sugerencias-y-sin-tipo-se-detecta', async ({ page, qa }) => {
  await qa.boot();
  await page.evaluate(() => { window.__qa.setPlan([]); window.__qa.setResp({ respuesta: 'Hola, ¿qué hacemos hoy? Puedo ayudarte con ideas o guiones cuando quieras.', tipo: 'charla' }); });
  await qa.send('Hola');
  await expect(page.getByRole('group', { name: 'Sugerencias para continuar' })).toBeVisible({ timeout: 30000 });
  await expect(acc(page)).toHaveCount(0);
  await page.evaluate(g => window.__qa.setResp({ respuesta: g }), GUION); // sin «tipo»: la heurística lo reconoce
  await qa.send('Otra idea');
  await expect(acc(page)).toBeVisible({ timeout: 30000 });
});

test('cadena-con-ideas-sin-piezas-trae-acciones-y-guarda-una-por-idea', async ({ page, qa }) => {
  const { client } = require('./fixtures');
  const c = client(); c.equipo = [...c.equipo, { id: 'ideas', n: 'Ideas', modo: 'texto' }];
  await qa.boot({ docs: { [CP]: c } });
  await page.evaluate(() => window.__qa.setPlan([{ agente: 'ideas', instruccion: 'Dame 3 temas para grabar' }]));
  await qa.send('Temas para grabar esta semana');
  await expect(acc(page)).toBeVisible({ timeout: 40000 });
  expect((await piezas(page)).length).toBe(0); // el agente Ideas no deja piezas solo
  await chip(page, 'bandeja').click();
  await expect.poll(async () => (await piezas(page)).length).toBe(3);
  expect((await piezas(page)).every(p => p.aprobacion === 'pendiente')).toBe(true);
  await expect(page.locator('body')).toContainText('3 ideas enviadas a tu Bandeja');
  await chip(page, 'porhacer').click();
  await expect.poll(async () => (await piezas(page)).filter(p => p.aprobacion === 'aprobado').length).toBe(3);
  expect((await piezas(page)).length).toBe(3);
});

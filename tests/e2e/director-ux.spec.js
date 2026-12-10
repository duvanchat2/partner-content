// 0.3.28 · Recorrido de 6 pasos, versión visible, dictado, estilo de respuesta y varita «Mejorar prompt».
const { test, expect, CP, client } = require('./fixtures');
const conGuia = page => page.addInitScript(() => { const set = Storage.prototype.setItem; Storage.prototype.setItem = function (k, v) { if (k === 'co-guia-v2' || k === 'co-guia-v3') return; return set.call(this, k, v); }; });
const input = page => page.getByRole('textbox', { name: 'Mensaje para el Director', exact: true });
const planes = page => page.evaluate(() => window.__qa.samples.filter(p => p.includes('Responde SOLO JSON')));
// Dictado falso: el runtime real lo da con claude.use('dictation')
const conDictado = (page, { rechazo } = {}) => page.addInitScript(rechazo => {
  const H = { p: [], f: [], s: [] }; let st = 'idle';
  const setSt = (v, reason) => { st = v; H.s.forEach(fn => fn(v === 'idle' ? { state: v, reason } : { state: v })); };
  window.__fakeDict = {
    start() { window.__dictStarts = (window.__dictStarts || 0) + 1; if (rechazo) return Promise.reject({ code: rechazo, message: 'x' }); setSt('starting'); setSt('listening'); return Promise.resolve(); },
    stop() { setSt('finishing'); window.__dictStop = () => setSt('idle', 'stopped'); return Promise.resolve(); }, active() { return st !== 'idle'; }, state(v, r) { setSt(v, r); },
    onPartial(fn) { H.p.push(fn); return () => {}; }, onFinal(fn) { H.f.push(fn); return () => {}; }, onState(fn) { H.s.push(fn); return () => {}; },
    partial(t) { H.p.forEach(fn => fn({ text: t })); }, final(t) { H.f.forEach(fn => fn({ text: t })); },
  };
  let c; Object.defineProperty(window, 'claude', { configurable: true, get() { return c; }, set(v) { const use = v.use; v.use = async n => n === 'dictation' ? window.__fakeDict : use(n); c = v; } });
}, rechazo || null);

test('recorrido-de-6-pasos-con-ejemplos-atras-y-resaltes', async ({ page, qa }) => {
  await conGuia(page);
  await qa.boot();
  const guia = page.getByRole('dialog', { name: 'Guía rápida', exact: true });
  await expect(guia).toContainText('Paso 1 de 6');
  await expect(guia).toContainText('Bienvenido a la oficina de tu Director');
  await expect(guia.locator('[data-guia-ejemplo]')).toContainText('Ejemplo');
  await expect(guia.getByRole('button', { name: 'Atrás', exact: true })).toHaveCount(0);
  const sig = () => guia.getByRole('button', { name: 'Siguiente', exact: true }).click();
  await sig(); await expect(guia).toContainText('Pide, ajusta y dirige a tu ritmo');
  await sig(); await expect(guia).toContainText('Con la varita');
  await expect(page.locator('[data-wand]')).toBeVisible(); // se muestra para señalarla
  await guia.getByRole('button', { name: 'Atrás', exact: true }).click();
  await expect(guia).toContainText('Paso 2 de 6');
  await sig(); await sig(); await expect(guia).toContainText('Elige cómo quieres que te responda');
  await sig(); await expect(guia).toContainText('Cada sección cumple un papel');
  await sig(); await expect(guia).toContainText('Paso 6 de 6');
  await expect(guia).toContainText('Claude Code');
  await expect(guia).toContainText('Ayuda');
  await guia.getByRole('button', { name: 'Empezar', exact: true }).click();
  await expect(guia).toHaveCount(0);
  expect(qa.pageErrors).toEqual([]);
});

test('version-visible-y-recorrido-desde-ayuda', async ({ page, qa }) => {
  await qa.boot({ docs: { [CP]: { ...client(), plantilla_version: '0.3.28' } } });
  await expect(page.getByTestId('version')).toHaveText('v0.3.28');
  await qa.go('ayuda');
  await expect(page.locator('body')).toContainText('Creator OS v0.3.28');
  await page.locator('[data-recorrido]').click();
  await expect(page.getByRole('dialog', { name: 'Guía rápida', exact: true })).toContainText('Paso 1 de 6');
});

test('estilo-de-respuesta-llega-al-director', async ({ page, qa }) => {
  await qa.boot();
  await qa.send('Hola');
  await expect.poll(async () => (await planes(page)).length).toBeGreaterThan(0);
  expect((await planes(page)).pop()).not.toContain('Preferencias del cliente');
  const btn = page.locator('[data-estilo-btn]');
  await btn.click();
  const panel = page.getByRole('dialog', { name: 'Cómo te responde el Director', exact: true });
  await expect(panel).toBeVisible();
  await expect(panel.getByRole('radio', { name: 'Breve', exact: true })).toHaveAttribute('aria-checked', 'true');
  await panel.getByRole('radio', { name: 'Detallado', exact: true }).click();
  await panel.getByRole('radio', { name: 'Por puntos', exact: true }).click();
  await expect(panel.getByRole('radio', { name: 'Detallado', exact: true })).toHaveAttribute('aria-checked', 'true');
  await expect(panel).toContainText('Paso a paso, con contexto');
  await page.keyboard.press('Escape');
  await expect(panel).toHaveCount(0);
  await expect(btn).toHaveAttribute('aria-label', /Detallado, Cercano, Por puntos/);
  const antes = (await planes(page)).length;
  await expect.poll(() => page.evaluate(() => !!document.querySelector('[aria-label="Mensaje para el Director"]'))).toBe(true);
  await page.waitForTimeout(500);
  await qa.send('Quiero ideas');
  await expect.poll(async () => (await planes(page)).length).toBeGreaterThan(antes);
  const ultimo = (await planes(page)).pop();
  expect(ultimo).toContain('Respuestas detalladas');
  expect(ultimo).toContain('Formato por puntos');
  expect(await page.evaluate(() => localStorage.getItem('co-estilo-cliente-test'))).toContain('detallado');
  expect(qa.pageErrors).toEqual([]);
});

test('varita-mejora-el-borrador-y-se-puede-deshacer', async ({ page, qa }) => {
  await qa.boot();
  await page.evaluate(() => { window.__qa.custom = p => p.includes('Mejora esta instrucción') ? 'Crea un guion breve de 30 segundos con gancho claro y cierre con llamado a la acción.' : null; });
  await input(page).fill('hazme');
  await expect(page.locator('[data-wand]')).toHaveCount(0); // con menos de 3 palabras no aparece
  await input(page).fill('hazme un guion corto de esto');
  const varita = page.locator('[data-wand]');
  await expect(varita).toHaveAttribute('aria-label', 'Mejorar mi instrucción');
  await varita.click();
  await expect(input(page)).toHaveValue('Crea un guion breve de 30 segundos con gancho claro y cierre con llamado a la acción.');
  await expect(varita).toHaveAttribute('aria-label', 'Deshacer la mejora');
  expect(await page.evaluate(() => window.__qa.samples.filter(p => p.includes('Mejora esta instrucción')).length)).toBe(1);
  expect(await page.evaluate(() => window.__qa.samples.some(p => p.includes('Responde SOLO JSON')))).toBe(false); // no envió nada
  await varita.click();
  await expect(input(page)).toHaveValue('hazme un guion corto de esto');
  expect(qa.pageErrors).toEqual([]);
});

test('varita-si-falla-avisa-y-no-toca-el-texto', async ({ page, qa }) => {
  await qa.boot();
  await page.evaluate(() => window.__qa.sampleMode('reject'));
  await input(page).fill('hazme un guion corto de esto');
  await page.locator('[data-wand]').click();
  await expect(page.locator('body')).toContainText('No pude mejorarla ahora');
  await expect(input(page)).toHaveValue('hazme un guion corto de esto');
});

test('dictado-escribe-en-el-input-y-se-detiene', async ({ page, qa }) => {
  await conDictado(page);
  await qa.boot();
  const mic = page.getByRole('button', { name: 'Dictar con tu voz', exact: true });
  await expect(mic).toBeVisible();
  await mic.click();
  await expect(page.getByRole('button', { name: 'Detener dictado', exact: true })).toBeVisible();
  await page.evaluate(() => window.__fakeDict.partial('Dame tres'));
  await expect(input(page)).toHaveValue('Dame tres');
  await page.evaluate(() => { window.__fakeDict.final('Dame tres ideas'); window.__fakeDict.final(' para reels'); });
  await expect(input(page)).toHaveValue('Dame tres ideas para reels');
  await page.getByRole('button', { name: 'Detener dictado', exact: true }).click();
  await expect(page.locator('[data-mic="procesando"]')).toHaveAttribute('aria-label', 'Terminando de escribir lo que dijiste…');
  await page.evaluate(() => window.__dictStop());
  await expect(mic).toBeVisible();
  // dictar otra vez después de escribir a mano: no se pegan las palabras
  await input(page).fill('listo');
  await mic.click();
  await page.evaluate(() => window.__fakeDict.final('Cambia el tono'));
  await expect(input(page)).toHaveValue('listo Cambia el tono');
  expect(await page.evaluate(() => window.__dictStarts)).toBe(2);
  expect(qa.pageErrors).toEqual([]);
});

test('dictado-sin-permiso-avisa-y-se-puede-escribir', async ({ page, qa }) => {
  await conDictado(page, { rechazo: 'not_granted' });
  await qa.boot();
  await page.getByRole('button', { name: 'Dictar con tu voz', exact: true }).click();
  await expect(page.locator('body')).toContainText('Micrófono bloqueado');
  const bloq = page.locator('[data-mic="bloqueado"]');
  await expect(bloq).toBeVisible();
  await expect(bloq).toHaveAttribute('title', /actívalo en el menú Permisos/);
  await input(page).fill('Lo escribo');
  await expect(input(page)).toHaveValue('Lo escribo');
});

test('sin-dictado-el-microfono-explica-por-que', async ({ page, qa }) => {
  await qa.boot();
  const mic = page.locator('[data-mic="nodisponible"]');
  await expect(mic).toBeVisible();
  await expect(mic).toHaveAttribute('title', /no está disponible en este navegador/);
  await mic.click();
  await expect(page.locator('body')).toContainText('Usa Chrome, Edge o la app de Claude');
});

test('la-demo-no-cambia', async ({ page, qa }) => {
  await qa.boot({ real: false });
  await expect(page.locator('[data-estilo-btn]')).toHaveCount(0);
  await expect(page.getByTestId('version')).toHaveCount(0);
  await expect(page.getByRole('button', { name: 'Grabar nota de voz', exact: true })).toBeVisible();
});

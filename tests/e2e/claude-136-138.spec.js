// T12–T14 del pedido para Codex: onboarding de un cliente real (#136), estado de la ronda e icono (#137)
// y nada de la demo en un cliente real, mensajes legibles y verdad sobre las redes (#138).
const { test, expect, CP, client } = require('./fixtures');
const path = require('node:path');
const MIN = 60000, HOUR = 3600000;
const dia = ms => new Intl.DateTimeFormat('en-CA', { timeZone: 'America/Bogota', year: 'numeric', month: '2-digit', day: '2-digit' }).format(new Date(ms));
const hoy = () => dia(Date.now()), ayer = () => dia(Date.now() - 86400000);
const ig = { instagram: { estado: 'conectada', cuenta: '@prueba', fuente: 'navegador' } };
function docs({ cli = {}, resumen, piezas = [], metricas } = {}) {
  const d = { [CP]: { ...client(), ...cli } };
  if (resumen) d[CP + '/vivo/resumen'] = resumen;
  for (const p of piezas) d[CP + '/piezas/' + p.id] = p;
  if (metricas) d[CP + '/vivo/metricas'] = metricas;
  return d;
}
const pieza = (id, extra = {}) => ({ id, titulo: id, formato: 'reel', texto: 'Gancho de prueba\n\n• Punto uno\n• Punto dos', aprobacion: 'pendiente', creado: new Date().toISOString(), ...extra });
const status = page => page.getByTestId('office-status');
const nivel = page => page.getByTestId('office-level');
const tira = page => page.getByRole('group', { name: 'Tus primeros pasos', exact: true });
const paso = (page, name) => page.getByRole('button', { name, exact: true });
// La guía de primera visita: el arnés la apaga guardando co-guia-v2; aquí se deja ver.
const conGuia = page => page.addInitScript(() => { const set = Storage.prototype.setItem; Storage.prototype.setItem = function (k, v) { if (k === 'co-guia-v2') return; return set.call(this, k, v); }; });
const demoPedidos = page => { const urls = []; page.on('request', r => { if (/\/demo\.mp4|\/posters\/demo-/.test(r.url())) urls.push(r.url()); }); return urls; };

// ---------- T12 · onboarding de un cliente real ----------
test('T12-nuevo-se-prepara-y-muestra-primeros-pasos', async ({ page, qa }) => {
  await qa.boot({ docs: docs({ cli: { creado: new Date(Date.now() - 5 * MIN).toISOString() } }) });
  await expect(status(page)).toContainText('Tu oficina se está preparando');
  await expect(nivel(page)).toHaveText('Preparándose');
  await expect(tira(page)).toBeVisible();
  await expect(paso(page, 'Conecta tus redes: siguiente paso')).toBeVisible();
  await expect(paso(page, 'Oficina preparándose: todavía sin señal')).toBeVisible();
  expect(qa.pageErrors).toEqual([]);
});
test('T12-a-medias-el-siguiente-es-aprobar', async ({ page, qa }) => {
  await qa.boot({ docs: docs({ cli: { redes: ig }, resumen: { at: Date.now() - 4 * MIN }, piezas: [pieza('Idea uno')] }) });
  await expect(paso(page, 'Aprueba tu primera pieza: siguiente paso')).toBeVisible();
  await expect(paso(page, 'Conecta tus redes: listo')).toBeVisible();
  await expect(paso(page, 'Pide tus primeras ideas: listo')).toBeVisible();
  await expect(paso(page, 'Oficina encendida: listo')).toBeVisible();
  expect(qa.pageErrors).toEqual([]);
});
test('T12-completo-sin-tira', async ({ page, qa }) => {
  await qa.boot({ docs: docs({ cli: { redes: ig }, resumen: { at: Date.now() - 4 * MIN }, piezas: [pieza('Idea aprobada', { aprobacion: 'aprobado' })] }) });
  await expect(nivel(page)).toHaveText('Activa');
  await expect(page.getByTestId('primeros-pasos')).toHaveCount(0);
  expect(qa.pageErrors).toEqual([]);
});
test('T12-instalado-hace-30h-sin-senal-no-dice-preparando', async ({ page, qa }) => {
  await qa.boot({ docs: docs({ cli: { creado: new Date(Date.now() - 30 * HOUR).toISOString() } }) });
  await expect(status(page)).toContainText('Todavía no llega una señal de tu oficina');
  await expect(status(page)).not.toContainText('se está preparando');
  await expect(nivel(page)).toHaveText('Sin señal');
  expect(qa.pageErrors).toEqual([]);
});
test('T12-ocultar-se-recuerda-al-recargar', async ({ page, qa }) => {
  await qa.boot({ docs: docs({ cli: { creado: new Date(Date.now() - 5 * MIN).toISOString() } }) });
  await page.getByRole('button', { name: 'Ocultar los primeros pasos', exact: true }).click();
  await expect(page.getByTestId('primeros-pasos')).toHaveCount(0);
  await page.reload(); await page.waitForFunction(() => window.__coMotor?.ok);
  await expect(status(page)).toContainText('se está preparando');
  await expect(page.getByTestId('primeros-pasos')).toHaveCount(0);
  expect(qa.pageErrors).toEqual([]);
});
test('T12-guia-de-4-pasos-y-el-chat-no-tapa-el-edificio', async ({ page, qa }) => {
  await conGuia(page);
  await qa.boot({ docs: docs({ cli: { creado: new Date(Date.now() - 5 * MIN).toISOString() } }) });
  const guia = page.getByRole('dialog', { name: 'Guía rápida', exact: true });
  await expect(guia).toContainText('Paso 1 de 4');
  await guia.getByRole('button', { name: 'Siguiente', exact: true }).click();
  await expect(guia).toContainText('Paso 2 de 4');
  await page.getByRole('textbox', { name: 'Mensaje para el Director', exact: true }).click();
  await page.waitForTimeout(400);
  await expect(page.getByRole('button', { name: 'Cerrar chat', exact: true })).toHaveCount(0);
  await guia.getByRole('button', { name: 'Siguiente', exact: true }).click();
  await guia.getByRole('button', { name: 'Siguiente', exact: true }).click();
  await expect(guia).toContainText('Paso 4 de 4');
  await guia.getByRole('button', { name: 'Listo', exact: true }).click();
  await expect(guia).toHaveCount(0);
  await page.getByRole('textbox', { name: 'Mensaje para el Director', exact: true }).click();
  await expect(page.getByRole('button', { name: 'Cerrar chat', exact: true })).toBeVisible();
  expect(qa.pageErrors).toEqual([]);
});
test('T12-demo-igual-sin-tira-y-guia-de-siempre', async ({ page, qa }) => {
  await conGuia(page);
  await qa.boot({ real: false });
  const guia = page.getByRole('dialog', { name: 'Guía rápida', exact: true });
  await expect(guia).toContainText('Paso 1 de 3');
  await expect(guia).toContainText('Este es tu edificio: tu equipo trabajando');
  await expect(page.getByTestId('primeros-pasos')).toHaveCount(0);
  await expect(page.getByTestId('office-status')).toHaveCount(0);
  expect(qa.pageErrors).toEqual([]);
});

// ---------- T13 · estado de la ronda e icono de la app ----------
const conRonda = (edadMs, extra = {}) => docs({ cli: { ronda: { intervalo_min: 30, activa: true }, ...(extra.cli || {}) }, resumen: { at: Date.now() - edadMs, rondas_total: 48, rondas_hoy: 12, rondas_dia: hoy(), ...(extra.resumen || {}) } });
test('T13-activa-con-contador', async ({ page, qa }) => {
  await qa.boot({ docs: conRonda(7 * MIN) });
  await expect(nivel(page)).toHaveText('Activa');
  await expect(status(page)).toContainText('Tu oficina está encendida');
  await expect(status(page)).toContainText('Última ronda hace 7 minutos');
  await expect(status(page)).toContainText('Revisa cada 30 min');
  await expect(status(page)).toContainText('12 rondas hoy · 48 en total');
  await expect(status(page)).toHaveAttribute('role', 'status');
  expect(qa.pageErrors).toEqual([]);
});
for (const [nombre, edad, etiqueta, texto] of [['falta', 80 * MIN, 'Falta ronda', 'Falta una ronda: la última fue hace 1 hora (12 rondas hoy · 48 en total)'], ['inactiva', 5 * HOUR, 'Inactiva', 'Tu oficina no da señal desde hace 5 h']])
  test('T13-' + nombre, async ({ page, qa }) => {
    await qa.boot({ docs: conRonda(edad) });
    await expect(nivel(page)).toHaveText(etiqueta);
    await expect(status(page)).toContainText(texto);
    expect(qa.pageErrors).toEqual([]);
  });
test('T13-en-pausa', async ({ page, qa }) => {
  await qa.boot({ docs: conRonda(7 * MIN, { cli: { ronda: { intervalo_min: 30, activa: false } } }) });
  await expect(nivel(page)).toHaveText('En pausa');
  await expect(status(page)).toContainText('/creator-os:frecuencia');
  expect(qa.pageErrors).toEqual([]);
});
for (const [edad, etiqueta] of [[14 * MIN, 'Activa'], [25 * MIN, 'Falta ronda']])
  test('T13-intervalo-10-min-a-los-' + edad / MIN + '-min', async ({ page, qa }) => {
    await qa.boot({ docs: conRonda(edad, { cli: { ronda: { intervalo_min: 10, activa: true } } }) });
    await expect(nivel(page)).toHaveText(etiqueta);
    expect(qa.pageErrors).toEqual([]);
  });
test('T13-sin-ronda-usa-30-min', async ({ page, qa }) => {
  await qa.boot({ docs: docs({ resumen: { at: Date.now() - 40 * MIN } }) });
  await expect(nivel(page)).toHaveText('Activa');
  await expect(status(page)).toContainText('Revisa cada 30 min');
  expect(qa.pageErrors).toEqual([]);
});
test('T13-rondas-de-ayer-no-cuentan-como-hoy', async ({ page, qa }) => {
  await qa.boot({ docs: conRonda(7 * MIN, { resumen: { rondas_dia: ayer() } }) });
  await expect(status(page)).toContainText('48 en total');
  await expect(status(page)).not.toContainText('rondas hoy');
  expect(qa.pageErrors).toEqual([]);
});
const conEscritorio = (page, conApp) => page.addInitScript(conApp => {
  let real; Object.defineProperty(window, 'claude', { configurable: true, get() { return real; }, set(v) {
    const use = v.use; real = { ...v, use: async n => n === 'desktop' ? (conApp ? { app: { dock: { setIcon: async url => { (window.__iconos = window.__iconos || []).push(url); return { written: true }; } } } } : { install: {} }) : use(n) };
  } });
}, conApp);
test('T13-icono-de-la-app-kenny-k', async ({ page, qa }) => {
  await conEscritorio(page, true);
  await qa.boot({ docs: docs({ cli: { tema: { ink: '#14110f', acc: '#d98c5f' } } }) });
  await expect.poll(() => page.evaluate(() => (window.__iconos || []).length)).toBe(1);
  const url = await page.evaluate(() => window.__iconos[0]);
  expect(url.startsWith('data:image/png;base64,')).toBe(true);
  expect(Buffer.from(url.split(',')[1], 'base64').length).toBeLessThan(256 * 1024);
  const png = Buffer.from(url.split(',')[1], 'base64');
  expect([png.readUInt32BE(16), png.readUInt32BE(20)]).toEqual([512, 512]); // ancho y alto del PNG
  await page.waitForTimeout(800);
  expect(await page.evaluate(() => window.__iconos.length)).toBe(1);
  expect(qa.pageErrors).toEqual([]);
});
test('T13-sin-app-de-escritorio-no-pasa-nada', async ({ page, qa }) => {
  await conEscritorio(page, false);
  await qa.boot();
  await page.waitForTimeout(1200);
  expect(await page.evaluate(() => window.__iconos)).toBeUndefined();
  expect(qa.pageErrors).toEqual([]);
});
test('T13-la-demo-no-pide-icono', async ({ page, qa }) => {
  await conEscritorio(page, true);
  await qa.boot({ real: false });
  await page.waitForTimeout(1200);
  expect(await page.evaluate(() => window.__iconos)).toBeUndefined();
  expect(qa.pageErrors).toEqual([]);
});

// ---------- T14 · nada de la demo en un cliente real, mensajes legibles y verdad sobre las redes ----------
async function abrirVista(page, qa, p) {
  await page.route('**/_blob/preview-test', r => r.fulfill({ contentType: 'video/mp4', path: path.join(__dirname, 'vendor/preview-test.mp4') }));
  await qa.boot({ docs: docs({ piezas: [p] }) });
  await qa.go('bandeja');
  await page.getByRole('button', { name: 'Ver vista previa de ' + p.titulo, exact: true }).click();
  const vista = page.locator('[data-sc-name="Vista previa"]');
  await expect(vista.getByRole('dialog')).toBeVisible();
  return vista;
}
test('T14-reel-con-clip-propio-sin-poster-de-demo', async ({ page, qa }) => {
  const demo = demoPedidos(page);
  const vista = await abrirVista(page, qa, pieza('Reel con clip', { preview: '/_blob/preview-test' }));
  const video = vista.locator('video');
  await expect(video).toHaveCount(1);
  await expect.poll(() => video.evaluate(v => v.getAttribute('src') || v.src)).toContain('/_blob/preview-test');
  expect(await video.getAttribute('poster')).toBeFalsy();
  expect(demo).toEqual([]);
  expect(qa.pageErrors).toEqual([]);
});
test('T14-reel-sin-clip-muestra-el-guion-y-ningun-video', async ({ page, qa }) => {
  const demo = demoPedidos(page);
  const vista = await abrirVista(page, qa, pieza('Reel sin clip'));
  await expect(vista).toContainText('Gancho de prueba');
  await expect(vista).toContainText('• Punto dos');
  await expect(vista.locator('video')).toHaveCount(0);
  await page.waitForTimeout(500);
  expect(demo).toEqual([]);
  expect(qa.pageErrors).toEqual([]);
});
test('T14-carrusel-real-muestra-su-texto', async ({ page, qa }) => {
  const demo = demoPedidos(page);
  const vista = await abrirVista(page, qa, pieza('Carrusel real', { formato: 'carrusel', texto: 'Lámina 1: título propio\nLámina 2: cierre propio' }));
  await expect(vista).toContainText('Lámina 1: título propio');
  await expect(vista).not.toContainText('sonrisa');
  await expect(vista.locator('video')).toHaveCount(0);
  expect(demo).toEqual([]);
  expect(qa.pageErrors).toEqual([]);
});
test('T14-metricas-abre-la-publicacion-real-no-un-video-de-ejemplo', async ({ page, qa }) => {
  const demo = demoPedidos(page);
  const pub = { titulo: 'Publicación real', formato: 'video', permalink: 'https://www.instagram.com/p/prueba', publicado_en: '2026-12-01', metricas: { vistas: 10, alcance: null, likes: 1, comentarios: 0, guardados: 2, compartidos: 3, seguidores_ganados: null } };
  await qa.boot({ docs: docs({ cli: { redes: ig }, metricas: { instagram: { al: Date.now() - HOUR, fuente: 'navegador', seguidores: 100, publicaciones: [pub], totales: {} } } }) });
  await qa.go('metricas');
  await page.evaluate(() => { window.__abiertos = []; window.open = u => { window.__abiertos.push(u); return null; }; });
  await page.getByRole('button', { name: 'Ver video: Publicación real', exact: true }).first().click();
  await expect.poll(() => page.evaluate(() => window.__abiertos)).toEqual(['https://www.instagram.com/p/prueba']);
  await expect(page.getByRole('dialog', { name: 'Video: Publicación real', exact: true })).toHaveCount(0);
  expect(demo).toEqual([]);
  expect(qa.pageErrors).toEqual([]);
});
test('T14-el-chat-respeta-saltos-de-linea', async ({ page, qa }) => {
  await qa.boot();
  await page.evaluate(() => window.__coMotor.comps[0].addMsg({ dir: true, text: 'Línea uno de prueba\n\n• punto a\n• punto b' }));
  const burbuja = page.getByText('Línea uno de prueba', { exact: false }).last();
  await expect(burbuja).toBeVisible();
  expect(await burbuja.evaluate(el => getComputedStyle(el).whiteSpace)).toBe('pre-line');
  expect(qa.pageErrors).toEqual([]);
});
test('T14-el-director-sabe-que-instagram-no-esta-conectada', async ({ page, qa }) => {
  await qa.boot();
  await qa.send('Analiza mi Instagram y dime qué ha funcionado');
  const plan = () => page.evaluate(() => window.__qa.samples.find(s => s.includes('Responde SOLO JSON')) || '');
  await expect.poll(plan).toContain('<estado_redes>');
  const p = await plan();
  expect(p).toContain('Instagram: NO conectada');
  expect(p).toContain('nunca prometas revisar o analizar una red que no esté conectada');
  const agente = () => page.evaluate(() => window.__qa.samples.find(s => s.includes('REGLA DE VERDAD') && !s.includes('Responde SOLO JSON')) || '');
  // El prompt del agente llega después del plan del Director: con la máquina cargada tarda más de 10 s (evidencia: corrida de depuración).
  await expect.poll(agente, { timeout: 30000 }).toContain('una línea en blanco entre bloques');
  expect(qa.pageErrors).toEqual([]);
});
test('T14-red-conectada-y-leida-se-informa-como-tal', async ({ page, qa }) => {
  await qa.boot({ docs: docs({ cli: { redes: ig }, metricas: { instagram: { al: Date.now() - HOUR, fuente: 'navegador', seguidores: 100 } } }) });
  await qa.send('Analiza mi Instagram');
  const plan = () => page.evaluate(() => window.__qa.samples.find(s => s.includes('Responde SOLO JSON')) || '');
  await expect.poll(plan).toContain('Instagram: conectada (@prueba), con números leídos');
  expect(qa.pageErrors).toEqual([]);
});

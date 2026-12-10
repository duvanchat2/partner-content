// T9: ¿el precompilado del Inicio lo hace más rápido? Se mide con y sin inicio.precompiled.js,
// alternando, en las mismas condiciones que velocidad.spec.js (CPU x4, 4G simulada, contexto frío).
// Es larga: solo corre con CO_T9=1 y escribe evidencia/t9-velocidad.json (no toca velocidad-*.json).
const { test, expect } = require('./fixtures');
const fs = require('node:fs'), path = require('node:path');
const OUT = path.join(__dirname, 'evidencia', 't9-velocidad.json');
const REPS = Number(process.env.CO_T9_REPS || 5);
const rows = [];
const median = a => { const s = [...a].sort((x, y) => x - y), m = s.length >> 1; return s.length % 2 ? s[m] : (s[m - 1] + s[m]) / 2; };
test.describe('T9-precompilado', () => {
  test.skip(!process.env.CO_T9, 'Medición larga: correr con CO_T9=1');
  for (let i = 1; i <= REPS; i++) for (const modo of ['con', 'sin']) test(`T9-${modo}-${i}`, async ({ page, qa }) => {
    test.setTimeout(300000);
    if (modo === 'sin') await page.route('**/inicio.precompiled.js', r => r.fulfill({ contentType: 'application/javascript', body: '/* T9: sin precompilado */' }));
    const cdp = await page.context().newCDPSession(page);
    await cdp.send('Network.enable');
    await cdp.send('Network.setCacheDisabled', { cacheDisabled: true });
    await cdp.send('Network.emulateNetworkConditions', { offline: false, latency: 150, downloadThroughput: 1600000, uploadThroughput: 750000, connectionType: 'cellular4g' });
    await cdp.send('Emulation.setCPUThrottlingRate', { rate: 4 });
    qa.transferDelay = true;
    await page.addInitScript(() => {
      window.__speed = {};
      const watch = new MutationObserver(() => {
        const root = document.querySelector('#dc-root');
        if (!root || !root.textContent.includes('Mi edificio')) return;
        if (!window.__speed.textMs) window.__speed.textMs = performance.now();
        const c = window.__coMotor?.comps?.[0], b = root.querySelector('button[aria-label^="Notificaciones"]');
        if (c && b && !window.__speed.clickStart) { window.__speed.clickStart = performance.now(); b.click(); }
        if (c?.state.screen === 'bandeja' && c?.state.bSeg === 'notif' && !window.__speed.clickMs) requestAnimationFrame(() => { window.__speed.clickMs ||= performance.now(); c.go('edificio'); });
      });
      watch.observe(document, { subtree: true, childList: true, attributes: true });
    });
    await qa.boot();
    await page.waitForFunction(() => window.__speed.clickMs);
    await page.waitForFunction(() => window.__coMotor.comps[0].h3d, null, { timeout: 120000 });
    const r = await page.evaluate(() => ({ textMs: window.__speed.textMs, clickMs: window.__speed.clickMs, threeMs: performance.now(), babelCalls: window.__qaPerf.babel.length, precompilado: window.__coPrecompiledUsed || false }));
    expect(r.precompilado).toBe(modo === 'con');
    rows.push({ modo, rep: i, ...Object.fromEntries(Object.entries(r).map(([k, v]) => [k, typeof v === 'number' ? Math.round(v) : v])) });
  });
  test('T9-resumen', async () => {
    const por = m => rows.filter(r => r.modo === m);
    const res = m => ({ n: por(m).length, textMs: median(por(m).map(r => r.textMs)), clickMs: median(por(m).map(r => r.clickMs)), threeMs: median(por(m).map(r => r.threeMs)) });
    const out = { medianas: { con: res('con'), sin: res('sin') }, corridas: rows, babelCalls: [...new Set(rows.map(r => r.babelCalls))],
      condiciones: 'CPU x4, latencia 150 ms, 1.6 MB/s bajada, contexto frío, caché desactivada, CDN simulado con demora, sin fuentes, Chromium SwiftShader. Alternando con/sin. No es producción ni LCP.' };
    fs.writeFileSync(OUT, JSON.stringify(out, null, 2));
    expect(rows.length).toBe(2 * REPS);
  });
});

const { test: base, expect } = require('@playwright/test');
const fs = require('node:fs');
const path = require('node:path');
const CP = 'clientes/cliente-test';
const SCREENS = ['edificio', 'bandeja', 'porhacer', 'calendario', 'metricas', 'ganadores', 'cerebro', 'estudio', 'redes', 'ayuda'];
const client = () => ({ nombre: 'Marca de prueba', md: 'Marca sintética de formación. Sin datos privados.', cerebro: {}, aprendido: [], redes: {}, equipo: [
  { id: 'director', n: 'Director', modo: 'texto' },
  { id: 'guion', n: 'Guionista', modo: 'texto' },
] });
function mockClaude({ docs, delay, sampleMode }) {
  localStorage.setItem('co-guia-v2', '1'); localStorage.setItem('co-guia-v3', '1');
  const clone = x => JSON.parse(JSON.stringify(x));
  const data = clone(docs), subscriptions = new Map(), writes = [], samples = [], attempts = [];
  let reverse = false, failure = null, mode = sampleMode || 'normal', shape = 'id', planOverride = null, respOverride = null;
  const operationModes = {};
  async function operation(op, p) {
    attempts.push({ op, path: p });
    if (operationModes[op] === 'hang') await new Promise(() => {});
    if (operationModes[op] === 'reject' || failure === p || failure === '*') throw new Error('SIMULATED_WRITE_DENIED');
  }
  const snap = p => ({ docs: Object.keys(data).filter(k => k.startsWith(p + '/') && !k.slice(p.length + 1).includes('/'))
    .sort().map(k => ({ ...(shape === 'ref' ? { ref: { id: k.split('/').pop() } } : shape === 'path' ? { path: k } : { id: k.split('/').pop() }), data: () => clone(data[k]) })) });
  function emit(p) { const s = snap(p); if (reverse) s.docs.reverse(); for (const fn of subscriptions.get(p) || []) fn(s); }
  const notify = p => setTimeout(() => emit(p.slice(0, p.lastIndexOf('/'))), 0);
  const db = {
    collection(p) { return { onSnapshot(fn) { if (!subscriptions.has(p)) subscriptions.set(p, new Set()); subscriptions.get(p).add(fn); const t = setTimeout(() => { if (subscriptions.get(p).has(fn)) fn(snap(p)); }, delay || 0); return () => { clearTimeout(t); subscriptions.get(p).delete(fn); }; } }; },
    doc(p) { return {
      async set(v) { await operation('set', p); data[p] = clone(v); writes.push({ op: 'set', path: p, value: clone(v) }); notify(p); },
      async update(v) { await operation('update', p); if (!data[p]) throw new Error('SIMULATED_NOT_FOUND'); data[p] = { ...data[p], ...clone(v) }; writes.push({ op: 'update', path: p, value: clone(v) }); notify(p); },
      async delete() { delete data[p]; writes.push({ op: 'delete', path: p }); notify(p); },
      async get() { return { id: p.split('/').pop(), exists: !!data[p], data: () => data[p] && clone(data[p]) }; },
    }; },
  };
  async function sample(prompt) {
    samples.push(prompt);
    if (mode === 'hang') return new Promise(() => {});
    if (mode === 'reject') throw new Error('SIMULATED_SAMPLE_FAILURE');
    if (prompt.includes('agente de aprendizaje')) return { text: mode === 'already' ? 'YA: No usar emojis.' : 'No usar emojis.' };
    if (prompt.includes('Responde SOLO JSON')) return { text: JSON.stringify(/<pedido>\s*no uses emojis\s*<\/pedido>/.test(prompt) ? { plan: [], respuesta: 'Entendido' } : { plan: planOverride || [{ agente: 'guion', instruccion: 'Escribe tres ideas' }], aviso: 'Preparando las ideas 😄', ...(respOverride || {}) }) };
    if (window.__qa && typeof window.__qa.custom === 'function') { const t = window.__qa.custom(prompt); if (t != null) return { text: t }; }
    if (prompt.includes('Rehaz esta pieza')) return { text: 'Idea revisada para formación\nGancho revisado.\nDesarrollo claro.\nCierre revisado.' };
    if (prompt.startsWith('Eres Director') || prompt.startsWith('Eres el Director de operaciones')) return { text: 'Las ideas están en tu Bandeja para revisar. 😄' };
    return { text: '1. Formación práctica\nGancho para aprender una habilidad.\nDesarrollo y cierre propios.\n\n2. Taller creativo\nGancho para crear un proyecto.\nDesarrollo y cierre propios.\n\n3. Aprendizaje compartido\nGancho para estudiar en equipo.\nDesarrollo y cierre propios.' };
  }
  window.claude = { use: async name => name === 'db' ? db : name === 'sample' ? sample : null };
  window.__qa = { data, writes, samples, attempts, put(p, v) { data[p] = clone(v); notify(p); }, reorder() { reverse = !reverse; for (const p of subscriptions.keys()) emit(p); }, fail(p) { failure = p; }, sampleMode(v) { mode = v; }, operationMode(op, value) { operationModes[op] = value; }, setPlan(value) { planOverride = value; }, setResp(value) { respOverride = value; }, snapshotShape(value) { shape = value; for (const p of subscriptions.keys()) emit(p); }, subscriptions };
}
function measureBabel() {
  window.__qaPerf = { babel: [] };
  let babel;
  Object.defineProperty(window, 'Babel', { configurable: true, get: () => babel, set(value) {
    babel = value; let transform = value.transform;
    Object.defineProperty(value, 'transform', { configurable: true, enumerable: true, set(fn) { transform = fn; }, get() {
      return function (...args) { const start = performance.now(); try { return transform.apply(this, args); } finally { window.__qaPerf.babel.push({ filename: args[1]?.filename || '', ms: performance.now() - start, chars: args[0]?.length || 0 }); } };
    } });
  } });
}
const test = base.extend({
  qa: async ({ page }, use, info) => {
    const consoleErrors = [], pageErrors = [], external = [], failedRequests = [];
    page.on('response', r => { if (r.status() >= 400) failedRequests.push({ url: r.url(), status: r.status() }); });
    page.on('console', m => { if (m.type() === 'error') consoleErrors.push(m.text()); });
    page.on('pageerror', e => pageErrors.push(e.message));
    await page.route('**/*', async route => {
      const url = new URL(route.request().url());
      // The published demo references an MP4 absent from this repository. Supply only
      // that exact URL with a synthetic black clip; every other HTTP error stays visible.
      if (url.hostname === '127.0.0.1' && url.pathname === '/demo.mp4') return route.fulfill({
        contentType: 'video/mp4', path: path.join(__dirname, 'vendor', 'preview-test.mp4'),
      });
      if (url.hostname === '127.0.0.1') return route.continue();
      let file;
      if (url.hostname === 'unpkg.com') {
        if (url.pathname.includes('/react-dom@')) file = 'react-dom.js';
        else if (url.pathname.includes('/react@')) file = 'react.js';
        else if (url.pathname.includes('@babel/standalone@')) file = 'babel.js';
      }
      if (url.hostname === 'cdn.jsdelivr.net') {
        if (url.pathname.includes('/controls/OrbitControls.js')) file = 'OrbitControls.js';
        else if (url.pathname.includes('/geometries/RoundedBoxGeometry.js')) file = 'RoundedBoxGeometry.js';
        else if (url.pathname.includes('/three@0.160.0')) file = 'three.js';
      }
      if (file) {
        let body = fs.readFileSync(path.join(__dirname, 'vendor', file), 'utf8');
        if (file === 'OrbitControls.js' || file === 'RoundedBoxGeometry.js') body = body.replace("from 'three'", "from 'https://cdn.jsdelivr.net/npm/three@0.160.0/+esm'");
        if (qa.transferDelay) await new Promise(resolve => setTimeout(resolve, 150 + Buffer.byteLength(body) / 1600));
        return route.fulfill({ contentType: 'application/javascript', body, headers: { 'access-control-allow-origin': '*' } });
      }
      // Fonts are deliberately absent; no network is allowed. Geometry differs from production.
      if (url.hostname === 'fonts.googleapis.com') return route.fulfill({ contentType: 'text/css', body: '' });
      external.push(route.request().url());
      return route.abort('blockedbyclient');
    });
    const qa = {
      consoleErrors, pageErrors, external, failedRequests,
      async engine({ docs = { [CP]: client() }, sampleMode = 'normal' } = {}) {
        await page.route('**/qa-engine.html', route => route.fulfill({ contentType: 'text/html', body: '<meta name="creator-os:cid" content="cliente-test"><pre id="state"></pre>' }));
        await page.goto('/qa-engine.html'); await page.evaluate(mockClaude, { docs, sampleMode });
        await page.addScriptTag({ path: path.join(__dirname, '../../plataforma/v2/co-motor.js') });
        await page.waitForFunction(() => window.__coMotor?.ok);
        await page.evaluate(() => {
          window.__avisos = []; window.addEventListener('co-aviso', e => window.__avisos.push(e.detail.texto));
          window.__comp = { state: { chat: [], floors: {} }, setState(next) { Object.assign(this.state, typeof next === 'function' ? next(this.state) : next); document.querySelector('#state').textContent = JSON.stringify(this.state, null, 2); }, addMsg(m) { this.state.chat.push(m); this.setState({}); }, walk() {} };
          window.__coMotor.attach(window.__comp);
        });
      },
      async boot({ real = true, docs = { [CP]: client() }, delay = 0, sampleMode = 'normal' } = {}) {
        await page.addInitScript(measureBabel);
        await page.addInitScript(mockClaude, { docs, delay, sampleMode });
        if (real) await page.route('**/Creator%20OS%20v2.dc.html', async route => {
          const response = await route.fetch();
          const html = (await response.text()).replace('<meta name="creator-os:cid" content="demo">', '<meta name="creator-os:cid" content="cliente-test">');
          await route.fulfill({ response, body: html });
        });
        await page.goto('/Creator%20OS%20v2.dc.html');
        await expect(page.locator('#dc-root')).toBeVisible();
        await expect(page.locator('body')).toContainText('Mi edificio');
        if (real && docs[CP]) await page.waitForFunction(() => window.__coMotor?.ok);
      },
      async go(screen) {
        const close = page.getByRole('button', { name: 'Cerrar chat', exact: true });
        if (await close.isVisible()) await close.click();
        await page.evaluate(screen => window.dispatchEvent(new CustomEvent('co-go', { detail: { screen } })), screen);
        // Wait for the actual dc-import to render, not merely for the event to fire.
        const names = { calendario:'Calendario', metricas:'Metricas', ganadores:'Ganadores', cerebro:'Mi cerebro', estudio:'Estudio de video', redes:'Mis redes' };
        if (names[screen]) {
          const host = page.locator(`[data-sc-name="${names[screen]}"]`).first();
          await expect(host).toBeVisible();
          await expect(host.locator('.sc-placeholder')).toHaveCount(0);
          await expect.poll(async () => (await host.innerText()).length).toBeGreaterThan(20);
        }
        await page.waitForTimeout(150);
      },
      async capture(name) {
        const dest = path.join(__dirname, 'capturas', name + '.png'); fs.mkdirSync(path.dirname(dest), { recursive: true });
        // Capture the rendered viewport directly. Playwright's extra frame-stability
        // wait can stall on the animated demo under software WebGL on this host.
        const cdp = await page.context().newCDPSession(page);
        try { const shot = await cdp.send('Page.captureScreenshot', { format: 'png', fromSurface: true, captureBeyondViewport: false }); fs.writeFileSync(dest, Buffer.from(shot.data, 'base64')); }
        finally { await cdp.detach(); }
      },
      async put(p, value) { await page.evaluate(([p, value]) => window.__qa.put(p, value), [p, value]); },
      async send(text) { await page.evaluate(text => window.dispatchEvent(new CustomEvent('co-ask-director', { detail: { text } })), text); },
    };
    await use(qa);
    await qa.capture(info.title.replace(/[^a-zA-Z0-9-]/g, '-').slice(0, 100)).catch(e => consoleErrors.push('Evidence capture failed: ' + e.message));
    await info.attach('browser-observations', { body: JSON.stringify({ consoleErrors, pageErrors, external, failedRequests }, null, 2), contentType: 'application/json' });
  },
});
module.exports = { test, expect, CP, SCREENS, client };

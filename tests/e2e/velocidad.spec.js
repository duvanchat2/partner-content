const { test, expect } = require('./fixtures');
const fs = require('node:fs'), path = require('node:path');
test('T1-fast4g-cpu4-before-after', async ({ page, qa }) => {
  test.setTimeout(300000);
  const cdp = await page.context().newCDPSession(page);
  await cdp.send('Network.enable');
  await cdp.send('Network.setCacheDisabled', { cacheDisabled: true });
  await cdp.send('Network.emulateNetworkConditions', { offline: false, latency: 150, downloadThroughput: 1600000, uploadThroughput: 750000, connectionType: 'cellular4g' });
  await cdp.send('Emulation.setCPUThrottlingRate', { rate: 4 });
  // Fulfilled CDN fixtures bypass CDP transport, so model their transfer explicitly too.
  qa.transferDelay = true;
  await page.addInitScript(() => {
    window.__speed = {};
    const watch = new MutationObserver(() => {
      const root = document.querySelector('#dc-root');
      if (!root || !root.textContent.includes('Mi edificio')) return;
      if (!window.__speed.textMs) window.__speed.textMs = performance.now();
      const c = window.__coMotor?.comps?.[0], b = root.querySelector('button[aria-label^="Notificaciones"]');
      if (c && b && !window.__speed.clickStart) {
        window.__speed.clickStart = performance.now(); b.click();
      }
      if (c?.state.screen === 'bandeja' && c?.state.bSeg === 'notif' && !window.__speed.clickMs) {
        requestAnimationFrame(() => { window.__speed.clickMs ||= performance.now(); c.go('edificio'); });
      }
    });
    watch.observe(document, { subtree: true, childList: true, attributes: true });
  });
  await qa.boot();
  await page.waitForFunction(() => window.__speed.clickMs);
  await page.waitForFunction(() => window.__coMotor.comps[0].h3d);
  const result = await page.evaluate(() => ({ ...window.__speed, threeMs: performance.now(), babelMs: window.__qaPerf.babel.reduce((n,x)=>n+x.ms,0), babelCalls: window.__qaPerf.babel.length, precompiled: window.__coPrecompiledUsed || false }));
  Object.assign(result, { cpu: 4, latencyMs: 150, downloadBytesPerSecond: 1600000, uploadBytesPerSecond: 750000, environment: 'Chromium SwiftShader; cold context; local HTTP; simulated Claude; CDN fixtures with transfer delay; fonts omitted. Not production/LCP.' });
  fs.writeFileSync(path.join(__dirname,'evidencia', process.env.CO_SPEED_PHASE === 'before' ? 'velocidad-antes.json' : 'velocidad-despues.json'), JSON.stringify(result,null,2));
  expect(result.clickMs).toBeGreaterThan(0);
  expect(result.clickMs).toBeLessThan(3000);
  expect(result.threeMs).toBeGreaterThan(result.clickMs);
});
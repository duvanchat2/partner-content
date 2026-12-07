const { test, expect, CP, client } = require('./fixtures');
async function calendar(page, qa, rows) {
  await qa.boot(); await qa.go('calendario');
  const fecha = await page.evaluate(() => { const d = new Date(); return `${d.getFullYear()}-${String(d.getMonth()+1).padStart(2,'0')}-${String(d.getDate()).padStart(2,'0')}`; });
  await qa.put(CP + '/vivo/calendario', { items: rows.map((r, i) => ({ pieza_id: 'c' + i, titulo: 'Agenda ' + i, red: 'instagram', formato: 'reel', fecha, hora: `${10 + i}:00`, ...r })) });
}
test('C01-calendar-contract-statuses', async ({ page, qa }) => {
  await calendar(page, qa, ['publicado', 'fallido', 'idea', 'programado'].map(estado => ({ estado })));
  for (const [id, label] of ['Publicado', 'No se pudo', 'Idea', 'Programado'].entries()) {
    await expect(page.locator(`[data-thumb="c${id}"]`).first()).toContainText(label);
  }
});
test('C02-calendar-blocks-unsafe-permalink', async ({ page, qa }) => {
  await calendar(page, qa, [{ estado: 'publicada', permalink: 'javascript:alert(1)' }]);
  await page.evaluate(() => { window.__opened = []; window.open = u => window.__opened.push(u); });
  await page.locator('[data-thumb="c0"]').first().click();
  await page.getByRole('button', { name: /Ver en Instagram/ }).last().click();
  expect(await page.evaluate(() => window.__opened)).toEqual([]);
});
test('C03-calendar-opens-https-permalink', async ({ page, qa }) => {
  test.setTimeout(300000); // Full-suite run exhausted 120 s under memory pressure; isolated case passed.
  await calendar(page, qa, [{ estado: 'publicada', permalink: 'https://www.instagram.com/p/synthetic/' }]);
  await page.evaluate(() => { window.__opened = []; window.open = u => window.__opened.push(u); });
  await page.locator('[data-thumb="c0"]').first().click();
  await page.getByRole('button', { name: /Ver en Instagram/ }).last().click();
  expect(await page.evaluate(() => window.__opened)).toEqual(['https://www.instagram.com/p/synthetic/']);
});

test('C04-real-calendar-detail-has-no-demo-or-invented-metrics', async ({ page, qa }) => {
  await calendar(page, qa, [{ estado: 'publicado' }]);
  await page.locator('[data-thumb="c0"]').first().click();
  await expect(page.locator('body')).not.toContainText('@dralaura');
  expect(await page.locator('img[src*="demo"],video[src*="demo"],a[href*="demo.mp4"],video[poster*="demo"]').count()).toBe(0);
  await expect(page.locator('body')).toContainText('—');
  await page.getByRole('button', { name: 'Mes', exact: true }).click();
  expect(await page.locator('img[src*="demo"],video[src*="demo"],video[poster*="demo"]').count()).toBe(0);
});

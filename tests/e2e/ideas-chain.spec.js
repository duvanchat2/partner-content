const { test, expect, CP, client } = require('./fixtures');
const catalog = require('../../plugin/equipo/equipo.json');

test('ideas-chain-finishes-in-browser-and-delivers-to-inbox', async ({ page, qa }) => {
  const c = client(); c.equipo = catalog;
  expect(c.equipo.find(a => a.id === 'analista').oficina).toBe(true);
  await qa.boot({ docs: { [CP]: c } });
  await page.evaluate(() => window.__qa.setPlan([
    { agente: 'analista', instruccion: 'Analiza los datos disponibles de la marca' },
    { agente: 'estratega', instruccion: 'Propone una estrategia para tres ideas' },
    { agente: 'guion', instruccion: 'Escribe tres ideas de reels' },
  ]));
  await qa.send('dame 3 ideas');
  await expect.poll(() => page.evaluate(cp => Object.entries(window.__qa.data)
    .filter(([path]) => path.startsWith(cp + '/pedidos/'))
    .map(([, pedido]) => [pedido.agente, pedido.estado]), CP))
    .toEqual([['analista', 'hecho'], ['estratega', 'hecho'], ['guion', 'hecho'], ['director', 'hecho']]);
  expect(await page.evaluate(cp => window.__qa.writes.some(w =>
    w.path.startsWith(cp + '/pedidos/') && w.value?.destino === 'oficina'), CP)).toBe(false);
  await expect.poll(() => page.evaluate(() => window.__coMotor.piezas.length)).toBe(3);
  await qa.go('bandeja');
  for (const title of ['Formación práctica', 'Taller creativo', 'Aprendizaje compartido']) {
    await expect(page.locator('article').filter({ hasText: title })).toBeVisible();
  }
  expect(qa.pageErrors).toEqual([]);
});
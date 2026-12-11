// 0.3.30 · Sugerencias para continuar: 2 o 3 chips bajo la última respuesta del Director.
const { test, expect } = require('./fixtures');
const grupo = page => page.getByRole('group', { name: 'Sugerencias para continuar', exact: true });
const chips = async page => (await grupo(page).getByRole('button').allInnerTexts()).map(t => t.replace(/arrow_forward/g, '').trim());

test('ideas-entregadas-traen-3-chips-y-el-chip-manda-la-pieza', async ({ page, qa }) => {
  await qa.boot();
  await qa.send('Quiero ideas');
  await expect(grupo(page)).toBeVisible({ timeout: 30000 });
  expect(await chips(page)).toEqual(['Desarrollar la idea 1', 'Dame 3 ideas más disruptivas', 'Ver en mi Bandeja']);
  const aprendizajes = await page.evaluate(() => window.__qa.samples.filter(p => p.includes('agente de aprendizaje')).length);
  const planes = await page.evaluate(() => window.__qa.samples.filter(p => p.includes('Responde SOLO JSON')).length);
  await grupo(page).getByRole('button', { name: 'Desarrollar la idea 1' }).click();
  await expect(page.locator('body')).toContainText('Desarrollar la idea 1');
  await expect.poll(() => page.evaluate(() => window.__qa.samples.filter(p => p.includes('Responde SOLO JSON')).length)).toBeGreaterThan(planes);
  const ultimo = await page.evaluate(() => window.__qa.samples.filter(p => p.includes('Responde SOLO JSON')).pop());
  expect(ultimo).toContain('Sobre la pieza «');
  expect(ultimo).toContain('<<<PIEZA');
  // del texto de la pieza no se aprenden reglas
  expect(await page.evaluate(() => window.__qa.samples.filter(p => p.includes('agente de aprendizaje')).length)).toBe(aprendizajes);
  // el chat no muestra la instrucción interna, solo la etiqueta
  await expect(page.locator('body')).not.toContainText('<<<PIEZA');
  expect(qa.pageErrors).toEqual([]);
});

test('ver-en-mi-bandeja-navega', async ({ page, qa }) => {
  await qa.boot();
  await qa.send('Quiero ideas');
  await expect(grupo(page)).toBeVisible({ timeout: 30000 });
  await grupo(page).getByRole('button', { name: /Ver en mi Bandeja/ }).click();
  await expect(page.locator('h1, [role="heading"]').first()).toContainText('Bandeja');
});

test('respuesta-directa-trae-chips-de-arranque-y-se-bloquean-mientras-responde', async ({ page, qa }) => {
  await qa.boot();
  await page.evaluate(() => window.__qa.setPlan([]));
  await qa.send('Hola');
  await expect(grupo(page)).toBeVisible({ timeout: 30000 });
  expect(await chips(page)).toEqual(['Dame 3 ideas de reels', '¿Qué publico esta semana?', 'Carrusel con idea validada']);
  await page.evaluate(() => window.__coMotor.comps[0].setState({ dirTyping: true }));
  await expect(grupo(page).getByRole('button').first()).toHaveAttribute('aria-disabled', 'true');
});

test('reglas-de-las-sugerencias', async ({ page, qa }) => {
  await qa.boot();
  const r = await page.evaluate(() => {
    const M = window.__coMotor, L = x => x.map(s => s.label);
    return {
      propias: L(M.sugerenciasRespuesta({ sugerencias: [{ t: 'Acortar guion', p: 'Acorta el guion' }, { t: 'Proponer 3 ganchos', p: 'Propón 3 ganchos' }, { t: 'x'.repeat(60), p: 'larga' }, { t: 'Cuarta', p: 'cuarta' }] })),
      rechazado: L(M.sugerenciasCadena({ veredicto: 'RECHAZADO', calidad: 'falta gancho', q: 'un reel' })),
      corregir: L(M.sugerenciasCadena({ veredicto: 'CORREGIR', calidad: 'gancho flojo', pieza: { titulo: 'T', texto: 'abc' }, titulos: ['T'], total: 1, formato: 'reel' })),
      carrusel: L(M.sugerenciasCadena({ pieza: { titulo: 'T', texto: 'abc' }, titulos: ['T'], total: 1, formato: 'carrusel' })),
      analisis: L(M.sugerenciasCadena({ res: 'Tu mejor horario es a las 7 pm porque tu audiencia se conecta después del trabajo y comenta más.' })),
      nada: L(M.sugerenciasCadena({ res: 'Listo' })),
    };
  });
  expect(r.propias).toEqual(['Acortar guion', 'Proponer 3 ganchos', 'Cuarta']);
  expect(r.rechazado).toEqual(['Rehacerlo con esos cambios', 'Probar otro enfoque']);
  expect(r.corregir).toEqual(['Aplicar los cambios de Calidad', 'Dame 2 opciones de gancho', 'Ver en mi Bandeja']);
  expect(r.carrusel).toEqual(['Mejorar el cierre', 'Convertir en guion de reel', 'Ver en mi Bandeja']);
  expect(r.analisis).toEqual(['Convertir esto en 3 ideas', 'Explícalo más simple']);
  expect(r.nada).toEqual([]);
});

test('en-movil-los-chips-no-desbordan', async ({ page, qa }) => {
  await page.setViewportSize({ width: 390, height: 844 });
  await qa.boot();
  await qa.send('Quiero ideas');
  await expect(grupo(page)).toBeVisible({ timeout: 30000 });
  expect(await page.evaluate(() => document.documentElement.scrollWidth - innerWidth)).toBeLessThanOrEqual(0);
  await qa.capture('sugerencias-movil');
});

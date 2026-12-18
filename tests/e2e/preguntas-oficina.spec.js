// 0.3.56 · Preguntas de la oficina (vivo/bandeja con opciones) en Bandeja › «Te preguntan»; la respuesta va a respuestas/<id>
const { test, expect, CP, client } = require('./fixtures');
const ahora = Date.now();
const BANDEJA = { items: [
  { id: 'carpeta-1', tipo: 'proceso', titulo: '¿Puedo buscar tus videos en esa carpeta?',
    que_es: '¿Puedo buscar tus videos en «VIDEOS DEL LOCAL»? Solo miro videos y no toco nada.', necesito: 'Elige una opción',
    detalle: 'Encontré 3 videos', opciones: ['Sí, búscalos', 'No'], agente: 'editor', at: ahora },
  { id: 'sin-opciones', tipo: 'proceso', titulo: 'Un referente', que_es: 'Referente sin preguntas', necesito: '', opciones: [], agente: 'referentes', at: ahora },
  { id: 'regla-9', tipo: 'proceso', titulo: 'Una regla para tus videos', que_es: 'Zoom suave de 1,1 en la frase clave',
    necesito: 'Elige una opción', opciones: ['Sí, aplícala', 'No'], agente: 'editor', at: ahora },
] };
const docs = (extra = {}) => ({ [CP]: client(), [CP + '/vivo/bandeja']: BANDEJA, ...extra });
const resp = (page, id) => page.evaluate(([cp, id]) => window.__qa.data[cp + '/respuestas/' + id], [CP, id]);

async function abrirPreguntas(page, qa) {
  await qa.go('bandeja');
  await page.getByText('Te preguntan', { exact: false }).first().click();
}

test('P01-la-pregunta-de-la-oficina-se-ve-y-la-respuesta-llega-a-la-ronda', async ({ page, qa }) => {
  await qa.boot({ docs: docs() });
  await abrirPreguntas(page, qa);
  await expect(page.getByText('¿Puedo buscar tus videos en «VIDEOS DEL LOCAL»?', { exact: false })).toBeVisible();
  await expect(page.getByText('Zoom suave de 1,1 en la frase clave', { exact: false })).toBeVisible();
  await expect(page.getByText('Referente sin preguntas', { exact: false })).toHaveCount(0);   // sin opciones: no es pregunta
  await page.getByRole('button', { name: 'Sí, búscalos' }).click();
  await expect.poll(() => resp(page, 'carpeta-1')).toMatchObject({ respuesta: 'Sí, búscalos', sync: false });
  await expect(page.getByText('¿Puedo buscar tus videos en «VIDEOS DEL LOCAL»?', { exact: false })).toHaveCount(0);
  expect(qa.pageErrors).toEqual([]);
});

test('P02-una-pregunta-ya-respondida-no-vuelve-a-salir', async ({ page, qa }) => {
  await qa.boot({ docs: docs({ [CP + '/respuestas/regla-9']: { respuesta: 'No', at: ahora, sync: true } }) });
  await abrirPreguntas(page, qa);
  await expect(page.getByText('¿Puedo buscar tus videos en «VIDEOS DEL LOCAL»?', { exact: false })).toBeVisible();
  await expect(page.getByText('Zoom suave de 1,1 en la frase clave', { exact: false })).toHaveCount(0);
  // la oficina reescribe vivo/bandeja (otra ronda): la respondida sigue sin salir
  await qa.put(CP + '/vivo/bandeja', { items: BANDEJA.items.map(x => ({ ...x, at: ahora + 1 })) });
  await page.waitForTimeout(400);
  await expect(page.getByText('Zoom suave de 1,1 en la frase clave', { exact: false })).toHaveCount(0);
  expect(qa.pageErrors).toEqual([]);
});

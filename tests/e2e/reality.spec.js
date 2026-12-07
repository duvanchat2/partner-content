const { test, expect } = require('./fixtures');

test('R01-real-studio-does-not-simulate-upload', async ({ page, qa }) => {
  await qa.boot(); await qa.go('estudio');
  await page.getByLabel('Elegir video').setInputFiles({ name: 'video-sintetico.mp4', mimeType: 'video/mp4', buffer: Buffer.from('synthetic-test-not-a-real-video') });
  await expect(page.locator('body')).not.toContainText('Subiendo tu video');
  await expect(page.getByRole('alert')).toContainText('No se pudo subir el video');
});

test('R02-real-agent-chat-does-not-invent-progress', async ({ page, qa }) => {
  await qa.boot();
  await page.evaluate(() => window.__coMotor.comps[0].opts3d().onDept('ideas', { id: 'guion', name: 'Guionista', group: 'ideas' }));
  await expect(page.locator('[data-sc-name="Chat Agente"]').first()).toBeVisible();
  await expect(page.locator('[data-sc-name="Chat Agente"] .sc-placeholder')).toHaveCount(0);
  await page.waitForTimeout(1500);
  await expect.soft(page.locator('body')).not.toContainText('Leer los temas que pegaron');
  await expect(page.locator('body')).toContainText('Todavía no he trabajado para ti');
  await page.clock.install(); await page.clock.fastForward(180000);
  await expect.soft(page.locator('body')).not.toContainText('Terminé:');
  await expect(page.locator('body')).not.toContainText('Ya está en tu Bandeja');
});

test('R03-demo-agent-keeps-its-scripted-progress', async ({ page, qa }) => {
  await page.goto('/Chat%20Agente.dc.html');
  await expect(page.locator('#dc-root')).toContainText('Leer los temas que pegaron');
  await page.clock.install(); await page.clock.fastForward(10000);
  await expect(page.locator('body')).toContainText('Terminé:');
});

test('R04-real-agent-chat-refreshes-late-steps', async ({ page, qa }) => {
  test.setTimeout(180000); // Lazy import can exceed 10 s under software WebGL during the full suite.
  await qa.boot();
  await page.evaluate(() => window.__coMotor.comps[0].opts3d().onDept('ideas', { id: 'guionista', name: 'Guionista', group: 'ideas' }));
  const chat = page.locator('[data-sc-name="Chat Agente"]').first();
  await expect(chat).toContainText('Todavía no he trabajado para ti', { timeout: 60000 });
  await qa.put('clientes/cliente-test/vivo/estado', { items: { guion: { estado: 'libre', pasos: [{ t: 'Guion real recibido tarde', at: Date.now() }] } } });
  await expect(chat).toContainText('Guion real recibido tarde');
  await expect(chat).toContainText('Estos son mis últimos pasos');
});
const { test, expect } = require('./fixtures');

test('R01-real-studio-does-not-simulate-upload', async ({ page, qa }) => {
  await qa.boot(); await qa.go('estudio');
  await page.locator('input[type=file]').first().setInputFiles({ name: 'video-sintetico.mp4', mimeType: 'video/mp4', buffer: Buffer.from('synthetic-test-not-a-real-video') });
  await expect(page.locator('body')).not.toContainText('Subiendo tu video');
  await expect(page.locator('body')).toContainText('todavía no sube archivos');
});

test('R02-real-agent-chat-does-not-invent-progress', async ({ page, qa }) => {
  await qa.boot();
  await page.evaluate(() => window.__coMotor.comps[0].opts3d().onDept('ideas', { id: 'guion', name: 'Guionista', group: 'ideas' }));
  await expect(page.locator('[data-sc-name="Chat Agente"]').first()).toBeVisible();
  await expect(page.locator('[data-sc-name="Chat Agente"] .sc-placeholder')).toHaveCount(0);
  await page.waitForTimeout(1500);
  await expect.soft(page.locator('body')).not.toContainText('Leer los temas que pegaron');
  await expect(page.locator('body')).toContainText('El Director coordina tus pedidos');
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

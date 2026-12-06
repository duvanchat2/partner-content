const { test, expect } = require('./fixtures');
test('T1-precompiled-real-imports-and-hidden-renderer', async ({ page, qa }) => {
  test.setTimeout(240000);
  await qa.boot();
  expect(await page.evaluate(()=>window.__coPrecompiledUsed)).toBe(true);
  await page.waitForFunction(()=>window.__coMotor.comps[0].h3d);
  const frame = await page.evaluate(()=>{
    Object.defineProperty(document,'hidden',{configurable:true,get:()=>true});
    document.dispatchEvent(new Event('visibilitychange'));
    return window.__coMotor.comps[0].h3d.r.info.render.frame;
  });
  await page.waitForTimeout(300);
  expect(await page.evaluate(()=>window.__coMotor.comps[0].h3d.r.info.render.frame)).toBe(frame);
  await page.evaluate(()=>{delete document.hidden;document.dispatchEvent(new Event('visibilitychange'));});
  await qa.go('metricas'); await expect(page.locator('[data-sc-name="Metricas"]')).toBeVisible();
  await qa.go('bandeja'); await qa.send('dame 3 ideas');
  await expect.poll(()=>page.evaluate(()=>window.__coMotor.piezas.length)).toBe(3);
  await expect(page.locator('article').filter({hasText:'Formación práctica'})).toBeVisible();
  expect(qa.pageErrors).toEqual([]);
});
test('T1-demo-keeps-original-template-and-navigation', async ({ page, qa }) => {
  await qa.boot({real:false});
  expect(await page.evaluate(()=>!!window.__coPrecompiledUsed)).toBe(false);
  await qa.go('cerebro');await expect(page.locator('[data-sc-name="Mi cerebro"]')).toBeVisible();
  expect(qa.pageErrors).toEqual([]);
});
test('T1-template-edit-falls-back-instead-of-stale-build',async({page,qa})=>{
  await qa.boot();
  await page.evaluate(()=>{
    const name=window.__dcRootName();window.__dcUpdate(name,'html',window.__dcTemplateSource(name) + '<p>Mi edificio actualizado</p>',false);
  });
  await expect(page.locator('body')).toContainText('Mi edificio actualizado');
  expect(qa.pageErrors).toEqual([]);
});
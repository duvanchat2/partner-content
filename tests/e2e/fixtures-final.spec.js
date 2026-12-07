const { test, expect } = require('./fixtures');
test('T5-demo-video-fixture-and-other-404-still-visible',async({page,qa})=>{
 await qa.engine();
 const response=await page.evaluate(async()=>{const r=await fetch('/demo.mp4');return {status:r.status,type:r.headers.get('content-type')};});
 expect(response.status).toBe(200);expect(response.type).toContain('video/mp4');
 await page.evaluate(async()=>{const v=document.createElement('video');v.muted=true;v.src='/demo.mp4';document.body.append(v);await v.play();});
 await expect.poll(()=>page.locator('video').evaluate(v=>v.currentTime)).toBeGreaterThan(0);
 await page.evaluate(()=>fetch('/qa-missing-video.mp4'));
 await expect.poll(()=>qa.failedRequests.map(x=>new URL(x.url).pathname)).toEqual(['/qa-missing-video.mp4']);
});

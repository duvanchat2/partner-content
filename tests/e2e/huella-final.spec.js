const { test, expect } = require('@playwright/test');
const fs=require('node:fs'),path=require('node:path'),os=require('node:os'),crypto=require('node:crypto'),cp=require('node:child_process');
test('T6-cli-huella-is-content-based-and-works-outside-repo',()=>{
 const root=path.resolve(os.tmpdir()),tmp=fs.mkdtempSync(path.join(root,'creator-os-huella-'));
 try {
  const video=path.join(tmp,'original.mp4'),renamed=path.join(tmp,'otro-nombre.mp4');
  fs.copyFileSync(path.join(__dirname,'vendor/preview-test.mp4'),video);
  const run=file=>cp.execFileSync('python',[path.resolve(__dirname,'../../app/cli.py'),'huella','--video',file],{cwd:tmp,encoding:'utf8'}).trim();
  const first=run(video);
  expect(first).toBe(crypto.createHash('sha256').update(fs.readFileSync(video)).digest('hex'));
  fs.renameSync(video,renamed);expect(run(renamed)).toBe(first);
  fs.appendFileSync(renamed,Buffer.from([1]));expect(run(renamed)).not.toBe(first);
 } finally {
  if(path.dirname(path.resolve(tmp))!==root || !path.basename(tmp).startsWith('creator-os-huella-'))throw Error('Unexpected temporary path');
  fs.rmSync(tmp,{recursive:true,force:true});
 }
});

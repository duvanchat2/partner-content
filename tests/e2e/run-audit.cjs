const fs = require('node:fs'), path = require('node:path'), cp = require('node:child_process');
const label = process.argv[2] || 'final';
if (!/^[\w-]+$/.test(label)) throw new Error('Use a simple evidence label');
const log = fs.openSync(path.join(__dirname, 'evidencia', label + '.txt'), 'w');
const result = cp.spawnSync(process.execPath, [require.resolve('@playwright/test/cli'), 'test', ...process.argv.slice(3)], {
  cwd: __dirname, stdio: ['ignore', log, log],
});
fs.closeSync(log);
if (result.error) throw result.error;
cp.execFileSync(process.execPath, [path.join(__dirname, 'save-evidence.cjs'), label + '-results.json'], { stdio: 'inherit' });
process.exitCode = result.status == null ? 1 : result.status;

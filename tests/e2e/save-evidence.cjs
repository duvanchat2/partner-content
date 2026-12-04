// Preserve a compact result outside Playwright's overwritten test-results directory.
const fs = require('node:fs');
const path = require('node:path');
const root = __dirname;
const dest = process.argv[2] || 'suite-results.json';
if (!/^[\w-]+\.json$/.test(dest)) throw new Error('Use a simple JSON filename');
for (const name of fs.readdirSync(path.join(root, 'evidencia'))) {
  if (name !== dest.replace(/-results\.json$/, '.txt')) continue;
  const file = path.join(root, 'evidencia', name), data = fs.readFileSync(file);
  const decoded = data.toString(data[0] === 0xff && data[1] === 0xfe ? 'utf16le' : 'utf8');
  fs.writeFileSync(file, decoded.replace(/^\uFEFF/, '').replace(/\x1b\[[0-9;]*m/g, '').replace(/\r\n/g, '\n').replace(/[ \t]+$/gm, ''));
}
const report = JSON.parse(fs.readFileSync(path.join(root, 'test-results/results.json'), 'utf8'));
const tests = [];
function walk(s) {
  for (const spec of s.specs || []) for (const t of spec.tests) tests.push({
    title: spec.title, file: spec.file, status: t.status,
    results: t.results.map(r => ({ status: r.status, durationMs: r.duration, errors: (r.errors || []).map(e => e.message),
      observations: r.attachments.filter(a => a.name === 'browser-observations' && a.body).map(a => JSON.parse(Buffer.from(a.body, 'base64').toString('utf8'))) })),
  });
  for (const child of s.suites || []) walk(child);
}
walk(report);
fs.writeFileSync(path.join(root, 'evidencia', dest), JSON.stringify({ stats: report.stats, tests }, null, 2));
console.log(JSON.stringify(report.stats));

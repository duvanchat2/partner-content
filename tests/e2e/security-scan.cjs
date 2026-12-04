// Static heuristic only. Never prints or stores matched values. No client/env/backup reads.
const fs = require('node:fs'), path = require('node:path');
const root = path.resolve(__dirname, '../..');
const patterns = {
  privateKey: /-----BEGIN (?:RSA |EC |OPENSSH )?PRIVATE KEY-----/,
  githubToken: /\bgh[pousr]_[A-Za-z0-9]{30,}\b/,
  awsKey: /\bAKIA[A-Z0-9]{16}\b/,
  providerKey: /\bsk-(?:proj-|ant-)?[A-Za-z0-9_-]{40,}\b/,
  metaToken: /\bEAA[A-Za-z0-9]{70,}\b/,
};
const files = [], findings = [];
function visit(dir) {
  for (const e of fs.readdirSync(dir, { withFileTypes: true })) {
    if (e.isSymbolicLink() || ['clientes', '.venv', 'node_modules', '__pycache__', 'respaldos', 'backups', 'RESPALDOS'].includes(e.name)) continue;
    const p = path.join(dir, e.name);
    if (e.isDirectory()) visit(p);
    else if (/\.(py|js|json|html|md|yaml|sh)$/.test(e.name)) {
      const rel = path.relative(root, p).replaceAll('\\', '/'); files.push(rel);
      fs.readFileSync(p, 'utf8').split('\n').forEach((line, i) => {
        for (const [kind, re] of Object.entries(patterns)) if (re.test(line)) findings.push({ file: rel, line: i + 1, kind });
      });
    }
  }
}
for (const dir of ['app', 'scripts', 'templates', 'plugin', 'plataforma/v2']) visit(path.join(root, dir));
const report = { scope: files, filesScanned: files.length, findings, limitation: 'Heuristic patterns only; no history, runtime database, external services, env, client directories or backups inspected.' };
fs.writeFileSync(path.join(__dirname, 'evidencia/security-scan.json'), JSON.stringify(report, null, 2));
console.log(JSON.stringify({ filesScanned: files.length, findingCount: findings.length }));

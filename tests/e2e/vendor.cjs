const fs = require('node:fs');
const path = require('node:path');
const crypto = require('node:crypto');
const root = __dirname;
const files = {
  'react.js': 'react/umd/react.production.min.js',
  'react-dom.js': 'react-dom/umd/react-dom.production.min.js',
  'babel.js': '@babel/standalone/babel.min.js',
  'three.js': 'three/build/three.module.js',
  'OrbitControls.js': 'three/examples/jsm/controls/OrbitControls.js',
  'RoundedBoxGeometry.js': 'three/examples/jsm/geometries/RoundedBoxGeometry.js',
  'react-LICENSE.txt': 'react/LICENSE',
  'react-dom-LICENSE.txt': 'react-dom/LICENSE',
  'babel-LICENSE.txt': '@babel/standalone/LICENSE',
  'three-LICENSE.txt': 'three/LICENSE',
};
fs.mkdirSync(path.join(root, 'vendor'), { recursive: true });
const manifest = {};
for (const [dest, src] of Object.entries(files)) {
  const bytes = fs.readFileSync(path.join(root, 'node_modules', src));
  fs.writeFileSync(path.join(root, 'vendor', dest), bytes);
  manifest[dest] = { source: src, sha256: crypto.createHash('sha256').update(bytes).digest('hex') };
}
fs.writeFileSync(path.join(root, 'vendor', 'manifest.json'), JSON.stringify(manifest, null, 2) + '\n');

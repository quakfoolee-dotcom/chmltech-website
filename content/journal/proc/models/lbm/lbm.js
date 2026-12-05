/* Loads the engine: ./cfd-lbm.js inside the download zip, assets/js/cfd-lbm.js in the website repository. */
const fs = require('fs'), path = require('path');
const local = path.join(__dirname, 'cfd-lbm.js'), repo = path.join(__dirname, '..', '..', '..', '..', '..', 'assets', 'js', 'cfd-lbm.js');
const file = fs.existsSync(local) ? local : repo;
if (process.env.LBM_LIDOLD) {
  /* diagnostic only (cases cavold_*): the first version of the moving lid, which also gave the lid's momentum to the
     diagonal link of each top corner node that points into the corner (two links in all) */
  const Module = require('module'), m = new Module(file, module), src = fs.readFileSync(file, 'utf8');
  const a = 'g[OPP[i] * N + k] = fs - (solid[tx + y * nx] ? 0 : 6 * W[i] * rho[k] * EX[i] * lid); continue;';
  if (!src.includes(a)) throw new Error('lid line not found');
  m.filename = file; m.paths = module.paths;
  m._compile(src.replace(a, 'g[OPP[i] * N + k] = fs - 6 * W[i] * rho[k] * EX[i] * lid; continue;'), file);
  module.exports = m.exports;
} else if (process.env.LBM_F64) {
  /* precision test only: the same engine with 64-bit instead of 32-bit storage (Float32Array -> Float64Array) */
  const Module = require('module'), m = new Module(file, module);
  m.filename = file; m.paths = module.paths;
  m._compile(fs.readFileSync(file, 'utf8').replace(/Float32Array/g, 'Float64Array'), file);
  module.exports = m.exports;
} else module.exports = require(file);

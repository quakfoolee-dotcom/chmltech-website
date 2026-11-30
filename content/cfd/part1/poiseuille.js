/* Node check of the engine's outlets in a channel with no-slip walls (solid top and bottom rows).
   Usage: node poiseuille.js [tau] [outlet]  -> mean density drift, centreline speed against the analytic profile. */
const L = require('../../../assets/js/cfd-lbm.js');
const tau = +(process.argv[2] || 0.52), outlet = process.argv[3] || 'pressure';
const nx = 200, ny = 34, u = 0.05, nu = (tau - 0.5) / 3, s = L.create(nx, ny, { nu, u, outlet, sponge: 0 });
const m = new Uint8Array(nx * ny); for (let x = 0; x < nx; x++) { m[x] = 1; m[x + (ny - 1) * nx] = 1; }
s.setObstacle(m); s.reset();
const H = ny - 2;                         /* fluid rows 1..ny-2, halfway walls at y = 0.5 and ny - 1.5 */
for (let t = 0; t < 60000; t += 1000) {
  s.step(1000); const f = s.fields(); let rs = 0, c = 0;
  for (let k = 0; k < nx * ny; k++) if (!f.solid[k]) { rs += f.rho[k]; c++; }
  if ((t + 1000) % 20000 === 0) {
    const x = 150, uc = (f.ux[x + Math.floor(ny / 2) * nx] + f.ux[x + Math.ceil(ny / 2 - 1) * nx]) / 2;
    console.log(JSON.stringify({ outlet, tau, step: t + 1000, meanRho: +(rs / c).toFixed(4), centreSpeed: +uc.toFixed(5), parabolaCentre: +(1.5 * u).toFixed(5) }));
  }
}

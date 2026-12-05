/* The core of a lattice Boltzmann solver: one collide-and-stream step (D2Q9, two-relaxation-time collision,
   halfway bounce-back walls), run on force-driven flow between two plates and checked against the exact profile.
   A teaching version of the step in Chmltech's browser engine (assets/js/cfd-lbm.js), cut down to the essentials:
   periodic in x, a uniform body force g drives the flow, solid rows at y = 0 and y = ny - 1.
   Chmltech Online Journal, Vol. 106, Issue 27. Usage: node lbm_appendix.js [H] [magic]     (Node 16 or later) */
'use strict';
const H = +(process.argv[2] || 16), MAGIC = +(process.argv[3] || 0.25);   // nodes across the channel; magic parameter
const nx = 4, ny = H + 2, N = nx * ny;
const EX = [0, 1, 0, -1, 0, 1, -1, -1, 1], EY = [0, 0, 1, 0, -1, 1, 1, -1, -1];
const W = [4 / 9, 1 / 9, 1 / 9, 1 / 9, 1 / 9, 1 / 36, 1 / 36, 1 / 36, 1 / 36], OPP = [0, 3, 4, 1, 2, 7, 8, 5, 6];
const tauP = 0.8, nu = (tauP - 0.5) / 3;                  // viscosity in lattice units: nu = cs^2 (tau+ - 1/2), cs^2 = 1/3
const tauM = 0.5 + MAGIC / (tauP - 0.5);                  // the magic parameter fixes the second relaxation time
const wP = 1 / tauP, wM = 1 / tauM;
const umax = 0.01, g = 8 * nu * umax / (H * H);           // body force for a peak speed of 0.01 (exact solution below)
let f = new Float64Array(9 * N), ft = new Float64Array(9 * N);
const solid = (y) => y === 0 || y === ny - 1;

function feq(i, rho, ux, uy) {                            // Eq. (1): second-order equilibrium
  const eu = EX[i] * ux + EY[i] * uy;
  return W[i] * rho * (1 + 3 * eu + 4.5 * eu * eu - 1.5 * (ux * ux + uy * uy));
}
for (let k = 0; k < N; k++) for (let i = 0; i < 9; i++) f[i * N + k] = W[i];

function step() {
  for (let y = 0; y < ny; y++) for (let x = 0; x < nx; x++) {
    const k = x + y * nx; if (solid(y)) continue;
    let rho = 0, jx = 0, jy = 0;
    for (let i = 0; i < 9; i++) { const v = f[i * N + k]; rho += v; jx += v * EX[i]; jy += v * EY[i]; }
    const ux = (jx + 0.5 * g) / rho, uy = jy / rho;     // half the force added to the velocity (second-order forcing)
    for (let i = 0; i < 9; i++) {
      const j = OPP[i], fi = f[i * N + k], fj = f[j * N + k], ei = feq(i, rho, ux, uy), ej = feq(j, rho, ux, uy);
      // collide, Eq. (2): symmetric part relaxes at wP, antisymmetric part at wM
      const sym = 0.5 * (fi + fj) - 0.5 * (ei + ej), asym = 0.5 * (fi - fj) - 0.5 * (ei - ej);
      const force = 3 * W[i] * EX[i] * g * (1 - 0.5 * wM);   // body force acts on the antisymmetric (momentum) part
      let post = fi - wP * sym - wM * asym + force;
      // stream, Eq. (4): move one node in direction i; a packet that would enter a wall comes back (halfway bounce-back)
      const tx = (x + EX[i] + nx) % nx, ty = y + EY[i];
      if (solid(ty)) ft[j * N + k] = post; else ft[i * N + tx + ty * nx] = post;
    }
  }
  const t = f; f = ft; ft = t;
}

const tDiff = H * H / nu;
for (let s = 0; s < 6 * tDiff; s++) step();
// compare with the exact parabola, walls halfway between the solid and the first fluid row (y = 1/2 and y = H + 1/2)
let e2 = 0, u2 = 0;
for (let y = 1; y <= H; y++) {
  const k = 1 + y * nx; let rho = 0, jx = 0;
  for (let i = 0; i < 9; i++) { rho += f[i * N + k]; jx += f[i * N + k] * EX[i]; }
  const u = (jx + 0.5 * g) / rho, eta = (y - 0.5) / H, exact = 4 * umax * eta * (1 - eta);
  e2 += (u - exact) ** 2; u2 += exact * exact;
}
console.log(`H = ${H}, magic = ${MAGIC}: RMS error of the profile ${Math.sqrt(e2 / u2).toExponential(3)} of the RMS speed`);

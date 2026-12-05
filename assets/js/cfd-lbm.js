/* cfd-lbm.js: a small two-dimensional lattice Boltzmann flow solver (D2Q9) for the Chmltech CFD series (V5.88).

   Method
   - D2Q9 lattice, two-relaxation-time (TRT) collision with the "magic" parameter 1/4. TRT is as cheap as BGK,
     stays stable closer to tau = 0.5 and keeps the bounce-back wall position independent of the viscosity
     (it sits close to, not exactly at, halfway between nodes; a magic parameter of 3/16 puts it exactly halfway
     for Poiseuille flow).
   - Solid obstacles: halfway bounce-back. The force on the obstacle comes from momentum exchange on the wall links.
   - Inlet (left column): Zou-He velocity condition at the inlet speed.
   - Outlet (right column), opts.outlet:
       'gradient' (default): the populations entering from outside are copied from the column next to it. This
         outlet has no pressure reference. With free-slip walls the mean density stays at 1, but with no-slip
         walls (solid rows along the channel) the density drifts upward without bound. Use 'pressure' there.
       'pressure': Zou-He pressure outlet at density 1 (lattice pressure 1/3). It reflects pressure waves back into
         the domain in unsteady flow, so use it for steady internal flows (channels, pipes with walls) and keep
         the default outlet, with the sponge, for wakes and other unsteady flows.
   - Sponge: in the last opts.sponge of the channel (default 0.12) the viscosity rises to 0.1 to absorb eddies.
   - Top and bottom: free slip (specular reflection), or periodic with opts.periodicY. With opts.lid = U the top
     boundary is instead a no-slip wall moving at speed U along x (halfway bounce-back with the moving-wall
     momentum term), for the lid-driven cavity; make the other three walls solid nodes in the mask (Journal Vol. 106, Issue 27).
     Corners: a diagonal link from a top corner node that points into the corner crosses the boundary at the corner
     point itself, where the moving lid meets a still side wall. That link bounces back as from a still wall (no lid
     momentum): giving it the lid's momentum makes the lid act half a node beyond its ends, and in the cavity tests of
     Issue 27 it held the error to first order (u min 9.9% off the benchmark at 64 x 64 against 3.1% with this rule).
   - opts.magic sets the TRT magic parameter (default 1/4); (tau - 1/2)^2 reproduces BGK, 3/16 puts a bounce-back
     wall exactly halfway in Poiseuille flow (added for the verification runs of Journal Vol. 106, Issue 27).
   All quantities are in lattice units: one node spacing, one time step, density about 1.

   API (browser: window.CfdLbm; Node: require('./cfd-lbm.js'))
     var sim = CfdLbm.create(nx, ny, { nu: 0.02, u: 0.08, periodicY: false, sponge: 0.12, outlet: 'gradient', lid: undefined, magic: 0.25 });
     sim.setObstacle(mask)   mask: Uint8Array(nx*ny), 1 = solid. Index = x + y*nx.
     sim.setNu(nu); sim.setInlet(u)
     sim.step(n)             advance n time steps
     sim.fields()            { nx, ny, ux, uy, rho, solid } (Float32Array / Uint8Array, refreshed by each step)
     sim.force()             { fx, fy } on the solid, averaged over the last step() call
     sim.reset()             uniform flow at the inlet speed, with a small kick to start any wake asymmetry
     sim.time                time steps since reset
     CfdLbm.shape(nx, ny, kind, { cx, cy, d, angle })   mask for 'cylinder' | 'square' | 'plate' | 'airfoil'
   MIT-style use within chmltech.com articles and papers. */
(function (root) {
  'use strict';
  var EX = [0, 1, 0, -1, 0, 1, -1, -1, 1], EY = [0, 0, 1, 0, -1, 1, 1, -1, -1];
  var W = [4 / 9, 1 / 9, 1 / 9, 1 / 9, 1 / 9, 1 / 36, 1 / 36, 1 / 36, 1 / 36];
  var OPP = [0, 3, 4, 1, 2, 7, 8, 5, 6];
  var MIRY = [0, 1, 4, 3, 2, 8, 7, 6, 5];            /* the same direction with ey reversed */

  function create(nx, ny, opts) {
    opts = opts || {};
    var N = nx * ny, f = new Float32Array(9 * N), g = new Float32Array(9 * N);
    var ux = new Float32Array(N), uy = new Float32Array(N), rho = new Float32Array(N), solid = new Uint8Array(N);
    var nu = opts.nu || 0.02, uin = opts.u === undefined ? 0.08 : opts.u, periodicY = !!opts.periodicY, pOut = opts.outlet === 'pressure';
    var fx = 0, fy = 0, sponge = opts.sponge === undefined ? 0.12 : opts.sponge;
    var lid = opts.lid === undefined ? null : +opts.lid, magic = opts.magic === undefined ? 0.25 : +opts.magic;
    var WP = new Float32Array(nx), WM = new Float32Array(nx);
    /* relaxation rates per column. In the sponge zone in front of the outlet the viscosity rises smoothly to
       0.1 lattice units, which damps eddies before they reach the outlet and stops pressure waves reflecting
       back up the channel. Results are read upstream of it. */
    function rates() {
      var x0 = nx * (1 - sponge);
      for (var x = 0; x < nx; x++) {
        var a = sponge > 0 && x > x0 ? (x - x0) / (nx - x0) : 0, v = nu + (Math.max(nu, 0.1) - nu) * a * a;
        var tp = 3 * v + 0.5, tm = 0.5 + magic / (tp - 0.5);
        WP[x] = 1 / tp; WM[x] = 1 / tm;
      }
    }
    function feq(i, r, u, v) {
      var eu = EX[i] * u + EY[i] * v, uu = u * u + v * v;
      return W[i] * r * (1 + 3 * eu + 4.5 * eu * eu - 1.5 * uu);
    }
    function setNode(k, r, u, v) {
      for (var i = 0; i < 9; i++) f[i * N + k] = feq(i, r, u, v);
      rho[k] = r; ux[k] = u; uy[k] = v;
    }
    var sim = {
      nx: nx, ny: ny, time: 0,
      setNu: function (v) { nu = Math.max(1e-4, v); rates(); },
      setInlet: function (u) { uin = u; },
      setObstacle: function (mask) {
        for (var k = 0; k < N; k++) {
          solid[k] = mask[k] ? 1 : 0;
          if (solid[k]) { ux[k] = 0; uy[k] = 0; }
        }
      },
      reset: function () {
        for (var y = 0; y < ny; y++) for (var x = 0; x < nx; x++) {
          var k = x + y * nx;
          if (solid[k]) { setNode(k, 1, 0, 0); continue; }
          /* a small, short-lived sideways kick behind the obstacle region breaks the symmetry so a wake
             that wants to shed starts within a few flow-throughs instead of waiting for round-off */
          var kick = 0.02 * uin * Math.sin(2 * Math.PI * y / ny) * Math.exp(-Math.pow((x - nx * 0.3) / (nx * 0.1), 2));
          setNode(k, 1, uin, kick);
        }
        sim.time = 0; fx = 0; fy = 0;
      },
      step: function (n) {
        n = n || 1; var sfx = 0, sfy = 0;
        for (var s = 0; s < n; s++) {
          var lfx = 0, lfy = 0, x, y, k, i;
          /* 1. macroscopic values and TRT collision, in place */
          for (k = 0; k < N; k++) {
            if (solid[k]) continue;
            var wp = WP[k % nx], wm = WM[k % nx];
            var r = 0, mx = 0, my = 0, fi;
            for (i = 0; i < 9; i++) { fi = f[i * N + k]; r += fi; mx += EX[i] * fi; my += EY[i] * fi; }
            var u = mx / r, v = my / r;
            rho[k] = r; ux[k] = u; uy[k] = v;
            var uu = 1.5 * (u * u + v * v);
            f[k] += -wp * (f[k] - W[0] * r * (1 - uu));
            for (i = 1; i < 5; i++) {                 /* pairs (1,3), (2,4), (5,7), (6,8) handled once each */
              var j = OPP[i];
              if (j < i) continue;
              collidePair(k, i, j, r, u, v, uu, wp, wm);
            }
            collidePair(k, 5, 7, r, u, v, uu, wp, wm); collidePair(k, 6, 8, r, u, v, uu, wp, wm);
          }
          /* 2. streaming with bounce-back on solids and free slip (or periodic) at top and bottom */
          for (y = 0; y < ny; y++) for (x = 0; x < nx; x++) {
            k = x + y * nx;
            if (solid[k]) continue;
            g[k] = f[k];
            for (i = 1; i < 9; i++) {
              var fs = f[i * N + k], tx = x + EX[i], ty = y + EY[i];
              if (tx < 0 || tx >= nx) continue;                 /* left/right columns are rebuilt below */
              if (ty < 0 || ty >= ny) {
                if (periodicY) ty = (ty + ny) % ny;
                else if (lid !== null && ty >= ny) {        /* moving lid: bounce back with momentum 6 w_i rho (e_i . U), */
                  /* except on a corner link whose side neighbour is a wall: that one sees a still wall (see header) */
                  g[OPP[i] * N + k] = fs - (solid[tx + y * nx] ? 0 : 6 * W[i] * rho[k] * EX[i] * lid); continue;
                }
                else { var m = MIRY[i]; if (!solid[tx + y * nx]) g[m * N + tx + y * nx] = fs; continue; }
              }
              var t = tx + ty * nx;
              if (solid[t]) { g[OPP[i] * N + k] = fs; lfx += 2 * EX[i] * fs; lfy += 2 * EY[i] * fs; }
              else g[i * N + t] = fs;
            }
          }
          var tmp = f; f = g; g = tmp;
          /* 3. inlet: Zou-He velocity condition (the three populations entering from the left are rebuilt so the
                column has exactly the inlet velocity); outlet: the three populations entering from the right are
                copied from the column next to it */
          for (y = 0; y < ny; y++) {
            var k0 = y * nx, kn = k0 + nx - 1, km = kn - 1;
            if (!solid[k0]) {
              var f0 = f[k0], f2 = f[2 * N + k0], f3 = f[3 * N + k0], f4 = f[4 * N + k0], f6 = f[6 * N + k0], f7 = f[7 * N + k0];
              var r0 = (f0 + f2 + f4 + 2 * (f3 + f6 + f7)) / (1 - uin);
              f[N + k0] = f3 + (2 / 3) * r0 * uin;
              f[5 * N + k0] = f7 - 0.5 * (f2 - f4) + r0 * uin / 6;
              f[8 * N + k0] = f6 + 0.5 * (f2 - f4) + r0 * uin / 6;
            }
            if (solid[kn]) continue;
            if (pOut) {
              var g0 = f[kn], g1 = f[N + kn], g2 = f[2 * N + kn], g4 = f[4 * N + kn], g5 = f[5 * N + kn], g8 = f[8 * N + kn];
              var uo = -1 + (g0 + g2 + g4 + 2 * (g1 + g5 + g8));          /* density fixed at 1 */
              f[3 * N + kn] = g1 - (2 / 3) * uo;
              f[7 * N + kn] = g5 + 0.5 * (g2 - g4) - uo / 6;
              f[6 * N + kn] = g8 - 0.5 * (g2 - g4) - uo / 6;
            } else { f[3 * N + kn] = f[3 * N + km]; f[6 * N + kn] = f[6 * N + km]; f[7 * N + kn] = f[7 * N + km]; }
          }
          sfx += lfx; sfy += lfy; sim.time++;
        }
        fx = sfx / n; fy = sfy / n;
        return sim;
      },
      fields: function () { return { nx: nx, ny: ny, ux: ux, uy: uy, rho: rho, solid: solid }; },
      force: function () { return { fx: fx, fy: fy }; },
      params: function () { return { nu: nu, u: uin, tau: 3 * nu + 0.5, magic: magic, lid: lid }; }
    };
    function collidePair(k, i, j, r, u, v, uu, wp, wm) {
      var a = f[i * N + k], b = f[j * N + k];
      var eu = EX[i] * u + EY[i] * v;
      var ep = W[i] * r * (1 + 4.5 * eu * eu - uu), em = W[i] * r * 3 * eu;   /* symmetric and antisymmetric equilibrium */
      var dp = wp * ((a + b) / 2 - ep), dm = wm * ((a - b) / 2 - em);
      f[i * N + k] = a - dp - dm; f[j * N + k] = b - dp + dm;
    }
    rates(); sim.reset();
    return sim;
  }

  /* obstacle masks. d = size in nodes (diameter, side, plate height or chord), angle in degrees (airfoil) */
  function shape(nx, ny, kind, o) {
    o = o || {};
    var cx = o.cx === undefined ? nx * 0.22 : o.cx, cy = o.cy === undefined ? ny / 2 : o.cy, d = o.d || ny / 8;
    var m = new Uint8Array(nx * ny), a = (o.angle || 0) * Math.PI / 180, ca = Math.cos(a), sa = Math.sin(a);
    for (var y = 0; y < ny; y++) for (var x = 0; x < nx; x++) {
      var dx = x - cx, dy = y - cy, in_ = false;
      if (kind === 'square') in_ = dx > -d / 2 && dx <= d / 2 && dy > -d / 2 && dy <= d / 2;   /* exactly d x d nodes */
      else if (kind === 'plate') in_ = Math.abs(dx) <= Math.max(1, d * 0.06) && Math.abs(dy) <= d / 2;
      else if (kind === 'airfoil') {
        /* NACA 0012 section, chord d, leading edge at cx - d/2, nose-up angle of attack a */
        var px = (dx * ca - dy * sa) / d + 0.5, py = (dx * sa + dy * ca) / d;
        if (px >= 0 && px <= 1) {
          var t = 0.6 * (0.2969 * Math.sqrt(px) - 0.1260 * px - 0.3516 * px * px + 0.2843 * px * px * px - 0.1036 * px * px * px * px);
          in_ = Math.abs(py) <= t;
        }
      } else in_ = dx * dx + dy * dy <= d * d / 4;
      if (in_) m[x + y * nx] = 1;
    }
    return m;
  }

  var api = { create: create, shape: shape, EX: EX, EY: EY, W: W };
  if (typeof module !== 'undefined' && module.exports) module.exports = api;
  else root.CfdLbm = api;
})(typeof window !== 'undefined' ? window : this);

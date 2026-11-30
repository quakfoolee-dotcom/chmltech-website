/* Shedding frequency from a lift history: 16x zero-padded Hann spectrum with log-parabolic peak, plus a sine-fit check. */
function stOf(lift, dt, D, u) {
  const n = lift.length, mean = lift.reduce((a, b) => a + b, 0) / n;
  const x = lift.map((v, i) => (v - mean) * 0.5 * (1 - Math.cos(2 * Math.PI * i / (n - 1))));
  const pw = (f) => { let re = 0, im = 0; for (let i = 0; i < n; i++) { const a = 2 * Math.PI * f * i * dt; re += x[i] * Math.cos(a); im -= x[i] * Math.sin(a); } return re * re + im * im; };
  const f0 = 0.05 * u / D, f1 = 0.5 * u / D, df = 1 / (n * dt) / 16;
  let best = f0, bp = -1; for (let f = f0; f <= f1; f += df) { const p = pw(f); if (p > bp) { bp = p; best = f; } }
  const la = Math.log(pw(best - df)), lb = Math.log(bp), lc = Math.log(pw(best + df));
  const fp = best + df * 0.5 * (la - lc) / (la - 2 * lb + lc);
  /* sine fit: scan frequency near the peak, least squares for amplitude and phase at each */
  let fs_ = fp, err = Infinity;
  for (let f = fp * 0.98; f <= fp * 1.02; f += fp * 0.00005) {
    let ss = 0, cc = 0, sc = 0, ys = 0, yc = 0;
    for (let i = 0; i < n; i++) { const a = 2 * Math.PI * f * i * dt, s = Math.sin(a), c = Math.cos(a), y = lift[i] - mean; ss += s * s; cc += c * c; sc += s * c; ys += y * s; yc += y * c; }
    const det = ss * cc - sc * sc, A = (ys * cc - yc * sc) / det, B = (yc * ss - ys * sc) / det;
    let e = 0; for (let i = 0; i < n; i++) { const a = 2 * Math.PI * f * i * dt, r = lift[i] - mean - A * Math.sin(a) - B * Math.cos(a); e += r * r; }
    if (e < err) { err = e; fs_ = f; }
  }
  return { St: fp * D / u, StSineFit: fs_ * D / u };
}
module.exports = { stOf };

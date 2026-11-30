/* Re-read the saved lift histories and measure the shedding frequency with a 16x zero-padded spectrum
   (Hann window, direct DFT evaluated every 1/16 of a bin, parabolic interpolation on log power) and a
   least-squares sine fit as a cross-check. Updates St in run_*.json.  Usage: node postproc.js */
const fs = require('fs'), path = require('path');
const { stOf } = require('./spectrum.js');
for (const f of fs.readdirSync(__dirname).filter(f => /^run_.*\.json$/.test(f))) {
  const r = JSON.parse(fs.readFileSync(path.join(__dirname, f)));
  if (!r.St) { console.log(f, 'steady, no St'); continue; }
  const L = JSON.parse(fs.readFileSync(path.join(__dirname, `lift_D${r.D}_H${r.HD}_Re${r.Re}.json`)));
  const s = stOf(L.lift, L.dt, r.D, r.u);
  r.StCoarseBins = r.StCoarseBins || r.St; r.St = +s.St.toFixed(4); r.StSineFit = +s.StSineFit.toFixed(4); r.StMethod = '16x zero-padded spectrum, log-parabolic peak';
  fs.writeFileSync(path.join(__dirname, f), JSON.stringify(r)); console.log(f, r.St, r.StSineFit, 'was', r.StCoarseBins);
}

/* Stability check of assets/js/cfd-lbm.js: node stability.js D u Re steps [shape]. Used to set the Re limit of Figure 2 (160) and the grid sizes. */
const L = require('../../../assets/js/cfd-lbm.js');
function test(D, u, Re, steps, shape='cylinder') {
  const nx = 20*D, ny = 8*D, nu = u*D/Re, s = L.create(nx, ny, {nu, u});
  s.setObstacle(L.shape(nx, ny, shape, {cx:5*D, cy:ny/2+0.3, d:D})); s.reset();
  for (let t=0;t<steps;t+=100){ s.step(100); const f=s.fields(); let m=0, bad=false; for (let k=0;k<f.ux.length;k++){const v=Math.hypot(f.ux[k],f.uy[k]); if(!isFinite(v)) {bad=true;break;} if(v>m)m=v;}
    if (bad||m>0.5){ return `D${D} u${u} Re${Re} ${shape}: blew up at t=${s.time} max=${m.toFixed(3)} tau=${(3*nu+.5).toFixed(4)}`; } }
  return `D${D} u${u} Re${Re} ${shape}: ok to ${steps} tau=${(3*nu+.5).toFixed(4)}`;
}
const a=process.argv.slice(2); console.log(test(+a[0],+a[1],+a[2],+a[3],a[4]));

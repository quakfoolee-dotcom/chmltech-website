/* Figure 2 of Vol. 106, Issue 28: the 15 agent CFD attempts, live.
   Data: the JSON in #a28-data, written by content/journal/figure-scripts/agentcfd_figs.py from
   content/journal/proc/models/agentcfd/results.json (summarise.py).
   Views: each of the five tasks, and "Compare all". Every view animates from load:
   - left, the flow of the task, drawn as a speed colour field with moving tracers (a schematic of the case, not the
     agents' solved fields): laminar pipe, lid-driven cavity, backward-facing step, rough pipe, half-pipe jacket;
   - right, each attempt's answer error sliding onto the task's excellent / acceptable / poor bands, and its process
     points filling in item by item; the markers replay every few seconds;
   - compare all: the error of all 15 answers against their bands, one row replaying at a time, beside the mean
     score of each task and every total.
   The figure cycles through the views on its own until the reader picks one; the chosen view stays and keeps
   animating (cycling resumes after a minute without input). Reduced motion: still frames, no cycling.
   Styles: assets/css/acf28.css. */
(function () {
  var root = document.getElementById('a28');
  if (!root) return;
  var D = JSON.parse(document.getElementById('a28-data').textContent);
  // small integer lists arrive as strings (see agentcfd_figs.py): bands "2|5|15", process "222222", answer "333", total "15|15|14"
  D.tasks.forEach(function (t) {
    t.deliverables.forEach(function (d) { d.bands = d.bands.split('|').map(Number); });
    t.process = t.process.map(function (r) { return r.split('').map(Number); });
    t.answer = t.answer.split('').map(Number);
    t.total = t.total.split('|').map(Number);
  });
  var fig = root.closest('figure');
  root.hidden = false;
  if (fig) fig.classList.add('j-fig-live-on');
  var $ = function (id) { return document.getElementById(id); };
  var NS = 'http://www.w3.org/2000/svg';
  var ORDER = [0, 1, 2, 3, 4, 'all'];
  var reduce = window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  var state = { view: 0 }, pinned = !!reduce, idleT = null, lastSwitch = performance.now(), visible = true, raf = null;
  var cycleStart = performance.now(), CYCLE = 9000;
  var cv = $('a28-flow'), ctx = cv.getContext('2d'), W = cv.width, H = cv.height;
  var COL = D.colors, ZONE = D.zones, NAVY = '#0B2A5A', INK = '#4A5568';

  // ---- flows: velocity u(x, y) in canvas pixels per second, and the fluid region --------------------------------
  var BLUES = [[247, 251, 255], [198, 219, 239], [107, 174, 214], [33, 113, 181], [8, 48, 107]];
  function cmap(t) {
    t = Math.max(0, Math.min(1, t)) * (BLUES.length - 1);
    var i = Math.min(BLUES.length - 2, Math.floor(t)), f = t - i;
    return [0, 1, 2].map(function (k) { return Math.round(BLUES[i][k] + f * (BLUES[i + 1][k] - BLUES[i][k])); });
  }
  var FL = {};
  // laminar pipe: side view, parabolic profile, centreline twice the mean
  FL.pipe = { x0: 30, x1: 530, y0: 70, y1: 230, umax: 120,
    inside: function (x, y) { return x >= this.x0 && x <= this.x1 && y >= this.y0 && y <= this.y1; },
    vel: function (x, y) { var e = (2 * (y - this.y0) / (this.y1 - this.y0)) - 1; return [this.umax * (1 - e * e), 0]; },
    cap: 'Laminar oil in a 1½ in. pipe, side view: the speed profile is a parabola, fastest on the centreline (twice the mean).' };
  // rough pipe: flatter turbulent profile, jagged walls, small jitter
  FL.rough = { x0: 30, x1: 530, y0: 70, y1: 230, umax: 130, jitter: 22,
    inside: FL.pipe.inside,
    vel: function (x, y) { var e = Math.abs((2 * (y - this.y0) / (this.y1 - this.y0)) - 1); return [this.umax * Math.pow(Math.max(0, 1 - e), 1 / 7), 0]; },
    cap: 'Turbulent liquid in a commercial steel pipe: a flat profile with steep gradients at the rough walls. Wall roughness sets the friction.' };
  // lid-driven cavity: stream function psi = A x^2 (1-x)^2 y^2 (1-y), lid at the top moving right
  FL.cavity = { x0: 150, x1: 410, y0: 20, y1: 280, A: -2600,
    inside: function (x, y) { return x > this.x0 + 1 && x < this.x1 - 1 && y > this.y0 + 1 && y < this.y1 - 1; },
    vel: function (x, y) {
      var L = this.x1 - this.x0, X = (x - this.x0) / L, Y = (this.y1 - y) / L, a = this.A;
      var dpsidy = a * X * X * (1 - X) * (1 - X) * (2 * Y - 3 * Y * Y);
      var dpsidx = a * 2 * X * (1 - X) * (1 - 2 * X) * Y * Y * (1 - Y);
      return [-dpsidy * L / 60, -dpsidx * L / 60];
    },
    cap: 'Square cavity at Re 1,000, the top wall sliding to the right: one main vortex, with the strongest reverse flow low on the vertical centreline.' };
  // backward-facing step: main stream plus a recirculating bubble behind the step
  FL.step = { x0: 20, x1: 540, ytop: 40, ystep: 175, ybot: 250, xs: 110, H: 75, xr: 110 + 6.26 * 0.62 * 75, umax: 150,
    inside: function (x, y) { if (y < this.ytop || y > this.ybot || x < this.x0 || x > this.x1) return false; return !(x < this.xs && y > this.ystep); },
    vel: function (x, y) {
      var hb = this.ybot - this.ytop;
      if (x < this.xs) { var e = (2 * (y - this.ytop) / (this.ystep - this.ytop)) - 1; return [this.umax * Math.pow(Math.max(0, 1 - Math.abs(e)), 1 / 7), 0]; }
      var cx = (this.xs + this.xr) / 2, cy = this.ystep + 0.55 * (this.ybot - this.ystep), ax = (this.xr - this.xs) / 2, ay = (this.ybot - this.ystep) * 0.55;
      var dx = (x - cx) / ax, dy = (y - cy) / ay, r = dx * dx + dy * dy;
      var main = this.umax * Math.pow(Math.max(0, 1 - Math.abs((2 * (y - this.ytop) / hb) - 1)), 1 / 7);
      if (r < 1) { var om = 0.55 * (1.15 - 0.6 * r); return [om * -ax * dy, om * ay * dx]; }
      var blend = Math.min(1, (r - 1) * 2);
      return [main * (0.25 + 0.75 * blend), 0];
    },
    cap: 'Air over a backward-facing step: the flow separates at the step, a bubble of reverse flow forms behind it, and the stream reattaches downstream, measured at 6.26 step heights (distances along the flow are compressed here).' };
  // half-pipe jacket: side view along the channel (heated vessel wall below) and a cross-section inset
  FL.halfpipe = { x0: 20, x1: 330, y0: 80, y1: 220, umax: 130, cx: 445, cyy: 210, R: 95,
    inside: function (x, y) {
      if (x >= this.x0 && x <= this.x1 && y >= this.y0 && y <= this.y1) return true;
      var dx = x - this.cx, dy = this.cyy - y; return dy > 2 && dx * dx + dy * dy < (this.R - 2) * (this.R - 2);
    },
    vel: function (x, y) {
      if (x <= this.x1 + 1) { var e = Math.abs((2 * (y - this.y0) / (this.y1 - this.y0)) - 1); return [this.umax * Math.pow(Math.max(0, 1 - e), 1 / 7), 0]; }
      // two counter-rotating Dean cells in the cross-section (secondary flow of the curved coil, as a1 modelled it)
      var dx = (x - this.cx) / this.R, dy = (this.cyy - y) / this.R, sgn = dx < 0 ? -1 : 1;
      var qx = (Math.abs(dx) - 0.45), qy = dy - 0.42, r2 = (qx * qx + qy * qy) / 0.16;
      var s = 40 * Math.exp(-r2) ;
      return [sgn * -qy * s * 2.2, -sgn * qx * s * 2.2];
    },
    cap: 'Half-pipe coil on the vessel wall. Left, along the channel, with the cooled vessel wall (orange) below; right, the cross-section, with the secondary flow a curved coil adds (a1 solved the curved channel; a2 and a3 a straight one).' };

  // half-pipe cross-section: the colour shows the axial speed (fast core, slow corners); the tracers show the secondary flow
  FL.halfpipe.shade = function (x, y) {
    if (x <= this.x1 + 1) return null;
    var dx = x - this.cx, dy = this.cyy - y, r = Math.sqrt(dx * dx + dy * dy), d = Math.min(this.R - r, dy) / (this.R * 0.45);
    return this.umax * Math.pow(Math.max(0, Math.min(1, d)), 1 / 7);
  };
  var bg = {};
  function background(name) {
    if (bg[name]) return bg[name];
    var f = FL[name], off = document.createElement('canvas'); off.width = W; off.height = H;
    var o = off.getContext('2d'), im = o.createImageData(W, H), umax = f.umax || 120;
    for (var y = 0; y < H; y++) for (var x = 0; x < W; x++) {
      var p = 4 * (y * W + x);
      if (!f.inside(x, y)) { im.data[p + 3] = 0; continue; }
      var v = f.vel(x, y), sh = f.shade ? f.shade(x, y) : null, s = sh !== null ? sh : Math.sqrt(v[0] * v[0] + v[1] * v[1]);
      var c = cmap(0.08 + 0.75 * Math.min(1, s / (name === 'cavity' ? 70 : umax)));
      im.data[p] = c[0]; im.data[p + 1] = c[1]; im.data[p + 2] = c[2]; im.data[p + 3] = 255;
    }
    o.putImageData(im, 0, 0);
    bg[name] = off; return off;
  }

  var P = [];
  function spawn(f, anywhere) {
    for (var k = 0; k < 60; k++) {
      var x = anywhere ? Math.random() * W : (f.x0 || 0) + Math.random() * 6, y = Math.random() * H;
      if (f.inside(x, y)) return { x: x, y: y, px: x, py: y, age: Math.random() * 4 };
    }
    return { x: W / 2, y: H / 2, px: W / 2, py: H / 2, age: 0 };
  }
  var curFlow = null;
  function resetTracers(name) {
    curFlow = name; P = [];
    var f = FL[name];
    for (var n = 0; n < (name === 'cavity' ? 260 : 220); n++) P.push(spawn(f, true));
  }
  function stepTracers(dt) {
    var f = FL[curFlow];
    P.forEach(function (q, i) {
      q.px = q.x; q.py = q.y;
      var v = f.vel(q.x, q.y);
      var jx = f.jitter ? (Math.random() - 0.5) * f.jitter * dt * 4 : 0, jy = f.jitter ? (Math.random() - 0.5) * f.jitter * dt * 4 : 0;
      q.x += v[0] * dt + jx; q.y += v[1] * dt + jy; q.age += dt;
      var reset = !f.inside(q.x, q.y) || q.age > 14;
      if (curFlow === 'cavity' && reset) { var r = spawn(f, true); P[i] = r; return; }
      if (curFlow === 'halfpipe' && q.px > f.x1 + 2 && reset) { var r2 = spawn(f, true); P[i] = r2; return; }
      if (reset) { var r3 = spawn(f, false); if (Math.random() < 0.2) r3 = spawn(f, true); P[i] = r3; }
    });
  }

  function walls(name) {
    var f = FL[name];
    ctx.strokeStyle = '#2D3748'; ctx.lineWidth = 3; ctx.fillStyle = '#C9D3E0';
    if (name === 'pipe' || name === 'rough') {
      ctx.fillRect(f.x0, f.y0 - 12, f.x1 - f.x0, 12); ctx.fillRect(f.x0, f.y1, f.x1 - f.x0, 12);
      if (name === 'rough') {
        ctx.fillStyle = '#8A94A6';
        for (var x = f.x0; x < f.x1; x += 9) {
          ctx.beginPath(); ctx.moveTo(x, f.y0); ctx.lineTo(x + 4.5, f.y0 + 5); ctx.lineTo(x + 9, f.y0); ctx.fill();
          ctx.beginPath(); ctx.moveTo(x, f.y1); ctx.lineTo(x + 4.5, f.y1 - 5); ctx.lineTo(x + 9, f.y1); ctx.fill();
        }
      }
      label('Pipe wall', f.x0 + 4, f.y0 - 18, 'left');
    } else if (name === 'cavity') {
      ctx.strokeRect(f.x0, f.y0, f.x1 - f.x0, f.y1 - f.y0);
      ctx.strokeStyle = '#E07A3A'; ctx.lineWidth = 5; ctx.beginPath(); ctx.moveTo(f.x0, f.y0); ctx.lineTo(f.x1, f.y0); ctx.stroke();
      arrowR(f.x1 + 10, f.y0, 36, '#E07A3A'); label('Lid moves', f.x1 + 12, f.y0 + 18, 'left');
      ctx.setLineDash([4, 4]); ctx.strokeStyle = '#0B2A5A'; ctx.lineWidth = 1;
      var xc = (f.x0 + f.x1) / 2; ctx.beginPath(); ctx.moveTo(xc, f.y0); ctx.lineTo(xc, f.y1); ctx.stroke(); ctx.setLineDash([]);
      label(narrow() ? 'Centreline' : 'Vertical centreline', xc + 6, f.y1 - 8, 'left');
    } else if (name === 'step') {
      ctx.fillRect(f.x0, f.ytop - 10, f.x1 - f.x0, 10);
      ctx.fillRect(f.x0, f.ystep, f.xs - f.x0, f.ybot - f.ystep + 10); ctx.fillRect(f.xs, f.ybot, f.x1 - f.xs, 10);
      ctx.strokeStyle = '#E07A3A'; ctx.lineWidth = 2; ctx.beginPath(); ctx.moveTo(f.xr, f.ybot + 2); ctx.lineTo(f.xr, f.ybot - 22); ctx.stroke();
      label('Reattachment', narrow() ? f.xr - 6 : f.xr + 6, f.ybot - 26, narrow() ? 'right' : 'left', '#B4561F'); label('Step, height H', f.x0 + 4, f.ystep + 18, 'left');
    } else if (name === 'halfpipe') {
      ctx.fillRect(f.x0, f.y0 - 10, f.x1 - f.x0, 10);
      ctx.fillStyle = '#E07A3A'; ctx.fillRect(f.x0, f.y1, f.x1 - f.x0, 8);
      label(narrow() ? 'Vessel wall' : 'Vessel wall (cooled side of the batch)', f.x0 + 4, f.y1 + 8 + fsize(), 'left', '#B4561F'); label('Along the channel', f.x0 + 4, f.y0 - 16, 'left');
      ctx.strokeStyle = '#2D3748'; ctx.lineWidth = 3; ctx.beginPath(); ctx.arc(f.cx, f.cyy, f.R, Math.PI, 2 * Math.PI); ctx.stroke();
      ctx.strokeStyle = '#E07A3A'; ctx.lineWidth = 5; ctx.beginPath(); ctx.moveTo(f.cx - f.R, f.cyy + 2); ctx.lineTo(f.cx + f.R, f.cyy + 2); ctx.stroke();
      label('Cross-section', f.cx, f.cyy - f.R - 10, 'center');
    }
  }
  // canvas text is drawn in canvas pixels; scale it so it shows at about 11 px or more however narrow the figure is
  function fsize() { var cw = cv.clientWidth || W; return Math.max(12, Math.round(11 * W / cw)); }
  function narrow() { return (cv.clientWidth || W) < 500; }
  function label(t, x, y, al, c) { ctx.fillStyle = c || NAVY; ctx.font = fsize() + 'px Inter, system-ui, sans-serif'; ctx.textAlign = al || 'left'; ctx.fillText(t, x, y); }
  function arrowR(x, y, len, c) {
    ctx.strokeStyle = c; ctx.fillStyle = c; ctx.lineWidth = 2;
    ctx.beginPath(); ctx.moveTo(x, y); ctx.lineTo(x + len - 8, y); ctx.stroke();          // the line ends at the base of the head
    ctx.beginPath(); ctx.moveTo(x + len, y); ctx.lineTo(x + len - 8, y - 5); ctx.lineTo(x + len - 8, y + 5); ctx.closePath(); ctx.fill();
  }

  function drawFlow() {
    ctx.clearRect(0, 0, W, H);
    ctx.drawImage(background(curFlow), 0, 0);
    ctx.lineCap = 'round';
    P.forEach(function (q) {
      var dx = q.x - q.px, dy = q.y - q.py, n = Math.sqrt(dx * dx + dy * dy) || 1, L = Math.min(9, 2 + n * 2.2);
      var inset = curFlow === 'halfpipe' && q.x > FL.halfpipe.x1 + 2;
      ctx.strokeStyle = inset ? 'rgba(11,42,90,0.85)' : 'rgba(255,255,255,0.9)'; ctx.lineWidth = inset ? 1.8 : 1.6;
      ctx.beginPath(); ctx.moveTo(q.x - dx / n * L, q.y - dy / n * L); ctx.lineTo(q.x, q.y); ctx.stroke();
    });
    walls(curFlow);
  }

  // compare-all canvas: every deliverable's error against its bands
  var ROWS = [];
  var NSHORT = { pipe: 'Laminar pipe', cavity: 'Cavity', step: 'Step', rough: 'Rough pipe', halfpipe: 'Half-pipe' };
  var SHORTL = { dp_kPa_per_100m: '\u0394p', umax_over_umean: 'u ratio', umin_over_ulid: 'u min', y_at_umin: 'y', xr_over_H: 'x_r/H', h_W_per_m2K: 'h', dp_Pa_per_m: '\u0394p' };
  D.tasks.forEach(function (t) { t.deliverables.forEach(function (d) { ROWS.push({ t: t, d: d }); }); });
  function drawCompare(prog) {
    ctx.clearRect(0, 0, W, H);
    var nar = narrow(), x0 = nar ? 118 : 150, x1 = W - 14, top = 18, rh = (H - 46) / ROWS.length, xmax = 3.6;
    var X = function (v) { return x0 + (x1 - x0) * Math.min(v, xmax) / xmax; };
    ROWS.forEach(function (r, i) {
      var y = top + i * rh, b = r.d.bands, lim = [0, 1, b[1] / b[0], b[2] / b[0], xmax], z = ['excellent', 'acceptable', 'poor', null];
      for (var k = 0; k < 3; k++) { ctx.fillStyle = ZONE[z[k]]; ctx.fillRect(X(lim[k]), y + 2, X(Math.min(lim[k + 1], xmax)) - X(lim[k]), rh - 4); }
      label(r.t.name.split(' ')[0] + ' ' + (nar ? SHORTL[r.d.key] : r.d.label), x0 - 6, y + rh / 2 + fsize() * 0.35, 'right');
      r.d.err.forEach(function (e, j) {
        // one row at a time slides in again, so the view never stands still: row i replays in its slot of the cycle
        var slot = (prog * ROWS.length - i), k = (slot >= 0 && slot < 1) ? ease(Math.min(1, Math.max(0, slot * 1.4 - j * 0.12))) : 1;
        var v = Math.abs(e) / b[0] * k;
        ctx.fillStyle = COL[D.attempts[j]]; ctx.beginPath(); ctx.arc(X(v), y + rh / 2 + (j - 1) * rh * 0.22, 4.5, 0, 2 * Math.PI); ctx.fill();
        ctx.strokeStyle = '#fff'; ctx.lineWidth = 1; ctx.stroke();
      });
    });
    ctx.strokeStyle = '#9AA8BA'; ctx.lineWidth = 1; ctx.beginPath(); ctx.moveTo(x0, H - 26); ctx.lineTo(x1, H - 26); ctx.stroke();
    for (var g = 0; g <= 3; g++) label(String(g), X(g), H - 6, 'center');
  }
  function ease(t) { return 1 - Math.pow(1 - t, 3); }

  // ---- right panel ---------------------------------------------------------------------------------------------
  function el(name, attrs, parent, text) {
    var e = document.createElementNS(NS, name);
    for (var k in attrs) e.setAttribute(k, attrs[k]);
    if (text !== undefined) e.textContent = text;
    if (parent) parent.appendChild(e);
    return e;
  }
  function fmt(v) { var x = +v.toPrecision(5); return Math.abs(x) >= 1000 ? x.toLocaleString('en-CA', { maximumFractionDigits: 0 }) : String(x).replace('-', '\u2212'); }
  var markers = [], cells = [];
  function panel() {
    var es = $('a28-err'), ps = $('a28-proc');
    while (es.firstChild) es.removeChild(es.firstChild);
    while (ps.firstChild) ps.removeChild(ps.firstChild);
    markers = []; cells = [];
    if (state.view === 'all') {
      $('a28-h').textContent = 'Mean score of each task (out of 15)'; $('a28-h2').textContent = 'Score of every attempt';
      D.tasks.forEach(function (t, i) {
        var y = 8 + i * 27;
        el('text', { x: 0, y: y + 13, 'class': 'a28-l' }, es, narrow() ? t.name.split(' ')[0] + ' ' + NSHORT[t.flow] : t.name);
        var bw = narrow() ? 150 : 170;
        el('rect', { x: 150, y: y + 2, width: bw, height: 15, fill: '#EDF2F7', rx: 2 }, es);
        var bar = el('rect', { x: 150, y: y + 2, width: 0, height: 15, fill: '#0B6FA4', rx: 2 }, es);
        el('text', { x: 358, y: y + 14, 'class': 'a28-v', 'text-anchor': 'end' }, es, t.mean.toFixed(2));
        markers.push({ type: 'bar', node: bar, w: bw * t.mean / 15, delay: i * 0.08 });
      });
      es.setAttribute('viewBox', '0 0 360 145');
      var k = 0;
      D.tasks.forEach(function (t, i) {
        t.total.forEach(function (tot, j) {
          var x = 6 + (k % 15) * 23, c = el('rect', { x: x, y: 18, width: 19, height: 19, rx: 3, fill: '#EDF2F7' }, ps);
          el('text', { x: x + 9.5, y: 31, 'class': 'a28-s', 'text-anchor': 'middle' }, ps, String(tot));
          cells.push({ node: c, fill: tot === 15 ? '#DCEFCB' : '#FAD9B8', delay: k * 0.05 }); k++;
        });
      });
      el('text', { x: 6, y: 11, 'class': 'a28-s' }, ps, 'Totals of all 15 attempts, T1 a1 to T5 a3');
      el('text', { x: 6, y: 58, 'class': 'a28-l' }, ps, '12 of 15 full marks · 3 process deductions');
      el('text', { x: 6, y: 76, 'class': 'a28-l' }, ps, 'No dangerous errors · mean 14.73 of 15');
      ps.setAttribute('viewBox', '0 0 360 86');
      $('a28-note').textContent = 'Every answer but one landed in its excellent band. The answers rest on an exact solution (T1), benchmarks the agents knew (all of T2, two of three in T3), a correlation (T4) and, only in T5, the agents’ own CFD with no target in mind.';
      $('a28-cap').textContent = 'Error of all 15 reported answers, as a multiple of each task’s excellent band (green), with the acceptable (amber) and poor (red) bands.';
      return;
    }
    var t = D.tasks[state.view];
    $('a28-h').textContent = 'Answer error against the bands'; $('a28-h2').textContent = 'Process points (0\u20132 per item)';
    var y = 4;
    t.deliverables.forEach(function (d) {
      var b = d.bands, xmax = b[2] * 1.15, x0 = 8, x1 = 352, X = function (v) { return x0 + (x1 - x0) * Math.min(v, xmax) / xmax; };
      el('text', { x: x0, y: y + 11, 'class': 'a28-l' }, es, d.label + ' · reference ' + fmt(d.ref));
      var zs = [[0, b[0], 'excellent'], [b[0], b[1], 'acceptable'], [b[1], b[2], 'poor']];
      zs.forEach(function (z) { el('rect', { x: X(z[0]), y: y + 16, width: X(z[1]) - X(z[0]), height: 34, fill: ZONE[z[2]] }, es); });
      [0, b[0], b[1], b[2]].forEach(function (v) { el('text', { x: X(v), y: y + 61, 'class': 'a28-s', 'text-anchor': 'middle' }, es, v + '%'); });
      d.err.forEach(function (e, j) {
        var cy = y + 22 + j * 11, c = el('circle', { cx: X(0), cy: cy, r: 4.6, fill: COL[D.attempts[j]], stroke: '#fff', 'stroke-width': 1 }, es);
        markers.push({ type: 'dot', node: c, x0: X(0), x1: X(Math.abs(e)), delay: j * 0.15 });
      });
      var vals = d.values.map(function (v, j) { return D.attempts[j] + ' ' + fmt(v); }).join(' · ');
      el('text', { x: x0, y: y + 75, 'class': 'a28-v' }, es, vals);
      y += 84;
    });
    es.setAttribute('viewBox', '0 0 360 ' + y);
    var names = ['Ans', '1', '2', '3', '4', '5', '6'];
    names.forEach(function (n, k) { el('text', { x: 52 + k * 36 + 15, y: 11, 'class': 'a28-s', 'text-anchor': 'middle' }, ps, n); });
    el('text', { x: 52 + 7 * 36 + 18, y: 11, 'class': 'a28-s', 'text-anchor': 'middle' }, ps, 'Total');
    t.process.forEach(function (row, j) {
      var yy = 18 + j * 30;
      el('text', { x: 4, y: yy + 16, 'class': 'a28-l' }, ps, D.attempts[j]);
      el('circle', { cx: 36, cy: yy + 12, r: 5, fill: COL[D.attempts[j]] }, ps);
      [t.answer[j]].concat(row).forEach(function (v, k) {
        var full = k === 0 ? 3 : 2, x = 52 + k * 36;
        var c = el('rect', { x: x, y: yy, width: 30, height: 24, rx: 3, fill: '#EDF2F7' }, ps);
        el('text', { x: x + 15, y: yy + 16, 'class': 'a28-v', 'text-anchor': 'middle' }, ps, String(v));
        cells.push({ node: c, fill: v === full ? '#DCEFCB' : '#FAD9B8', delay: 0.25 + j * 0.25 + k * 0.08 });
      });
      el('text', { x: 52 + 7 * 36 + 18, y: yy + 16, 'class': 'a28-v', 'text-anchor': 'middle' }, ps, String(t.total[j]));
    });
    ps.setAttribute('viewBox', '0 0 360 108');
    $('a28-note').textContent = t.note;
    $('a28-cap').textContent = FL[t.flow].cap;
  }
  function animatePanel(prog) {
    markers.forEach(function (m) {
      var p = ease(Math.min(1, Math.max(0, (prog - m.delay) / 0.45)));
      if (m.type === 'dot') m.node.setAttribute('cx', (m.x0 + (m.x1 - m.x0) * p).toFixed(1));
      else m.node.setAttribute('width', (m.w * p).toFixed(1));
    });
    cells.forEach(function (c) { c.node.setAttribute('fill', prog >= c.delay ? c.fill : '#EDF2F7'); });
  }

  function setView(v) {
    state.view = v; cycleStart = performance.now();
    Array.prototype.forEach.call(root.querySelectorAll('.a28-tab'), function (b) {
      var bv = b.getAttribute('data-v'); b.setAttribute('aria-pressed', String(bv) === String(v) ? 'true' : 'false');
    });
    if (v !== 'all') resetTracers(D.tasks[v].flow);
    panel(); frame(reduce ? 1 : 0);
  }
  function frame(prog) {
    if (state.view === 'all') drawCompare(prog); else drawFlow();
    animatePanel(prog * 3);
  }
  function pin() {
    pinned = true; clearTimeout(idleT);
    if (!reduce) idleT = setTimeout(function () { pinned = false; lastSwitch = performance.now(); }, 60000);
  }
  Array.prototype.forEach.call(root.querySelectorAll('.a28-tab'), function (b) {
    b.addEventListener('click', function () { pin(); var v = b.getAttribute('data-v'); setView(v === 'all' ? 'all' : +v); });
  });

  var last = performance.now();
  function loop(now) {
    raf = null;
    if (!visible) return;
    var dt = Math.min(50, now - last) / 1000; last = now;
    if (!pinned && now - lastSwitch > CYCLE) { lastSwitch = now; setView(ORDER[(ORDER.indexOf(state.view) + 1) % ORDER.length]); }
    if (now - cycleStart > CYCLE) cycleStart = now;          // the markers replay: the chosen view keeps animating
    var prog = (now - cycleStart) / CYCLE;
    if (state.view !== 'all') stepTracers(dt);
    frame(prog);
    raf = requestAnimationFrame(loop);
  }
  function start() { if (!raf && visible && !reduce) { last = performance.now(); raf = requestAnimationFrame(loop); } }
  if ('IntersectionObserver' in window) {
    new IntersectionObserver(function (es) { visible = es[0].isIntersecting && !document.hidden; start(); }, { threshold: 0.05 }).observe(root);
  }
  document.addEventListener('visibilitychange', function () { visible = !document.hidden; start(); });
  setView(0);
  if (!reduce) for (var n = 0; n < 30; n++) stepTracers(0.03);
  start();
})();

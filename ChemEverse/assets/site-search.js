// Adds results from all of ChemEverse below the results of a course that searches only its own lessons (GAI, DEI).
(() => {
  const q = document.getElementById('q'), list = document.getElementById('results'), dialog = document.getElementById('search');
  if (!q || !list || !dialog) return;
  const me = document.currentScript, root = me.dataset.root || '../', own = new RegExp(`(?:lessons/${me.dataset.course}-\\d\\d|tracks/${me.dataset.course})\\.html$`);
  const cache = new Map();
  const load = (name) => {
    if (!cache.has(name)) cache.set(name, fetch(root + name).then((r) => { if (!r.ok) throw Error(name); return r.json(); }).catch(() => { cache.delete(name); return []; }));
    return cache.get(name);
  };
  // "My learning" opens the same window for saved lessons. It stays as it is.
  const personal = () => /my learning|bookmarks|saved/i.test(q.placeholder + ' ' + (dialog.getAttribute('aria-label') || ''));
  const row = (...parts) => { const li = document.createElement('li'); li.className = 'site-result'; li.append(...parts); return li; };
  let timer = 0;
  async function run(full = false) {
    const term = q.value.trim().toLowerCase(), words = term.split(/\s+/).filter(Boolean);
    if (!words.length || personal()) return;
    const summary = await load('search-summary.json');
    let docs = summary;
    if (full || !docs.some((d) => words.every((w) => d.title.toLowerCase().includes(w)))) { full = true; docs = (await Promise.all([load('search-index.json'), load('icv/search.json')])).flat(); }
    if (term !== q.value.trim().toLowerCase() || personal()) return;
    const seen = new Set(), hits = [];
    for (const d of docs) {
      if (own.test(d.url) || seen.has(d.url)) continue;
      const text = d.text.toLowerCase(), title = d.title.toLowerCase();
      if (!words.every((w) => text.includes(w) || title.includes(w))) continue;
      seen.add(d.url);
      let score = title.includes(term) ? 100 : 0;
      for (const w of words) score += (title.includes(w) ? 10 : 0) + text.split(w).length - 1;
      const at = Math.max(0, text.indexOf(words[0]) - 60);
      hits.push({ d, score, part: d.text.slice(at, at + 130) });
    }
    hits.sort((a, b) => b.score - a.score);
    list.querySelectorAll('.site-result').forEach((li) => li.remove());
    if (hits.length && !list.querySelector('a')) list.replaceChildren();
    if (hits.length) { const head = document.createElement('small'); head.textContent = 'More in ChemEverse'; const li = row(head); li.style.padding = '12px 16px 4px'; list.append(li); }
    for (const { d, part } of hits.slice(0, 6)) {
      const a = document.createElement('a'), b = document.createElement('b'), s = document.createElement('small');
      a.href = root + d.url; b.textContent = d.title; s.textContent = `…${part}…`; s.style.display = 'block';
      a.append(b, s); list.append(row(a));
    }
    if (!full) { const more = document.createElement('button'); more.type = 'button'; more.className = 'ghost'; more.textContent = 'Search full lesson text'; more.onclick = () => run(true); const li = row(more); li.style.padding = '8px 16px'; list.append(li); }
  }
  q.addEventListener('input', () => { clearTimeout(timer); timer = setTimeout(run, 200); });
})();

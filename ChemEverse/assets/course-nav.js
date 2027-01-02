// The course scripts own TPH and NAN theme switching.
(() => {
  const html = document.documentElement;
  const button = document.getElementById('theme');
  if (['lab','cap'].includes(document.body.dataset.ce)) {
    button.addEventListener('click', () => {
      html.dataset.theme = html.dataset.theme === 'dark' ? 'light' : 'dark';
      try { localStorage.setItem('chemeverse:theme', html.dataset.theme); } catch {}
    });
  }
  const header = document.getElementById('ce-top');
  const nanSearch = document.getElementById('search-open');
  nanSearch?.addEventListener('click', () => document.getElementById('ce-search').close(), {capture:true});
  new ResizeObserver(() => html.style.setProperty('--ce-height', header.offsetHeight + 'px')).observe(header);
{
      const root = document.body.dataset.ceRoot || './';
      const dlg = document.getElementById('ce-search');
      const q = document.getElementById('q');
      const list = document.getElementById('results');
      let timer = 0;
      const cache = new Map();
      const esc = (s) => s.replace(/[&<>"']/g, (c) => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c]));
      function load(name) {
        if (!cache.has(name)) cache.set(name, fetch(root + name).then(r => {
          if (!r.ok) throw Error();
          return r.json();
        }).catch(() => {cache.delete(name);return [];}));
        return cache.get(name);
      }
      async function run(full = false) {
        const term = q.value.trim().toLowerCase();
        if (!term) { list.innerHTML = ''; return; }
        const words = term.split(/\s+/).filter(Boolean);
        const labs = 'assets/lab34-search.json';
        const summary = (await Promise.all(['search-summary.json', labs].map(load))).flat().filter((d, i, all) => all.findIndex(x => x.url === d.url) === i);
        let docs = summary;
        if (full || !docs.some(d => words.every(w => d.title.toLowerCase().includes(w)))) {
          const sources = ['search-index.json', labs, 'assets/ads8/search.json',
            'assets/ihd531/search.json', 'assets/cap15/search.json', 'assets/tph8/search.json'];
          docs = (await Promise.all(sources.map(load))).flat().filter((d, i, all) => all.findIndex(x => x.url === d.url) === i);
        }
        if (term !== q.value.trim().toLowerCase()) return;
        const hits = docs.map((d) => {
          const t = d.text.toLowerCase(), ti = d.title.toLowerCase();
          let score = ti.includes(term) ? 100 : 0;
          for (const w of words) {
            if (!t.includes(w) && !ti.includes(w)) return null;
            score += (ti.includes(w) ? 10 : 0) + t.split(w).length - 1;
          }
          const at = Math.max(0, t.indexOf(words[0]) - 60);
          return { d, score, ex: d.text.slice(at, at + 160) };
        }).filter(Boolean).sort((a, b) => b.score - a.score).slice(0, 8);
        const re = new RegExp('(' + words.map((w) => w.replace(/[.*+?^${}()|[\]\\]/g, '\\$&')).join('|') + ')', 'gi');
        list.innerHTML = hits.length ? hits.map(({ d, ex }) =>
          `<li><a href="${esc(root + d.url)}"><b>${esc(d.title)}</b><span>…${esc(ex).replace(re, '<mark>$1</mark>')}…</span></a></li>`).join('')
          : '<li class="muted" style="padding:12px">No matches. Try a shorter term or another spelling.</li>';
        if (!docs.length) list.textContent = 'Search unavailable. Check the connection and try again.';
        if (docs === summary) {
          const more = document.createElement('button');
          more.type = 'button';
          more.textContent = 'Search full lesson text';
          more.onclick = () => run(true);
          const row = document.createElement('li');
          row.append(more);
          list.append(row);
        }
      }
      document.getElementById('open-search').addEventListener('click', () => { dlg.showModal(); q.focus(); });
      addEventListener('keydown', (e) => {
        if (document.querySelector('dialog[open]:not(#ce-search)')) return;
        if ((e.ctrlKey || e.metaKey) && e.key.toLowerCase() === 'k') { e.preventDefault(); dlg.open ? dlg.close() : (dlg.showModal(), q.focus()); }
      });
      q.addEventListener('keydown', e => {
        if (e.key === 'Escape') { e.preventDefault(); dlg.close(); }
        if (e.key === 'Enter') { e.preventDefault(); clearTimeout(timer); run(); }
      });
      q.addEventListener('input', () => { clearTimeout(timer); timer = window.setTimeout(run, 150); });
      document.getElementById('search-form').addEventListener('submit', (e) => { if (e.submitter?.getAttribute('value') !== 'close') { e.preventDefault(); run(); } });
    }
})();

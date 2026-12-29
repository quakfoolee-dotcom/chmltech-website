// Runs a lesson's Python in the reader's own browser, off the page's main thread.
// Pyodide itself is served from this folder. Add-on packages (numpy, scipy …) come from Pyodide's public
// package server, and the two pure-Python ones it does not carry come from PyPI: fixed files, checked against their SHA-256.
// scripts/pyodide.mjs copies this file next to the Pyodide files.
import { loadPyodide, version } from './pyodide.mjs';

const CDN = `https://cdn.jsdelivr.net/pyodide/v${version}/full/`;
const PYPI = {
  iapws: { needs: ['numpy', 'scipy'], wheels: [
    ['https://files.pythonhosted.org/packages/cb/01/256404a8f1fec81606c7127fa99b5a45f88da3c5ecce7a07f38b46e54984/iapws-1.5.5-py3-none-any.whl', '97810dca5155cce1e2ec964dd254fc9e4858fbb1c9967da6c4f817adaf3a818e']] },
  openpyxl: { needs: [], wheels: [
    ['https://files.pythonhosted.org/packages/c1/8b/5fe2cc11fee489817272089c4203e679c63b570a5aaeb18d852ae3cbba6a/et_xmlfile-2.0.0-py3-none-any.whl', '7a91720bc756843502c3b7504c77b8fe44217c85c537d85037f0f536151b2caa'],
    ['https://files.pythonhosted.org/packages/c0/da/977ded879c29cbd04de313843e76868e6e13408a94ed6b987245dc7c8506/openpyxl-3.1.5-py2.py3-none-any.whl', '5282c12b107bffeef825f4617dc029afaf41d0ea60823bbb665ef3079dc79de2']] },
};
const LIMIT = 200000; // characters of output before a run is stopped
let runId = 0;        // sent back with every message, so that the page can drop late ones
const post = (type, data = {}) => self.postMessage({ type, id: runId, ...data });
self.close = () => { throw new Error('close() is not available here'); };

let py, tools;
const have = new Set(); // PyPI packages already added
let buf = '', last = 0, count = 0, flooded = false;
const flush = () => { if (buf) { post('out', { text: buf }); buf = ''; } last = performance.now(); };
const writer = () => {
  const dec = new TextDecoder();
  return (bytes) => {
    if (flooded) return bytes.length;
    const s = dec.decode(bytes, { stream: true }).slice(0, LIMIT - count);
    buf += s; count += s.length;
    if (count >= LIMIT) { flooded = true; flush(); post('flood'); } else if (performance.now() - last > 60) flush();
    return bytes.length;
  };
};

// Loading: loadPyodide() waits for ever if its large file does not arrive, so every download is watched here.
async function load() {
  const real = self.fetch;
  let fail;
  const broken = new Promise((_, no) => { fail = no; });
  self.fetch = async (...a) => {
    try {
      const r = await real(...a);
      if (!r.ok) throw new Error(`${r.url} ${r.status}`);
      return new Response(await r.arrayBuffer(), { headers: { 'content-type': /\.wasm$/.test(r.url) ? 'application/wasm' : r.headers.get('content-type') ?? '' } });
    } catch (e) { fail(e); throw e; }
  };
  // An older browser may refuse to compile the file, which Pyodide only writes to the console. Its small feature tests may fail.
  const wasm = {};
  for (const k of ['compile', 'compileStreaming', 'instantiate', 'instantiateStreaming']) {
    wasm[k] = WebAssembly[k];
    if (wasm[k]) WebAssembly[k] = (src, ...rest) => {
      const p = wasm[k].call(WebAssembly, src, ...rest);
      if (k.endsWith('Streaming') || src?.byteLength > 1e6) p.catch((e) => fail(e));
      return p;
    };
  }
  try { return await Promise.race([loadPyodide({ packageBaseUrl: CDN, env: { HOME: '/home/pyodide', MPLBACKEND: 'AGG' } }), broken]); }
  finally { self.fetch = real; Object.assign(WebAssembly, wasm); broken.catch(() => {}); }
}

// What a script may change for the next one, and the way back.
const TOOLS = `
import asyncio, builtins, os, sys, warnings
warnings.filterwarnings('ignore', message='FigureCanvasAgg is non-interactive')   # the figure is shown under the output
warnings.filterwarnings('ignore', message=r'The \\w+ parameter as float was deprecated')   # from inside Matplotlib
_names, _path, _cwd, _env = dict(vars(builtins)), list(sys.path), os.getcwd(), dict(os.environ)
_filters, _limit, _streams = list(warnings.filters), sys.getrecursionlimit(), (sys.stdin, sys.stdout, sys.stderr)

def figures():
    plt = sys.modules.get('matplotlib.pyplot')
    if plt is None:
        return []
    import io, base64
    out = []
    try:
        for n in plt.get_fignums()[:12]:
            f = plt.figure(n)
            w, h = f.get_size_inches()
            try:   # a label outside the picture would be cut off: make room for it
                f.canvas.draw()
                x = f.get_tightbbox(f.canvas.get_renderer())
                if min(x.x0, x.y0, w - x.x1, h - x.y1) < -0.005 and f.get_layout_engine() is None:
                    with warnings.catch_warnings():
                        warnings.simplefilter('ignore')
                        f.tight_layout()
            except Exception:
                pass
            b = io.BytesIO()
            f.savefig(b, format='png', dpi=min(110, 2400 / max(w, h)))
            out.append(base64.b64encode(b.getvalue()).decode())
    finally:
        plt.close('all')
        sys.modules['matplotlib'].rcdefaults()
        plt.switch_backend('agg')
    return out

def flush():
    for f in (sys.stdout, sys.stderr, *_streams[1:]):
        try:
            f.flush()
        except Exception:
            pass

def restore():
    for t in asyncio.all_tasks(asyncio.get_event_loop()):
        t.cancel()
    _now = vars(builtins)
    for n in [n for n in _now if n not in _names]:
        del _now[n]
    _now.update(_names)
    sys.stdin, sys.stdout, sys.stderr = _streams
    if sys.stdout.closed or sys.stderr.closed:
        raise RuntimeError('output closed')
    sys.path[:] = _path
    os.chdir(_cwd)
    os.environ.clear()
    os.environ.update(_env)
    sys.setrecursionlimit(_limit)
    warnings.filters[:] = _filters
    if hasattr(warnings, '_filters_mutated_lock_held'):
        with warnings._lock:
            warnings._filters_mutated_lock_held()
    elif hasattr(warnings, '_filters_mutated'):
        warnings._filters_mutated()
`;

async function start() {
  post('status', { text: 'Getting Python ready (about 6 MB, the first time only)…' });
  py = await load();
  py.setStdin({ stdin: () => null });
  tools = py.toPy({ __name__: 'chemeverse' });
  py.runPython(TOOLS, { globals: tools });
}

// One fixed file from PyPI, used only if its contents are exactly the ones that were tested.
async function wheel(url, sha) {
  const r = await fetch(url);
  if (!r.ok) throw new Error(url + ' ' + r.status);
  const data = await r.arrayBuffer();
  const got = [...new Uint8Array(await crypto.subtle.digest('SHA-256', data))].map((b) => b.toString(16).padStart(2, '0')).join('');
  if (got !== sha) throw new Error(url + ' has changed');
  return data;
}

async function packages(names) {
  const errors = [];
  const quiet = { messageCallback() {}, errorCallback: (m) => errors.push(m) };
  const pypi = names.filter((n) => PYPI[n]);
  const want = [...new Set([...names.filter((n) => !PYPI[n]), ...pypi.flatMap((n) => PYPI[n].needs)])];
  const missing = () => want.filter((n) => !(n in py.loadedPackages));
  const pip = pypi.filter((n) => !have.has(n));
  if (missing().length || pip.length) post('status', { text: `Adding ${names.join(', ')} (the first time takes longer)…` });
  if (missing().length) await py.loadPackage(missing(), quiet);
  if (missing().length) throw new Error('PACKAGE ' + missing().join(', '));
  for (const n of pip) {
    try { for (const [url, sha] of PYPI[n].wheels) py.unpackArchive(await wheel(url, sha), 'whl'); }
    catch { throw new Error('PACKAGE ' + n); }
    have.add(n);
  }
}

// A crash of Python itself (not an error in a script) can leave the run without an answer: report it here.
let running = false;
const crash = (e) => {
  const r = e.reason ?? e.error;
  if (r?.type === 'SystemExit') e.preventDefault(); // sys.exit() has already been handled as the end of the run
  if (!running || r?.name === 'PythonError') return;
  e.preventDefault(); running = false;
  flush();
  post('done', { error: '', ms: 0, figs: [], spoiled: true, fresh: true });
};
self.addEventListener('unhandledrejection', crash);
self.addEventListener('error', crash);

// Ends the page's wait whatever happened. "spoiled" asks the page to start a new Python for the next run.
self.onmessage = async ({ data }) => {
  runId = data.id;
  buf = ''; count = 0; flooded = false; last = 0;
  const fresh = !py;
  try {
    if (!py) await start();
    await packages(data.names);
  } catch (e) {
    const m = String(e?.message ?? e);
    return post('failed', { pack: m.startsWith('PACKAGE ') ? m.slice(8) : '', text: m });
  }
  post('running');
  running = true;
  let trace = null, error = '', plotError = '', figs = [], spoiled = false, ms = 0;
  const t0 = performance.now();
  try {
    const globals = py.toPy({ __name__: '__main__' });
    py.setStdout({ write: writer() }); py.setStderr({ write: writer() });
    try { await py.runPythonAsync(data.code, { globals, filename: 'script.py' }); }
    catch (e) {
      error = String(e?.message ?? e);
      if (e?.type === 'SystemExit' && /SystemExit(: (0|None))?\s*$/.test(error)) error = '';
      else if (!(e instanceof py.ffi.PythonError)) spoiled = true;
    }
    ms = performance.now() - t0;
    if (data.plot && !error && !spoiled) {
      try { await py.runPythonAsync(data.plot, { globals, filename: 'plot.py' }); }
      catch (e) { plotError = String(e?.message ?? e); if (!(e instanceof py.ffi.PythonError)) spoiled = true; }
    }
    if (!spoiled) {
      const call = (name) => { const f = tools.get(name); try { return f(); } finally { f.destroy(); } };
      call('flush');
      if(data.plot && !plotError && globals.has('_ely_trace')){
        const series=globals.get('_ely_trace');
        trace=series.toJs();series.destroy()
      }
      try { const f = call('figures'); figs = f.toJs(); f.destroy(); } catch (e) { error ||= String(e?.message ?? e); }
      globals.destroy();
      call('restore');
    }
  } catch { spoiled = true; }
  if (!running) return; // already reported as a crash
  running = false;
  flush();
  post('done', { error, plotError, ms, figs, trace, spoiled, fresh });
  runId = 0;
};

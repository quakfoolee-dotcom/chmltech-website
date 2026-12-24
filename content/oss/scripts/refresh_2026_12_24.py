"""Refresh of 2026-12-24: add new models and re-read the benchmark boards. Runs on top of the Nov 28 build.
Run: python3 -I content/oss/scripts/merge_all.py && python3 -I content/oss/scripts/apply_redteam.py && python3 -I content/oss/scripts/refresh_2026_12_24.py
Inputs (content/oss/refresh_2026-12-24/): boards.json (board rows), new_models.json (hand-checked entries), hf_stats.json, prices.json.
Every change is logged to refresh_2026-12-24/changes.json."""
import json, os, re, collections
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
D = f'{R}/refresh_2026-12-24'
DAY = '2026-12-24'
load = lambda p: json.load(open(p, encoding='utf-8'))
d = load(f'{R}/models_final.json')
assert d['as_of'] == '2026-11-28', 'run merge_all.py and apply_redteam.py first'
NEW, ST, PR = load(f'{D}/new_models.json'), load(f'{D}/hf_stats.json'), load(f'{D}/prices.json')
B = collections.defaultdict(dict)
for o in load(f'{D}/boards.json'): B[o['bench']].setdefault(o['name'], o)
by = {m['hf_repo']: m for m in d['models']}
bench = {b['id']: b for b in d['benchmarks']}
log = []
URL = {'arena_text': 'https://arena.ai/leaderboard/text', 'arena_webdev': 'https://arena.ai/leaderboard/webdev', 'arena_vision': 'https://arena.ai/leaderboard/vision',
       'arena_vision_ocr': 'https://arena.ai/leaderboard/vision', 'arena_document': 'https://arena.ai/leaderboard/document',
       'aa_index': 'https://artificialanalysis.ai/leaderboards/models'}
url = lambda b: URL.get(b) or ('https://livebench.ai/data/20261106/table.csv' if b.startswith('lb_') else bench[b]['url'])
low = lambda s: re.sub('[^a-z0-9]', '', str(s).lower())
bare = lambda s: low(re.sub(r'\((max|high|xhigh|reasoning|thinking)\)', '', str(s).lower()))

def rec(b, o):
    s = dict(bench=b, value=o['value'], board_entry=o['name'], source_url=url(b), as_of=o['as_of'])
    for k in ('ci95', 'votes', 'rank', 'ci', 'answer_rate', 'ci95_half_width', 'scaffold', 'setting'):
        if o.get(k) is not None: s[k] = o[k]
    if o.get('cov'): s['note'] = f"Average over the languages this model covers ({o['cov']})"
    return s

# ---- 1. Artificial Analysis Intelligence Index: v5.0.2 -> v5.1.1. Scales differ, so the old values move to their own benchmark ----
AA_NOW = {  # whole numbers, as the leaderboard shows them
 'Qwen/Qwen4-35B-A3B': 24, 'zai-org/GLM-5.4': 37, 'deepseek-ai/DeepSeek-V4.1-Flash-1214': 40, 'meta-models/Muse-Glimmer-1.5-30B': 31,
 'mistralai/NemoChonk-Flash-422B-A24B-Preview': 37, 'mistralai/NemoChonk-Nano-95B-A7B-Preview': 34, 'Amazon-FMR/Ergo': 35, 'inclusionAI/Ling-3.2-flash': 30,
 'moonshotai/Kimi-K3.1-Pro': 43, 'tencent/Hy4': 32, 'tencent/Hy4-flash': 22, 'zai-org/GLM-5.3-Flash': 26, 'thinkingmachines/Inkling-2-Small': 28,
 'thinkingmachines/Inkling-2-Mini': 19, 'reflection/Beam-1.0-501B-A23B': 15, 'baidu/ERNIE-5.5-Flash-Preview': 29, 'XiaomiMiMo/MiMo-V2.6-Pro-RL': 27,
 'mistralai/Mistral-Large-4-1T-A52B': 24, 'nvidia/NVIDIA-Nemotron-3.5-Super-VL-120B-A12B-BF16': 13, 'CohereLabs/command-a-plus-05-2026-bf16': 6,
 'CohereLabs/North-Mini-Code-1.0': 3}
old = dict(bench['aa_index']); old.update(id='aa_index_502', name='Artificial Analysis Intelligence Index v5.0.2 (previous version)',
    caveat='Replaced by v5.1.1 in December 2026. Kept because many models have not been re-run; do not compare with v5.1.1 values.')
i = d['benchmarks'].index(bench['aa_index']); d['benchmarks'].insert(i + 1, old); bench['aa_index_502'] = old
bench['aa_index'].update(name='Artificial Analysis Intelligence Index v5.1.1', as_of=f'retrieved {DAY} (Index v5.1.1; whole numbers as shown on the board)')
for m in d['models']:
    for s in m['scores']:
        if s['bench'] == 'aa_index': s['bench'] = 'aa_index_502'
log.append(dict(action='moved 44 Artificial Analysis Index v5.0.2 values to aa_index_502'))

# ---- 2. update existing scores from the current boards ----
KEEP = {'aa_index', 'aa_index_502', 'lb_overall', 'lb_reasoning', 'lb_data', 'lb_research', 'lb_long', 'lb_coding'}  # LiveBench release unchanged
FULL = {'oasr_multi_er', 'otts_en_wer', 'otts_en_utmos', 'otts_en_clone_sim'}  # re-scored by the maintainer: drop values not on the new board
ALIAS = {('aa_mmmu_pro', 'moonshotai/Kimi-K3.1-Pro'): 'Kimi K3.1 Pro (Max)', ('aa_tb41', 'moonshotai/Kimi-K3.1-Pro'): 'Kimi K3.1 Pro (Max)',
         ('arena_webdev', 'tencent/Hy4'): 'Hy4'}
def find(m, s):
    E = B[s['bench']]; a = ALIAS.get((s['bench'], m['hf_repo']))
    if a: return a
    if s['bench'] != 'tbench':
        for k in ('board_name', 'board_entry', 'variant', 'setting'):
            if s.get(k) in E: return s[k]
    keys = {low(m['name']), low(m['hf_repo'].split('/')[1])} | {low(s[k]) for k in ('variant', 'board_name', 'board_entry', 'setting') if s.get(k)}
    for n, o in E.items():
        if low(n) in keys or str(o.get('url', '')).endswith(m['hf_repo']) or low(re.sub(r'[^\x00-\x7f]|PARETO', '', n)) in keys: return n
for m in d['models']:
    keep = []
    for s in m['scores']:
        b = s['bench']
        if b in KEEP or b not in B: keep.append(s); continue
        n = find(m, s)
        if n is None:
            if b in FULL: log.append(dict(repo=m['hf_repo'], bench=b, action='removed (not on the re-scored board)', was=s['value'])); continue
            if b.startswith('arena_'): s['note'] = ((s.get('note') or '') + f' No longer on the board on {DAY}; last listed value shown.').strip()
            keep.append(s); continue
        o = B[b][n]
        if abs(o['value'] - s['value']) > 1e-9: log.append(dict(repo=m['hf_repo'], bench=b, action='updated', was=s['value'], now=o['value']))
        r = rec(b, o); keep.append({**{k: v for k, v in s.items() if k not in ('board_name', 'variant', 'setting', 'data_url', 'as_of', 'rank', 'votes', 'ci95', 'ci', 'uncertainty')}, **r})
    m['scores'] = keep

# ---- 3. results the November data did not have, matched on the exact model name ----
SKIP = {('tbench', 'mistralai/Mistral-Large-4-1T-A52B'), ('lb_coding', 'mistralai/Mistral-Large-4-1T-A52B'),  # board does not say which checkpoint
        ('arena_webdev', 'deepseek-ai/DeepSeek-V3.2')}  # two rows, thinking and not
for m in d['models']:
    have = {s['bench'] for s in m['scores']}; keys = {bare(m['name']), bare(m['hf_repo'].split('/')[1])}
    for b, E in B.items():
        if b in have or b in ('aa_index',) or b.startswith('otts') or (b, m['hf_repo']) in SKIP: continue
        for n, o in E.items():
            if bare(n.split('/')[-1]) in keys or o.get('url') == m['hf_repo']:
                if b == 'oasr_multi_er' and int(o['cov'].split('/')[0]) < 6: break
                m['scores'].append(rec(b, o)); log.append(dict(repo=m['hf_repo'], bench=b, action='added result', now=o['value'], board_entry=n)); break

# ---- 4. new models ----
W = {'lb_long': 2, 'lb_coding': 1.5}
for r, n in NEW.items():
    assert r not in by, r
    st = ST[r]; n = dict(n); bd = n.pop('boards')
    m = dict(id=low(n['name']) and re.sub('[^a-z0-9]+', '-', n['name'].lower()).strip('-'), hf_repo=r, **n)
    m['params_total_b'] = n.get('params_total_b') or (round(st['p'] / 1e9, 2) if st.get('p') else None)
    for k, v in dict(params_active_b=None, context_tokens=None, modalities_out=['text'], reasoning='n/a', ollama=None, ollama_cloud_only=None, gguf_q4_gb=None, gguf_q4_source=None).items(): m.setdefault(k, v)
    if m.get('type') is None: m['type'] = 'general-vlm' if 'vision' in m['tasks'] else None
    m.update(license_url=f'https://huggingface.co/{r}', legacy=False, added=DAY, found_by=['refresh-2026-12-24'], sources=[f'https://huggingface.co/{r}'],
             released_quality='repo' if re.search('HF repo creation|weights were published', n['released_source']) else 'pub')
    m['scores'] = [rec(b, B[b][x]) for b, x in bd.items() if x in B.get(b, {}) and b != 'aa_index']
    d['models'].append(m); by[r] = m
    log.append(dict(repo=r, action='added model', scores=len(m['scores'])))
# LiveBench overall = published weights (long agentic 2, coding and design 1.5, others 1); checked against the 16 values already on the page
for r, v in {'Qwen/Qwen4-35B-A3B': 61.1, 'zai-org/GLM-5.4': 68.2, 'deepseek-ai/DeepSeek-V4.1-Flash-1214': 72.6, 'Amazon-FMR/Ergo': 63.1}.items():
    by[r]['scores'].append(dict(bench='lb_overall', value=v, source_url='https://livebench.ai/', as_of='2026-11-06', note="Weighted with LiveBench's published _overall_weights, as on livebench.ai"))
for r, v in AA_NOW.items():
    by[r]['scores'].insert(0, dict(bench='aa_index', value=v, source_url=URL['aa_index'], as_of=DAY))

# Vals Index v2.2 -> v2.3 (board updated 2026-12-22): replace every value; models no longer on the board lose theirs
VALS = {'deepseek-ai/DeepSeek-V4.1-Flash-1214': 61.46, 'moonshotai/Kimi-K3.1-Pro': 61.15, 'mistralai/NemoChonk-Flash-422B-A24B-Preview': 60.25,
 'deepseek-ai/DeepSeek-V4.1-Flash-1017': 59.70, 'mistralai/NemoChonk-Nano-95B-A7B-Preview': 58.87, 'meta-models/Muse-Glimmer-1.5-30B': 56.78, 'Amazon-FMR/Ergo': 56.59,
 'zai-org/GLM-5.4': 56.09, 'mistralai/Mistral-Large-4-1T-A52B': 54.58, 'thinkingmachines/Inkling-2-Small': 54.39, 'MiniMaxAI/MiniMax-M3.1-Flash': 51.88,
 'moonshotai/Kimi-K3': 51.15, 'zai-org/GLM-5.3-Flash': 49.57, 'meta-models/Muse-Spark-Open-816B-A42B': 45.58, 'thinkingmachines/Inkling-2-Mini': 44.10,
 'nvidia/NVIDIA-Nemotron-3.5-Super-VL-120B-A12B-BF16': 29.68, 'thinkingmachines/Inkling': 28.31, 'thinkingmachines/Inkling-Small': 26.62}
for m in d['models']:
    was = [s['value'] for s in m['scores'] if s['bench'] == 'vals_index']; now = VALS.get(m['hf_repo'])
    if was and now is None: log.append(dict(repo=m['hf_repo'], bench='vals_index', action='removed (not on the v2.3 board)', was=was[0]))
    m['scores'] = [s for s in m['scores'] if s['bench'] != 'vals_index']
    if now is not None: m['scores'].append(dict(bench='vals_index', value=now, source_url='https://www.vals.ai/benchmarks/vals_index', as_of='2026-12-22'))
bench['vals_index'].update(name='Vals Index v2.3', as_of='board updated 2026-12-22')

# ---- 5. downloads, likes, prices, superseded models, duplicate ids ----
for m in d['models']:
    st = ST.get(m['hf_repo'])
    if st:
        m['hf_downloads_30d'] = st['dl'] or None; m['hf_likes'] = st['lk']; m['gated'] = st['gated']
    p = PR.get(m['hf_repo'])
    if p:
        m.update(hosted_price_in=p['pin'], hosted_price_out=p['pout'], hosted_provider='OpenRouter ' + p['prov'] + (f" ({p['q']})" if p.get('q') and p['q'] != 'unknown' else ''))
    elif m.get('hosted_price_in') and 'embed' not in m['tasks']:
        log.append(dict(repo=m['hf_repo'], action='price removed (no longer hosted on OpenRouter)', was=[m['hosted_price_in'], m['hosted_price_out']]))
        m.update(hosted_price_in=None, hosted_price_out=None, hosted_provider=None)
for r in ('deepseek-ai/DeepSeek-V4.1-Flash-1017', 'meta-models/Muse-Glimmer-30B', 'CohereLabs/cohere-transcribe-03-2026', 'PaddlePaddle/PaddleOCR-VL-1.6', 'Nanbeige/Nanbeige4.2-3B', 'tencent/Hy4-flash'):
    if not by[r]['legacy']: by[r]['legacy'] = True; log.append(dict(repo=r, action='marked older (replaced by a newer release of the same model)'))
by['deepseek-ai/DeepSeek-V4.1-Flash-1017'].update(ollama='deepseek-v4.1-flash:763b-a16b-1017-mxfp8', ollama_cloud_only=None)
seen = set()
for m in d['models']:
    if m['id'] in seen:
        o = m['id']; m['id'] = re.sub('[^a-z0-9]+', '-', m['hf_repo'].split('/')[1].lower()).strip('-') + '-original'; log.append(dict(repo=m['hf_repo'], action='duplicate id fixed', was=o, now=m['id']))
    assert m['id'] not in seen, m['id']; seen.add(m['id'])

# ---- 6. benchmark dates ----
for ids, t in ((('arena_text', 'arena_webdev', 'arena_vision', 'arena_vision_ocr', 'arena_document'), '2026-12-23 (leaderboard_publish_date in Arena\'s published dataset)'),
               (('eci',), f'data file retrieved {DAY} (file carries no global date)'), (('vectara_halluc',), 'README "Last updated on November 30, 2026"'),
               (('tbench',), f'retrieved {DAY}'), (('aa_tb41', 'aa_mmmu_pro'), f'{DAY} for models still on the board; 2026-11-28 for models it no longer shows'),
               (('aa_speech_arena_elo',), DAY), (('omnidocbench',), '2026-12-17'),
               (('oasr_en_wer', 'oasr_en_rtfx', 'oasr_multi_er', 'oasr_longform_wer', 'otts_en_wer', 'otts_en_utmos', 'otts_en_clone_sim'), '2026-12-23')):
    for b in ids: bench[b]['as_of'] = t
for b in bench.values():
    b['name'] = b['name'].replace('Leaderboard v1.17.0', 'Leaderboard v1.21.0').replace('Leaderboard v1.8.1', 'Leaderboard v1.11.1').replace('Average ER (8 languages)', 'Average ER (15 languages)')
bench['oasr_multi_er']['caveat'] = 'Expanded from 8 to 15 languages in December 2026. The average covers only the languages a model supports, so compare models with the same coverage.'
bench['otts_en_wer']['caveat'] = 'Re-scored in December 2026 with a harder sentence set and a new normaliser, so values are not comparable with earlier snapshots.'
d['as_of'] = DAY
json.dump(d, open(f'{R}/models_final.json', 'w', encoding='utf-8'), indent=1)
json.dump(log, open(f'{D}/changes.json', 'w', encoding='utf-8'), indent=1, ensure_ascii=False)
print(len(d['models']), 'models;', collections.Counter(x['action'].split(' (')[0] for x in log))

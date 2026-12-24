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
for o in load(f'{D}/boards.json'):
    o['name'] = re.sub(r'(PARETO)?[\u00b9\u00b2\u00b3\u2070-\u2079]*$', '', o['name'])  # badge and footnote text
    c = B[o['bench']].get(o['name'])
    if c is None or (o.get('votes') or 0) > (c.get('votes') or 0): B[o['bench']][o['name']] = o  # duplicate rows: keep the one with most votes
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
         ('arena_webdev', 'tencent/Hy4'): 'Hy4',
         ('arena_webdev', 'deepseek-ai/DeepSeek-V4-Flash'): 'DeepSeek-V4-Flash Preview (High)', ('tbench', 'thinkingmachines/Inkling-2-Small'): 'Inkling Small 2'}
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
            if b.startswith(('arena_', 'oasr_')): s['note'] = ((s.get('note') or '') + f' No longer on the board on {DAY}; last listed value shown.').strip()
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
    m.update(license_url=f'https://huggingface.co/{r}', legacy=n.get('legacy', False), added=DAY, found_by=['refresh-2026-12-24'], sources=[f'https://huggingface.co/{r}'],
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
 'zai-org/GLM-5.4': 56.09, 'mistralai/Mistral-Large-4-1T-A52B': 54.58, 'stepfun-ai/Step-5-Preview': 53.28, 'reflection/Beam-1.0-501B-A23B': 41.65, 'thinkingmachines/Inkling-2-Small': 54.39, 'MiniMaxAI/MiniMax-M3.1-Flash': 51.88,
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
# ---- 7. red-team corrections of 2026-12-24 (two independent agents; findings in redteam_facts.json and redteam_scores.json) ----
MISSED = [('deepseek-ai/DeepSeek-V4-Flash-0731', 'arena_webdev', 1582.0, 'DeepSeek-V4-Flash (High)'), ('reflection/Beam-1.0-501B-A23B', 'tbench', 6.36, 'Beam 1.0'),
 ('reflection/Beam-1.0-501B-A23B', 'aa_tb41', 3.03, 'Beam 1.0'), ('nvidia/NVIDIA-Nemotron-3.5-Super-VL-120B-A12B-BF16', 'tbench', 0.3, 'Nemotron 3.5 Super VL'),
 ('nvidia/NVIDIA-Nemotron-3.5-Super-VL-120B-A12B-BF16', 'aa_tb41', 0, 'Nemotron 3.5 Super VL'),
 ('nvidia/NVIDIA-Nemotron-3.5-Super-VL-120B-A12B-BF16', 'arena_webdev', 1407.1, 'NVIDIA-Nemotron-3.5-Super-VL-120B-A12B (NVFP4)'),
 ('nvidia/NVIDIA-Nemotron-3.5-Super-VL-120B-A12B-BF16', 'lb_coding', 54.1, 'nemotron-super-vl-3.5'), ('Qwen/Qwen3.8-2.4T-A95B', 'lb_coding', 60.9, 'qwen3.8-max'),
 ('mistralai/Mistral-Large-4-1T-A52B', 'lb_coding', 79.4, 'mistral-large-4-0'), ('meta-models/Muse-Glimmer-30B', 'arena_webdev', 1351.9, 'Muse Glimmer'),
 ('deepseek-ai/DeepSeek-V3.2', 'arena_webdev', 1325.9, 'DeepSeek-V3.2'), ('mistralai/Mistral-Small-3.2-24B-Instruct-2506', 'arena_vision', 1140.2, 'Mistral Small 3.2 (2506)'),
 ('mistralai/Mistral-Small-3.2-24B-Instruct-2506', 'arena_vision_ocr', 1141.1, 'Mistral Small 3.2 (2506)'), ('Qwen/Qwen2.5-Coder-32B-Instruct', 'eci', 118.88, 'Qwen2.5-Coder-32B'),
 ('Qwen/Qwen2.5-Coder-14B-Instruct', 'eci', 113.62, 'Qwen2.5-Coder-14B'), ('Qwen/Qwen2.5-Coder-7B-Instruct', 'eci', 107.28, 'Qwen2.5-Coder (7B)'), ('Qwen/Qwen2.5-7B-Instruct', 'eci', 116.37, 'Qwen2.5-7B')]
for r, b, v, n in MISSED:
    m = by[r]; m['scores'] = [s for s in m['scores'] if s['bench'] != b]
    m['scores'].append(rec(b, B[b][n]) if n in B[b] and abs(B[b][n]['value'] - v) < 1e-6 else dict(bench=b, value=v, board_entry=n, source_url=url(b), as_of='2026-12-23' if b.startswith('arena') else DAY))
    log.append(dict(repo=r, bench=b, action='red team: result added', now=v, board_entry=n))
HE = {'reasoning': 'hybrid'}
MUSE = 'Apache 2.0, with a Meta usage policy published alongside it that rules out uses such as military work, weapons and running critical infrastructure or heavy machinery. Read it before commercial use.'
FIX = {
 'neuphonic/neutts-mini-1': dict(license_note='Free commercial use only while annual revenue is under US$1M; at or above that a paid licence is needed. Research and non-commercial use is free. The files are gated.'),
 'meta-models/Muse-Glimmer-1.5-30B': dict(license_note=MUSE, ollama='muse-glimmer-1.5:30b-q4_K'), 'meta-models/Muse-Glimmer-30B': dict(license_note=MUSE),
 'mistralai/NemoChonk-Flash-422B-A24B-Preview': dict(ollama='mistral-5-flash:422b-a24b-q4_K_M', gguf_q4_gb=232.3, gguf_q4_source='ollama mistral-5-flash:422b-a24b-q4_K_M'),
 'RecursiveSI/flint-v1.1': dict(ollama='flint-1.1:40b-a2b-q4_K_M'), 'google/medgemma-2-26B-A4B-it': dict(ollama='medgemma2:26b-q4_K_M'), 'google/medgemma-2-E4B-it': dict(ollama='medgemma2:e4b-q4_K_M'),
 'nvidia/NVIDIA-Nemotron-3.5-Bolt-E2B-BF16': dict(HE, ollama='nemotron-3.5-bolt:e2b-q4_K_M', gguf_q4_gb=4.1, gguf_q4_source='ollama nemotron-3.5-bolt:e2b-q4_K_M', released='2026-12-04', released_source='Model card release date', notes='Small model for voice and device assistants, post-trained by NVIDIA from Gemma 4 E2B.'),
 'tencent/Hy4.1-flash': dict(HE, gguf_q4_gb=168.4, gguf_q4_source='AngelSlim/Hy4.1-flash-GGUF (Q4_K_M, linked from the card)'), 'nvidia/Nemotron-Labs-Cascade-3-30B-A3B': HE,
 'nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B-BF16': HE, 'Zyphra/ZAYA1.5-8B-Diffusion': HE, 'XingChen-AGI/Xing4.1-Preview': HE,
 'Maincode/Matilda-Quokka-1-40B': dict(HE, gguf_q4_gb=24.6, gguf_q4_source='Maincode/Matilda-Quokka-1-40B-GGUF (Q4_K_M)', notes='Assembled from layers of Qwen3.8 27B and Qwen3.6 27B, then trained further. 39.1B language model plus a 0.46B image tower.'),
 'SperoAI/odesa-1-pro': dict(arch='moe', params_active_b=3.8, languages=36, country='United States', notes='A system of several models. The 26.6B counted here is only its main English model, so real memory use is higher than shown.'),
 'llamaindex/OCRia-nano': dict(released='2026-12-07', released_source='Version 1.5.0 release commit'),
 'Aleph-Alpha/Bienenelfe-Mini': dict(released='2026-12-12', released_source='Model card release date', notes='German and English. For research only: the card says it is not intended for production or any other deployment.',
     license_note='Permissive licence, but the model card says it is not intended for production use or any other deployment.'),
 'Aleph-Alpha/Bienenelfe-1.1': dict(released='2026-11-23', released_source='Model card release date'), 'PaddlePaddle/PaddleOCR-VL-1.8': dict(released='2026-12-03', released_source='Model card news'),
 'mistralai/Mistral-Multimodal-Embed-1B': dict(released='2026-11-27', released_source='First commit on Hugging Face'), 'ibm-granite/granite-docling-v2-2b': dict(released='2026-11-30', released_source='First commit on Hugging Face'),
 'allenai/Molmo3-4B': dict(released='2026-12-03', released_source='First commit on Hugging Face'), 'ai-sage/GigaChat4-37B-A4B': dict(released='2026-11-26', released_source='First commit on Hugging Face'),
 'Zyphra/ZONOS3-Small': dict(released='2026-12-22', released_source='First commit on Hugging Face', voice_cloning='yes', realtime='yes', modalities_in=['text', 'audio']),
 'naklecha/caramel-2': dict(developer='Cloudy', license_note='Permissive; commercial use allowed. Keep the NOTICE file and credit Cloudy when you redistribute or deploy it commercially.',
     notes='English, two voices. Made for Macs with Apple Silicon and not tested elsewhere by its maker, who warns that phone numbers and codes can be misread.'),
 'perplexity-ai/hydra-1-flash': dict(context_tokens=1048576, params_active_b=18), 'dots-studio/dots.scribe': dict(languages=2, params_active_b=3)}
for r, f in FIX.items():
    m = by[r]
    for k, v in f.items():
        if m.get(k) != v: log.append(dict(repo=r, field=k, action='red team: corrected', was=m.get(k), now=v)); m[k] = v
    if 'released_source' in f: m['released_quality'] = 'pub'
for s in by['SperoAI/odesa-1-pro']['scores']: s['note'] = ((s.get('note') or '') + ' The board flags this entry as an ensemble.').strip()
for m in d['models']:
    if m['hf_repo'] in NEW or m['hf_repo'] in {x[0] for x in MISSED}:
        for s in m['scores']:
            if s['bench'].startswith('lb_') and (m['hf_repo'] in NEW or s['bench'] == 'lb_coding'): s['as_of'] = '2026-12-22'
for b in bench.values():
    if b['id'].startswith('lb_'): b['as_of'] = 'question release 2026-11-06; results table updated 2026-12-22'
bench['oasr_multi_er']['measures'] = 'Average error rate over up to 15 languages, taken over the languages each model supports. The details of each model show how many it covers.'
bench['arena_document'].pop('notes', None)
bench['otts_en_wer']['measures'] = "Intelligibility: word error rate when a speech recogniser transcribes the model's English speech, averaged over the Seed-TTS, CV3-Eval, MiniMax, ZTTS2 and Gradium hard-sentence test sets."
bench['otts_en_wer']['caveat'] = 'In December 2026 a set of hard sentences was added and the text normaliser changed, so values are not comparable with earlier snapshots.'
# ---- 8. LiveBench release 2026-12-16: new coding and design tasks, so coding and overall are replaced in full; the other four suites are unchanged ----
import csv
LBU = 'https://livebench.ai/data/20261216/table.csv'; WT = {'long_agentic': 2, 'coding': 1.5, 'design': 1.5}
T = {r.pop('model'): {k: float(v) for k, v in r.items()} for r in csv.DictReader(open(f'{D}/livebench_20261216.csv'))}
LBM = {'deepseek-ai/DeepSeek-V4.1-Flash-1017': 'deepseek-v4.1-flash-1017', 'deepseek-ai/DeepSeek-V4.1-Flash-1214': 'deepseek-v4.1-flash-1214', 'Amazon-FMR/Ergo': 'ergo-1.0',
 'zai-org/GLM-5.3-Flash': 'glm-5.3-flash', 'zai-org/GLM-5.4': 'glm-5.4', 'thinkingmachines/Inkling-2-Mini': 'inkling-2-mini', 'thinkingmachines/Inkling-2-Small': 'inkling-2-small',
 'moonshotai/Kimi-K3.1-Pro': 'kimi-k3.1-pro', 'XiaomiMiMo/MiMo-V2.6-Pro-RL': 'mimo-v2.6-pro', 'MiniMaxAI/MiniMax-M3.1-Flash': 'minimax-m3.1-flash',
 'mistralai/NemoChonk-Flash-422B-A24B-Preview': 'mistral-5-flash', 'mistralai/NemoChonk-Nano-95B-A7B-Preview': 'mistral-5-nano', 'mistralai/Mistral-Large-4-1T-A52B': 'mistral-large-4-0',
 'meta-models/Muse-Glimmer-1.5-30B': 'muse-glimmer-1.5', 'nvidia/NVIDIA-Nemotron-3.5-Super-VL-120B-A12B-BF16': 'nemotron-super-vl-3.5', 'Qwen/Qwen4-35B-A3B': 'qwen4-35b-a3b'}
COL = {'lb_reasoning': 'reasoning', 'lb_data': 'data_analysis', 'lb_research': 'research', 'lb_long': 'long_agentic', 'lb_coding': 'coding'}
for r, m in by.items():
    old = {s['bench']: s for s in m['scores'] if s['bench'].startswith('lb_')}; row = T.get(LBM.get(r))
    m['scores'] = [s for s in m['scores'] if not s['bench'].startswith('lb_')]
    if row:
        vals = {b: row[c] for b, c in COL.items()}; vals['lb_overall'] = round(sum(v * WT.get(k, 1) for k, v in row.items()) / sum(WT.get(k, 1) for k in row), 1)
        for b, v in vals.items():
            if b in old and abs(old[b]['value'] - v) > .05 or b not in old: log.append(dict(repo=r, bench=b, action='LiveBench 2026-12-16', was=old.get(b, {}).get('value'), now=v))
            m['scores'].append(dict(bench=b, value=v, board_entry=LBM[r], source_url=LBU, as_of='2026-12-22', **({'note': "Weighted with LiveBench's published _overall_weights, as on livebench.ai"} if b == 'lb_overall' else {})))
    else:
        for b, s in old.items():
            if b in ('lb_overall', 'lb_coding'): log.append(dict(repo=r, bench=b, action='removed (not re-run in LiveBench 2026-12-16)', was=s['value']))
            else: s['note'] = ((s.get('note') or '') + ' From the 2026-11-06 release; this suite did not change.').strip(); m['scores'].append(s)
for b in bench.values():
    if b['id'].startswith('lb_'):
        b['as_of'] = 'release 2026-12-16; results table updated 2026-12-22'; b['name'] = b['name'].replace(' (release 2026-11-06)', ' (release 2026-12-16)')
        if 'table.csv' in b['url']: b['url'] = LBU
        if b['id'] in ('lb_overall', 'lb_coding'): b['caveat'] = 'The December 16, 2026 release changed the coding and design tasks, so values are not comparable with earlier snapshots.'
# ---- 9. translation and image-to-SVG types: second red team (redteam_types_*.json) and Translate Bench ----
HYMT = {'released_source': "Release date in Tencent's model card"}
GEM = " Google's Gemma terms also apply, because it is built on Gemma."
TG = dict(released='2026-01-15', released_source='Google announcement', languages=55, context_tokens=2048)
NLLB = dict(context_tokens=512, notes='Older model, still widely used for its language coverage. Research model: its card says it is not for production, and that text over 512 tokens may lose quality.')
OPUS = dict(license_note="Commercial use allowed. The Hugging Face page says Apache 2.0, while the developer's own project says CC BY 4.0, so credit the authors.")
RAIL = 'Labelled Apache 2.0, but built on {}, whose BigCode OpenRAIL-M licence bans certain harmful uses and requires passing those limits on. Commercial use is allowed.'
SV = dict(license_class='cond', license_name='Apache 2.0, OpenRAIL-M base model', modalities_in=['image'], notes='Made for icons, logos and diagrams; the card says it does not work on photos or illustrations.')
PLN = 'Commercial use is free after registering with Preferred Networks, while annual revenue including affiliates is 1 billion yen or less; above that a commercial licence is needed. Products that redistribute it must say "Built with PLaMo".'
FIX2 = {**{f'tencent/Hy-MT3-{z}': dict(HYMT, released='2026-11-24', context_tokens=8192) for z in ('30B-A3B', '7B', '1.8B')},
 **{f'tencent/Hy-MT2-{z}': dict(HYMT, released='2026-05-21') for z in ('30B-A3B', '7B', '1.8B')},
 **{f'google/translategemma-{z}-it': dict(TG) for z in ('27b', '12b', '4b')},
 **{f'facebook/nllb-200-{z}': NLLB for z in ('3.3B', 'distilled-1.3B', 'distilled-600M')},
 **{f'Helsinki-NLP/opus-mt-{z}': OPUS for z in ('en-fr', 'fr-en')},
 **{f'pfnet/plamo-3-translate-{z}': dict(license_note=PLN, context_tokens=32768) for z in ('0.8b', '2b', '8b', '31b')},
 **{f'xiaomi-research/MiLMMT-46-{z}-v1.0': dict(context_tokens=c, notes='Built on Gemma 3.') for z, c in (('12B', 131072), ('4B', 131072), ('1B', 32768))},
 'IndexTeam/Index-Translate-9B': dict(modalities_in=['text', 'image'], context_tokens=262144, gguf_q4_gb=5.8, gguf_q4_source='IndexTeam/Index-Translate-9B-GGUF (Q4_K_M)', notes='Built on Qwen3.5. Also translates text inside images.'),
 'CohereLabs/North-Small-Translate-1.0': dict(license_note='Non-commercial use only; commercial use needs a separate agreement with Cohere.'),
 'sarvamai/sarvam-translate': dict(context_tokens=8192, notes='Translates between English and the 22 official Indian languages. From one Indian language to another, go through English. Built on Gemma 3 4B.',
     license_note='Commercial use allowed, but software you distribute with it may have to be released under the GPL.' + GEM),
 'Unbabel/Tower-Plus-72B': dict(context_tokens=131072), 'Unbabel/Tower-Plus-9B': dict(license_note='Non-commercial use only; derivatives must keep the same licence.' + GEM),
 'Unbabel/Tower-Plus-2B': dict(license_note='Non-commercial use only; derivatives must keep the same licence.' + GEM),
 'google/madlad400-10b-mt': dict(gguf_q4_gb=6.0, gguf_q4_source='google/madlad400-10b-mt (model-q4k.gguf)'), 'google/madlad400-3b-mt': dict(gguf_q4_gb=1.7, gguf_q4_source='google/madlad400-3b-mt (model-q4k.gguf)'),
 'starvector/starvector-8b-im2svg': dict(SV, context_tokens=16000, license_note=RAIL.format('StarCoder2 7B')), 'starvector/starvector-1b-im2svg': dict(SV, context_tokens=8192, license_note=RAIL.format('StarCoderBase 1B')),
 'OmniSVG/OmniSVG1.1_4B': dict(license_class='no', license_name='Apache 2.0, non-commercial base model', license_note='Labelled Apache 2.0, but built on Qwen2.5-VL 3B, whose licence allows only research and evaluation. Commercial use needs a licence from Alibaba, so treat it as non-commercial.'),
 'InternSVG/InternSVG-8B': dict(context_tokens=32768),
 # same licence family, same class as the other OpenRAIL models on the page
 'bigcode/starcoder2-15b': dict(license_class='cond'), 'Supertone/supertonic-3': dict(license_class='cond')}
for r, f in FIX2.items():
    m = by[r]
    for k, v in f.items():
        if m.get(k) != v: log.append(dict(repo=r, field=k, action='red team 2: corrected', was=m.get(k), now=v)); m[k] = v
TBN = load(f'{D}/translate_bench.json')
d['benchmarks'].append(dict(id='translate_bench', name='Translate Bench v0.1 - Overall', maintainer='takechanman1228 (independent developer)', higher_better=True, unit='points',
    measures='Mean of three scores from 0 to 100: closeness to human translations (COMET-22), share of translations two AI judges found free of errors, and pass rate on 208 hard cases. English paired with nine languages, in both directions.',
    url='https://translatebench.com/', as_of=f'retrieved {DAY} (release v0.1)', task='translate',
    caveat='Run by one person, who publishes every translation and judgement. Models ran as 4-bit versions, and part of the score comes from AI judges. It has no margin of error, so treat gaps of a point or two as ties. Test your own languages and documents.'))
for t in TBN:
    m = by.get(t['repo'])
    if m and m.get('type') == 'translation':
        c = t['directions']; s = dict(bench='translate_bench', value=t['overall'], board_entry=t['entry'], source_url='https://github.com/takechanman1228/translate-bench/blob/main/results/overall.json', as_of=DAY,
            note=f"4-bit version. Error-free translations {t['error_free']}%, hard cases passed {t['hard']}%." + (f' Covers {c} of the 18 directions, so not exactly the same test.' if c < 18 else ''))
        m['scores'].append(s); log.append(dict(repo=t['repo'], bench='translate_bench', action='added result', now=t['overall']))
# ---- 10. second pass on 2026-12-24: older boards read again, third red team (redteam3_*.json) ----
def put(r, b, v, **k):
    m = by[r]; old = [s for s in m['scores'] if s['bench'] == b]
    if old and abs(old[0]['value'] - v) < .06 and b.startswith('aa_'): old[0]['as_of'] = DAY; return
    m['scores'] = [s for s in m['scores'] if s['bench'] != b]; m['scores'].append(dict(bench=b, value=v, as_of=DAY, **k))
    if not old or abs(old[0]['value'] - v) >= .05: log.append(dict(repo=r, bench=b, action='second pass: ' + ('updated' if old else 'added result'), was=old[0]['value'] if old else None, now=v))
# MTEB and ViDoRe: averages worked out with the mteb package (2.28.16) from the maintainers' results dataset; only models with every task
for r, v in load(f'{D}/mteb_20261224.json').items():
    if r in by:
        for b, x in v.items(): put(r, b, x, source_url=bench[b]['url'], data_url='https://huggingface.co/datasets/mteb/results')
for b in bench.values():
    if b['id'].startswith(('mteb', 'vidore')): b['as_of'] = DAY
for t in load(f'{D}/aa_evals_20261224.json'):
    if len(t['repos']) == 1: put(t['repos'][0], t['bench'], t['value'], board_entry=t['entry'], source_url=bench[t['bench']]['url'])
for b in ('aa_gpqa', 'aa_hle', 'aa_tb21', 'aa_tbhard', 'aa_lcb'): bench[b]['as_of'] = f'{DAY} for models the page shows; 2026-11-28 for the others'
CODING = {'deepseek-ai/DeepSeek-V4.1-Flash-1214': (48.99, 'DeepSeek Harness', 'DeepSeek V4.1 Flash 1214 (Max)'), 'mistralai/NemoChonk-Flash-422B-A24B-Preview': (47.46, 'Mistral Vibe', 'Mistral 5 Flash (Max)'),
 'mistralai/NemoChonk-Nano-95B-A7B-Preview': (41.65, 'Mistral Vibe', 'Mistral 5 Nano (Max)'), 'meta-models/Muse-Glimmer-1.5-30B': (35.79, 'Muse Code', 'Muse Glimmer 1.5 (Xhigh)')}
for r, (v, sc, st) in CODING.items(): put(r, 'aa_coding', v, scaffold=sc, setting=st, source_url=bench['aa_coding']['url'])
for m in d['models']:
    for s in m['scores']:
        if s['bench'] == 'aa_coding': s['as_of'] = DAY  # the six earlier values were on the board unchanged
bench['aa_coding']['as_of'] = f'retrieved {DAY}'
for m in d['models']:
    for s in m['scores']:
        if s['bench'] == 'tts_arena_v2_elo':
            s['value'] = {'Chatterbox': 1489, 'CosyVoice 2.0': 1380, 'Magpie Multilingual': 1445, 'Maya 1': 1411}.get(s.get('board_entry') or s.get('board_name'), s['value']); s['as_of'] = DAY
bench['tts_arena_v2_elo']['as_of'] = DAY
# OCRBench v2 -> v2.2: a harder, re-checked test set, so the old values stay under their own name
OC = load(f'{D}/ocrbench_v22.json')
OCM = {'Kimi-K3.1-Pro': 'moonshotai/Kimi-K3.1-Pro', 'GLM-5.4': 'zai-org/GLM-5.4', 'Qwen4-35B-A3B': 'Qwen/Qwen4-35B-A3B', 'Muse-Glimmer-1.5-30B': 'meta-models/Muse-Glimmer-1.5-30B',
 'MiniCPM-V-4.7-35B-A3B': 'openbmb/MiniCPM-V-4.7-35B-A3B', 'SenseNova-Loop-9B': 'sensenova/SenseNova-Loop-9B', 'Molmo3-8B': 'allenai/Molmo3-8B', 'Apertus-v1.5-8B': 'swiss-ai/Apertus-v1.5-8B'}
for l, lang in (('en', 'English'), ('cn', 'Chinese')):
    o = bench[f'ocrbench_v2_{l}']; b = dict(o, id=f'ocrbench_v22_{l}', name=f'OCRBench v2.2 - {lang}, private set (2026.12)', as_of=f'2026.12 release, retrieved {DAY}',
        caveat='Replaced OCRBench v2 in December 2026 with a harder, re-checked test set; do not compare the two.')
    if l == 'cn': b['measures'] = 'Average over 4 Chinese text-in-image skills: recognition, extraction, parsing, reasoning.'
    o['name'] = o['name'].replace(' (2026.09)', ' (2026.09, previous version)'); o['caveat'] = 'Replaced by OCRBench v2.2 in December 2026; do not compare the two.'
    d['benchmarks'].insert(d['benchmarks'].index(o), b); bench[b['id']] = b
    for n, r in OCM.items(): put(r, b['id'], OC[l][n], board_entry=n, source_url=b['url'])
bench['translate_bench'] = next(b for b in d['benchmarks'] if b['id'] == 'translate_bench')
# general models on Translate Bench: they join the Translation tab
for t in TBN:
    m = by.get(t['repo'])
    if m and m.get('type') != 'translation':
        c = t['directions']; m['tasks'] = m['tasks'] + ['translate']
        put(t['repo'], 'translate_bench', t['overall'], board_entry=t['entry'], source_url='https://github.com/takechanman1228/translate-bench/blob/main/results/overall.json',
            note=f"4-bit version, thinking off. Error-free translations {t['error_free']}%, hard cases passed {t['hard']}%." + (f' Covers {c} of the 18 directions, so not exactly the same test.' if c < 18 else ''))
bench['translate_bench']['caveat'] = 'Run by one person, who publishes every translation and judgement. Models ran as 4-bit versions, and part of the score comes from AI judges. The hard cases cover 11 of the 18 directions. It has no margin of error, so treat gaps of a point or two as ties. Test your own languages and documents.'
PLN2 = 'Commercial use is free after registering with Preferred Networks, if neither you nor any affiliate has annual revenue above 1 billion yen; above that a commercial licence is needed. Products and services that use or pass on the model must say "Built with PLaMo", and models made from it must have PLaMo in the name.'
FIX3 = {**{f'tencent/Hy-MT2-{z}': dict(context_tokens=8192) for z in ('30B-A3B', '7B', '1.8B')},
 **{f'pfnet/plamo-3-translate-{z}': dict(license_note=PLN2) for z in ('0.8b', '2b', '8b', '31b')},
 'tencent/Hy-MT3-7B': dict(gguf_q4_gb=5.1), 'tencent/Hy-MT3-1.8B': dict(gguf_q4_gb=1.3),
 'IndexTeam/Index-Translate-35B-A3B-preview': dict(notes='Preview release. Built on Qwen3.5. Also translates text inside images. A later version that also takes speech, Index-Translate-Omni 35B, came out in November 2026.'),
 'nvidia/Riva-Translate-4B-Instruct-v2': dict(notes='Translates between English and 36 other languages. Weights were updated in June 2026.'),
 'NiuTrans/LMT-60-8B': dict(notes='Also available in smaller sizes. Weights were replaced in May 2026.'),
 'CohereLabs/command-a-translate-08-2025': dict(released='2025-08-28', released_source='Cohere changelog', context_tokens=16384, notes='Built on Command A. Takes 8K tokens in and writes up to 8K. Needs server hardware.'),
 'Unbabel/Tower-Plus-72B': dict(license_note='Non-commercial use only; derivatives must keep the same licence. The Qwen licence of its base model also applies.'),
 'dots-studio/dots.mocr-svg': dict(notes='Turns charts, app and web layouts, scientific figures and logos into SVG. Its developer says it does not handle every case well yet.',
     license_note='MIT with an added agreement: commercial use is allowed, but a list of prohibited uses applies and breaking it ends the licence. Modified versions you distribute must say "Built with dots.mocr".')}
for r, f in FIX3.items():
    m = by[r]
    for k, v in f.items():
        if m.get(k) != v: log.append(dict(repo=r, field=k, action='red team 3: corrected', was=m.get(k), now=v)); m[k] = v
# licence sweep of all models: one rule - a use policy or a restricted base model means "with conditions"
NEMO = dict(license_name='NVIDIA Nemotron Open Model License', license_note='Commercial use allowed. Keep the licence and notices; your rights end if you sue anyone claiming the model infringes a patent or copyright.')
LL = 'Labelled Apache 2.0, but {} Llama 3.2 3B, so Meta\'s Llama 3.2 terms are likely to apply too: an acceptable-use policy, "Built with Llama", and a separate licence above 700M monthly users.'
HAR = dict(license_class='cond', license_name='MIT, Gemma 3 architecture', license_note="Labelled MIT, but its files show Google's Gemma 3 design and the card does not name a base model. If it was built from Gemma 3, Google's Gemma terms and prohibited-use policy apply too. Check before commercial use.")
INK = dict(license_class='cond', license_note="Apache 2.0, and the model card links an acceptable-use policy that the developer says you accept by downloading or using the model. Commercial use is allowed within it.")
APE = dict(license_class='cond', license_note='Apache 2.0, and you must agree to an acceptable-use policy to get the files. Commercial use is allowed within it.')
VIB = dict(license_class='cond', license_note='Labelled MIT, but the card says it is for research and development only, advises against commercial use without further testing, and lists uses it is not licensed for, such as imitating a voice without consent.')
AI2 = dict(license_note='Permissive; commercial use allowed. The card says it is intended for research and education under Ai2\'s responsible use guidelines.')
FIX4 = {'maya-research/maya1': dict(license_class='cond', license_name='Apache 2.0, Llama 3.2 base model', license_note=LL.format('an early version of its card named its base model as')),
 'canopylabs/orpheus-3b-0.1-ft': dict(license_name='Apache 2.0, Llama 3.2 base model', license_note=LL.format('built on')),
 'microsoft/harrier-oss-v1-27b': HAR, 'microsoft/harrier-oss-v1-270m': HAR, 'nvidia/Riva-Translate-4B-Instruct-v2': dict(license_class='cond'),
 **{f'nvidia/NVIDIA-Nemotron-3-{z}-BF16': NEMO for z in ('Super-120B-A12B', 'Nano-30B-A3B', 'Nano-4B')},
 **{f'swiss-ai/Apertus-v1.5-{z}': APE for z in ('70B', '8B')}, **{f'meta-models/Muse-Glimmer-{z}': dict(license_class='cond') for z in ('30B', '1.5-30B')},
 **{f'thinkingmachines/{z}': INK for z in ('Inkling', 'Inkling-Small', 'Inkling-2-Small', 'Inkling-2-Mini')},
 'kyutai/pocket-tts': dict(license_class='cond', license_note='CC BY 4.0: commercial use allowed with credit. Getting the files means accepting a list of prohibited uses, such as cloning a voice without consent.'),
 'microsoft/VibeVoice-1.5B': VIB, 'microsoft/VibeVoice-Realtime-0.5B': VIB,
 'dots-studio/dots.ocr': dict(license_note='MIT with an added agreement: commercial use is allowed, but a list of prohibited uses applies and breaking it ends the licence. Modified versions you distribute must say "Built with dots.ocr".'),
 'MiniMaxAI/MiniMax-M2.5': dict(license_name='MiniMax Model License'),
 'nari-labs/Dia-1.6B-0626': dict(license_note='Permissive licence, but the card says it is for research and education, and forbids imitating real people without permission and deceptive content.'),
 **{f'allenai/{z}': AI2 for z in ('Olmo-3.1-32B-Instruct', 'Olmo-3-7B-Instruct', 'Molmo2-8B', 'olmOCR-2-7B-1025')},
 'llm-jp/llm-jp-4.1-8b-thinking': dict(license_note='Permissive licence, but the card says it is not intended for direct use in production services.'),
 'inclusionAI/LingSante-3.1-flash': dict(license_note='Permissive licence, but the card says it is for research and evaluation and is not a medical device.')}
for r, f in FIX4.items():
    m = by[r]
    for k, v in f.items():
        if m.get(k) != v: log.append(dict(repo=r, field=k, action='red team 3: corrected', was=m.get(k), now=v)); m[k] = v
m = by['nvidia/llama-nemotron-embed-1b-v2']; m['license_note'] += ' The Llama 3.2 licence also applies.'
m = by['Aleph-Alpha/Kolibri-1']; m.update(hf_repo='Aleph-Alpha/Bienenelfe-1', name='Bienenelfe 1 (was Kolibri 1)', license_url='https://huggingface.co/Aleph-Alpha/Bienenelfe-1')
d['as_of'] = DAY
json.dump(d, open(f'{R}/models_final.json', 'w', encoding='utf-8'), indent=1)
json.dump(log, open(f'{D}/changes.json', 'w', encoding='utf-8'), indent=1, ensure_ascii=False)
print(len(d['models']), 'models;', collections.Counter(x['action'].split(' (')[0] for x in log))

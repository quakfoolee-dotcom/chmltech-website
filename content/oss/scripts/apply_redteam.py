"""Apply red-team findings (redteam/*.json) to models_merged.json -> models_final.json, and log every change to changes.json.
Run: python3 -I content/oss/scripts/merge_all.py && python3 -I content/oss/scripts/apply_redteam.py"""
import json, os, copy
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # content/oss
d = json.load(open(f'{R}/models_merged.json'))
by = {m['hf_repo']: m for m in d['models']}
log = []
SIMPLE = {'context_tokens', 'released', 'gguf_q4_gb', 'license_class', 'license_note', 'license_url', 'license_id',
          'params_active_b', 'params_total_b', 'legacy', 'hf_downloads_30d', 'notes', 'license_name', 'gated', 'country', 'ollama', 'name'}
DROP = {'Reson8/Rumble-2-Flash'}
skipped = []

def apply(f, src):
    r, fld = f['repo'], f['field']
    if r == '*' or r in DROP: return
    m = by.get(r)
    if m is None: skipped.append((src, r, fld, 'repo not found')); return
    if fld.startswith('scores.'):
        b = fld.split('.', 1)[1]
        cur = [s for s in m['scores'] if s['bench'] == b]
        if not cur: skipped.append((src, r, fld, 'no such score')); return
        c = f.get('correct')
        if c is None:
            m['scores'] = [s for s in m['scores'] if s['bench'] != b]
            log.append(dict(src=src, repo=r, field=fld, action='removed score', was=cur[0]['value'], why=f.get('note', '')))
        elif isinstance(c, (int, float)) and abs(c - float(cur[0]['value'])) < 1e-9:
            cur[0]['note'] = ((cur[0].get('note') or '') + ' ' + f.get('note', '')).strip()[:220]
            log.append(dict(src=src, repo=r, field=fld, action='noted score caveat', why=f.get('note', '')[:120]))
        elif isinstance(c, (int, float)):
            log.append(dict(src=src, repo=r, field=fld, action='changed score', was=cur[0]['value'], now=c, why=f.get('note', '')))
            cur[0]['value'] = c
            if f.get('evidence_url'): cur[0]['source_url'] = f['evidence_url']
        elif isinstance(c, dict):
            for k, v in c.items(): cur[0][k] = v
            log.append(dict(src=src, repo=r, field=fld, action='updated score fields', now=c, why=f.get('note', '')))
        else:
            # text instruction -> attach as a note on the score
            cur[0]['note'] = ((cur[0].get('note') or '') + ' ' + str(c)).strip()[:200]
            log.append(dict(src=src, repo=r, field=fld, action='noted', now=str(c)[:120]))
        return
    if fld == 'hf_repo' or fld not in SIMPLE:
        skipped.append((src, r, fld, 'manual')); return
    c = f.get('correct')
    if fld == 'notes':
        m['notes'] = ((m.get('notes') or '') + ' | Red team: ' + str(c)).strip(' |'); log.append(dict(src=src, repo=r, field=fld, action='note added')); return
    if fld in ('released',) and isinstance(c, str): m['released_source'] = 'Corrected by red team from launch announcement'
    log.append(dict(src=src, repo=r, field=fld, action='set', was=m.get(fld), now=c, why=f.get('note', '')))
    m[fld] = c

for fn in ('facts', 'scores', 'coverage'):
    p = f'{R}/redteam/{fn}.json'
    if not os.path.exists(p): print('missing', p); continue
    rt = json.load(open(p))
    for f in rt.get('findings', []): apply(f, fn)
    for nm in rt.get('missing_models', []):
        if nm['hf_repo'] in by: skipped.append((fn, nm['hf_repo'], 'missing_model', 'already present')); continue
        nm = copy.deepcopy(nm); nm.setdefault('found_by', [fn]); nm['added_by_red_team'] = True
        d['models'].append(nm); by[nm['hf_repo']] = nm; log.append(dict(src=fn, repo=nm['hf_repo'], action='added model'))

# ---- manual decisions ----
for r in DROP:
    if r in by:
        d['models'] = [m for m in d['models'] if m['hf_repo'] != r]; del by[r]
        log.append(dict(src='editor', repo=r, action='removed model', why='fine-tune of Qwen3-ASR-0.6B by a small startup; not an original model'))
om = by.get('hf-audio/omniasr-llm-7b-v2')
if om:
    om['hf_repo'] = 'facebook/omniASR-LLM-7B'; by['facebook/omniASR-LLM-7B'] = by.pop('hf-audio/omniasr-llm-7b-v2')
    om['developer'] = 'Meta'; om['hf_downloads_30d'] = None
    om['notes'] = (om.get('notes') or '') + ' | Listed under Meta\'s official repo; Open ASR Leaderboard scores were run on Hugging Face\'s Transformers port (hf-audio/omniasr-llm-7b-v2) of the same model family.'
    log.append(dict(src='editor', repo='facebook/omniASR-LLM-7B', action='repo switched to official Meta repo'))
kat = by.get('Kwaipilot/KAT-Coder-V2.5-Dev')
if kat: kat['notes'] = (kat.get('notes') or '') + ' | Post-trained by Kwaipilot from Qwen/Qwen3.6-35B-A3B.'
# types for added models so they land in the right tabs
TY = {'Qwen/Qwen3-TTS-12Hz-1.7B-VoiceDesign': 'tts', 'Qwen/Qwen3-TTS-12Hz-0.6B-CustomVoice': 'tts', 'openai/whisper-tiny': 'asr',
      'datalab-to/surya-ocr-2.5': 'document-ocr', 'BAAI/bge-reranker-large': 'reranker'}
for m in d['models']:
    if m['hf_repo'] in TY: m['type'] = TY[m['hf_repo']]
    elif m.get('added_by_red_team') and 'embed' in m['tasks'] and not m.get('type'): m['type'] = 'embedding'
    if m.get('hf_downloads_30d') == 0: m['hf_downloads_30d'] = None
    if m.get('country') == 'USA': m['country'] = 'United States'
    rs = str(m.get('released_source') or '')
    m['released_quality'] = 'pub' if rs and 'repo creation' not in rs.lower() else 'repo'

# ---- manual follow-ups from the scores red team ----
LBURL = 'https://livebench.ai/data/20261106/table.csv'
q = by.get('Qwen/Qwen3.8-2.4T-A95B')
if q:
    have = {x['bench'] for x in q['scores']}
    for b, v in (('lb_overall', 60.9), ('lb_reasoning', 88.2), ('lb_data', 78.4), ('lb_research', 72.8), ('lb_long', 26.6)):
        if b not in have:
            q['scores'].append(dict(bench=b, value=v, source_url=LBURL, as_of='2026-11-06', board_entry='qwen3.8-max (linked by LiveBench to this repo)'))
    log.append(dict(src='scores', repo=q['hf_repo'], action='added LiveBench scores'))
AAR = {1060: 1061, 1022: 1023, 917: 918, 931: 932, 1230: 1231, 1178: 1179, 1104: 1105, 1043: 1044, 1049: 1050, 955: 957}
for m in d['models']:
    for x in m['scores']:
        if x['bench'] == 'aa_speech_arena_elo' and x['value'] in AAR:
            log.append(dict(src='scores', repo=m['hf_repo'], field='scores.aa_speech_arena_elo', action='rounded', was=x['value'], now=AAR[x['value']])); x['value'] = AAR[x['value']]
        if x['bench'] == 'tbench' and 'submitted' in x:
            x['model_release_date_on_board'] = x.pop('submitted')
BN = {
 'aa_hle': 'Artificial Analysis now lists this evaluation as Legacy; values are still published.',
 'aa_tb21': 'Artificial Analysis now lists this evaluation as Legacy.',
 'aa_tbhard': 'Artificial Analysis now lists this evaluation as Legacy.',
 'aa_lcb': 'Artificial Analysis now lists this evaluation as Legacy.',
 'tts_arena_v2_elo': 'Most open models on this board are no longer active in voting, so their ratings are frozen.',
 'omnidocbench': 'Run by OpenDataLab (Shanghai AI Laboratory), which also develops MinerU.',
 'olmocr_bench': 'Run by AllenAI, which also develops olmOCR.',
 'oasr_en_wer': 'Run by Hugging Face.',
}
for b in d['benchmarks']:
    if b['id'] in BN and BN[b['id']] not in b.get('measures', ''):
        b['caveat'] = BN[b['id']]
# OmniDocBench leaders missing from the dataset (facts pulled from the HF API on 2026-11-28)
ODB = 'https://github.com/opendatalab/OmniDocBench'
raw = {x['r']: x for x in json.load(open(f'{R}/redteam/omnidoc_add_raw.json'))}
LIC = {
 'tencent/Youtu-Parsing-Omni': ('other', 'Youtu-Parsing License', 'cond', 'Apache-2.0-style terms with a territorial limit: not intended for use within the European Union. Keep notices when redistributing.', 'https://huggingface.co/tencent/Youtu-Parsing-Omni/blob/main/LICENSE', 'Omni-modal parser; OmniDocBench row "Youtu-Parsing" was updated on 2026-11-26 to this omni-modal 5B release.'),
 'SoMarkAI/OXR-1.0': ('other', 'OXR Open Source License', 'cond', 'Apache-2.0-based. Free commercial use only while total funding and annual revenue stay under set thresholds (revenue under US$2M); above that a commercial licence is needed. Online services must show "SoMark OXR" attribution.', 'https://huggingface.co/SoMarkAI/OXR-1.0/blob/main/LICENSE', ''),
 'XingChen-AGI/TeleOCR': ('apache-2.0', 'Apache 2.0', 'ok', 'Permissive; commercial use allowed.', 'https://www.apache.org/licenses/LICENSE-2.0', ''),
 'ATH-MaaS/OvisOCR2': ('apache-2.0', 'Apache 2.0', 'ok', 'Permissive; commercial use allowed.', 'https://www.apache.org/licenses/LICENSE-2.0', 'Earlier version of OvisOCR3.'),
}
NM = {'tencent/Youtu-Parsing-Omni': 'Youtu-Parsing Omni', 'SoMarkAI/OXR-1.0': 'OXR 1.0', 'XingChen-AGI/TeleOCR': 'TeleOCR', 'ATH-MaaS/OvisOCR2': 'OvisOCR2'}
for r, x in raw.items():
    if r in by: continue
    li = LIC[r]
    m = dict(id=r.split('/')[1].lower(), name=NM[r], hf_repo=r, developer=x['dev'], country=x['country'], tasks=['ocr', 'vision'], type='document-ocr',
             released=x['c'][:10], released_source='HF repo creation date', params_total_b=round(x['p'] / 1e9, 2), params_active_b=None, arch='dense',
             context_tokens=None, modalities_in=['text', 'image'], modalities_out=['text'], reasoning='n/a', license_id=li[0], license_name=li[1],
             license_class=li[2], license_note=li[3], license_url=li[4], gated=bool(x['g']), hf_downloads_30d=x['dl'], hf_likes=x['lk'], ollama=None,
             gguf_q4_gb=None, gguf_q4_source=None, hosted_price_in=None, hosted_price_out=None, hosted_provider=None, legacy=r == 'ATH-MaaS/OvisOCR2',
             video=False, notes=li[5], sources=[f'https://huggingface.co/{r}', ODB], found_by=['scores'], added_by_red_team=True,
             scores=[dict(bench='omnidocbench', value=x['score'], source_url=ODB, as_of='2026-11-26', board_entry=NM[r])], released_quality='repo')
    d['models'].append(m); by[r] = m; log.append(dict(src='scores', repo=r, action='added model (OmniDocBench leader)'))

json.dump(d, open(f'{R}/models_final.json', 'w'), indent=1)
json.dump(dict(changes=log, skipped=skipped), open(f'{R}/changes.json', 'w'), indent=1)
print(len(d['models']), 'models;', len(log), 'changes;', len(skipped), 'skipped')
for s in skipped: print('  skip', s)

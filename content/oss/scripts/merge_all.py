"""Merge the five research files (research/*.json) into models_merged.json; fact disagreements go to conflicts.json."""
import os
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.chdir(R)
import json,collections
CC={'CN':'China','US':'United States','FR':'France','DE':'Germany','KR':'South Korea','JP':'Japan','CA':'Canada','CH':'Switzerland','AE':'UAE','IN':'India','IL':'Israel','GB':'United Kingdom','UK':'United Kingdom','SG':'Singapore','TW':'Taiwan','RU':'Russia','PT':'Portugal','NL':'Netherlands'}
DEV={'Google DeepMind':'Google','Z.ai (Zhipu)':'Z.ai (Zhipu AI)','Meta (Superintelligence Labs)':'Meta'}
def norm(m):
    if m.get('country') in CC: m['country']=CC[m['country']]
    if m.get('developer') in DEV: m['developer']=DEV[m['developer']]
    return m
order=['chat','code','vision','embed','speech']
FACTS=['developer','country','released','params_total_b','params_active_b','arch','context_tokens','license_id','license_class','gated','hf_downloads_30d','gguf_q4_gb']
benches={};models={};conf=[]
for t in order:
    d=json.load(open(f'research/{t}.json'))
    for b in d['benchmarks']:
        b=dict(b);b['task']=t;benches.setdefault(b['id'],b)
    for m in d['models']:
        m=norm(m);r=m['hf_repo']
        if r not in models:
            mm=dict(m);mm['tasks']=sorted(set(m.get('tasks',[])+[t]));mm['found_by']=[t];models[r]=mm;continue
        mm=models[r];mm['found_by'].append(t);mm['tasks']=sorted(set(mm['tasks']+m.get('tasks',[])+[t]))
        for f in FACTS:
            a,b=mm.get(f),m.get(f)
            if a is None and b is not None: mm[f]=b
            elif a is not None and b is not None and a!=b:
                if isinstance(a,(int,float)) and isinstance(b,(int,float)) and abs(a-b)<=0.05*max(abs(a),abs(b),1e-9): continue
                conf.append({'repo':r,'field':f,mm['found_by'][0]:a,t:b})
        have={(s['bench']) for s in mm['scores']}
        mm['scores']+= [s for s in m.get('scores',[]) if s['bench'] not in have]
        for k,v in m.items():
            if k not in mm: mm[k]=v
        if m.get('notes'): mm['notes']=(mm.get('notes') or '')+(' | ['+t+'] '+m['notes'] if m['notes'] not in (mm.get('notes') or '') else '')
        mm['sources']=sorted(set(mm.get('sources',[])+m.get('sources',[])))
out={'as_of':'2026-11-28','benchmarks':list(benches.values()),'models':list(models.values())}
json.dump(out,open('models_merged.json','w'),indent=1)
json.dump(conf,open('conflicts.json','w'),indent=1)
c=collections.Counter(t for m in models.values() for t in m['tasks'])
print(len(models),'models',dict(c),'benches',len(benches),'conflicts',len(conf))
print(collections.Counter(m['license_class'] for m in models.values()))
print('no score',sum(1 for m in models.values() if not m['scores']))
for x in conf: print(x)

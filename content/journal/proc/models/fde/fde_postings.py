"""Forward deployed engineer (FDE) job-opening dataset for Chmltech Online Journal, Vol. 106, Issue 49.

Reads public job-board feeds (Ashby, Greenhouse, Lever), keeps engineering roles whose title says "forward deployed",
merges near-identical descriptions from one employer, and codes each description with keyword rules.
Usage: python3 fde_postings.py            read ./raw (saved feeds) if present, else download, then write the CSV
       python3 fde_postings.py --refresh  download today's feeds first (results will differ from the paper's)
The paper's feeds were read on December 22, 2026. Full descriptions belong to the employers and are not redistributed."""
import collections, csv, datetime, glob, html, json, os, re, statistics as st, subprocess, sys

ASHBY = """openai cohere ramp scaleai harvey sierra decagon elevenlabs langchain writer perplexity notion mistral baseten modal cursor cognition glean hebbia lovable replit distyl anysphere wandb snowflake supabase vanta rogo crusoe llamaindex norm-ai hippocratic-ai adaptive-ml ada abridge clay workos hex deepgram assemblyai openevidence factory braintrust crewai temporal sardine ambiencehealthcare ambience eliseai retool tennr mercor turing invisible poolside reducto unstructured trunktools pylon giga parloa synthesia n8n dust nabla helsing faculty multiverse aleph-alpha camunda sierra-ai legora hightouch rippling plaid zip watershed unify neon spellbook blackforestlabs openrouter lakera cresta blueyonder thinkingmachines physicalintelligence skildai bland vapi tavily exa vercel airtable windsurf warp aisera kognitos tulip augury cognite seeq litmus sightmachine""".split()
GREENHOUSE = """anthropic databricks scaleai gleanwork stripe datadog c3iot addepar cresta samsara figureai xai deepmind moveworks togetherai runwayml intercom shieldai andurilindustries hightouch fireworksai glean arizeai labelbox snorkelai ada verkada coreweave togetherai workato ada18 benchling waabi clio affinity hootsuite 1password vercel airtable gitlab elastic twilio mongodb cloudflare rubrikjobs grafanalabs asanahq dataiku h2oai celonis neo4j redis commure flatironhealth tempus geckorobotics cognite tulip augury sightmachine seeq parloa synthesia assemblyai abridge invisibletech turing sambanovasystems cerebrassystems groq lambda nebius fivetran dbtlabsinc cockroachlabs clickhouse singlestore starburst collibra okta pagerduty newrelic sumologic relativity hebbia imprint instabase abnormalsecurity celestialai chainguard axiom netskope applovin smartsheet benchsci coveo faire wealthsimple tenstorrent xanadu geotab d2l applyboard thinkific trulioo dapperlabs""".split()
LEVER = """palantir mistral cohere anyscale shieldai waabi samsara clio benchsci ada certn thinkific ironclad weride palantir-canada cognite tulip augury sightmachine seeq octoai pigment aledade veeva welocalize 1password matchgroup sonatype clari cohere-ai lyrahealth outreach zoox spotify arcadia rover brillio wealthsimple trulioo jobber neofinancial koho sophos""".split()
URLS = {"ash": "https://api.ashbyhq.com/posting-api/job-board/%s?includeCompensation=true",
        "gh": "https://boards-api.greenhouse.io/v1/boards/%s/jobs?content=true", "lev": "https://api.lever.co/v0/postings/%s?mode=json"}


def download():
    os.makedirs("raw", exist_ok=True)
    for k, names in (("ash", ASHBY), ("gh", GREENHOUSE), ("lev", LEVER)):
        for n in names:
            f = f"raw/{k}_{n}.json"
            code = subprocess.run(["curl", "-s", "-m", "60", "-o", f, "-w", "%{http_code}", URLS[k] % n], capture_output=True, text=True).stdout
            if code != "200" and os.path.exists(f): os.remove(f)


def strip(h):
    h=html.unescape(html.unescape(h or '')); h=re.sub(r'<(br|/p|/li|/h\d|/div)[^>]*>','\n',h); h=re.sub(r'<[^>]+>',' ',h); h=h.replace('\xa0',' ')
    return re.sub(r'[ \t]+',' ',h)

NOT=r'product manager|manager|director|head of|\blead,|engineering lead|\bintern(?:ship)?\b|pre-sales|value engineer|banker|strategist|researcher|accelerator|recruit|scientist|equity research|analyst|deployment lead|vp\b|designer|counsel'
# roles read and removed by hand: the title says engineer but the ad asks for sales, finance or procurement experience
HAND = {("harvey", "Forward Deployed Finance Engineer, Buyout"), ("harvey", "Forward Deployed Finance Engineer, Real Estate"),
        ("assemblyai", "Forward Deployed Engineer, Onboarding"), ("zip", "AI Forward Deployed Engineer - Applied AI"),
        ("zip", "AI Forward Deployed Engineer - Procurement")}
def eng(t): return re.search(r'engineer|developer|\bFDE\b|\bSWE\b',t,re.I) and not re.search(NOT,t,re.I)

P={
'Python':r'\bpython\b','TypeScript or JavaScript':r'typescript|javascript|\breact\b|node\.?js','Java, C++, Go, Rust or Scala':r'\bjava\b|c\+\+|\bgolang\b|\bgo\b(?=[,/) ]+(?:or|and|java|python|rust|c\+\+|typescript|etc))|\brust\b|\bscala\b','SQL':r'\bsql\b|postgres',
'LLMs or generative AI':r'\bllms?\b|large language model|generative ai|\bgen ?ai\b|foundation model','AI agents':r'\bagents?\b|\bagentic\b','RAG or retrieval':r'\brag\b|retrieval','Evaluation (evals)':r'\bevals?\b|(?<!several )(?<!technical )(?<!customer )(?<!product )(?<!enterprise )\bevaluations?\b(?! of (?:the )?(?:candidate|vendor))|evaluat(?:e|ing)\b[^.\n]{0,50}(?:\bagents?\b|\bllms?\b|\bai\b|their behavio|model)','MCP':r'\bmcp\b|model context protocol',
'Cloud platform':r'\baws\b|\bgcp\b|\bazure\b|google cloud|cloud (?:platform|environment|infrastructure|service|provider)','Containers or infrastructure as code':r'kubernetes|\bk8s\b|docker|terraform|\bhelm\b|infrastructure[- ]as[- ]code','Integration, APIs or data pipelines':r'integrat|\bapis?\b|data pipeline|\betl\b|\belt\b',
'Security or access control':r'\bsso\b|\brbac\b|\biam\b|soc ?2|hipaa|fedramp|least[- ]privilege|security (?:requirement|review|control|architecture|constraint|model|engineering|clear(?!ance))|secure (?:deploy|environment|integration|architecture)|network(?:ing)? (?:security|architecture)|air[- ]gapped|regulated',
'Direct work with customers':r'customer|client','Customer-facing or consulting background':r'customer[- ]facing|client[- ]facing|(?:consulting|consultant|solutions? engineer\w*|solutions? architect\w*|professional services)[^.\n]{0,60}(?:experience|background|role)|experience[^.\n]{0,80}(?:with|for|alongside|directly) (?:enterprise |external |technical )?(?:customers|clients)',
'Communication':r'communicat','Travel required or expected':r'(?!x)x','Degree mentioned':r"bachelor|master['’]s|\bmsc\b|masters or phd|\bph\.?d|\bdegree(?! of)",
'Feedback to product':r'product (?:team|roadmap|feedback|development|engineering|direction)|feedback (?:loop )?(?:to|into)|roadmap|core (?:product|platform)|reusable|generaliz','Variable or on-target pay':r'\d[\d,kK]* ?(?:USD |GBP )?OTE|eligible (?:to earn|for)[^.]{0,60}(?:commission|incentive compensation)|\bquota\b','Security clearance or citizenship':r'clearance|u\.?s\.? citizen'}
HEAD=r"(what we(?:'|’)?(?:re| are)? look(?:ing)? for|what we are looking for|qualifications|you might thrive|requirements|what you(?:'|’)?(?:ll| will)? (?:need|bring)|who you are|you may be a (?:good|great) fit|what we (?:require|value)|must[- ]have|about you|you have|your (?:background|experience|profile)|you(?:'|’)?(?:re| are) a (?:good|great|strong) fit|ideal candidate|you might excel|minimum|you(?:'|’)ll (?:bring|need)|skills|we(?:'|’)d love|you should have|you could be|who we(?:'|’)?re looking for|good fit|what makes you|you bring)"
STOP=(r"\n[^\n]{0,30}(?:compensation|salary|pay range|base pay|benefits|perks|what we offer|we offer|why join|why you|life at palantir|our commitment|equal opportunity|equal employment|"
      r"recruit\w* (?:fraud|scam|imperson)|privacy|how we hire|our (?:recruiting )?process|interview process|logistics|full-time (?:employees|benefits)|location and travel)"
      r"|\n\s*about (?!you)\w+|equal opportunity|(?:verify|unsure about|all|discontinue) (?:a )?communications?|posted on the \w+ careers page|the (?:annual|expected|estimated|base|us)? ?(?:base )?salary range|provides? (?:reasonable )?accommodation|accommodations")
def req(t):
    b=len(t)*.2
    for m in re.finditer(r'(?:^|\n)[^\n]{0,40}?'+HEAD+r'[^\n]{0,60}',t,re.I):
        if m.start()>=b:
            r=t[m.start():]; e=re.search(STOP,r[250:],re.I)      # stop at pay, benefits, company and fraud-warning text
            return r[:250+e.start()] if e else r
    return None
def travel(t):
    return any(re.search(r'customer|client|site|\d ?%|up to|willing|requir|abilit|as needed|comfortable|expect|travel-?ready|frequent|occasional',x,re.I) and not re.search(r'insurance|budget|stipend|offsite|off-site|benefit|allowance|perk|vacation|voucher',x,re.I) for x in re.findall(r'[^.\n]*\btravel[^.\n]*',t,re.I))

def years(t):
    m=re.findall(r'(\d{1,2})\s*(?:\+|plus)?\s*(?:(?:-|–|—|to)\s*(\d{1,2})\s*\+?)?\s*(?:years|yrs)(?![^.\n]{0,12}(?:ago|old))([^.\n]{0,90})',t,re.I)
    v=[int(a) for a,b,c in m if 0<=int(a)<=15 and not re.search('audio|innovation',c) and re.search(r'experience|engineer|work|building|develop|industry|professional|software|in |of ',c,re.I)]
    return v[0] if v else None
def money(s,txt):
    s='\n'.join(l for l in (s or '').splitlines() if not (l.startswith('[CANADA]') and 'CA$' not in l))   # a Canada tier without a stated currency is left out
    # US$ only from structured comp or posting text
    def rng(x):
        out=[]
        for m in re.finditer(r'(CA\$|A\$|S\$|C\$|£|€|US\$|\$)\s?(\d{2,3}(?:,\d{3})|\d{2,3}(?:\.\d)?\s?[kK])(?:\.00)?(?:\s*(?:USD|CAD|per year|annually))?\s*(?:-|–|—|to)\s*(?:CA\$|C\$|US\$|\$|£|€)?\s?(\d{2,3}(?:,\d{3})|\d{2,3}(?:\.\d)?\s?[kK])(?:\.00)?\s*(USD|CAD|AUD|SGD)?',x):
            f=lambda z: float(z.lower().replace('k','').replace(',',''))*(1000 if 'k' in z.lower() else 1)
            c=m[1]; c={'US$':'$','C$':'CA$'}.get(c,c); 
            if m[4] in('CAD','AUD','SGD'): c=m[4]
            lo,hi=f(m[2]),f(m[3])
            if 60000<=lo<=hi<=700000: out.append((c,lo,hi))
        return out
    m=re.match(r'(\d+)-(\d+) (\w+)',s or '')
    if m: return [({'USD':'$','CAD':'CA$'}.get(m[3],m[3]),float(m[1]),float(m[2]))]
    return rng(s or '') or rng(txt)


def main():
    if "--refresh" in sys.argv or not os.path.isdir("raw"): download()
    rows=[];boards=0;alljobs=0
    for f in sorted(glob.glob('raw/*.json')):
        k,c=f[4:-5].split('_',1)
        try: d=json.load(open(f))
        except: continue
        J=d if isinstance(d,list) else d.get('jobs',[])
        if not J: continue
        boards+=1; alljobs+=len(J)
        for j in J:
            t=(j.get('title') or j.get('text') or '').replace('\xa0',' ').strip()
            if not re.search(r'forward[- ]deployed',t,re.I): continue
            if k=='ash':
                loc=[j.get('location') or '']+[x.get('location','') for x in j.get('secondaryLocations',[])]
                txt=j.get('descriptionPlain') or strip(j.get('descriptionHtml')); comp='\n'.join(f"{'[CANADA] ' if 'canad' in (x.get('title') or '').lower() else ''}{x.get('tierSummary') or ''}" for x in (j.get('compensation') or {}).get('compensationTiers',[])) or (j.get('compensation') or {}).get('compensationTierSummary') or ''
                url=j['jobUrl']; date=j.get('publishedAt','')[:10]
            elif k=='gh':
                loc=[j['location']['name']]; txt=strip(j.get('content')); comp=''; url=j['absolute_url']; date=(j.get('first_published') or j.get('updated_at') or '')[:10]
            else:
                cat=j.get('categories',{}); loc=cat.get('allLocations') or [cat.get('location','')]
                txt=(j.get('descriptionPlain') or '')+'\n'+'\n'.join(x['text']+'\n'+strip(x['content']) for x in j.get('lists',[]))+'\n'+(j.get('additionalPlain') or '')
                sr=j.get('salaryRange') or {}; comp=f"{sr.get('min')}-{sr.get('max')} {sr.get('currency')}" if sr else ''
                url=j['hostedUrl']; date=datetime.datetime.fromtimestamp(j['createdAt']/1000, datetime.timezone.utc).strftime('%Y-%m-%d')
            rows.append(dict(board=k,company=c,title=t,loc='; '.join(x for x in loc if x),comp=comp,date=date,url=url,text=txt))
    E=[r for r in rows if eng(r['title']) and (r['company'], r['title']) not in HAND]
    U=[]
    for r in E:
        w=set(re.findall(r'[a-z]{4,}',r['text'].lower()))
        for u in U:
            if u['company']==r['company'] and len(w&u['w'])/max(1,len(w|u['w']))>=.85:
                u['n']+=1; u['locs'].append(r['loc']); u['urls'].append(r['url']); u['comps'].append(r['comp']); u['texts'].append(r['text']);break
        else: U.append(dict(r,w=w,n=1,locs=[r['loc']],urls=[r['url']],comps=[r['comp']],texts=[r['text']]))
    for u in U:
        t=u['text']; u['f']={k:bool(re.search(p,t,re.I)) for k,p in P.items()}; u['f']['Travel required or expected']=travel(t)
        R=req(t); u['req']=R; u['fr']={k:bool(re.search(p,R or '',re.I)) for k,p in P.items()}; u['yrs']=years(t)
        tr=[max(int(x) for x in re.findall(r'(\d{1,3})\s?%',s)) for s in re.findall(r'[^.\n]*travel[^.\n]*',t,re.I) if re.findall(r'(\d{1,3})\s?%',s)]
        u['travel']=max(tr) if tr else None
        us=[x for c,tt in zip(u['comps'],u['texts']) for x in money(c,tt) if x[0]=='$']; u['us']=(min(x[1] for x in us),max(x[2] for x in us)) if us else None
    keys=[k for k in P if k!='Travel required or expected']
    with open("fde_postings_coded.csv","w",newline="",encoding="utf-8") as fh:
        w=csv.writer(fh); w.writerow(["employer","title","openings","locations","first_posted","url","min_years","max_travel_pct","usd_low","usd_high","has_requirements_section"]+["any: "+k for k in P]+["req: "+k for k in keys])
        for u in U: w.writerow([u['company'],u['title'],u['n']," | ".join(dict.fromkeys(u['locs'])),u['date'],u['urls'][0],"" if u['yrs'] is None else u['yrs'],u['travel'] or "",int(u['us'][0]) if u['us'] else "",int(u['us'][1]) if u['us'] else "",int(bool(u['req']))]+[int(u['f'][k]) for k in P]+[int(u['fr'][k]) for k in keys])
    R=[u for u in U if u['req']]
    print(f"{boards} boards, {alljobs} jobs, {len(rows)} forward-deployed titles, {len(E)} engineering openings, {len(U)} distinct descriptions, {len({u['company'] for u in U})} employers; {len(R)} with a candidate section")
    for k in keys: print(f"  {k:42s} any {sum(u['f'][k] for u in U)/len(U):4.0%}   candidate section {sum(u['fr'][k] for u in R)/len(R):4.0%}")
    print("  travel required or expected", f"{sum(u['f']['Travel required or expected'] for u in U)/len(U):.0%}")
    y=[u['yrs'] for u in U if u['yrs'] is not None]; tv=[u['travel'] for u in U if u['travel']]; p=[u['us'] for u in U if u['us']]
    print("  minimum years: n", len(y), "median", st.median(y), "| travel %: n", len(tv), "median", st.median(tv), "at 50 or more", sum(x>=50 for x in tv))
    print("  US$ pay: n", len(p), "median low", st.median(a for a,b in p), "high", st.median(b for a,b in p), "midpoint", st.median((a+b)/2 for a,b in p))


if __name__ == "__main__":
    main()

"""AI Leadership series, Part 2: a one-page AI strategy (priorities, use cases, value vs feasibility matrix, the page itself)."""
from ailcommon import (Fig, callout, stats, plink, cite, C, CASE)

SLUG = "one-page-ai-strategy-for-smes"
TITLE = "A One-Page AI Strategy for SMEs: Pick the Right Use Cases and Say No to the Rest"
DESC = ("Write an AI strategy that fits on one page: start from business priorities, score use cases on value and feasibility "
        "with an interactive matrix, and set the guardrails.")
TAGS = ["AI strategy", "one-page AI strategy", "AI use cases", "value vs feasibility", "AI prioritization", "SME AI plan", "AI roadmap"]
READ = 11
NEEDS_ECON_JS = False

f = Fig()

# Coastline Supply's candidate use cases: (name, workflow, value 1-5, feasibility 1-5)
UC = [("Quote drafting from past quotes", "Sales", 5, 4), ("Order entry from emailed POs", "Operations", 4, 4),
      ("Invoice matching (AP)", "Finance", 3, 4), ("Email tidy-up and replies", "Everyone", 2, 5),
      ("Demand forecasting by item", "Purchasing", 5, 2), ("Product data clean-up", "Purchasing", 3, 3),
      ("Website chatbot for customers", "Sales", 2, 2), ("Collections reminders", "Finance", 3, 5)]

T_PAT = f.table(
    ["What AI does well", "Typical SME workflow", f"{CASE} example"],
    [["Draft text from examples", "Quotes, proposals, replies, job ads", "First draft of a quote from the three most similar past quotes"],
     ["Extract data from documents", "Purchase orders, invoices, packing slips, forms", "Read emailed POs and fill the order screen for a person to check"],
     ["Classify and route", "Support emails, leads, expense coding", "Sort the shared inbox into orders, quotes, complaints and spam"],
     ["Summarize and search", "Contracts, manuals, meeting notes, policies", "Answer staff questions from supplier catalogues and price lists"],
     ["Forecast and spot patterns", "Demand, cash, maintenance, churn", "Flag items likely to stock out and customers who stopped ordering"],
     ["Act across systems (agents)", "Multi-step admin work", "Later: chase overdue invoices end to end, with approval before sending"]],
    "Six things today's AI does well, with examples. Most first projects use the first four.", num_cols=[], cls="prose")

T_IND = f.table(
    ["Industry", "Common quick wins", "Common big bets", "Watch out for"],
    [["Manufacturing", "Quote and RFQ drafting, work-instruction search, maintenance log summaries", "Scheduling, demand forecasting, vision inspection", "Messy routings and bills of materials; shop-floor data on paper"],
     ["Wholesale and distribution", "Order entry from emailed POs, quote drafting, supplier catalogue search", "Demand forecasting, dynamic pricing, slotting", "Item master quality; customer-specific prices in spreadsheets"],
     ["Construction and trades", "Estimate drafting from past jobs, daily-report summaries, bid document search", "Schedule risk prediction, takeoff from drawings", "Drawings and specs that change; safety-critical decisions"],
     ["Professional services", "Proposal and report drafting, meeting notes, document search", "Knowledge assistant over past work, pricing analysis", "Client confidentiality; professional liability for wrong advice"],
     ["Retail and e-commerce", "Product descriptions, customer-email drafting, review summaries", "Personalized offers, demand planning", "Customer-facing answers; personal information"]],
    "Where SME AI projects commonly start, by industry. A starting point for your list, not a substitute for scoring your own.", num_cols=[], cls="prose")

T_WHY = f.table(
    ["#", "Use case", "Value", "Feasibility", f"Why {CASE} scored it this way"],
    [["1", "Quote drafting from past quotes", "5", "4", "Directly drives the top priority (win more quotes); five years of quotes in the ERP; a person still approves every quote"],
     ["2", "Order entry from emailed POs", "4", "4", "Drives order accuracy; most POs arrive as PDFs in a few standard layouts; needs the ERP connection"],
     ["3", "Invoice matching (AP)", "3", "4", "Saves time but is not a stated priority; the accounting system already does part of it"],
     ["4", "Email tidy-up and replies", "2", "5", "Easy with any business AI tool, but no measurable effect on the priorities"],
     ["5", "Demand forecasting by item", "5", "2", "Supports flat inventory with growth, but item data has duplicates and gaps"],
     ["6", "Product data clean-up", "3", "3", "Mostly a manual project; AI can help suggest matches but cannot decide them"],
     ["7", "Website chatbot for customers", "2", "2", "Few customers asked for it; wrong answers could make the company liable"],
     ["8", "Collections reminders", "3", "5", "Easy and useful for cash, but collections are not a problem today"]],
    f"How {CASE} scored its eight candidates. The reasons matter more than the numbers: they are what you revisit each quarter.", num_cols=[2, 3], cls="prose")

T_SCORE = f.table(
    ["Score 1 to 5", "Value: how much it matters", "Feasibility: how ready you are"],
    [["Ask", "Does it move one of your two or three priorities?", "Is the data there, digital and reasonably clean?"],
     ["Ask", "How often does the work happen, and how much time or error is in it?", "Is the process stable and written down, or different every time?"],
     ["Ask", "Can you measure the result (hours, errors, days, sales)?", "Can an off-the-shelf tool do it, or would you have to build?"],
     ["Ask", "Would customers or staff notice the difference?", "Is the risk low enough with a person checking the output?"],
     ["Ask", "", "Is there a manager who wants to own it?"]],
    "How to score each use case. Give each side one score from 1 (low) to 5 (high) after talking through its questions.", num_cols=[], cls="prose")

PAGE = f.table(
    ["Section of the page", f"{CASE}, 2027"],
    [["1. Business priorities (from your business plan)", "Win more quotes (respond same day); cut order errors below 1%; keep inventory flat while sales grow 8%"],
     ["2. AI use cases we will do, with an owner", "Quote drafting (sales manager); order entry from emailed POs (operations manager). Easy extras such as email replies and collections reminders: staff may use the approved business AI tool within the guardrails"],
     ["3. What we will not do yet, and why", "Website chatbot (risk and low value). Demand forecasting is a big bet: clean the item data first (starts in Q2), then revisit forecasting in Q3"],
     ["4. Guardrails", "Business accounts only; no customer pricing or personal data in consumer tools; a person approves every quote, order and customer email"],
     ["5. Budget and payback test", "Up to $30,000 in year one for the two pilots, plus a separate training budget; each pilot must show a 12-month payback on measured numbers before it scales"],
     ["6. People and skills", "No layoffs from these pilots; two AI champions in inside sales; one hour a week of practice time for the pilot teams"],
     ["7. Measures and review dates", "Quote turnaround, quote win rate, order error rate, hours per order, days sales outstanding; review the first Monday of each month"]],
    f"{CASE}'s one-page AI strategy. The left column is the template; copy it for your own business.", num_cols=[], cls="prose ail-page")

MATRIX = """
<section class="calc ail-mx" id="ail2-mx" aria-label="AI use-case matrix">
<p class="calc-t">Interactive: rank AI use cases on value and feasibility</p>
<p class="calc-i">The chart starts with """ + CASE + """'s eight candidates. Change any score and the point moves. Use <b>Start my own list</b> to type your own use cases. Nothing is saved or sent.</p>
<div class="presets"><span>Load:</span><button type="button" data-mx="ex" class="on">""" + CASE + """ example</button><button type="button" data-mx="blank">Start my own list</button></div>
<div class="ail-mx-grid">
<div class="ail-mx-chart"><svg id="ail2-svg" viewBox="0 0 420 420" role="img" aria-label="Use cases plotted by value (up) and feasibility (right)"></svg></div>
<div class="ail-mx-tbl"><table><thead><tr><th scope="col">#</th><th scope="col">Use case</th><th scope="col">Value</th><th scope="col">Feasibility</th></tr></thead><tbody id="ail2-rows"></tbody></table>
<div class="ail-mx-sum" id="ail2-sum" aria-live="polite"></div></div>
</div>
</section>"""

BODY = f"""
<p class="lead">An AI strategy for a small business does not need forty slides. It needs one page that says which problems AI will work on, which it will not, what the rules are, what it may cost and how you will know it worked. If the page cannot be read in two minutes, your team will not use it.</p>
<p>This is Part 2 of the AI Leadership series. {plink(1, 'Part 1')} set out the five decisions only the owner can make. This part turns the first one, <em>where</em>, into a page you can share, with an interactive matrix for ranking use cases. {plink(3, 'Part 3')} then puts numbers on the budget and payback.</p>

<h2>Why one page, and why start from the business</h2>
<p>Most AI plans fail in one of two ways: they start from a tool ("we should use Copilot") or they list every idea anyone had. Both skip the question that matters: what is the business trying to achieve this year? McKinsey's 2026 survey found that the firms getting real profit from AI are far more likely to have redesigned specific workflows around it, about three-quarters of high performers against about a quarter of others{cite('mck26')}. You cannot redesign a workflow you have not chosen.</p>
<p>Research on pilots also suggests where to look. MIT's NANDA study found that budgets lean toward sales and marketing tools, where results are easy to show, while stronger returns often came from back-office work such as cutting outsourced processing and agency costs{cite('bdw_nanda')}. For an SME, "boring" processes like order entry and invoice matching are often the best first bets.</p>

<h2>Step 1: write down two or three business priorities</h2>
<p>Take them from your business plan or budget, not from an AI brochure. Good priorities are specific and measurable: respond to quotes the same day, cut order errors in half, collect cash ten days faster, grow sales without adding office staff. If you are not sure what yours are, our <a href="../digital-assessment.html">Digital Assessment</a> asks about the problems behind them.</p>

<h2>Step 2: list the workflows behind each priority, and what AI could do in them</h2>
<p>For each priority, name the workflows that drive it and where the time, errors or delays sit. Then ask which of the following AI patterns fits. Statistics Canada's surveys show text and data analytics are the commonest AI uses in Canadian businesses today{cite('sc_cbs_q2')}, and they cover most good first projects.</p>
{T_PAT}
<p>Aim for six to ten candidates. More than that, and you are listing ideas rather than choosing. If you are stuck, this table shows where SME projects commonly start in different industries.</p>
{T_IND}
<h3>Run it as a two-hour workshop</h3>
<p>Steps 2 and 3 work best as one meeting with the owner and the managers who run the main workflows, and one or two people who do the work every day.</p>
<ol>
<li><b>15 minutes:</b> the owner states the two or three priorities and the guardrails from {plink(1, 'Part 1')}.</li>
<li><b>30 minutes:</b> each manager names the workflows behind each priority and where time, errors or delays sit.</li>
<li><b>30 minutes:</b> match each pain point to an AI pattern; write each candidate on its own card.</li>
<li><b>30 minutes:</b> score value and feasibility together; disagreements are useful, so note the reason for each score.</li>
<li><b>15 minutes:</b> agree the quick wins, the owners, the not-yet list and the date to share the page.</li>
</ol>

<h2>Step 3: score each candidate on value and feasibility</h2>
<p>Score each use case twice, from 1 to 5. <b>Value</b> is how much it moves a priority. <b>Feasibility</b> is how ready you are to do it now. Score with the people who do the work; they know where the data is messy and the process is different every time.</p>
{T_SCORE}
<p>Then plot them. The top-right corner holds your <b>quick wins</b>: high value, ready now. Top-left are <b>big bets</b>: valuable but not ready, usually because the data or process needs work first. Bottom-right are <b>easy extras</b>: let staff use general AI tools for these within your rules, but do not spend project money on them. Bottom-left: <b>park</b> them.</p>
{MATRIX}
<p>In {CASE}'s case, quote drafting and order entry from emailed purchase orders land in the quick-win corner. Demand forecasting is the most valuable idea of all but sits in big bets: item data is inconsistent and the history has gaps, so the right first step is a data clean-up, not an AI tool. The website chatbot scores low on both: few customers asked for it, and after the <em>Moffatt v. Air Canada</em> decision{cite('moffatt')} the owner was not willing to let AI answer customers unsupervised yet.</p>
{T_WHY}
{callout('Rule of thumb', '<p>Pick no more than two or three quick wins for the first six months, each with a named owner. One success that the team can see beats five pilots nobody finishes. Big bets go on the page too, with the groundwork they need, so people know they were not forgotten.</p>', 'key')}

<h2>Step 4: write the page</h2>
<p>The page has seven short sections. Here is {CASE}'s version. Copy the left column as your template.</p>
{PAGE}
<p>Two sections are worth a second look. <b>What we will not do yet</b> is the most useful line on the page: it stops a parade of new tool requests and tells people their idea was considered. <b>Guardrails</b> turns Part 1's risk decision into rules anyone can follow; {plink(4, 'Part 4')} expands them into a short AI policy.</p>

<h2>Step 5: share it, then review it every quarter</h2>
<p>Walk the team through the page in 20 minutes. Ask each owner to come back in two weeks with a baseline: today's hours, errors or days for their workflow. Without a baseline, no one will be able to say later whether the pilot worked. Review the page every quarter: move use cases between corners as data and processes improve, and add new candidates as the business changes.</p>

<h2>Common mistakes</h2>
<ul>
<li><b>Starting with a tool.</b> Licences are easy to buy and hard to turn into results. Start from a priority.</li>
<li><b>Too many pilots.</b> Each one needs an owner, a baseline and attention. Two or three is plenty for a 25-person firm.</li>
<li><b>Ignoring feasibility.</b> A valuable idea with messy data becomes an expensive data project with an AI label. Fix the data first and say so.</li>
<li><b>Building when you could buy.</b> For most SMEs, a well-chosen product configured to your process is faster and safer than a custom build; vendor and partner projects reached deployment about twice as often as internal builds in the MIT study{cite('bdw_nanda')}. Our <a href="../ai-tools.html">AI Tools Landscape</a> compares the options by category.</li>
<li><b>No "not yet" list.</b> Without it, every new idea reopens the strategy.</li>
</ul>

<h2>Common questions</h2>
<h3>What if everything looks like a quick win?</h3>
<p>Then the scoring was too generous. Ask the feasibility questions again with the people who do the work, and check whether each idea really moves one of your priorities. Even among genuine quick wins, start with no more than three.</p>
<h3>Should AI agents be in the strategy?</h3>
<p>Only where a use case needs one. An agent that acts across systems is a later step for most SMEs, once a simpler version of the same workflow has proved itself with a person checking each output. {plink(7, 'Part 7')} covers how to decide how much autonomy to give.</p>
<h3>How is this different from a digital strategy?</h3>
<p>It is part of one. Many good AI use cases depend on basics such as a working ERP, clean data and documented processes. If the scoring keeps showing low feasibility, the real first project may be digital rather than AI; our <a href="../digital-assessment.html">Digital Assessment</a> helps with that.</p>
<h3>Who should see the page?</h3>
<p>Everyone. It contains no secrets, and staff who can see what AI is for, and what it is not for, are less anxious and more useful. Keep the budget line general if you prefer.</p>

<h2>Key takeaways</h2>
<ul>
<li>Start from two or three business priorities, not from tools.</li>
<li>List the workflows behind them and match each to an AI pattern: draft, extract, classify, summarize, forecast or act.</li>
<li>Score each candidate on value and feasibility; start with quick wins and name the groundwork for big bets.</li>
<li>Fit it on one page: priorities, use cases with owners, what you will not do, guardrails, budget, people and measures.</li>
<li>Measure a baseline before every pilot and review the page each quarter.</li>
</ul>
<p><b>Next:</b> {plink(3, 'Part 3, Budgeting for AI')} adds up what {CASE}'s quick wins really cost, including the hidden costs, and shows how to set the payback test.</p>
"""

import json as _json
SCRIPT = """
var box=document.getElementById('ail2-mx'); if(!box) return;
var EX=""" + _json.dumps([[n, v, fz] for n, _w, v, fz in UC]) + """;
var data=EX.map(function(r){return r.slice()});
var svg=document.getElementById('ail2-svg'), rows=document.getElementById('ail2-rows'), sum=document.getElementById('ail2-sum');
var NS='http://www.w3.org/2000/svg';
function el(t,a,txt){var e=document.createElementNS(NS,t);for(var k in a)e.setAttribute(k,a[k]);if(txt!=null)e.textContent=txt;return e}
var X0=56,X1=404,Y0=16,Y1=364; function px(v){return X0+(v-0.5)/5*(X1-X0)} function py(v){return Y1-(v-0.5)/5*(Y1-Y0)}
function quad(r){var hv=r[1]>=3.5,hf=r[2]>=3.5;return hv&&hf?'Quick win':hv?'Big bet':hf?'Easy extra':'Park'}
function draw(){svg.textContent='';
 var mx=px(3.5),my=py(3.5);
 svg.appendChild(el('rect',{x:mx,y:Y0,width:X1-mx,height:my-Y0,fill:'#e3f3f1'}));
 svg.appendChild(el('rect',{x:X0,y:Y0,width:mx-X0,height:my-Y0,fill:'#fff4e5'}));
 svg.appendChild(el('rect',{x:mx,y:my,width:X1-mx,height:Y1-my,fill:'#f2f5fa'}));
 svg.appendChild(el('rect',{x:X0,y:my,width:mx-X0,height:Y1-my,fill:'#f6f6f6'}));
 [['Quick wins',X1-8,Y0+18,'end','#0a5f59'],['Big bets',X0+8,Y0+18,'start','#8a5300'],['Easy extras',X1-8,Y1-10,'end','#0b2545'],['Park',X0+8,Y1-10,'start','#5b6676']].forEach(function(q){svg.appendChild(el('text',{x:q[1],y:q[2],'text-anchor':q[3],'font-size':13,'font-weight':700,fill:q[4]},q[0]))});
 for(var i=1;i<=5;i++){svg.appendChild(el('text',{x:px(i),y:Y1+18,'text-anchor':'middle','font-size':12,fill:'#5b6676'},i));svg.appendChild(el('text',{x:X0-10,y:py(i)+4,'text-anchor':'end','font-size':12,fill:'#5b6676'},i))}
 svg.appendChild(el('line',{x1:X0,y1:Y1,x2:X1,y2:Y1,stroke:'#8a94a6'}));svg.appendChild(el('line',{x1:X0,y1:Y0,x2:X0,y2:Y1,stroke:'#8a94a6'}));
 svg.appendChild(el('text',{x:(X0+X1)/2,y:Y1+40,'text-anchor':'middle','font-size':13,'font-weight':700,fill:'#1d2733'},'Feasibility: ready to do it now →'));
 var t=el('text',{x:16,y:(Y0+Y1)/2,'text-anchor':'middle','font-size':13,'font-weight':700,fill:'#1d2733',transform:'rotate(-90 16 '+(Y0+Y1)/2+')'},'Value to the business →');svg.appendChild(t);
 var cnt={},idx={};data.forEach(function(r){if(String(r[0]).trim()){var k=r[1]+'_'+r[2];cnt[k]=(cnt[k]||0)+1}});
 data.forEach(function(r,i){if(!String(r[0]).trim())return;var k=r[1]+'_'+r[2],n=idx[k]||0;idx[k]=n+1;
  var per=Math.min(cnt[k],3),row=Math.floor(n/3),col0=n%3,inRow=Math.min(per,cnt[k]-row*3);
  var cx=px(r[2])+(col0-(inRow-1)/2)*26,cy=py(r[1])+row*26;cx=Math.max(X0+14,Math.min(X1-14,cx));cy=Math.max(Y0+14,Math.min(Y1-14,cy));
  var q=quad(r),col=q==='Quick win'?'#0e7f78':q==='Big bet'?'#b86f00':q==='Easy extra'?'#3d6fb6':'#8a94a6';
  var g=el('g',{});g.appendChild(el('circle',{cx:cx,cy:cy,r:12,fill:col,stroke:'#fff','stroke-width':2}));g.appendChild(el('text',{x:cx,y:cy+4.5,'text-anchor':'middle','font-size':12,'font-weight':700,fill:'#fff'},i+1));
  g.appendChild(el('title',{},(i+1)+'. '+r[0]+': value '+r[1]+', feasibility '+r[2]+' ('+q+')'));svg.appendChild(g)});
 var by={};data.forEach(function(r,i){if(!String(r[0]).trim())return;var q=quad(r);(by[q]=by[q]||[]).push((i+1)+'. '+r[0])});
 sum.innerHTML=['Quick win','Big bet','Easy extra','Park'].map(function(q){return by[q]?'<p><b>'+q+(by[q].length>1&&q!=='Park'?'s':'')+':</b> '+by[q].map(function(s){return s.replace(/[&<>]/g,function(c){return {'&':'&amp;','<':'&lt;','>':'&gt;'}[c]})}).join('; ')+'</p>':''}).join('')||'<p class="muted">Type a use case and score it to see it on the chart.</p>'}
function sel(i,j,v){var s='<select data-i="'+i+'" data-j="'+j+'" aria-label="'+(j===1?'Value':'Feasibility')+' for use case '+(i+1)+'">';for(var k=1;k<=5;k++)s+='<option'+(k===v?' selected':'')+'>'+k+'</option>';return s+'</select>'}
function table(){rows.innerHTML=data.map(function(r,i){return '<tr><td>'+(i+1)+'</td><td><input type="text" data-i="'+i+'" data-j="0" maxlength="60" placeholder="Use case '+(i+1)+'" aria-label="Use case '+(i+1)+' name"></td><td>'+sel(i,1,r[1])+'</td><td>'+sel(i,2,r[2])+'</td></tr>'}).join('');
 rows.querySelectorAll('input').forEach(function(inp){inp.value=data[+inp.dataset.i][0]})}
rows.addEventListener('input',function(e){var t=e.target,i=+t.dataset.i,j=+t.dataset.j;if(isNaN(i))return;data[i][j]=j?+t.value:t.value;draw()});
rows.addEventListener('change',function(e){var t=e.target;if(t.tagName==='SELECT'){data[+t.dataset.i][+t.dataset.j]=+t.value;draw()}});
box.querySelectorAll('[data-mx]').forEach(function(b){b.addEventListener('click',function(){box.querySelectorAll('[data-mx]').forEach(function(x){x.classList.toggle('on',x===b)});
 data=b.dataset.mx==='ex'?EX.map(function(r){return r.slice()}):[0,1,2,3,4,5,6,7].map(function(){return ['',3,3]});table();draw()})});
table();draw();
"""

"""AI Leadership series, Part 5: leading your people through AI change (jobs conversation, ADKAR readiness check, champions, safety to report mistakes)."""
from ailcommon import (Fig, callout, stats, plink, cite, svg_open, txt, rect, line, C, CASE)

SLUG = "leading-your-people-through-ai-change"
TITLE = "Leading Your People Through AI Change: The Jobs Conversation, Champions and a Readiness Check"
DESC = ("How SME owners bring staff along with AI: what to say about jobs, what to promise, how to build AI champions and "
        "a readiness check to find where change is stuck.")
TAGS = ["AI change management", "AI and jobs", "ADKAR", "AI champions", "employee AI adoption", "leading AI change", "SME workforce"]
READ = 9
NEEDS_ECON_JS = False

f = Fig()

STAGES = [("Awareness", "Do people know why AI is coming and what it is for?"),
          ("Desire", "Do they want to take part, or fear what it means for them?"),
          ("Knowledge", "Do they know how to use the tools and the rules?"),
          ("Ability", "Can they do it in real work, with time and support?"),
          ("Reinforcement", "Is the new way recognized, measured and kept?")]


def fig_curve():
    """Productivity dip and recovery during an AI rollout, with and without support."""
    w, h = 760, 290
    s = svg_open(w, h, "Illustrative productivity curve during an AI rollout: a dip while people learn, then a gain. With training, time and champions the dip is shallower and shorter.")
    x0, x1, y0, y1 = 70, 730, 40, 230
    s += line(x0, y1, x1, y1, C["grey"]) + line(x0, y0, x0, y1, C["grey"])
    base = y0 + (y1 - y0) * 0.55
    s += line(x0, base, x1, base, C["grey"], 1, "4 4") + txt(x1, base + 18, "today's output", 11.5, C["mute"], "end")
    def path(pts):
        return "M" + " L".join(f"{x0 + (x1 - x0) * a:.1f},{base - (y1 - y0) * b:.1f}" for a, b in pts)
    supp = [(0, 0), (.08, 0), (.16, -.08), (.26, -.05), (.38, .06), (.55, .16), (.75, .22), (1, .25)]
    none = [(0, 0), (.08, 0), (.2, -.2), (.36, -.22), (.52, -.12), (.7, -.02), (.85, .03), (1, .05)]
    s += f'<path d="{path(none)}" fill="none" stroke="{C["red"]}" stroke-width="3" stroke-dasharray="7 5"/>'
    s += f'<path d="{path(supp)}" fill="none" stroke="{C["teal"]}" stroke-width="3.5"/>'
    s += txt(x0 + (x1 - x0) * .78, base - (y1 - y0) * .25 - 12, "with training, time and champions", 12.5, C["teal"], "middle", "700")
    s += txt(x0 + (x1 - x0) * .62, base + (y1 - y0) * .2 + 6, "tool rolled out, little support", 12.5, C["red"], "middle", "700")
    s += txt(x0 - 10, base + 4, "", 11, C["mute"], "end")
    s += txt((x0 + x1) / 2, 262, "Months after the rollout →", 12.5, C["ink"], "middle", "700")
    s += txt(28, (y0 + y1) / 2, "Team output", 12.5, C["ink"], "middle", "700").replace("<text ", f'<text transform="rotate(-90 28 {(y0 + y1) / 2:.0f})" ', 1)
    s += txt(x0 + 8, 30, "Illustrative shape, not measured data", 11.5, C["mute"], italic=True)
    return s + "</svg>"


T_PROMISE = f.table(
    ["You can usually promise", "Be careful promising"],
    [["Why you are using AI and which workflows come first", "That nobody's job will ever change"],
     ["What happens to time saved in the first pilots (growth, service, less overtime)", "Specific headcount for years ahead"],
     ["That people who use AI well will be recognized, not punished with more work", "That AI will only ever do the boring parts"],
     ["Training, practice time and someone to ask", "That everyone will find it easy"],
     ["That mistakes reported early will be treated as learning", "That AI output can be trusted without checking"]],
    "What to promise staff about AI. Promise only what you control, and keep every promise you make.", num_cols=[], cls="prose")

T_PLAN = f.table(
    ["When", "What", "Who"],
    [["Week 1", "All-hands: priorities, first two use cases, what happens to time saved, the AI policy", "Owner"],
     ["Week 1", "Name two AI champions in inside sales; one hour a week for helping others", "Sales manager"],
     ["Weeks 2–3", "Two-hour hands-on basics, then pilot-tool sessions (4 h for quoting, 2 h for order entry), using their own quotes and orders", "Champions, outside trainer"],
     ["Weeks 2–12", "Five-minute AI slot in the weekly team meeting: one tip, one mistake, one question", "Champions"],
     ["Week 6", "Anonymous three-question pulse: Do you understand why? Do you feel supported? Has your work got easier or harder?", "Owner"],
     ["Week 12", "Share pilot results with everyone, thank the people involved by name, decide next steps together", "Owner, use-case owners"]],
    f"{CASE}'s first 90-day people plan.", num_cols=[], cls="prose")

CHECK = """
<section class="calc ail-adk" id="ail5-adk" aria-label="AI change readiness check">
<p class="calc-t">Readiness check: where is your AI change stuck?</p>
<p class="calc-i">For one team, rate each stage from 1 (not at all) to 5 (fully). A stage scoring 3 or below counts as weak; change usually stalls at the first weak stage, so that is where to act first. Based on the ADKAR model. Nothing is saved or sent.</p>
<div class="presets"><span>Load example:</span><button type="button" data-adk="a" class="on">Coastline order desk, week 1</button><button type="button" data-adk="b">Same team, week 10</button></div>
<div class="ail-adk-grid">
<div class="ail-adk-in">""" + "".join(
    f'<div class="sl"><label for="adk{i}">{n}<span class="ail-sub">{q}</span></label><input type="range" id="adk{i}" min="1" max="5" step="1" value="3"><output id="adk{i}_o">3</output></div>'
    for i, (n, q) in enumerate(STAGES)) + """</div>
<div class="ail-adk-out"><div id="adk_bars" class="ail-bars"></div><div id="adk_res" aria-live="polite"></div></div>
</div>
</section>"""

BODY = f"""
<p class="lead">Every AI project in a small business is really a people project. The tools are easy to buy; what decides the result is whether the people who do the work understand why, believe it is safe for them, know how to use it and have time to learn. Owners often put off the jobs conversation because it feels risky. Saying nothing is riskier: people fill the silence with their own worst guess.</p>
<p>This is Part 5 of the AI Leadership series. {plink(4, 'Part 4')} set the rules; this part is about bringing people with you. {plink(6, 'Part 6')} then covers the skills each role needs.</p>

{stats([("61%", "Canadian workers", "intentionally use AI at work"),
        ("34%", "Canadians who trust AI output", "2025 survey"),
        ("57%", "Hide their AI use", "employees worldwide"),
        ("39%", "Expect AI headcount cuts", "next year, 2026 global survey"),
        ("14%", "Saw AI cut headcount", "in the past year, same survey"),
        ("5", "Stages of change", "awareness to reinforcement")])}

<h2>What your people are thinking</h2>
<p>Canadian workers are using AI but are wary of it. In the 2025 KPMG and University of Melbourne study, 61% of Canadian workers said they intentionally use AI at work, yet only 34% of Canadians surveyed were willing to trust information AI generates, and Canada ranked fourth-lowest of 47 countries for AI training and literacy{cite('kpmg_ca')}. Globally, 57% of employees said they hide their use of AI at work{cite('kpmg_gl')}. Hidden use is a sign that people are unsure whether AI is allowed, or worried about how using it will look.</p>
<p>Fear about jobs runs ahead of reality, at least so far. In McKinsey's 2026 survey, 39% of respondents expected AI to reduce their organization's headcount in the coming year, but only 14% said AI had actually contributed to a workforce decline in the past year, less than half the share who had expected one a year earlier{cite('mck26')}. That gap is exactly why the conversation matters: people react to what they expect, not to what has happened.</p>
<p>Behind the jobs question usually sit four quieter ones. Will I still be good at my job? Will I get more work instead of less? Will I be blamed when the AI is wrong? Is this fair to the people whose work it changes most? A good change plan answers all four.</p>

<h2>Have the jobs conversation early, and be specific</h2>
<p>Hold it before the first pilot, not after rumours start. Keep it short and concrete: why the business is using AI, which two or three workflows come first, what happens to time saved, what the rules are, who will be trained first, and how people can raise concerns. Then repeat it in writing, because people hear only part of a nervous meeting.</p>
{T_PROMISE}
{callout('A line that works', '<p>&ldquo;We are using AI to win more quotes and make fewer order errors. For these pilots, no one loses their job because of AI; the time we save goes into calling customers we have not heard from in a while. You will get training and time to practise, and if the AI gets something wrong, tell us, because that is how we make it better.&rdquo; Adapt it, but only promise what you can keep.</p>', 'key')}
<p>If your workforce is unionized, involve the union early: technology changes can be covered by your collective agreement, and early consultation usually goes better than a surprise.</p>

<h2>Use a simple change model: awareness to reinforcement</h2>
<p>Change models give you a checklist so you do not skip a step. A widely used one for individual change is ADKAR: people need <b>Awareness</b> of why the change is happening, the <b>Desire</b> to take part, the <b>Knowledge</b> of how, the <b>Ability</b> to do it in real work, and <b>Reinforcement</b> so it sticks. Change stalls at the first weak stage; training people (knowledge) who do not yet want to take part (desire) is wasted effort. Our article on <a href="5-change-models-every-ai-data-leader-should-know.html">change models for AI and data leaders</a> compares ADKAR with other approaches.</p>
{CHECK}
<p>At {CASE}, the order-desk team scored high on awareness at week one but low on desire: two long-serving clerks worried the extraction tool would replace them. The owner met them separately, explained that the time saved would go into handling the growing number of small orders and supplier follow-ups, and asked them to help test the tool. By week ten, they were the ones explaining the exceptions to new users.</p>

<h2>Expect a dip, and plan for it</h2>
<p>New tools usually make people slower before they make them faster. If the dip comes as a surprise, people conclude the tool does not work and drift back to the old way. Training, protected practice time and a champion to ask make the dip shallower and shorter.</p>
{f.figure(fig_curve(), "The typical shape of productivity during an AI rollout. Illustrative, not measured data.")}

<h2>Build a small network of AI champions</h2>
<p>Peers persuade better than memos. Pick one or two people per pilot team who are curious, respected and patient, not only the most technical. Give them time (an hour or two a week), a direct line to the use-case owner, and a simple job: help colleagues, collect tips and problems, and show one working example at each team meeting. Recognize them openly. In a 25-person company, two or three champions are enough.</p>

<h2>Make it safe to report mistakes and share tips</h2>
<p>AI will make mistakes, and so will people using it. What matters is whether you hear about them early. Keep a shared log of AI errors and near misses, thank people who add to it, and look at it first in every review. Treat a reported mistake as information about the process, not a mark against the person. The same goes for sharing tricks: when someone finds a better way to ask for a quote draft, make it everyone's way.</p>

<h2>Redesign the work, not just the tool</h2>
<p>People accept AI faster when their job visibly improves. When a task shrinks, decide together what fills the time: more customer contact, faster follow-up, better checking, learning a new skill. Update procedures and job descriptions to match, so the new way of working is the official one. McKinsey's surveys find that firms getting real profit from AI are far more likely to have redesigned workflows around it{cite('mck26')}; that redesign is a people job as much as a technical one.</p>

<h2>{CASE}'s first 90 days</h2>
{T_PLAN}

<h2>Common questions</h2>
<h3>What if AI really will mean fewer roles?</h3>
<p>Then be honest about the direction while being careful about specifics. Many SMEs handle it through natural turnover and growth: not replacing some leavers, moving people into roles the business needs. Give people as much notice and retraining as you can; trust lost in the first pilot is hard to win back for the next one.</p>
<h3>Some staff refuse to use AI. Should we insist?</h3>
<p>Start by finding out why: fear, bad first experience, or a real concern about quality. Champions and good examples change more minds than mandates. Once a use case is the agreed standard way of working, it is reasonable to expect people to use it, as with any other workplace tool.</p>
<h3>Should we tell customers we use AI?</h3>
<p>Be open where it matters to them, for example when they are dealing with an AI tool directly. Part 4 covers where the law requires it.</p>
<h3>How do we know if the change is working?</h3>
<p>Watch use (are people using the approved tools?), the pulse survey, the error log and the business measures from your pilot. {plink(8, 'Part 8')} puts them on one page.</p>

<h2>Key takeaways</h2>
<ul>
<li>People are already using AI, often quietly, and they expect more job impact than has happened so far. Silence feeds both.</li>
<li>Have the jobs conversation before the first pilot; be specific and promise only what you control.</li>
<li>Use awareness, desire, knowledge, ability and reinforcement as a checklist; act first where it is weakest.</li>
<li>Plan for a productivity dip; training, practice time and champions shorten it.</li>
<li>Make mistakes safe to report, and redesign the work so the new way is the official way.</li>
</ul>
<p><b>Next:</b> {plink(6, 'Part 6, AI skills by role')} sets out who needs to know what, and when to upskill, hire or partner.</p>
"""

SCRIPT = """
var box=document.getElementById('ail5-adk'); if(!box) return;
var N=['Awareness','Desire','Knowledge','Ability','Reinforcement'];
var ACT=['Explain the why again: the business priorities, the first use cases and what will not change. Repeat it in writing.',
 'Talk to worried people one to one; say what happens to time saved; involve sceptics in testing; recognize early users.',
 'Run hands-on training with your own documents; share the AI policy and a one-page how-to.',
 'Protect practice time, pair people with a champion, and fix tool or process problems quickly.',
 'Share results, thank people by name, update procedures and job descriptions, and keep the AI slot in team meetings.'];
var P={a:[5,2,2,1,1],b:[5,4,4,4,3]};
function upd(){var v=[];for(var i=0;i<5;i++){var e=document.getElementById('adk'+i);v.push(+e.value);document.getElementById('adk'+i+'_o').textContent=e.value}
 document.getElementById('adk_bars').innerHTML=v.map(function(x,i){var c=x<=2?'bad':x===3?'mid':'good';return '<div class="ail-bar"><span class="bl">'+N[i]+'</span><span class="bt"><span class="bf '+c+'" style="width:'+(x*20)+'%"></span></span><span class="bv">'+x+'/5</span></div>'}).join('');
 var k=-1;for(var j=0;j<5;j++)if(v[j]<=3){k=j;break}
 var r=document.getElementById('adk_res');
 if(k<0){r.innerHTML='<p><b>All stages are strong.</b> Keep reinforcing: share results and keep the AI slot in team meetings.</p>';return}
 r.innerHTML='<p><b>Stuck at: '+N[k]+'.</b> '+ACT[k]+'</p>'+(k<4&&v.slice(k+1).some(function(x){return x>v[k]})?'<p class="muted">Later stages score higher, but they will not hold until '+N[k].toLowerCase()+' improves.</p>':'');}
box.querySelectorAll('input[type=range]').forEach(function(e){e.addEventListener('input',function(){box.querySelectorAll('[data-adk]').forEach(function(b){b.classList.remove('on')});upd()})});
box.querySelectorAll('[data-adk]').forEach(function(b){b.addEventListener('click',function(){var p=P[b.dataset.adk];for(var i=0;i<5;i++)document.getElementById('adk'+i).value=p[i];box.querySelectorAll('[data-adk]').forEach(function(x){x.classList.toggle('on',x===b)});upd()})});
var p0=P.a;for(var i=0;i<5;i++)document.getElementById('adk'+i).value=p0[i];upd();
"""

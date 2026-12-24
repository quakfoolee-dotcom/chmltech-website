"""Chmltech Online Journal, Vol. 106, Issue 60: evidence review of 41 published Physical AI deployments.
Data and counts: models/evidence/ (cases.py, cases.csv, results.json); figures: figure-scripts/evidence_figs.py.

Changelog
  V2 (Dec 23 2026): after an independent check. Cases with figures read a second time and the 15 empty humanoid rows searched one by one: 12 cases recoded, two humanoid rows now have figures,
     Longcheer became the best-documented case; all counts new. Sources for Ultra corrected; AB InBev comparison corrected (the webinar names no site); payback wording and limits rewritten.
  V1 (Dec 23 2026): first draft.
"""
import json, os
_H = os.path.dirname(os.path.abspath(__file__)); _R = json.load(open(os.path.join(_H, "models", "evidence", "results.json"), encoding="utf-8")); _A, _HU, _O = _R["all"], _R["H"], _R["O"]
SLUG = 'who-checked-the-numbers-grading-the-published-evidence-on-41-physical-ai-deployments'
PUBLISHED = "2026-12-23"
META = dict(volume=106, issue=60,
    title='How Strong Is the Evidence for Physical AI? A Review of 41 Published Deployments',
    short_title='The Evidence for Physical AI: 41 Deployments Reviewed',
    meta='Of 41 named robot deployments, 16 published no operating figure and two gave the output, hours and human help that a payback sum starts from.',
    keywords=['physical AI', 'humanoid robots', 'evidence review', 'robot reliability', 'technology adoption', 'success rate', 'small and medium-sized enterprises'])
DIVISION = "Division of Artificial Intelligence and Machine Learning"
REFS = {
 'j1': ('Lee, Q. F. (2026). Physical AI: Foundations, architectures and the simulation-to-reality gap. <em>Chmltech Online Journal, 105</em>(1).', 'https://www.chmltech.com/post/physical-ai-foundations-architectures-and-the-sim-to-real-gap'),
 'j3': ('Lee, Q. F. (2026). Safety, reliability and economics of deploying physical AI. <em>Chmltech Online Journal, 105</em>(3).', 'https://www.chmltech.com/post/safety-reliability-and-economics-of-deploying-physical-ai'),
 'kg': ('Kress-Gazit, H., Hashimoto, K., Kuppuswamy, N., Shah, P., Horgan, P., Richardson, G., Feng, S., &amp; Burchfiel, B. (2024). <em>Robot learning as an empirical science: Best practices for policy evaluation</em>. arXiv:2409.09491.', 'https://arxiv.org/abs/2409.09491'),
 'vincent': ('Vincent, J. A., Nishimura, H., Itkina, M., Shah, P., Schwager, M., &amp; Kollar, T. (2024). <em>How generalizable is my behavior cloning policy? A statistical approach to trustworthy performance evaluation</em>. arXiv:2405.05439.', 'https://arxiv.org/abs/2405.05439'),
 'phail': ('Arkhangelskiy, S. (2026). <em>PhAIL: A real-robot VLA benchmark and distributional methodology</em>. arXiv:2605.29710.', 'https://arxiv.org/abs/2605.29710'),
 'aopl': ('AoPL. (2026, December 1). <em>Humanoid robots in factories: Deployment tracker, who is running pilots and where</em>.', 'https://aopl.tech/blog/humanoid-robots-in-factories-deployment-tracker-who-is-running-pilots-and-where'),
 'axis': ('Axis Intelligence. (2026, December 22). <em>Humanoid robot deployment tracker 2026</em>.', 'https://axis-intelligence.com/humanoid-robot-deployment-tracker/'),
 'epoch': ('Epoch AI. (2026). <em>Where autonomy works: Evaluating robot capabilities in 2026</em>.', 'https://epoch.ai/publications/where-autonomy-works-evaluating-robot-capabilities-in-2026'),
 'grade': ('Guyatt, G. H., Oxman, A. D., Vist, G. E., Kunz, R., Falck-Ytter, Y., Alonso-Coello, P., &amp; Schünemann, H. J. (2008). GRADE: An emerging consensus on rating quality of evidence and strength of recommendations. <em>BMJ, 336</em>(7650), 924–926.', 'https://doi.org/10.1136/bmj.39489.470347.AD'),
 'wilson': ('Wilson, E. B. (1927). Probable inference, the law of succession, and statistical inference. <em>Journal of the American Statistical Association, 22</em>(158), 209–212.', 'https://doi.org/10.1080/01621459.1927.10502953'),
 'stow': ('Hudson, N., Hooks, J., Warrier, R., Salisbury, C., Hartley, R., et al. (2025). <em>Stow: Robotic packing of items into fabric pods</em>. arXiv:2505.04572.', 'https://arxiv.org/abs/2505.04572'),
 'figbmw': ('Figure. (2025, November). <em>Production at BMW</em>.', 'https://www.figure.ai/news/production-at-bmw'),
 'siemens': ('Siemens AG. (2026, April 16). <em>Siemens and Humanoid bring Physical AI to the factory floor</em> [Press release].', 'https://assets.new.siemens.com/siemens/assets/api/uuid:8aa36241-8a03-4966-aedc-cc0b4f04945d/HQDIPR202604157381EN.pdf'),
 'trr': ('The Robot Report. (2026, October). <em>Agility and GXO Logistics plan expanded deployment of Digit humanoid</em>.', 'https://www.therobotreport.com/agility-gxo-logistics-plan-expanded-deployment-digit-humanoid/'),
 'unite': ('Unite.AI. (2026, December). <em>What a 96% success rate doesn’t tell you about humanoid robots</em>.', 'https://www.unite.ai/how-to-evaluate-humanoid-robot-success-rates/'),
 'conagra': ('Conagra Brands. (2026, May). <em>Autonomous robotics for predictive maintenance and energy savings</em> [Poster]. U.S. Department of Energy, Better Buildings.', 'https://betterbuildingssolutioncenter.energy.gov/sites/default/files/2026-05/Summit26-Posters-Plant-PRACTICE-Conagra-R2.pdf'),
 'abi': ('Boston Dynamics. (2025). <em>Energy savings and predictive maintenance at AB InBev’s largest European brewery</em> [Case study].', 'https://bostondynamics.com/case-studies/energy-savings-predictive-maintenance-at-ab-inbevs-largest-european-brewery/'),
 'gf': ('Poland Insight. (2026, November). <em>Boston Dynamics robots complete 90,000 chip factory inspections as Atlas trials near</em>.', 'https://polandinsight.com/boston-dynamics-globalfoundries-90000-inspections-atlas-98086/'),
 'long': ('Longcheer. (2026, April). <em>Eight-hour live endurance test on a tablet production line</em>.', 'https://www.longcheer.com/en/col76/262.html'),
 'pi': ('Physical Intelligence. (2026, February 24). <em>The physical intelligence layer</em>.', 'https://pi.website/blog/partner'),
 'rh': ('RoboHorizon. (2026, February). <em>Physical Intelligence AI hits 92% autonomy in real-world robot trials</em>.', 'https://robohorizon.uk/en-gb/news/2026/02/physical-intelligence-robot-autonomy/'),
 'agi': ('AGIBOT. (2026, April 15). <em>AGIBOT and Longcheer Technology achieve world’s first embodied AI deployment in consumer electronics precision manufacturing mass-production line</em> [Press release]. Robotics Tomorrow.', 'https://www.roboticstomorrow.com/news/2026/04/15/agibot-and-longcheer-technology-achieve-worlds-first-embodied-ai-deployment-in-consumer-electronics-precision-manufacturing-mass-production-line/26418/'),
 'ie': ('Interesting Engineering. (2026). <em>China: Agibot robots hit 99 percent success during six-day live factory demo</em>.', 'https://interestingengineering.com/ai-robotics/china-agibot-robots-hit-99-percent-success-during-six-day-live-factory-demo'),
 'cd': ('China Daily. (2025, May 8). <em>Humanoids in factories share knowledge as they learn</em>. China News Service.', 'https://www.ecns.cn/m/business/2025-05-08/detail-iherfyrs7208728.shtml'),
 'blue': ('TechCrunch. (2026, February 18). <em>Amazon halts Blue Jay robotics project after less than six months</em>.', 'https://www.techcrunch.com/2026/02/18/amazon-halts-blue-jay-robotics-project-after-less-than-six-months/'),
 'lidl': ('Automated Warehouse. (2025, December). <em>Lidl to unload containers with Stretch robots from Boston Dynamics in 2026</em>.', 'https://www.automatedwarehouseonline.com/lidl-unload-containers-boston-dynamics-stretch-robots-2026/'),
 'bdweb': ('Boston Dynamics. (2026). <em>Transforming manufacturing reliability inspections with mobile robots</em> [Webinar transcript].', 'https://bostondynamics.com/webinars/transforming-manufacturing-reliability-inspections-with-mobile-robots/'),
 'suncor': ('Suncor. (2026, August 13). <em>Back-to-back wins on our autonomous mining journey</em>.', 'https://www.suncor.com/en-ca/news-and-stories/our-stories/wins-on-our-autonomous-mining-journey'),
 'smart': ('Tech Briefs. (2025, June). <em>How SmartCap uses AI-powered robots to manufacture steel truck cap systems</em> (article supplied by GrayMatter Robotics).', 'https://www.techbriefs.com/component/content/article/53212-how-smartcap-uses-ai-powered-robots-to-manufacture-steel-truck-cap-systems'),
}
_nm = {"vol": "Work done (parts, totes, inspections)", "time": "Hours, or the period covered", "n": "Number of robots", "rate": "Output an hour", "ok": "Success rate", "tries": "Number of attempts behind it", "help": "How often people helped", "gain": "Money, or a comparison with people"}
_T2 = "\n".join(f"| {_nm[k]} | {_HU['items'][k]} | {_O['items'][k]} | {_A['items'][k]} |" for k in _nm) + f"\n| *None of the eight* | {_HU['none']} | {_O['none']} | {_A['none']} |"
_c = _R["ci"]["tries96"]; _T3 = "\n".join(f"| {n} | {round(.96 * int(n))} | {100 * a:.0f}% to {100 * b:.0f}% |" for n, (a, b) in _c.items())
BODY = r"""
## Introduction

A sales deck for a robot that learns usually has one large number on it: parts moved, picks an hour, a success rate. Behind the number sits a named customer, and the reader is meant to conclude that the machine works. Whether that follows depends on two things the deck seldom says. Who counted? And what else would have to be known before the number meant money?

This paper takes 41 named deployments of what is now called physical AI and asks those two questions of each. Physical AI here means robots whose perception or movement is driven by a trained model, working outside a fixed program [@j1]. The set covers humanoids, picking and stowing arms, truck unloaders, walking inspection robots and one fleet of haul trucks.

Reviews of the research literature have already found that the testing of learned robots is thin. Kress-Gazit and colleagues noted that success rates are often given with little or nothing about the number of runs, the starting conditions or what counted as success [@kg]. Vincent and colleagues observed that fewer than 50 trials is common [@vincent]. A 2026 benchmark paper put the usual depth at 25 trials or fewer for each condition, with no confidence interval [@phail]. Those papers are about laboratories. This one asks what happens to the evidence when the robot goes to work and the author of the report is a company.

Two public trackers cover part of the ground. AoPL lists humanoids in factories, and admits a row only when an official page names the host [@aopl]. Axis Intelligence counts humanoid deployments and reports the share confirmed by the operator, 8 of 11 on December 22, 2026 [@axis]. Epoch AI graded what robots can do by task, and marked down claims it could not verify [@epoch]. All three ask whether a deployment is real. The question here comes after that one: if it is real, has enough been published for somebody else to judge whether to buy?

An earlier issue of this journal gave the arithmetic of payback for a robot that learns, from its hours, its availability, its upkeep and the share of time that people have to help [@j3]. For a robot that is slower than a person, output an hour has to be added. A buyer knows the wage and can be quoted a price. The three numbers that only an existing site can supply are output an hour, hours run, and human help. They set the bar for this review.

## Method

### 2.1 Which deployments

The cases come in two sets, and they should not be mixed when shares are quoted.

- **Set H, humanoids: 21 cases.** Every row in the AoPL tracker of December 1, 2026 at the stage of pilot or commercial use. Its six announced plans are left out, because a robot that has not started cannot have results. This set is a census of one list, chosen before anything was coded.
- **Set O, other cases: 20.** Found by searching for named users of learned arms, truck unloaders, inspection robots and vehicles, together with one humanoid line that the tracker missed. It is not a census. Cases with numbers are easier to find than cases without, so this set flatters the field.

### 2.2 What was recorded

For each case the review records the stage (in production, pilot, or ended), **who confirms** that the robot works there, **who published** the figures, and which of eight items were given as a number for that deployment. Figure 1 shows how the items relate to a buying decision.

FIG s1-what-a-buyer-needs || The eight items and what each is for. The three in the top row are what a payback sum needs from the site; the others show whether to believe them. || Diagram. Top row, three boxes: output an hour, hours the robot runs, and how often people help; arrows lead from all three to a box marked payback. Bottom row, five boxes: number of robots, work done in total, success rate, number of attempts behind it, and money or a comparison with people; a bracket marks them as checks on the top row. ||

Three rules kept the coding strict. A company-wide total does not count for a single site: the 65,000 hours that Agility reports for all its Digit robots [@trr] is not evidence about any one of them. Plans and layouts do not count either: 20 robots on order or 546 points on a route are not results. And whoever published is the source, so a customer quoted only in a supplier's release or case study is recorded as the supplier. The tracker uses the same rule [@aopl]. Medicine learned to rate a body of evidence by how it was produced and not by how impressive it looks [@grade]. The same habit is used here in a much simpler form.

### 2.3 Limits of the method

The coding was done on December 23, 2026, from the page listed for each case in the data file. For most of set H that page is the tracker. All cases with figures were then read a second time, and each of the 15 humanoid rows without any was searched for by name. That changed 12 of the 41 cases, which are listed in the data file. Two of the 15 turned out to have figures in the press. The work was done with the help of an AI system and is not the agreement of two independent people. A figure that the search did not reach is recorded as missing, so the counts of what is missing are upper limits.

The item for time takes hours run and calendar periods alike. "Since 2024" is much weaker than "1,250 hours", and the data file shows which is which.

## Results

### 3.1 Most humanoid deployments published nothing to judge

For {HN} of the 21 humanoid deployments none of the eight items could be found (Table 1). The user confirmed {HU} of the 21; the other {HS} rest on the maker's word alone. None gave the number of attempts behind a success rate, and none said how often people had to step in.

One of the few figures is worth having because it does not flatter. In 2024 a small humanoid from UBTech spent 21 days moving material at a Zeekr plant and reached about 20% of a person's efficiency [@cd].

The other set looks better, as expected from the way it was found. {ON} of its 20 cases published nothing, and {O1} gave a single item.

TABLE Items published as a number for the deployment, by set. || Set H is every pilot or commercial row of one tracker; set O was found by search and is not a census. A case can give several items.
| Item | Humanoids (21) | Others (20) | All (41) |
{T2}

Figure 2 shows the whole picture. The empty rows are deployments where the public can know that a robot is present and nothing about how it does.

FIG fig1-what-41-deployments-published || What each of the 41 deployments published. A dot is a number given for that deployment. Gain is money or a comparison with people or the old way. || Grid with eight columns of items and one row for each deployment, grouped into humanoids and others and sorted by how much they published. Filled dots mark items given as numbers. Thirteen humanoid deployments with no figure share one empty row. The columns for number of attempts and for human help are almost empty: three dots each. ||

### 3.2 Two cases in 41 can start a payback sum

The three numbers wanted from a site are output an hour, the time over which it was kept up, and how often people helped. Two cases gave all three.

The first is a tablet line at Longcheer, with wheeled humanoids from AGIBOT. The user reported eight hours with no human intervention at all [@long]. The maker gave up to 310 units an hour [@agi] and later, for a six-day broadcast from the line, 64,828 tasks and 17,625 units in 64 hours with 99.99% success [@ie]. That is the fullest record in this review, and it comes from the maker. It also shows what a division does: 17,625 units in 64 hours is 275 an hour, about a tenth below the headline.

The second is a packing arm at a customer's warehouse, run by Ultra with a model from Physical Intelligence. The model's maker gave 96.4% autonomy over one full shift [@pi] and, in another place, 165 items an hour [@rh]. Both companies are suppliers, and the site is not named.

Human help is the scarcest item that bears directly on cost. Three of 41 cases gave it. Two of them covered a single shift, and the third gave no period.

### 3.3 Success rates without a denominator

Eight cases gave a success rate. Three said how many attempts lay behind it.

Longcheer is one. The other two come from the users themselves and show what a useful report looks like. Amazon's engineers published a paper on arms that push items into fabric bins: more than 500,000 stows in all, and in the latest 100,000 attempts 85.9% success, with the failures sorted by kind and a rate of 224 items an hour against 243 for people doing the same work [@stow]. Conagra put its trial of a walking inspection robot on one poster: 358 inspections, more than 85% of them successful, nine leaks found and an estimate of the savings [@conagra].

Neither number is flattering. That is part of why they are believable, and it is the kind of detail a plant can plan around. The higher rates came with less behind them. In November 2026 Google DeepMind reported 96% for humanoids sorting brackets on Mercedes-Benz lines, without the number of attempts [@unite]. Table 2 shows why the omission matters.

TABLE What a reported 96% could mean. || 95% confidence intervals by Wilson's method [@wilson]. They cover chance alone; a change of part, light or shift is not in them.
| Attempts | Successes | The true rate could be |
{T3}

With 25 attempts, 96% is compatible with nearly one failure in five. At 60 picks an hour that is the difference between a stop every 25 minutes and a stop every five. Figure 3 draws the same point.

FIG fig2-what-96-percent-could-mean || The range of true success rates compatible with a reported 96%, by number of attempts. || Chart with number of attempts on a logarithmic axis from 10 to 10,000 and success rate from 60 to 100 percent. A band around a line at 96 percent is wide at the left, from about 80 to 99 percent at 25 attempts, and narrows to about one point either side at 1,000 attempts. ||

### 3.4 Two honest numbers can be worth more than ten large ones

BMW has published more about its humanoid than any other car maker in the set. Its first robot at Spartanburg handled more than 90,000 parts in about 1,250 hours [@aopl]. Both figures are large, and most coverage stopped there. Divided, they give 72 parts an hour.

The maker's own account gives the target: three parts in a cycle of 84 seconds [@figbmw], or about 129 an hour. So across its running hours the first deployment delivered about 56% of the target pace. Nothing in either report says so, and neither explains the difference. It may be waiting for the line, slow cycles, stops or planned pauses. A buyer should want to know which, because only some of those would follow the robot to another plant.

The sum took one line because the user published both the work and the time. It cannot be done for GXO's site in Georgia, where more than 100,000 totes have been reported since 2024 without the hours or the number of robots [@aopl]. GXO's chief executive did supply the conclusion: on an earnings call in August 2026 he said the company had not yet earned a return on humanoids and was a couple of years away from it [@trr]. That sentence, from the user, is worth more to a buyer than the tote count.

### 3.5 Users say more than suppliers, about duller robots

Where the user confirms the deployment, a case gave more of the eight items than where only the supplier does: {MHU} against {MHS} on average among the humanoids and {MOU} against {MOS} in the other set. The gaps are modest, but they point the same way in both.

There is also an impression, no more than that, that the less spectacular robots have the better record. Lidl stated the rate it had required of a container unloader, 500 cartons an hour, said that its tests regularly beat it, and put the robot's reach at 600 [@lidl]. Two walking robots at a chip plant in Singapore were credited with more than 90,000 inspections since April 2026 and 99% of missions completed, though a completed mission is not the same as a fault correctly found [@gf]. A brewery in Belgium reported 1,800 inspections a week and nearly 150 anomalies in six months, through the robot's maker [@abi].

Inspection and unloading have something in common. The work comes in units that somebody already counted before the robot arrived.

### 3.6 Endings are hardly reported

Four of the 41 cases have ended. Three of the endings were announced as successes. The fourth, an Amazon sorting robot halted within six months of its unveiling, became known through the press. Amazon then said that it had been a prototype and that most of its technology would be used elsewhere [@blue].

It is unlikely that 41 deployments of new machinery produced no failures. The more probable reading is that failures are not published, in which case any average taken over published cases is too high. This review cannot correct for that. It can only say which way the error points.

The tidy endings deserve a second look as well. A trial that is called successful and then stops leaves an obvious question, which is why it was not extended. BMW answered it by starting a second project with a newer robot on another task. GXO answered it with a letter of intent for further trials of the same make, subject to targets that were not published [@aopl, @unite]. Siemens described its test as having met every target. In each case the reader learns that the company is still interested, and not what the first trial cost or what it would have taken to keep it running.

### 3.7 The same deployment, different numbers

Where two accounts of one deployment could be compared, they often disagreed, and the reasons are instructive.

- **BMW and Figure.** The user speaks of ten months of production work, the maker of eleven months [@aopl, @figbmw]. Set-up time may explain the gap. It matters to anyone who divides parts by months.
- **AB InBev.** The maker's case study of the brewery at Leuven gives 1,800 inspections a week and nearly 150 anomalies in the first six months [@abi]. A later webinar by the same maker gives AB InBev about 3,000 a week and 245 anomalies at the start, and does not name the site [@bdweb]. A reader cannot tell whether this is one brewery doing better or several.
- **GXO.** The tracker lists its site in Georgia as a commercial deployment [@aopl]. A trade report on the same robots says that GXO has not yet put humanoids into production [@trr].
- **Suncor.** One page of the company's own site gives both 14 and 19 for the number of trucks equipped at its Mildred Lake mine [@suncor].

None of these is a scandal. Numbers in case studies are written once, by different people, for different readers. But a figure that moves by a third on one page, or by two thirds between two, should not be typed into a payback model without a call to ask what was counted, where and when.

Definitions cause the same trouble without any disagreement on the page. "Autonomy" of 96.4% could mean that the share of items packed without help was 96.4%, or that the robot ran on its own for that share of the time. At 165 items an hour the first reading implies about six items an hour that needed a person. The second implies about two minutes of help an hour. A person who has to walk over six times is a different cost from one who watches for two minutes. "Success" may or may not include a second try. "Uptime" may count waiting for work as running. The buyer's three questions therefore need a fourth attached to each: how was it counted?

### 3.8 What the pattern suggests

Three explanations fit the gaps, and they are not exclusive. The robots are new, and many of the deployments listed as pilots had been running for months and not years, so there may be little to report. The user often has no reason to publish: a plant gains nothing by telling competitors how a trial went. And the supplier has a reason to choose. A total such as parts moved can only grow, whereas a rate can disappoint, which may be why totals and periods are the most common items in the table and human help is among the rarest.

The first explanation will fade with time. The other two will not, unless buyers begin to ask.

## A Grade for a Claim

The items above can be turned into a scale that takes a minute to apply. Table 3 gives it, with the number of cases that reached each level.

TABLE Four levels of evidence for a deployment claim. || Each case is counted at the highest level it reaches.
| Level | What has been published | What it supports | Cases |
| A | Output an hour, hours and help, from the user, with the number of attempts | A payback estimate, once price and wage are added | 0 |
| B | A success rate, output an hour or work done, with either the time or the number of attempts behind it | A trial with your own numbers | {GB} |
| C | Any other figure | A phone call to the user | {GC} |
| D | A name and a photograph | Knowing that the product exists | {GD} |

No case reached level A. That does not mean that no robot has paid back. It means that nobody outside the companies involved can tell from a user's own figures.

The scale says nothing about whether the robot is good. SmartCap's sanding cell is at level C because its supplier claims 50% more output with no baseline or period [@smart]. The cell may well do that. The claim is just not yet something to budget on.

CALLOUT Before a claim goes into a business case, ask for three numbers from the same site and the same period: good output an hour, hours run out of hours scheduled, and minutes of human help an hour. If the supplier cannot give them, the pilot has to.

## What a Buyer Can Do

**Ask for the missing three.** They cost a supplier little to give, since the robot's own log holds most of them. A refusal is information too.

**Ask what happened to the first site.** Whether it was extended, and whether the user paid for the extension, says more than any rate.

**Turn totals into rates.** Work divided by hours and by robots takes one line and often changes the impression, as it did for BMW. When the hours or the robots are missing, the total cannot be used.

**Discount short runs.** One shift without a stop shows that the task is possible. The number that matters is the share of ordinary shifts, including the ones with a new operator and a bad batch of parts.

**Publish your own.** A user who reports a pilot with all eight items, including the disappointing ones, would move the public record further than most of the 41 cases here. The Conagra poster shows that one page is enough.

## Limits

The review covers what is public and in reach of a search on one day. Companies often know more than they print, and a confidentiality clause is an ordinary reason for silence. The absence of a figure is evidence about the record, not about the robot.

Set H depends on one tracker, which leans towards factories and excludes cases known only from news. Set O was assembled by search and has no claim to be complete; its shares describe the cases found and nothing wider. Ten of its 20 cases use robots from one maker, Boston Dynamics. In set H several hosts appear more than once, and one row names four. The cases are therefore not independent. Several figures were read in trade press quoting the company, not in the original.

Borderline calls, such as whether "more than eight hours" is a figure for time, were counted in the case's favor. If thresholds are not accepted as figures, two of the eight success rates drop out, "above 90%" at Siemens [@siemens] and "above 85%" at Conagra. The counts moved between the first and second reading and would move a little again with a third. The pattern did not: no level A, very little on human help, and most humanoid rows empty.

The word learned also stretches. Some of the inspection robots use a trained model to walk and a fixed list of stops to visit. They are included because buyers meet them under the same label.

## Conclusion

This review took 41 named deployments of robots that learn, running or ended. For {AN} of them no operating figure could be found. Eight gave a success rate, three said how many attempts it rests on, and three said how often people helped. Two gave the output, hours and help that a payback sum starts from, and in both the main figures came from a supplier.

The useful reports in the set are short, mostly come from people who run the plant, and contain a number that is not flattering. A buyer who asks every supplier for output, hours and help from one site will learn more from which of them can answer than from anything on the slide.
"""
import importlib.util as _iu
_sp = _iu.spec_from_file_location("cases56", os.path.join(_H, "models", "evidence", "cases.py")); _m = _iu.module_from_spec(_sp); _sp.loader.exec_module(_m); _D = _m.D
_G = {g: sum(d["level"] == g for d in _D) for g in "ABCD"}; assert _G["A"] == 0 and sum(_G.values()) == 41 and _A["payback"] == 2 and _A["items"]["ok"] == 8 and _A["ok_tries"] == 3 and _A["items"]["tries"] == 3 and _A["items"]["help"] == 3 and _A["stage"]["ended"] == 4 and _R["bd"] == 10 and _HU["none"] == 13 and len(_m.CHANGES) > 0
_bw = _R["by_set_who"]
_num = {3: "Three", 8: "eight"}
_sub = dict(HN=_HU["none"], HU=_HU["who"]["user"], HS=_HU["who"]["supplier"], ON=_num.get(_O["none"], _O["none"]), T2=_T2, T3=_T3, O1=_num[_O["score"][1]], MHU=f"{_bw['H']['user']:.1f}", MHS=f"{_bw['H']['supplier']:.1f}", MOU=f"{_bw['O']['user']:.1f}", MOS=f"{_bw['O']['supplier']:.1f}", GB=_G["B"], GC=_G["C"], GD=_G["D"], AN=_A["none"])
for _k in sorted(_sub, key=len, reverse=True): BODY = BODY.replace("{" + _k + "}", str(_sub[_k]))
ABSTRACT = ("Suppliers of robots that learn point to named customers and large numbers. This paper asks who counted, and whether enough has been published for a buyer to judge. "
 f"It codes 41 named deployments: all 21 humanoid pilots and commercial uses in one public tracker, and 20 other cases of picking, unloading, inspection and hauling found by search. For each it records who confirms the deployment, who published the figures, and which of eight items were given as a number. "
 f"For {_HU['none']} of the 21 humanoid deployments none of the eight could be found. Across all 41, eight gave a success rate and three of those said how many attempts it rests on; three said how often people had to help. Two gave output an hour, hours and human help, the three numbers that a payback sum needs from a site, and in both the main figures came from a supplier. "
 "A reported 96% success with no number of attempts is compatible, at 25 attempts, with nearly one failure in five. Where a user published both work and hours, a single division was revealing: BMW's first humanoid deployment delivered about 56% of its maker's target pace. Failures are almost absent from the record, so averages over published cases are probably too high. "
 "The paper gives a four-level scale for grading a claim and three numbers to ask for before one enters a business case.")
DOWNLOADS = [{'file': 'physical_ai_deployments_v106_i60.csv', 'label': 'The 41 cases', 'note': 'Every case with its coding, the published figures and the source page (CSV)'}, {'file': 'physical_ai_evidence_counts.py', 'label': 'Coding and counts', 'note': 'cases.py: the cases, the rules and every count in the paper (Python 3, no packages needed)'}]
DOWNLOADS_BOX = {'button': 'Cases and counts', 'note': 'Free, no sign-up. Corrections are welcome.', 'title': 'Download the evidence table'}

"""Evidence review of Physical AI deployments: the cases, the coding and the counts. Chmltech Online Journal, Vol. 106, Issue 60.
Run: python3 FILE.py with this file's name  (writes cases.csv and results.json).  Coded by one reader on Dec 23 2026 from the page named in `src`.
V2 (Dec 23 2026): second reading of the cases with figures and a search for figures on the 15 humanoid rows without; 12 cases recoded (list in CHANGES at the end).
Set H: every humanoid row in the AoPL tracker of Dec 1 2026 at the stage pilot or commercial. Set O: other robots with learned perception or control, found by search; not a census.
who: who confirms that the robot works there (user, independent, supplier); a user quoted only in a supplier's own release or case study counts as supplier, as in the AoPL tracker. nsrc: who published the figures. Items, 1 = given in figures for this deployment:
vol work done; time hours or period; n robots; rate output an hour; ok success rate; tries number of attempts behind it; help human help or interventions; gain money or a comparison with people or the old way.
Company-wide figures, plans and layouts (points on a route) do not count. Level: A output, hours or period, and help from the user, with attempts; B success, output an hour or work done, with time or attempts; C any other figure; D none."""
import csv, json, os
from math import sqrt
I = ["vol", "time", "n", "rate", "ok", "tries", "help", "gain"]
AO = "https://aopl.tech/blog/humanoid-robots-in-factories-deployment-tracker-who-is-running-pilots-and-where"
C = [  # set, kind, host and site, robot, stage, who, nsrc, items, what is published, src
 ("H", "humanoid", "BMW, Spartanburg (body shop)", "Figure 02", "ended", "user", "user", "vol time", "More than 90,000 parts in about 1,250 hours over ten months", AO),
 ("H", "humanoid", "BMW, Spartanburg (logistics)", "Figure 03", "pilot", "user", "", "", "No figures", AO),
 ("H", "humanoid", "BMW, Leipzig", "Hexagon Aeon", "pilot", "user", "", "", "No figures", AO),
 ("H", "humanoid", "GXO, Flowery Branch", "Digit", "production", "user", "supplier", "vol time ok", "More than 100,000 totes since 2024; 98% accuracy in the maker's filing", AO),
 ("H", "humanoid", "GXO, unnamed US site", "Apollo", "ended", "user", "", "", "No figures; called successful", AO),
 ("H", "humanoid", "Schaeffler, sites unnamed", "Hexagon Aeon", "pilot", "user", "", "", "No operating figures", AO),
 ("H", "humanoid", "Siemens, Erlangen", "HMND 01 Alpha (wheeled)", "ended", "user", "user", "time n rate ok", "One robot; 60 tote moves an hour, more than 8 hours, success above 90%", "https://assets.new.siemens.com/siemens/assets/api/uuid:8aa36241-8a03-4966-aedc-cc0b4f04945d/HQDIPR202604157381EN.pdf"),
 ("H", "humanoid", "Schaeffler, Taicang", "Not named", "production", "user", "user", "n", "Six robots at five stations", AO),
 ("H", "humanoid", "Mercedes-Benz, Germany and Hungary", "Apollo", "pilot", "user", "supplier", "ok", "96% success, reported by Google DeepMind; number of attempts not given", "https://www.unite.ai/how-to-evaluate-humanoid-robot-success-rates/"),
 ("H", "humanoid", "Jabil, site unnamed", "Apollo", "pilot", "user", "", "", "No figures", AO),
 ("H", "humanoid", "Foxconn, US sites", "Not named", "pilot", "user", "", "", "No figures", AO),
 ("H", "humanoid", "Toyota Canada, Woodstock", "Digit", "production", "supplier", "supplier", "time n", "Year-long pilot with three robots; contract for seven", "https://techcrunch.com/2026/02/19/toyota-hires-seven-agility-humanoid-robots-for-canadian-factory/"),
 ("H", "humanoid", "Schaeffler, Cheraw", "Digit", "production", "supplier", "supplier", "time n", "One robot, eight hours a day", "https://www.eweek.com/news/digit-v5-20-hour-workdays/"),
 ("H", "humanoid", "OPmobility, Jabil, Foxconn, Honda", "UBTech wheeled", "production", "supplier", "", "", "Company-wide sales only", AO),
 ("H", "humanoid", "Zeekr", "Walker S Lite", "pilot", "supplier", "supplier", "time gain", "21-day trial in 2024; about 20% of a person's efficiency", "https://www.ecns.cn/m/business/2025-05-08/detail-iherfyrs7208728.shtml")] + [
 ("H", "humanoid", h, r, "pilot", "supplier", "", "", "No figures", AO) for h, r in (("BYD", "Walker S1"), ("Nio", "Walker S"), ("Dongfeng Liuzhou", "Walker S"), ("FAW-Volkswagen, Qingdao", "Walker S Lite"), ("Foxconn R&D centre", "Walker S2"), ("SANY Renewable Energy", "Walker S2"))] + [
 ("O", "humanoid", "Longcheer, tablet line", "AgiBot G2 (wheeled)", "production", "user", "supplier", "vol time n rate ok tries help", "Eight hours with no human help (user); four robots, up to 310 units an hour, 17,625 units and 64,828 tasks in 64 hours with 99.99% success (maker)", "https://interestingengineering.com/ai-robotics/china-agibot-robots-hit-99-percent-success-during-six-day-live-factory-demo"),
 ("O", "arm", "Amazon, one fulfilment centre", "Stowing arms", "pilot", "user", "user", "vol rate ok tries gain", "More than 500,000 stows; 85.9% success in 100,000 tries; 224 an hour against 243 by people", "https://arxiv.org/abs/2505.04572"),
 ("O", "arm", "Amazon, South Carolina", "Blue Jay", "ended", "user", "", "", "No operating figures; halted within six months of its unveiling, called a prototype", "https://www.techcrunch.com/2026/02/18/amazon-halts-blue-jay-robotics-project-after-less-than-six-months/"),
 ("O", "arm", "DHL Supply Chain", "Stretch", "production", "user", "", "", "Up to 700 cases an hour, a company-wide maximum", "https://group.dhl.com/en/media-relations/press-releases/2025/dhl-group-signs-mou-with-boston-dynamics-and-accelerates-cross-business-automation-strategy.html"),
 ("O", "arm", "Lidl, Germany", "Stretch", "pilot", "user", "user", "rate", "Required 500 cartons an hour, regularly beaten; up to 600", "https://www.automatedwarehouseonline.com/lidl-unload-containers-boston-dynamics-stretch-robots-2026/"),
 ("O", "arm", "FedEx, Hagerstown", "Dexterity Mech", "production", "user", "user", "vol time", "Nearly one million packages since October", "https://theinference.org/article/dexterity-robots-have-unloaded-nearly-1-million-packages-at-fedex-s-hagerstown-hub"),
 ("O", "arm", "Ultra, a customer's warehouse", "Packing arms with \u03c00.6", "pilot", "supplier", "supplier", "time rate help", "165 items an hour, 96.4% autonomous over one shift", "https://aimagazine.com/news/physical-intelligence-what-are-robot-foundation-models"),
 ("O", "arm", "Sea Breeze Cleaners", "Weave folding robot with \u03c00.6", "pilot", "supplier", "supplier", "help", "92% autonomous", "https://robohorizon.uk/en-gb/news/2026/02/physical-intelligence-robot-autonomy/"),
 ("O", "arm", "Monster Laundry", "Dyna folding robot", "production", "supplier", "supplier", "vol time ok", "More than 200,000 towels in three months; 99% accepted", "https://epoch.ai/publications/where-autonomy-works-evaluating-robot-capabilities-in-2026"),
 ("O", "arm", "F&P Manufacturing, Tottenham", "Autonomique", "production", "supplier", "", "", "No figures; the user is not quoted", "https://betakit.com/autonomique-says-backflipping-robots-are-not-the-point/"),
 ("O", "arm", "SmartCap", "GrayMatter sanding cell", "production", "supplier", "supplier", "gain", "50% more output; no baseline or period", "https://www.techbriefs.com/component/content/article/53212-how-smartcap-uses-ai-powered-robots-to-manufacture-steel-truck-cap-systems"),
 ("O", "inspection", "Conagra, Council Bluffs", "Spot", "pilot", "user", "user", "vol ok tries gain", "358 inspections, success above 85%; nine leaks; about US$88,500 a year in savings", "https://betterbuildingssolutioncenter.energy.gov/sites/default/files/2026-05/Summit26-Posters-Plant-PRACTICE-Conagra-R2.pdf"),
 ("O", "inspection", "AB InBev, Leuven", "Spot", "production", "supplier", "supplier", "vol time gain", "1,800 inspections a week; nearly 150 anomalies in six months; repair time from months to 13 days", "https://bostondynamics.com/case-studies/energy-savings-predictive-maintenance-at-ab-inbevs-largest-european-brewery/"),
 ("O", "inspection", "GlobalFoundries, Singapore", "Spot", "production", "user", "user", "vol time n ok", "Two robots, more than 90,000 inspections since April 2026; 99% of missions completed", "https://polandinsight.com/boston-dynamics-globalfoundries-90000-inspections-atlas-98086/"),
 ("O", "inspection", "Kia, Georgia", "Spot", "production", "supplier", "supplier", "n", "Two robots; 546 inspection points on two floors", "https://bostondynamics.com/case-studies/spot-at-kia-georgia/"),
 ("O", "inspection", "Michelin, Lexington", "Spot", "production", "user", "user", "vol", "Seven missions, about 350 points; 72 work orders raised", "https://www.dcvelocity.com/material-handling/robotics/spotting-issues-and-staying-ahead-of-the-curve"),
 ("O", "inspection", "Cargill, Amsterdam", "Spot", "pilot", "user", "user", "n gain", "One robot; inspections in half the time", "https://www.srmtoday.com/spot-robot-cuts-inspection-time-in-half-at-cargills-amsterdam-multiseed-plant/"),
 ("O", "inspection", "Nestl\u00e9 Purina, North America", "Spot", "production", "user", "user", "gain", "In use at 15 plants; payback expected within two years", "https://betterbuildingssolutioncenter.energy.gov/sites/default/files/Posters25-BP-PRAC-NestlePurina.pdf"),
 ("O", "inspection", "Imperial Oil, Cold Lake", "Spot", "production", "user", "user", "n", "Two on site; an executive's estimate of almost 70% of some rounds", "https://www.bnnbloomberg.ca/business/technology/2025/05/11/take-it-to-the-next-level-oil-and-gas-industry-players-embracing-ai-and-other-tech/"),
 ("O", "vehicle", "Suncor, Mildred Lake", "Autonomous haul trucks", "production", "user", "user", "n", "14 or 19 trucks equipped (the page gives both)", "https://www.suncor.com/en-ca/news-and-stories/our-stories/wins-on-our-autonomous-mining-journey"),
]
def wilson(k, n, z=1.96): p = k / n; d = 1 + z * z / n; c = p + z * z / 2 / n; h = z * sqrt(p * (1 - p) / n + z * z / 4 / n / n); return (c - h) / d, (c + h) / d
D = [dict(set=c[0], kind=c[1], host=c[2], robot=c[3], stage=c[4], who=c[5], nsrc=c[6], figures=c[8], src=c[9], **{i: int(i in c[7].split()) for i in I}) for c in C]
def grade(d):
    if d["rate"] and d["time"] and d["help"] and d["tries"] and d["nsrc"] == "user": return "A"
    return "B" if (d["ok"] or d["rate"] or d["vol"]) and (d["time"] or d["tries"]) else "C" if any(d[i] for i in I) else "D"
for d in D: d["score"] = sum(d[i] for i in I); d["level"] = grade(d)
if __name__ == "__main__":
    H = os.path.dirname(os.path.abspath(__file__)); w = csv.DictWriter(open(os.path.join(H, "cases.csv"), "w", newline="", encoding="utf-8"), fieldnames=list(D[0])); w.writeheader(); w.writerows(D)
    f = lambda L, t: sum(1 for d in L if t(d)); S = {"all": D, "H": [d for d in D if d["set"] == "H"], "O": [d for d in D if d["set"] == "O"]}; R = {}
    for n, L in S.items():
        R[n] = dict(n=len(L), who={k: f(L, lambda d: d["who"] == k) for k in ("user", "independent", "supplier")}, items={i: f(L, lambda d: d[i]) for i in I}, none=f(L, lambda d: d["score"] == 0), score=[f(L, lambda d: d["score"] == k) for k in range(9)], prod=f(L, lambda d: d["stage"] == "production"), stage={k: f(L, lambda d: d["stage"] == k) for k in ("production", "pilot", "ended")},
          payback=f(L, lambda d: d["rate"] and d["help"] and d["time"]), ok_tries=f(L, lambda d: d["ok"] and d["tries"]), level={k: f(L, lambda d: d["level"] == k) for k in "ABCD"}, userfig=f(L, lambda d: d["nsrc"] == "user"), supfig=f(L, lambda d: d["nsrc"] == "supplier"))
    R["ci"] = {"none_H": wilson(R["H"]["none"], R["H"]["n"]), "tries96": {n: wilson(round(.96 * n), n) for n in (25, 50, 100, 1000)}}
    R["by_who"] = {k: dict(n=f(D, lambda d: d["who"] == k), mean=sum(d["score"] for d in D if d["who"] == k) / f(D, lambda d: d["who"] == k), none=f(D, lambda d: d["who"] == k and not d["score"])) for k in ("user", "supplier")}
    m = lambda L: sum(d["score"] for d in L) / len(L); R["by_set_who"] = {s: {k: m([d for d in S[s] if d["who"] == k]) for k in ("user", "supplier")} for s in "HO"}; R["bd"] = f(D, lambda d: d["robot"] in ("Spot", "Stretch") and d["set"] == "O")
    json.dump(R, open(os.path.join(H, "results.json"), "w"), indent=1); print(json.dumps(R)); print([(d["host"], d["score"]) for d in D if d["score"] >= 3])
CHANGES = """V2 against V1. Added after search: Longcheer (robots, output an hour, success, attempts), Schaeffler Cheraw (hours a day, robots), Zeekr (period, comparison), Siemens (robots), Kia and Cargill (robots), Nestle Purina (payback).
Removed as not meeting the rules: DHL (company-wide maximum), Blue Jay (life of a project), Kia (points on a route), Michelin (work orders are no comparison), Nestle Purina (plants are not robots).
Who confirms: Cargill and Blue Jay, now the user. Stage: Toyota and Imperial Oil, now production."""

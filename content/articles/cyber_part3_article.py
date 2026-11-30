"""Cybersecurity series, Part 3: backups that survive ransomware (draft, V5.89).

Why backups fail when they are needed, the 3-2-1-1-0 rule, offline versus immutable, what to back up, how much data you
can lose and how fast you must be back (RPO/RTO), a restore-time calculator, a quarterly restore test and questions for
your IT provider. Figure 2 is an animated attack replay (assets/js/cyber3.js) that loops on its own; readers can pick a
stage. The calculator is in the same script.

Usage: python3 content/articles/cyber_part3_article.py
       python3 content/gen/add_article.py ransomware-proof-backups-for-small-businesses
       python3 content/gen/seo_pass.py .
"""
import json, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import feed_articles as F
import cyber_common as C

NAVY, BLUE, GREEN, GREEND, ORANGE, RED = F.NAVY, F.BLUE, F.GREEN, F.GREEND, F.ORANGE, F.RED
MUTED, LINE, PALE, GREENF, ORANGEF = F.MUTED, F.LINE, F.PALE, F.GREENF, F.ORANGEF
svg, fig, txt, box, arrow, DEFS = F.svg, F.fig, F.txt, F.box, F.arrow, F.DEFS

SLUG = C.SLUGS[3]
DATE = "2026-11-30"
JS = '<script src="../assets/js/cyber3.js" defer></script>'

# Restore-time example (same formula as cyber3.js): hours = data GB x 8000 / (Mbps x efficiency) / 3600 + rebuild hours
EX = dict(gb=1500, mbps=100, eff=70, local=1000, rebuild=12, target=24)


def hours(gb, mbps, eff, rebuild):
    return gb * 8000 / (mbps * eff / 100) / 3600 + rebuild


H_CLOUD = hours(EX["gb"], EX["mbps"], EX["eff"], EX["rebuild"])
H_LOCAL = hours(EX["gb"], EX["local"], EX["eff"], EX["rebuild"])


def fig_rule():
    """The 3-2-1-1-0 rule as five boxes."""
    s = ""
    items = [("3", "copies", ["The live data", "plus two backups"]), ("2", "kinds of storage", ["For example a local", "appliance and the cloud"]),
             ("1", "copy off site", ["Survives fire, flood", "or theft"]), ("1", "copy offline or immutable", ["Attackers cannot", "reach or change it"]),
             ("0", "errors on test restore", ["Restores are tested,", "not assumed"])]
    w, gap = 150, 14
    for i, (n, t, ln) in enumerate(items):
        x = 6 + i * (w + gap)
        key = i == 3
        s += f'<rect x="{x}" y="8" width="{w}" height="170" rx="10" fill="{GREENF if key else PALE}" stroke="{GREEND if key else "#9AB0C8"}" stroke-width="{2 if key else 1}"/>'
        s += txt(x + w / 2, 70, n, "middle", GREEND if key else NAVY, 48, True)
        tl = t.split(" ") if len(t) > 16 else [t]
        if len(tl) > 1:
            mid = (len(tl) + 1) // 2; tl = [" ".join(tl[:mid]), " ".join(tl[mid:])]
        for j, l in enumerate(tl): s += txt(x + w / 2, 100 + j * 17, l, "middle", NAVY, 13.5, True)
        for j, l in enumerate(ln): s += txt(x + w / 2, 142 + j * 16 + (8 if len(tl) == 1 else 12), l, "middle", MUTED, 12)
    return svg("The 3-2-1-1-0 backup rule: 3 copies of your data, the live data plus two backups; on 2 kinds of storage, for example a "
               "local appliance and the cloud; 1 copy off site, which survives fire, flood or theft; 1 copy offline or immutable, which "
               "cannot be reached or changed by an attacker; and 0 errors when restores are tested. The offline or immutable copy is "
               "highlighted as the one that matters against ransomware.", 830, 186, s, 640)


def body():
    calc = f"""<div class="oee-calc" role="group" aria-labelledby="c3h">
<h3 id="c3h">Try it: how long would a full restore take?</h3>
<p class="oee-hint">The starting values are the example above. A restore from the cloud is limited by your internet connection; a restore from a local copy by your network. Rebuild time covers reinstalling systems and checking them before people go back to work.</p>
<div class="oee-sliders">
<div class="oee-sl"><label for="c3-gb">Data to restore <output id="c3-gb-o"></output></label><input type="range" id="c3-gb" min="50" max="20000" step="50" value="{EX['gb']}"></div>
<div class="oee-sl"><label for="c3-mbps">Internet download speed <output id="c3-mbps-o"></output></label><input type="range" id="c3-mbps" min="10" max="2000" step="10" value="{EX['mbps']}"></div>
<div class="oee-sl"><label for="c3-local">Local network speed <output id="c3-local-o"></output></label><input type="range" id="c3-local" min="100" max="10000" step="100" value="{EX['local']}"></div>
<div class="oee-sl"><label for="c3-eff">Share of the speed you really get <output id="c3-eff-o"></output></label><input type="range" id="c3-eff" min="20" max="90" step="5" value="{EX['eff']}"></div>
<div class="oee-sl"><label for="c3-rebuild">Rebuild and checks <output id="c3-rebuild-o"></output></label><input type="range" id="c3-rebuild" min="0" max="120" step="2" value="{EX['rebuild']}"></div>
<div class="oee-sl"><label for="c3-target">Your target: back in <output id="c3-target-o"></output></label><input type="range" id="c3-target" min="4" max="240" step="4" value="{EX['target']}"></div>
</div>
<div class="oee-tiles">
<div class="oee-tile"><span class="k">From the cloud only</span><span class="v" id="c3-cloud"></span><span class="n" id="c3-cloudn"></span></div>
<div class="oee-tile key"><span class="k">From a local copy</span><span class="v" id="c3-loc"></span><span class="n" id="c3-locn"></span></div>
<div class="oee-tile"><span class="k">Data moved per hour</span><span class="v" id="c3-rate"></span><span class="n">from the cloud</span></div>
</div>
<p class="oee-hint" id="c3-read" aria-live="polite"></p>
</div>"""
    anim = """<figure class="cy3-fig" id="cy3">
<div class="cy3-chips" role="tablist" aria-label="Stages of the attack"></div>
<div class="cy3-bar" aria-hidden="true"><span></span></div>
<div class="cy3-stage" style="overflow-x:auto"><svg id="cy3-svg" viewBox="0 0 860 330" role="img" aria-labelledby="cy3-cap" style="width:100%;height:auto;display:block;min-width:640px" xmlns="http://www.w3.org/2000/svg" font-family="Inter,system-ui,sans-serif" font-size="13"></svg></div>
<p class="cy3-cap" id="cy3-cap" aria-live="polite"></p>
<noscript><p>Normal day: the server is backed up to a network drive, synced to the cloud, copied to an immutable cloud backup and, weekly, to a drive that is then disconnected. The attacker gets in with a stolen password, deletes the network backup, cannot delete the immutable copy or reach the offline drive, then encrypts the server; the cloud sync copies the encrypted files. Recovery comes from the immutable copy and the offline drive.</p></noscript>
<figcaption>Figure 2. What happens to each copy in a ransomware attack. The replay plays on its own; pick a stage to stop on it.</figcaption>
</figure>"""
    fails = [("Connected and reachable", "The backup sits on a network drive or server the attacker can reach with the same admin password, so it is deleted or encrypted with everything else."),
             ("Never tested", "Jobs report &ldquo;success&rdquo; but files are missing, corrupt or cannot be restored in a usable order. Nobody finds out until the day it matters."),
             ("Incomplete", "The server is backed up but not Microsoft 365 or Google mail, laptops, the line-of-business cloud app, the firewall settings or the plant&rsquo;s PLC programs."),
             ("Too slow", "The only copy is in the cloud and restoring several terabytes over the office internet takes days, while the business is stopped."),
             ("Kept too short", "Attackers can be inside for weeks before they strike. If you keep only 14 days of versions, every copy may already contain their tools or damaged files.")]
    fail_rows = "".join(f'<tr><td class="nw">{a}</td><td>{b}</td></tr>' for a, b in fails)
    what = [("Server and ERP database", "Daily or more often, plus a full image", "Your orders, stock and accounts; the hardest to rebuild"),
            ("File shares", "Daily", "Drawings, quotes, procedures"),
            ("Microsoft 365 or Google Workspace", "Daily, with a separate backup service", "Mail, OneDrive, SharePoint and Teams files can be deleted or encrypted through a synced device"),
            ("Laptops", "Daily, or keep work files only in backed-up locations", "Files saved on the desktop are often missed"),
            ("Cloud business apps", "Weekly export, if the app has no backup", "CRM, payroll, e-commerce: check what the vendor restores and for how long"),
            ("Firewall, switch and Wi-Fi settings", "After every change", "Rebuilding a network from memory takes days"),
            ("PLC, HMI and robot programs", "After every change, kept offline", "For plants: the only copy is often on one engineer&rsquo;s laptop"),
            ("Keys, licences and the backup console login", "Kept on paper or in a separate vault", "Without them you cannot open your own backups"),
            ("The incident response plan", "Printed", "You will not be able to open it on a locked server")]
    what_rows = "".join(f'<tr><td class="nw">{a}</td><td>{b}</td><td>{c}</td></tr>' for a, b, c in what)
    rto = [("ERP and order processing", "4 hours", "24 hours"), ("Email", "1 day", "4 hours"), ("Engineering file share", "1 day", "2 working days"),
           ("Accounting", "1 day", "3 working days"), ("Archive of old projects", "1 week", "2 weeks")]
    rto_rows = "".join(f'<tr><td class="nw">{a}</td><td class="nw">{b}</td><td class="nw">{c}</td></tr>' for a, b, c in rto)
    def hm(h): return f"{h:.0f} hours" if h < 48 else f"{h / 24:.1f} days"
    return f"""{F.CSS}<link rel="stylesheet" href="../assets/css/cyber.css">
<p>Almost every small business has a backup. Far fewer have one that would get them running again after ransomware. {C.series_link(1)} of this series showed that attackers go after the backups before they encrypt anything, so that paying looks like the only way out. This part explains why backups fail when they are needed, the simple rule that fixes most of it, what to back up, how to work out how long a restore would really take, and how to test it.</p>

<h2>Why backups fail when you need them</h2>
<p>Backups are the first thing attackers look for once they are inside. In Veeam&rsquo;s 2024 survey of organizations hit by ransomware, attackers tried to get at the backup repositories in 96% of attacks.{C.cite("veeam")} Sophos reported in 2025 that recovery of encrypted data from backups had fallen to its lowest level in six years.{C.cite("sophos")} Five failures account for most of the problems.</p>
<p class="oee-cap">Table 1. Five ways backups fail</p>
<table>
<tr><th>Failure</th><th>What happens</th></tr>
{fail_rows}
</table>
<p>There is a sixth limit that no backup fixes. Most ransomware groups now copy data before encrypting it and threaten to publish it. The Cyber Centre points out that backups alone are therefore not enough: they get you running again, but they do not stop a leak.{C.cite("rto")} That is why backups sit alongside the other controls in {C.series_link(2)}, and why the response plan in Part&nbsp;6 covers privacy reporting.</p>

<h2>The 3-2-1-1-0 rule</h2>
<p>The classic 3-2-1 rule (three copies, two kinds of storage, one off site) was written for fires and failed disks. Ransomware adds two numbers to it.</p>
{fig(fig_rule(), 1, "The 3-2-1-1-0 rule. The fourth number, one copy that is offline or immutable, is the one that defeats ransomware.")}
<p>The Cyber Centre&rsquo;s baseline controls ask for the same thing in their own words: back up essential data, test that you can restore it, keep backups encrypted with access restricted, and keep long-term backups (for example weekly ones) offline.{C.cite("base")} Its backup guidance recommends keeping a backup offline.{C.cite("backup")}</p>

<h2>What happens to each copy in an attack</h2>
<p>Figure 2 replays a typical attack on a small business with four copies of its data: a network drive in the office, files synced to the cloud, an immutable cloud backup and a drive that is plugged in once a week and then disconnected.</p>
{anim}
<p>The lesson of the replay: a network drive and a synced folder are convenient copies, but they are not protection against ransomware. Sync in particular copies the damage: when the files on the server are encrypted, the encrypted versions are synced to the cloud. Some sync services keep earlier versions for a while, but restoring thousands of files that way is slow, and an attacker with your admin password can delete them too. Only the copies the attacker cannot reach or cannot change survive.</p>

<h2>Offline, immutable and air-gapped</h2>
<p class="oee-cap">Table 2. Three ways to keep a copy out of an attacker&rsquo;s reach</p>
<table>
<tr><th>Term</th><th>What it means</th><th>Typical small-business form</th><th>Watch out for</th></tr>
<tr><td class="nw">Offline</td><td>Not connected to any network when not in use</td><td>A USB drive or tape swapped weekly and stored off site</td><td>Someone has to swap it; a drive left plugged in is not offline</td></tr>
<tr><td class="nw">Immutable</td><td>Connected, but locked so nobody can change or delete it until a set date</td><td>A cloud backup service or appliance with object lock or a retention lock</td><td>The lock must not be removable from the same admin account the attacker may steal</td></tr>
<tr><td class="nw">Air-gapped</td><td>Kept on a separate system with no shared accounts or network path</td><td>A backup service run by a provider, with separate logins and multi-factor</td><td>&ldquo;Air-gapped&rdquo; in a sales brochure needs checking: ask how it is separated</td></tr>
</table>
<p>For most small businesses the practical answer is an immutable cloud or appliance backup for daily copies, plus an offline copy weekly or monthly. The backup console should have its own login with multi-factor authentication, not the everyday Windows or Microsoft 365 admin account.</p>

<h2>What to back up</h2>
<p class="oee-cap">Table 3. A backup checklist</p>
<table>
<tr><th>What</th><th>How often</th><th>Why it matters</th></tr>
{what_rows}
</table>
<p>A common surprise: Microsoft 365 and Google Workspace keep your services running, but they are not a full backup of your data against deletion or encryption. Check what your plan restores and for how long, and add a separate backup service if it falls short.</p>

<h2>How much can you lose, and how fast must you be back?</h2>
<p>Two questions set the design of any backup. How much recent work can you afford to lose? That sets how often you back up (IT people call it the recovery point objective). How long can you be without the system? That sets how quickly you must be able to restore (the recovery time objective). Answer them for each important system with the people who use it, not only with IT.</p>
<p class="oee-cap">Table 4. Example targets for an illustrative 40-person fabricator in Vancouver</p>
<table>
<tr><th>System</th><th>Most work it can lose</th><th>Back within</th></tr>
{rto_rows}
</table>
<p>Now check whether the backup can meet those targets. Say the fabricator has about {EX['gb']:,} GB to restore, an office internet connection of {EX['mbps']} Mbps and a local network of {EX['local']:,} Mbps, and needs about {EX['rebuild']} hours to rebuild and check the systems. At {EX['eff']}% of the rated speed, restoring everything from the cloud takes about {hm(H_CLOUD)}. From a local copy it takes about {hm(H_LOCAL)}. Table 4 sets 24 hours for the ERP. Restoring everything from the local copy would fit inside that; restoring from the cloud alone would not.</p>
{calc}
<p>If the cloud-only figure is longer than you can afford to be down, you need a local copy (an immutable backup appliance, for example), a faster connection for the restore, or a provider who can ship your data on a drive. Restore the most important systems first; the archive of old projects can wait.</p>

<h2>Test it every quarter</h2>
<p>A backup that has never been restored is a hope, not a plan. A simple quarterly test:</p>
<ol>
<li><strong>Pick a system</strong>, rotating through the list in Table 3 so each one is tested at least once a year.</li>
<li><strong>Restore it somewhere safe</strong>, such as a test machine or a separate folder, not over the live system.</li>
<li><strong>Time it</strong> from the moment you start to the moment a user confirms it works.</li>
<li><strong>Check it as a user would</strong>: open the ERP and look up yesterday&rsquo;s orders, open a drawing, search an old email.</li>
<li><strong>Write down the result</strong>: date, system, time taken, problems found and who fixed them. Compare the time with the target in Table 4.</li>
</ol>
<p>Once a year, also practise restoring from the offline or immutable copy alone, as if everything connected to the network were gone.</p>

<h2>Questions to ask your IT provider</h2>
<ol>
<li>Which of our systems are backed up, how often, and for how long are versions kept?</li>
<li>Which copy can an attacker with our admin password not delete? How is it protected?</li>
<li>Does the backup console have its own login with multi-factor authentication?</li>
<li>Are Microsoft 365 or Google Workspace, laptops and our cloud apps included?</li>
<li>When did you last restore a whole system for us, and how long did it take?</li>
<li>How long would a full restore take from each copy, and in what order would you restore our systems?</li>
<li>Will you alert us if a backup job fails, and who checks the alerts?</li>
<li>Is any of this outside our current agreement?</li>
</ol>
<p>If the answers are vague, the <a href="{C.ASSESS}">Cyber Readiness Assessment</a> turns them into a list of priorities and a 90-day plan you can take to your provider. The Cyber Centre&rsquo;s ransomware playbook has more detail on preparing for and recovering from an attack.{C.cite("playbook")}</p>

<h2>The series</h2>
{C.series_list(3)}

<div class="oee-takeaway"><p><strong>Takeaway.</strong> A backup only protects you against ransomware if the attacker cannot reach it or change it, if it covers everything you need, if it can be restored fast enough, and if you have proved that by restoring it. Follow the 3-2-1-1-0 rule, keep at least one copy offline or immutable with its own login, keep versions long enough to go back before the attacker arrived, and test a restore every quarter.</p></div>
{C.NOTE}{JS}"""


def article():
    b, order = C.finalize(body())
    b += C.sources_html(order) + C.related_html([C.SLUGS[1], C.SLUGS[2], "management-of-change-for-small-plants"])
    return dict(slug=SLUG, title="Backups That Survive Ransomware: The 3-2-1-1-0 Rule for Small Businesses",
                desc="Why backups fail when ransomware hits, the 3-2-1-1-0 rule, offline versus immutable copies, what to back up, a restore-time calculator and a test plan.",
                cats=["digital-technology"], tags=["backup", "ransomware", "immutable backup", "3-2-1 rule", "disaster recovery", "RTO", "RPO", "small business"],
                body=F.nowrap(b.strip(), [(1, 0, 26), (3, 0, 36), (4, 0, 30)]), date=DATE, author="Quak Foo Lee", read="11 min read",
                series=C.SER(3), cover_label="Cybersecurity for SMEs", related=[C.SLUGS[1], C.SLUGS[2]])


if __name__ == "__main__":
    a = article()
    json.dump(a, open(os.path.join(HERE, SLUG + ".json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print("wrote", SLUG, "| desc", len(a["desc"]), "| cloud h", round(H_CLOUD, 1), "local h", round(H_LOCAL, 1))

"""Cybersecurity series, Part 5: identity and access (draft, V5.89).

Multi-factor authentication and which kinds resist phishing (Figure 1, a ladder), where to turn it on first, passwords and
password managers, admin accounts and least privilege, joiners/movers/leavers, a quarterly access review, and an
MFA coverage checker (assets/js/cyber5.js).

Usage: python3 content/articles/cyber_part5_article.py
       python3 content/gen/add_article.py identity-and-access-mfa-passwords-and-leavers
"""
import json, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import feed_articles as F
import cyber_common as C

NAVY, BLUE, GREEN, GREEND, ORANGE, RED = F.NAVY, F.BLUE, F.GREEN, F.GREEND, F.ORANGE, F.RED
MUTED, LINE, PALE, GREENF, ORANGEF = F.MUTED, F.LINE, F.PALE, F.GREENF, F.ORANGEF
svg, fig, txt, box, DEFS = F.svg, F.fig, F.txt, F.box, F.DEFS

SLUG = C.SLUGS[5]
DATE = "2026-11-30"
JS = '<script src="../assets/js/cyber5.js" defer></script>'
SYSTEMS = [("email", "Email (Microsoft 365 or Google Workspace)", 3), ("remote", "Remote access: VPN, remote desktop, remote support tools", 3),
           ("admin", "Administrator accounts (cloud and computers)", 3), ("bank", "Online banking and payment portals", 3),
           ("acct", "Accounting and payroll software", 2), ("pm", "Password manager", 2), ("backup", "Backup console", 2),
           ("cloud", "Other cloud apps: CRM, file sharing, e-commerce", 1), ("social", "Company social media and domain registrar", 1)]


def fig_ladder():
    """MFA methods from weakest to strongest, as rising steps."""
    s = ""
    steps = [("Password only", "Stolen or guessed", "passwords work alone", "#B43E3E", "#F8E1E1"),
             ("Code by text", "Better; codes can be", "phished or SIM-swapped", ORANGE, "#FFF6EC"),
             ("Code from an app", "Good; a fake page can", "still ask for the code", "#B78A1E", "#FBF3DD"),
             ("Push with number", "Good; stops people", "approving by mistake", BLUE, PALE),
             ("Passkey or key", "Phishing-resistant:", "won\u2019t sign in to fakes", GREEND, GREENF)]
    w, gap, base = 162, 10, 230
    for i, (t, a, b, c, f) in enumerate(steps):
        x = 10 + i * (w + gap); h = 70 + i * 30; y = base - h
        s += f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="8" fill="{f}" stroke="{c}" stroke-width="{2 if i == 4 else 1.2}"/>'
        s += txt(x + w / 2, y + 22, t, "middle", c, 13.5, True)
        s += txt(x + w / 2, y + 44, a, "middle", NAVY, 11.5) + txt(x + w / 2, y + 59, b, "middle", NAVY, 11.5)
    s += f'<line x1="10" y1="{base + 14}" x2="{10 + 5 * (w + gap) - gap}" y2="{base + 14}" stroke="{MUTED}" stroke-width="1.2" marker-end="url(#ah)"/>'
    s += txt(10, base + 32, "Weaker", "start", MUTED, 12, True) + txt(10 + 5 * (w + gap) - gap, base + 32, "Stronger", "end", MUTED, 12, True)
    return svg("A ladder of sign-in methods from weaker to stronger. Password only: stolen or guessed passwords work on their own. "
               "Code by text message: better, but codes can be phished or the SIM swapped. Code from an authenticator app: good, but "
               "a fake sign-in page can still ask for the code. Push notification with number matching: good, and stops people "
               "approving prompts by mistake. Passkey or security key: phishing-resistant, because it will not sign in to a fake site.",
               870, 274, DEFS + s, 640)


def body():
    rows = "".join(f'<div class="cy5-row" data-k="{k}" data-w="{w}"><span class="cy5-t">{t}</span><span class="cy2-opts" role="radiogroup" aria-label="{t}">'
                   + "".join(f'<label><input type="radio" name="cy5-{k}" value="{v}"><span>{l}</span></label>' for v, l in (("3", "Passkey or key"), ("2", "App or push"), ("1", "Text code"), ("0", "None"), ("na", "Not used")))
                   + '</span></div>' for k, t, w in SYSTEMS)
    jml = [("Joiner", "Own named account; access only to what the role needs; multi-factor set up on day one; password manager account; short security briefing.", "Hiring manager and IT"),
           ("Mover", "Add the new role&rsquo;s access and remove the old role&rsquo;s. People who change jobs inside a company often keep everything they ever had.", "Manager and IT"),
           ("Leaver", "Disable the account on the last day (or the moment of dismissal); remove remote access, cloud apps and building access; change shared passwords they knew; transfer mailbox and files; collect and wipe devices.", "Manager, HR and IT"),
           ("Contractor or vendor", "Named account with an end date; multi-factor; access only while the work is under way; removed when it ends.", "Contract owner")]
    jml_rows = "".join(f'<tr><td class="nw">{a}</td><td>{b}</td><td>{c}</td></tr>' for a, b, c in jml)
    return f"""{F.CSS}<link rel="stylesheet" href="../assets/css/cyber.css">
<p>Most attacks on small businesses do not break in; they log in. A password reused on a breached website, typed into a fake sign-in page or guessed, is enough when nothing else is asked for. This part covers the accounts side of security: multi-factor authentication and which kinds hold up against phishing, passwords, administrator rights, and removing access when people leave. It corresponds to controls 5 and 12 of the Cyber Centre&rsquo;s baseline controls, covered in {C.series_link(2)}.{C.cite("base")}</p>

<h2>Why accounts are the front door</h2>
<p>In Sophos&rsquo;s 2025 survey of organizations hit by ransomware, stolen credentials were the second most common way in, used in 23% of attacks, after unpatched weaknesses.{C.cite("sophos")} A Microsoft study of business accounts found that multi-factor authentication cut the risk of account compromise by more than 99%, and that authenticator apps did better than text-message codes.{C.cite("mfa")} No other single control removes so much risk for so little money.</p>

<h2>Not all multi-factor is equal</h2>
<p>Multi-factor authentication asks for something beyond the password: a code, a tap on a phone, a fingerprint or a security key. All forms improve security,{C.cite("base")} and the Cyber Centre strongly recommends phishing-resistant methods based on the FIDO standard (passkeys and security keys).{C.cite("mfaguide")}</p>
{fig(fig_ladder(), 1, "Sign-in methods from weaker to stronger. Any step up from a password alone is a large gain; passkeys and security keys also defeat fake sign-in pages.")}
<p>Why phishing resistance matters: criminals now run fake sign-in pages that sit between the user and the real site, pass on the password and the code as the user types them, and steal the signed-in session. The Cyber Centre has published findings from more than 100 such &ldquo;adversary-in-the-middle&rdquo; campaigns it detected, and calls phishing-resistant MFA critical for cloud accounts.{C.cite("aitm")} For its own systems, the Government of Canada requires a phishing-resistant authenticator for highly privileged and high-profile users, and strongly recommends one for everyone else.{C.cite("gcmfa")} A small business does not have to match that everywhere at once, but it is the direction to move in, starting with administrators and finance.</p>

<h2>Where to turn it on first</h2>
<p>Start with the accounts that would hurt most if taken over, then work down the list. Use the checker to see your own coverage.</p>
<div class="oee-calc cy5" role="group" aria-labelledby="cy5h">
<h3 id="cy5h">Try it: multi-factor coverage check</h3>
<p class="oee-hint">For each system, pick the strongest sign-in method that every user has to use. Your answers stay on this page.</p>
<div class="cy5-list">{rows}</div>
<div class="oee-tiles">
<div class="oee-tile key"><span class="k">Coverage score</span><span class="v" id="cy5-score">&ndash;</span><span class="n" id="cy5-n">Answer the systems above</span></div>
<div class="oee-tile"><span class="k">Without multi-factor</span><span class="v" id="cy5-none">&ndash;</span></div>
<div class="oee-tile"><span class="k">Phishing-resistant</span><span class="v" id="cy5-pr">&ndash;</span></div>
</div>
<div id="cy5-next" aria-live="polite"></div>
</div>
<p>Two practical points. Turn off older sign-in methods (&ldquo;legacy authentication&rdquo;) that skip multi-factor, or the attacker will simply use them. And protect the recovery path: if a password reset only needs a text message, that becomes the weak point.</p>

<h2>Passwords: fewer, longer, never reused</h2>
<ul>
<li><strong>Use a business password manager</strong> so everyone can have a different, long password for every system, and share team logins without sticky notes. The Cyber Centre advises protecting the password manager itself with a strong password and multi-factor.{C.cite("pass")}</li>
<li><strong>Prefer passphrases</strong>, several random words, for the few passwords people must remember, such as the computer login and the password manager.</li>
<li><strong>Change passwords when there is reason to</strong>, such as a suspected compromise or a leaver who knew a shared password, rather than on a fixed schedule. The baseline controls take the same approach.{C.cite("base")}</li>
<li><strong>Multi-factor changes the arithmetic.</strong> The Cyber Centre notes that with multi-factor in place, a shorter password can be acceptable, because the extra factor adds the protection.{C.cite("pass")} That is still no excuse for reusing passwords, and the password manager and computer logins should stay long.</li>
</ul>

<h2>Administrator rights: few people, separate accounts</h2>
<p>An administrator account can turn off security, read every mailbox and delete backups. The baseline controls ask for least privilege and for admin accounts kept separate from everyday user accounts.{C.cite("base")}</p>
<ul>
<li><strong>Two or three named people</strong> hold admin rights, each with a separate admin account used only for admin work, never for email or browsing.</li>
<li><strong>Remove local admin rights</strong> from staff computers, so a malicious download cannot install itself or switch off protection.</li>
<li><strong>Keep one emergency (&ldquo;break-glass&rdquo;) admin account</strong> with a long password stored offline in a safe, for the day the normal admins are locked out. Alert on any use of it.</li>
<li><strong>Your IT provider gets its own named accounts</strong> with multi-factor, not a shared login, and you can see when they are used.</li>
<li><strong>No shared accounts</strong> for everyday work. Every person signs in as themselves, so you know who did what and can remove one person without disrupting everyone.</li>
</ul>

<h2>Joiners, movers and leavers</h2>
<p class="oee-cap">Table 1. Access through a person&rsquo;s time with the business</p>
<table>
<tr><th>Event</th><th>What to do</th><th>Who</th></tr>
{jml_rows}
</table>
<p>The leaver step fails most often, usually because HR, the manager and IT each assume someone else did it. Put it on a checklist with a name next to each line, and have IT confirm in writing when it is done.</p>

<h2>A quarterly access review</h2>
<p>Once a quarter, spend an hour on these five checks:</p>
<ol>
<li>Compare the list of user accounts in your email and cloud systems with the current staff list. Disable anything that does not match.</li>
<li>List everyone with administrator rights. Confirm each one still needs them.</li>
<li>Check the multi-factor report: every account enrolled, including shared mailboxes and service accounts.</li>
<li>Review who has access to finance, payroll and the backup console.</li>
<li>Remove vendor and contractor accounts whose work has ended.</li>
</ol>

<h2>The series</h2>
{C.series_list(5)}

<div class="oee-takeaway"><p><strong>Takeaway.</strong> Turn on multi-factor authentication for email, remote access, administrator and banking accounts first, and move administrators and finance staff to passkeys or security keys. Give everyone a password manager, keep admin rights with two or three people on separate accounts, and remove access on a person&rsquo;s last day. Check it all with a one-hour review every quarter. The <a href="{C.ASSESS}">Cyber Readiness Assessment</a> checks these controls alongside the rest of the baseline.</p></div>
{C.NOTE}{JS}"""


def article():
    b, order = C.finalize(body())
    b += C.sources_html(order) + C.related_html([C.SLUGS[2], C.SLUGS[4], "agent-security-and-identity-prompt-injection-least-privilege-credentials-audit"])
    return dict(slug=SLUG, title="Identity and Access for Small Businesses: MFA, Passwords, Admin Rights and Leavers",
                desc="Which kinds of multi-factor resist phishing, where to turn it on first, passwords, admin rights and removing leavers, with a coverage check.",
                cats=["digital-technology"], tags=["multi-factor authentication", "MFA", "passkeys", "password manager", "least privilege", "access control", "small business"],
                body=F.nowrap(b.strip(), [(1, 0, 22), (1, 2, 22)]), date=DATE, author="Quak Foo Lee", read="9 min read",
                series=C.SER(5), cover_label="Cybersecurity for SMEs", related=[C.SLUGS[2], C.SLUGS[4]])


if __name__ == "__main__":
    a = article()
    json.dump(a, open(os.path.join(HERE, SLUG + ".json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print("wrote", SLUG, "| desc", len(a["desc"]))

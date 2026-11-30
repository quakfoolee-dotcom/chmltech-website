"""Cybersecurity series, Part 4: business email compromise and payment fraud (draft, V5.89).

The five common forms, AI voice and video fakes, the call-back rule as a swim lane (Figure 1, also written as a PNG for
the deliverables), payment and email controls, red flags with an interactive example email (assets/js/cyber4.js), and
what to do in the first hour if money has gone.

Usage: python3 content/articles/cyber_part4_article.py [--png]
       python3 content/gen/add_article.py business-email-compromise-and-payment-fraud-for-small-businesses
"""
import json, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import feed_articles as F
import cyber_common as C

NAVY, BLUE, GREEN, GREEND, ORANGE, RED = F.NAVY, F.BLUE, F.GREEN, F.GREEND, F.ORANGE, F.RED
MUTED, LINE, PALE, GREENF, ORANGEF = F.MUTED, F.LINE, F.PALE, F.GREENF, F.ORANGEF
svg, fig, txt, box, arrow, DEFS = F.svg, F.fig, F.txt, F.box, F.arrow, F.DEFS

SLUG = C.SLUGS[4]
DATE = "2026-11-30"
JS = '<script src="../assets/js/cyber4.js" defer></script>'
LANES = ["Email inbox", "Accounts payable", "Supplier", "Second approver"]
LANE_C = [("#8794A1", "#EEF0F3"), (BLUE, PALE), (GREEND, GREENF), ("#5B5BD0", "#ECECFA")]


def elbow(x1, y1, x2, y2, col=NAVY, w=1.6):
    """Right-angle connector from the right face of one step to the left face of the next."""
    xm = (x1 + x2) / 2
    return (f'<path d="M{x1},{y1} H{xm} V{y2} H{x2}" fill="none" stroke="{col}" stroke-width="{w}" '
            f'stroke-linejoin="round" marker-end="url(#ah)"/>')


def swim(standalone=False):
    LH, X0, STEP, B, H = 92, 120, 172, 136, 52
    col = lambda i: 130 + i * STEP
    W = col(5) + B + 14
    s = DEFS
    if standalone: s += f'<rect width="{W}" height="{LH * 4 + 64}" fill="#fff"/>'
    for i, (n, (c, f)) in enumerate(zip(LANES, LANE_C)):
        y = 14 + i * LH
        s += f'<rect x="10" y="{y}" width="{W - 20}" height="{LH}" fill="{f}" opacity=".55" stroke="{c}"/>'
        s += f'<rect x="10" y="{y}" width="{X0 - 20}" height="{LH}" fill="{c}"/>'
        words = n.split(" ")
        for j, wd in enumerate(words):
            s += txt(10 + (X0 - 20) / 2, y + LH / 2 + 5 - (len(words) - 1) * 8 + j * 16, wd, "middle", "#fff", 12.5, True)
    cy = lambda lane: 14 + lane * LH + LH / 2
    nodes = {1: (0, col(0), ["1. Email asks to", "change bank details"]), 2: (1, col(1), ["2. Freeze: no change,", "no payment; log it"]),
             4: (2, col(3), ["4. Supplier states", "the account details", "themselves"]), 5: (3, col(4), ["5. Checks the call note;", "approves the change"]),
             6: (1, col(5), ["6. Change made; next", "payment confirmed"]), 7: (0, col(3), ["Stop: report the", "email as fraud"])}
    DX, DY = 64, 36
    for k, (lane, x, lines) in nodes.items():
        c = ORANGE if k == 7 else LANE_C[lane][0]
        s += box(x, cy(lane) - (H + 12 * (len(lines) > 2)) / 2, B, H + 12 * (len(lines) > 2), lines, fill="#FFF6EC" if k == 7 else "#fff", stroke=c, fs=11.3, tc=ORANGE if k == 7 else NAVY)
    mx, my = col(2) + B / 2, cy(1)        # decision 3
    c = LANE_C[1][0]
    s += f'<polygon points="{mx},{my - DY} {mx + DX},{my} {mx},{my + DY} {mx - DX},{my}" fill="#fff" stroke="{c}" stroke-width="1.6"/>'
    s += txt(mx, my - 4, "3. Call a number", "middle", NAVY, 11, True) + txt(mx, my + 11, "already on file", "middle", NAVY, 11, True)
    right = lambda k: nodes[k][1] + B
    left = lambda k: nodes[k][1] - 2
    s += elbow(right(1), cy(0), left(2), cy(1))                                    # 1 -> 2
    s += f'<line x1="{right(2)}" y1="{cy(1)}" x2="{mx - DX - 2}" y2="{cy(1)}" stroke="{NAVY}" stroke-width="1.6" marker-end="url(#ah)"/>'   # 2 -> 3
    # Confirmed: from the right vertex, a right-angle connector into step 4's left face (supplier lane)
    s += elbow(mx + DX, cy(1), left(4), cy(2), GREEND)
    s += txt(mx + DX + 6, cy(1) - 8, "Confirmed", "start", GREEND, 11, True)
    # Not confirmed: up from the top vertex to the email lane, then right into the fraud box's left face
    s += f'<path d="M{mx},{my - DY} V{cy(0)} H{left(7)}" fill="none" stroke="{ORANGE}" stroke-width="1.6" stroke-dasharray="5 3" stroke-linejoin="round" marker-end="url(#ah)"/>'
    s += txt(mx + 6, cy(0) - 8, "Not confirmed", "start", ORANGE, 11, True)
    s += elbow(right(4), cy(2), left(5), cy(3))                                    # 4 -> 5
    s += elbow(right(5), cy(3), left(6), cy(1))                                    # 5 -> 6
    s += txt(W - 14, LH * 4 + 42, "Never use a phone number, link or contact from the email itself", "end", MUTED, 12)
    if standalone: s += txt(14, LH * 4 + 42, "Chmltech: the call-back rule for bank detail changes", "start", MUTED, 12)
    return s, W, LH * 4 + 56


def fig_swim():
    s, W, H = swim()
    return svg("Swim lane map of the call-back rule with four lanes: email inbox, accounts payable, the supplier on a known number, "
               "and a second approver. 1, an email asks to change a supplier's bank details. 2, accounts payable freezes: no change "
               "and no payment, and logs the request. 3, accounts payable calls the supplier on a number already on file. If the "
               "supplier does not confirm, stop and report the email as fraud. If confirmed, 4, the supplier states the account details themselves on the call. "
               "5, a second approver checks the call note and approves the change. 6, accounts payable makes the change and confirms "
               "the next payment. Never use a phone number, link or contact from the email itself.", W, H, s, 680)


def body():
    forms = [("Supplier bank change", "An email that looks like it comes from a real supplier says it has changed banks and asks you to pay the next invoice to a new account.", "Payment redirection; often follows a real order thread"),
             ("Executive impersonation", "A message that looks like it comes from the owner or a director asks for an urgent, confidential transfer or gift cards.", "Urgency, secrecy, the boss is &ldquo;in a meeting&rdquo;"),
             ("Fake invoice", "An invoice for goods or services you never ordered, or from a domain one letter different from a real supplier.", "Look-alike domain; small amounts that slip through"),
             ("Payroll diversion", "An employee&rsquo;s &ldquo;email&rdquo; asks HR or payroll to send their pay to a new account.", "The real employee notices only on payday"),
             ("Your own mailbox taken over", "An attacker logs in to one of your mailboxes, reads it for weeks and sends requests from it to your customers.", "Hidden forwarding rules; customers pay the attacker")]
    form_rows = "".join(f'<tr><td class="nw">{a}</td><td>{b}</td><td>{c}</td></tr>' for a, b, c in forms)
    flags = [("The request changes where money goes", "Any new bank account, new payee or new payment method"),
             ("Urgency or secrecy", "&ldquo;Today&rdquo;, &ldquo;before the cut-off&rdquo;, &ldquo;keep this between us&rdquo;"),
             ("A small change in the address", "rnicrosoft for microsoft, a .co instead of .ca, a free email account"),
             ("Reply-to differs from the sender", "Replies go to an address you have never seen"),
             ("Attachment or link to &ldquo;view the invoice&rdquo;", "A sign-in page that asks for your email password"),
             ("Unusual channel", "A text or voice message asking to move a payment conversation off email")]
    flag_rows = "".join(f'<tr><td class="nw">{a}</td><td>{b}</td></tr>' for a, b in flags)
    demo = """<div class="cy4" role="group" aria-labelledby="cy4h">
<h3 id="cy4h">Try it: how many red flags can you spot?</h3>
<p class="oee-hint">An example email to an accounts payable clerk. Look for the warning signs, then press the button to check.</p>
<div class="cy4-mail" aria-label="Example email">
<p class="cy4-hd"><span>From:</span> Karen Liu, Accounts Receivable &lt;<b data-f="1">karen.liu@coastal-steel-supp1y.com</b>&gt;</p>
<p class="cy4-hd"><span>Reply-to:</span> <b data-f="2">accounts.cssupply@outlook.com</b></p>
<p class="cy4-hd"><span>Subject:</span> RE: PO 4471 &ndash; updated remittance details</p>
<div class="cy4-bd"><p>Hi Mark,</p><p>Further to your order 4471, please note <b data-f="3">we have moved our banking to a new institution</b> following our annual audit. Kindly update our file with the attached details and <b data-f="4">process the outstanding balance of $48,600 today</b>, as the old account will be closed at 3 pm.</p><p><b data-f="5">Please do not call the office, as our phone lines are being upgraded this week</b>; reply to this email if you have questions.</p><p>Regards,<br>Karen</p><p class="cy4-att"><b data-f="6">Remittance_update.pdf.html</b></p></div>
</div>
<div class="btn-row"><button type="button" class="btn btn-ghost" id="cy4-btn" aria-expanded="false" aria-controls="cy4-ans">Show the red flags</button></div>
<ol class="cy4-ans" id="cy4-ans" hidden>
<li><strong>The sender&rsquo;s domain is a look-alike.</strong> &ldquo;supp1y&rdquo; uses the number 1 instead of the letter l.</li>
<li><strong>Replies go to a free email account</strong>, not the supplier&rsquo;s domain.</li>
<li><strong>It changes where the money goes.</strong> This alone means: call a number already on file.</li>
<li><strong>Urgency:</strong> pay a large amount today, before a deadline.</li>
<li><strong>It tells you not to call.</strong> Fraudsters block the one check that would expose them.</li>
<li><strong>The attachment is a web page in disguise</strong> (.pdf.html), likely a fake sign-in page.</li>
</ol>
</div>"""
    return f"""{F.CSS}<link rel="stylesheet" href="../assets/css/cyber.css">
<p>{C.series_link(1)} of this series showed that scams and fraud are the most common cyber incident at Canadian businesses, ahead of ransomware. This part is about the most damaging of them for a small business: business email compromise, where a criminal uses email to trick someone into sending money to the wrong account. No malware is needed, so antivirus does not stop it. A process does.</p>

<h2>How big the problem is</h2>
<p>Statistics Canada found that 55% of businesses affected by a cyber incident in 2025 were hit by scams and fraud.{C.cite("sc25")} The Canadian Anti-Fraud Centre (CAFC) received 813 reports of spear phishing in 2025, the category that covers business email compromise, with $67.9 million in reported losses.{C.cite("cafc25")} In the first six months of 2026 alone, reported spear phishing losses were about $57.7 million.{C.cite("cafc26")} The RCMP describes spear phishing, including business email compromise, as one of the most reported of the roughly 40 fraud types the CAFC records.{C.cite("rcmpbec")}</p>
<p>These are reported losses. Many businesses never report, so the real figures are higher.</p>

<h2>Five forms it takes</h2>
<p class="oee-cap">Table 1. Common forms of business email compromise</p>
<table>
<tr><th>Form</th><th>What happens</th><th>Typical sign</th></tr>
{form_rows}
</table>
<p>The supplier bank change is the most costly for most small businesses, because the amounts are real invoice amounts and the email often arrives in a genuine thread about a genuine order.</p>

<h2>Why AI makes it harder to spot</h2>
<p>The Cyber Centre reports that criminals use generative AI to write convincing messages, design social engineering campaigns and create deepfakes.{C.cite("rto")} In practice that means fluent emails with no spelling mistakes, written in the style of the person they imitate, and cloned voices that can leave a voicemail or join a call as the owner. Verizon&rsquo;s 2026 report found that phishing by phone and text had a median click rate 40% higher than phishing by email.{C.cite("dbir26")}</p>
<p>The answer is not to train people to spot better fakes. It is to make the decision depend on something the criminal does not control: a phone number you already had before the request arrived.</p>

<h2>The call-back rule</h2>
<p>Write this rule down, train it and apply it every time, including for the owner and long-standing suppliers: <strong>no change to anyone&rsquo;s bank details, and no unusual payment, without a phone call to a number already on file, and a second person&rsquo;s approval.</strong></p>
{fig(fig_swim(), 1, "The call-back rule as a process. The check that matters is step 3: the number comes from your own records, never from the email.")}
<ol>
<li><strong>Freeze.</strong> Do not change the vendor record or release any payment because of the email. Log the request.</li>
<li><strong>Call a number you already have</strong>: the vendor file, a past invoice, the supplier&rsquo;s website typed in by hand. Never a number, link or contact in the request.</li>
<li><strong>Ask open questions.</strong> &ldquo;Can you confirm the account details you want us to use?&rdquo; rather than reading out the new details and asking for a yes.</li>
<li><strong>Record the call</strong>: date, who you spoke to, what they confirmed.</li>
<li><strong>Second approval.</strong> A second person checks the call note and approves the change in the vendor master.</li>
<li><strong>Confirm the first payment</strong> to the new account with the supplier after it is sent.</li>
</ol>
<p>Apply the same rule to payroll changes (call the employee on the number in their HR file) and to any urgent request from the owner (call them on their own number, or ask a question only the real person would know).</p>

<h2>Payment and email controls that back it up</h2>
<p class="oee-cap">Table 2. Controls that make fraud harder</p>
<table>
<tr><th>Control</th><th>What to do</th></tr>
<tr><td class="nw">Two people for large payments</td><td>Set an amount above which a second person approves in the banking portal; keep setting up a payee and releasing a payment with different people.</td></tr>
<tr><td class="nw">Vendor master change log</td><td>Every change to a supplier&rsquo;s bank details is logged with the call note and both names, and reviewed monthly.</td></tr>
<tr><td class="nw">Bank fraud services</td><td>Ask your bank what payee verification, payment alerts or payment approval services it offers for business accounts.</td></tr>
<tr><td class="nw">Multi-factor authentication</td><td>On every mailbox, so a stolen password does not hand over your email. See Part&nbsp;5.</td></tr>
<tr><td class="nw">DMARC on your domain</td><td>Once set to quarantine or reject, stops criminals sending email that pretends to come from your exact domain; part of the Cyber Centre&rsquo;s baseline perimeter controls.{C.cite("base")} It does not stop look-alike domains such as the one in the example below, which is why the call-back rule still matters.</td></tr>
<tr><td class="nw">External email tag</td><td>Mark messages from outside the company, so a fake &ldquo;owner&rdquo; email stands out.</td></tr>
<tr><td class="nw">Block automatic forwarding</td><td>Stop mailboxes forwarding mail to outside addresses, and alert on new inbox rules, the usual sign of a taken-over mailbox.</td></tr>
</table>

<h2>Red flags</h2>
<p class="oee-cap">Table 3. Warning signs in a payment request</p>
<table>
<tr><th>Red flag</th><th>Examples</th></tr>
{flag_rows}
</table>
<p>The first row is the only one that matters for the rule: <strong>any request that changes where money goes gets a call-back</strong>, however genuine it looks. The others help people notice, but a well-made fraud may show none of them.</p>
{demo}

<h2>If money has already gone: the first hour</h2>
<ol>
<li><strong>Call your bank&rsquo;s fraud line immediately</strong> and ask them to recall or freeze the transfer. Speed matters most.</li>
<li><strong>Report it</strong> to your local police and the Canadian Anti-Fraud Centre. The CAFC says reporting quickly may improve the chance of recovering funds; in May 2026 it worked with a Canadian financial institution to help recover about $3.5 million from a payment redirection fraud against a Quebec business.{C.cite("cafcrec")}</li>
<li><strong>Keep the evidence.</strong> Do not delete the emails; save them with their full headers, and the invoices and bank records.</li>
<li><strong>Check your own mailboxes.</strong> Reset the password, sign out all sessions, check for forwarding and inbox rules, and confirm multi-factor is on. If a mailbox was taken over, report it to the Cyber Centre as well; the RCMP points businesses to the Cyber Centre when a technical compromise may have occurred.{C.cite("rcmpbec")}</li>
<li><strong>Warn the real supplier and your customers</strong> if your mailbox may have been used to send requests.</li>
<li><strong>Call your insurer</strong> if you have cover; social engineering losses are often covered only under a specific clause or limit. See Part&nbsp;7.</li>
</ol>

<h2>A ten-minute team exercise</h2>
<p>Print the example email above without the answers. Give it to everyone who can change vendor details or release payments, and ask: what would you do next, and who would you call? If anyone would reply to the email or update the bank details, the rule is not yet a habit. Repeat every few months with a new example, including a voicemail &ldquo;from the owner&rdquo;. The free course <a href="{C.COURSE}">Cybersecurity and Ransomware Basics for SMEs</a> has a module on payment fraud, and the <a href="{C.ASSESS}">Cyber Readiness Assessment</a> checks your payment controls.</p>

<h2>The series</h2>
{C.series_list(4)}

<div class="oee-takeaway"><p><strong>Takeaway.</strong> Business email compromise steals money without any malware, so the defence is a rule, not a product: no change to bank details or unusual payment without a call to a number already on file and a second person&rsquo;s approval. Back it up with multi-factor on every mailbox, DMARC on your domain and two-person approval for large payments. If money goes, call the bank first, then report it.</p></div>
{C.NOTE}{JS}"""


def article():
    b, order = C.finalize(body())
    b += C.sources_html(order) + C.related_html([C.SLUGS[1], C.SLUGS[5], C.SLUGS[6]])
    return dict(slug=SLUG, title="Business Email Compromise and Payment Fraud: The Call-Back Rule That Stops It",
                desc="The five forms of business email compromise, why AI makes them harder to spot, the call-back rule, payment controls and the first hour after a loss.",
                cats=["digital-technology"], tags=["business email compromise", "payment fraud", "spear phishing", "invoice fraud", "deepfake", "small business", "Canada"],
                body=F.nowrap(b.strip(), [(1, 0, 26), (2, 0, 30), (3, 0, 40)]), date=DATE, author="Quak Foo Lee", read="10 min read",
                series=C.SER(4), cover_label="Cybersecurity for SMEs", related=[C.SLUGS[1], C.SLUGS[5], C.SLUGS[6]])


if __name__ == "__main__":
    a = article()
    json.dump(a, open(os.path.join(HERE, SLUG + ".json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    s, W, H = swim(True)
    open("/tmp/cyber4_swim.svg", "w").write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W * 2}" height="{H * 2}" font-family="Inter,system-ui,sans-serif" font-size="13">{s}</svg>')
    print("wrote", SLUG, "| desc", len(a["desc"]), "| title", len(a["title"]))

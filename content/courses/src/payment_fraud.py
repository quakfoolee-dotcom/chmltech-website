"""Source for content/courses/payment-fraud.json (run: python3 content/courses/src/payment_fraud.py)."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _common import step, E, write

M1 = [
step("What business email compromise is", 6, """
<p><strong>Business email compromise (BEC)</strong> is fraud in which a criminal uses email, or another message channel, to trick someone into sending money or sensitive information to the wrong place. It usually needs no malware. The criminal relies on a believable message, a sense of urgency and a payment process that trusts what arrives in the inbox.</p>
<h3>Why it matters to a small business</h3>
<p>Statistics Canada found that scams and fraud were a method of attack for 55% of Canadian businesses affected by a cyber incident in 2025, the most widespread method. The Canadian Anti-Fraud Centre (CAFC) received 813 reports of spear phishing in 2025, the category that covers business email compromise, with $67.9 million in reported losses. In the first six months of 2026 alone, reported spear phishing losses were about $57.7 million. These are reported losses only; the CAFC estimates that only 5% to 10% of fraud is reported, so the real figures are much higher.</p>
<h3>Why antivirus does not stop it</h3>
<p>Ransomware needs software to run on your computers, so endpoint protection can catch it. BEC usually does not. A perfectly normal-looking email asks a person to do something they do every week: pay an invoice, update a supplier record, change an employee's deposit account. The only thing that stops it reliably is a <strong>process</strong> that does not depend on the email being genuine.</p>
<h3>What this course covers</h3>
<p>You will learn the common forms of BEC, how criminals research and time their attacks, and why generative AI makes the messages harder to spot. Then you will put in place the controls that block the most common routes to a loss: the call-back rule, two-person approval, a protected vendor master file, bank fraud services, and email security such as multi-factor authentication and DMARC. The last module covers what to do in the first hour after money has gone, and how to keep the controls working.</p>
<p>This is practical guidance for owners, finance staff and managers, not legal advice. For a specific incident, call your bank, the police and the CAFC, and your insurer if you have cover.</p>
<h3>Sources</h3>
<ul class="sources">
<li>Statistics Canada, <a href="https://www150.statcan.gc.ca/n1/daily-quotidien/261021/dq261021b-eng.htm" rel="noopener">Canadian Survey of Cyber Security and Cybercrime, 2025</a> (The Daily, October 21, 2026)</li>
<li>Canadian Anti-Fraud Centre, <a href="https://antifraudcentre-centreantifraude.ca/features-vedette/2026/02/top-fraud-2025-fraudes-plus-courantes-eng.htm" rel="noopener">Top frauds of 2025</a> and <a href="https://antifraudcentre-centreantifraude.ca/features-vedette/2026/08/fraud-trends-tendances-matiere-fraude-eng.htm" rel="noopener">fraud trends, first half of 2026</a></li>
<li>Canadian Anti-Fraud Centre, <a href="https://antifraudcentre-centreantifraude.ca/news-nouvelles/2026/2026-05-13-eng.htm" rel="noopener">recovery of about $3.5 million in a payment redirection fraud</a> (May 13, 2026)</li>
<li>RCMP, <a href="https://rcmp.ca/en/federal-policing/cybercrime/cyber-features/business-email-compromise" rel="noopener">Business email compromise</a></li>
<li>Canadian Centre for Cyber Security, <a href="https://www.cyber.gc.ca/en/guidance/national-cyber-threat-assessment-2025-2026" rel="noopener">National Cyber Threat Assessment 2025–2026</a> and <a href="https://cyber.gc.ca/en/guidance/baseline-cyber-security-controls-small-and-medium-organizations" rel="noopener">Baseline cyber security controls for small and medium organizations</a></li>
<li>Verizon, <a href="https://www.verizon.com/business/resources/infographics/2026-dbir-bis-smb-revenue-losses.pdf" rel="noopener">2026 Data Breach Investigations Report, small business findings</a></li>
<li>Office of the Privacy Commissioner of Canada, <a href="https://www.priv.gc.ca/en/privacy-topics/business-privacy/breaches-and-safeguards/privacy-breaches-at-your-business/gd_pb_201810/" rel="noopener">What you need to know about mandatory reporting of breaches of security safeguards</a></li>
</ul>
""", ["BEC tricks a person into sending money to the wrong account; usually no malware is involved.", "Scams and fraud were the most widespread method of attack on affected Canadian businesses in 2025.", "A payment process that does not trust the email is the main defence."],
 "Write down every person in your business who can change a supplier's bank details or release a payment. This list is the audience for the rest of this course.",
 "Why does antivirus software usually not stop business email compromise?", ["BEC messages are encrypted, so antivirus cannot read them", "BEC relies on a convincing message and a process, not malware", "Antivirus only scans files saved to the disk and never checks email", "BEC attacks switch off antivirus before they send email"], 1,
 "Most BEC involves no malware at all; a person is persuaded to make a normal-looking payment."),
step("Five forms it takes", 7, """
<p>BEC comes in a handful of recurring forms. Knowing them helps staff recognize the pattern even when the details are new.</p>
<table><thead><tr><th>Form</th><th>What happens</th><th>Typical sign</th></tr></thead><tbody>
<tr><td>Supplier bank change</td><td>An email that looks like it comes from a real supplier says it has changed banks and asks you to pay the next invoice to a new account.</td><td>Payment redirection; often arrives in a real order thread</td></tr>
<tr><td>Executive impersonation</td><td>A message that looks like it comes from the owner or a director asks for an urgent, confidential transfer or gift cards.</td><td>Urgency, secrecy, the boss is "in a meeting"</td></tr>
<tr><td>Fake invoice</td><td>An invoice for goods or services you never ordered, or from a domain one letter different from a real supplier.</td><td>Look-alike domain; small amounts that slip through</td></tr>
<tr><td>Payroll diversion</td><td>An employee's "email" asks HR or payroll to send their pay to a new account.</td><td>The real employee notices only on payday</td></tr>
<tr><td>Your own mailbox taken over</td><td>An attacker logs in to one of your mailboxes, reads it for weeks and sends requests from it to your customers.</td><td>Hidden forwarding rules; customers pay the attacker</td></tr>
</tbody></table>
<h3>The most costly form</h3>
<p>For most small businesses the supplier bank change does the most damage. The amount is a real invoice amount, often large, and the request frequently arrives inside a genuine email thread about a genuine order, because the criminal has access to the supplier's mailbox or to yours. Nothing about the message looks wrong.</p>
<h3>You can be the victim twice</h3>
<p>If one of your mailboxes is taken over, your customers can be defrauded in your name. They pay "you" into the criminal's account, and you may lose the payment, the customer's trust, or both. That is why email security is part of fraud prevention, not just an IT matter.</p>
<p>The lab after lesson 4 asks you to sort realistic requests into normal, call back first, or report as fraud.</p>
""", ["The five common forms are supplier bank change, executive impersonation, fake invoice, payroll diversion and mailbox takeover.", "Supplier bank changes usually cost the most because the amounts and threads are real.", "A taken-over mailbox lets criminals defraud your customers in your name."],
 "Check your records for the last bank-detail change requests from suppliers or staff. For each, note how it arrived and how it was verified.",
 "Why is the supplier bank change often the most costly form of BEC for a small business?", ["Banks cannot recall payments once they reach an account at another bank", "It uses real invoice amounts, often in a genuine order thread", "It is usually sent to the owner, who approves larger amounts", "Suppliers are legally liable, so businesses report it late"], 1,
 "Real amounts in real threads look completely normal, so they are paid without question."),
step("How criminals prepare and why AI makes it harder", 7, """
<p>BEC is rarely random. Criminals prepare, and their preparation explains why the messages feel so genuine.</p>
<h3>Research</h3>
<ul><li><strong>Public information:</strong> your website, LinkedIn and news posts tell them who approves payments, who works in finance, who your customers and suppliers are, and when the owner is travelling.</li>
<li><strong>Stolen mailboxes:</strong> a phished password for a mailbox, yours or a supplier's, lets them read real invoices, payment terms and the way people write.</li>
<li><strong>Look-alike domains:</strong> registering a domain one character different, such as <em>supp1y</em> for <em>supply</em> or <em>.co</em> instead of <em>.ca</em>, costs a few dollars.</li></ul>
<h3>Timing</h3>
<p>Requests are timed to land when checking is hardest: just before a payment run, late on a Friday, at month end, or while the person who would normally confirm is away. Urgency ("the old account closes at 3 pm") is designed to stop you from checking.</p>
<h3>Generative AI</h3>
<p>The Canadian Centre for Cyber Security (the Cyber Centre) reports that criminals use generative AI to write convincing messages, design social engineering campaigns and create deepfakes. In practice that means fluent emails with no spelling mistakes, written in the style of the person they imitate, and cloned voices that can leave a voicemail or join a call sounding like the owner. Verizon's 2026 Data Breach Investigations Report found that, in phishing simulations, attacks by phone and text had a 40% higher median click rate than attacks by email.</p>
<h3>What this means for your defence</h3>
<p>Training people to spot better and better fakes is a losing race. The reliable answer is to make every payment decision depend on something the criminal does not control: <strong>a phone number you already had before the request arrived</strong>, and a second person who checks. The next module turns that into a rule.</p>
""", ["Criminals research public information and read stolen mailboxes before they strike.", "Requests are timed for payment runs, Fridays, month end and absences.", "AI removes spelling mistakes and can clone voices, so decisions must rest on independent checks, not on spotting fakes."],
 "Look at your website and LinkedIn pages as a criminal would. Note what they reveal about who approves payments and who your suppliers are.",
 "Why is relying on staff to spot poor spelling no longer an effective defence?", ["Email filters now remove most incoming messages with spelling errors", "AI writes fluent, well-styled messages and can clone voices", "Criminals now mostly use phone calls instead of email", "Staff are told to ignore spelling in supplier emails"], 1,
 "AI-written messages are fluent and personalized, so verification must not depend on how the message looks."),
step("Red flags in a payment request", 7, """
<p>Red flags help people notice a suspicious request. They are useful, but a well-made fraud may show none of them, which is why the rule in the next module applies to every request that changes where money goes.</p>
<table><thead><tr><th>Red flag</th><th>Examples</th></tr></thead><tbody>
<tr><td>The request changes where money goes</td><td>Any new bank account, new payee or new payment method</td></tr>
<tr><td>Urgency or secrecy</td><td>"Today", "before the cut-off", "keep this between us"</td></tr>
<tr><td>A small change in the address</td><td><em>rnicrosoft</em> for <em>microsoft</em>, a .co instead of .ca, a free email account</td></tr>
<tr><td>Reply-to differs from the sender</td><td>Replies go to an address you have never seen</td></tr>
<tr><td>Attachment or link to "view the invoice"</td><td>A sign-in page that asks for your email password</td></tr>
<tr><td>Unusual channel</td><td>A text or voice message asking to move a payment conversation off email</td></tr>
<tr><td>A reason not to check</td><td>"Our phones are being upgraded, please reply by email only"</td></tr>
</tbody></table>
<h3>The one that decides</h3>
<p>The first row is the only one that matters for the rule: <strong>any request that changes where money goes gets a call-back</strong>, however genuine it looks and whoever it appears to come from. The other flags help people notice that something is off; they are not a test that a request must fail before you check it.</p>
<h3>Reading an address properly</h3>
<p>On a phone, the display name ("Karen Liu, Accounts Receivable") is shown and the real address is hidden. Teach staff to open the sender details and read the full address and the reply-to address, character by character, before acting on any payment email. Attachments ending in <em>.html</em> or <em>.htm</em>, even when named like a PDF, usually open a fake sign-in page.</p>
<p>Now try the lab: sort twelve requests into normal, call back first, or report as fraud.</p>
""", ["Any request that changes where money goes gets a call-back, regardless of other signs.", "Urgency, look-alike domains, odd reply-to addresses and reasons not to check are warning signs.", "Read the full sender and reply-to address, not just the display name."],
 "Pick three recent supplier emails and open the full sender details on each. Check the domain and reply-to address against your vendor file.",
 "An email from a long-standing supplier, in a real order thread, asks you to pay the next invoice to a new account. It shows no other warning signs. What should you do?", ["Reply in the same thread asking them to confirm the change", "Call a number already in your records before changing anything", "Pay it, since a real order thread means the email is genuine", "Ask them to send the new details on company letterhead"], 1,
 "A change to where money goes always gets a call-back to a known number; a real thread can come from a compromised mailbox."),
]

M2 = [
step("The call-back rule", 8, """
<p>The single most effective control against BEC is a written rule that everyone follows every time, including the owner and long-standing suppliers:</p>
<p><strong>No change to anyone's bank details, and no unusual payment, without a phone call to a number already on file, and a second person's approval.</strong></p>
<h3>The steps</h3>
<ol><li><strong>Freeze.</strong> Do not change the vendor record or release any payment because of the email. Log the request.</li>
<li><strong>Find a number you already have:</strong> the vendor file, a past invoice, or the supplier's website typed in by hand. Never a number, link or contact in the request itself.</li>
<li><strong>Call and ask open questions.</strong> "Can you confirm the account details you want us to use?" rather than reading out the new details and asking for a yes.</li>
<li><strong>Record the call:</strong> date, who you spoke to, what they confirmed.</li>
<li><strong>Second approval.</strong> A second person checks the call note and approves the change in the vendor master.</li>
<li><strong>Confirm the first payment</strong> to the new account with the supplier after it is sent.</li></ol>
<h3>Why each step matters</h3>
<p>Step 2 is the heart of the rule. A criminal who controls the email can also control any phone number, link or "colleague" named in it. A number from your own records reaches the real supplier. Open questions in step 3 stop a nervous or friendly person on the other end from simply agreeing. The second person in step 5 catches the clerk who was rushed, tired or persuaded.</p>
<h3>Payroll and the owner</h3>
<p>Apply the same rule to payroll changes: call the employee on the number in their HR file, or confirm in person. For an urgent request that appears to come from the owner or a director, call them on their own number, or ask a question only the real person would know. Owners should tell staff, in writing, that they will never be upset by a call-back, and that they will never ask anyone to skip it.</p>
<p>The figure shows the rule as a process. The lab after lesson 7 estimates what the rule costs in staff time compared with a single loss.</p>
""", ["No bank-detail change or unusual payment without a call to a number already on file and a second approval.", "The number must come from your records, never from the request.", "Apply the rule to suppliers, payroll and the owner alike, and record every call."],
 "Write your call-back rule in one sentence, add the six steps, and send it to everyone who handles payments. Ask the owner to sign it.",
 "Where should the phone number for a call-back come from?", ["The signature block of the email asking for the change", "A number already in your records, such as the vendor file", "The number on the new invoice attached to the request", "A number the requester texts you to speed things up"], 1,
 "Only a number you held before the request reliably reaches the real supplier; anything in the request may be the criminal's."),
step("Two people, clear limits and a protected vendor file", 7, """
<p>The call-back rule is strongest when the payment system itself makes fraud hard. Three controls do most of the work.</p>
<h3>Two-person approval</h3>
<ul><li>Set an amount above which a second person must approve a payment in the banking portal. Many banks support approval workflows for business accounts.</li>
<li>Keep setting up a new payee and releasing a payment to it with different people, so no single person can both change where money goes and send it.</li>
<li>In a very small business where two people are not always available, the owner can approve new payees from their phone, or payments to new accounts can wait until a second person is back.</li></ul>
<h3>A protected vendor master</h3>
<p>The vendor master file holds suppliers' bank details. Treat it like cash.</p>
<ul><li>Limit who can edit it to a small number of named people.</li>
<li>Log every change to bank details with the call note and both names.</li>
<li>Review the change log monthly: every change should have a matching call note.</li>
<li>Run a report of payments to accounts changed in the last 30 days before each payment run.</li></ul>
<h3>Clear limits and exceptions</h3>
<p>Write down your limits: the approval threshold, who can approve, and what happens when an approver is away. Write down the exceptions too, because criminals target them. A rule that "urgent payments can skip approval" will be used against you. If there must be an exception process, it should still require a call-back and should be reported to the owner the same day.</p>
<h3>Separation in small teams</h3>
<p>Full separation of duties is hard with three people in the office. Focus it where the money moves: creating or changing a payee and releasing payment. Everything else can be shared.</p>
""", ["Use two-person approval above a set amount and separate payee changes from payment release.", "Lock down the vendor master, log every bank change and review the log monthly.", "Write down limits and exceptions; never let urgency skip the call-back."],
 "Log in to your banking portal and check: is there an approval threshold, and can one person both add a payee and release a payment? Note what you would change.",
 "Which pair of tasks should be done by different people to make payment fraud hard?", ["Entering invoices and filing the paper copies afterwards", "Changing a payee and releasing a payment to that payee", "Reconciling the bank and preparing the monthly report", "Approving purchase orders and receiving the goods"], 1,
 "Separating payee changes from payment release means one deceived person cannot send money to a new account alone."),
step("Bank services and payment practices", 6, """
<p>Your bank can be a strong partner in preventing payment fraud, but only if you ask what it offers and switch it on.</p>
<h3>Questions to ask your bank</h3>
<ul><li>What payee verification, payment alerts or payment approval services do you offer for business accounts?</li>
<li>Can we require two approvers in online banking above an amount we choose?</li>
<li>Can new payees be held for a period before the first payment can be sent?</li>
<li>Can we receive alerts for new payees, large payments and changes to user access?</li>
<li>What is the fastest way to report a fraudulent payment, and is the fraud line available after hours?</li>
<li>Do you offer positive pay or similar matching services for cheques and electronic payments?</li></ul>
<p>Services and names vary from bank to bank, so ask for the details in writing and record what you turned on.</p>
<h3>Practices that reduce exposure</h3>
<ul><li><strong>Protect banking logins:</strong> every user has their own login with multi-factor authentication, and accounts are removed the day someone leaves.</li>
<li><strong>Pay from known records:</strong> pay suppliers from the vendor master, never from bank details typed in from an email or a PDF invoice.</li>
<li><strong>Watch the first payment:</strong> confirm with the supplier that the first payment to any new or changed account arrived.</li>
<li><strong>Reconcile often:</strong> check outgoing payments against approved invoices at least weekly, so a fraudulent payment is found in days, not at month end.</li>
<li><strong>Keep the fraud line handy:</strong> put your bank's business fraud number on the printed incident card from the last module.</li></ul>
<p>The calculator in the lab compares the yearly staff cost of call-backs and approvals with the size of a single fraudulent payment.</p>
""", ["Ask your bank, in writing, what payee verification, alerts and approval services it offers.", "Every banking user needs their own login with MFA; remove leavers the same day.", "Pay only from the vendor master, confirm first payments and reconcile weekly."],
 "Call your bank's business service team with the six questions above. Turn on at least one new alert or approval control.",
 "Why should suppliers be paid from the vendor master rather than from bank details on an emailed invoice?", ["Banks reject payments that reference an emailed invoice", "Emailed bank details can be altered; the master holds verified ones", "The vendor master pays faster because it skips approval", "Invoices sent by email are not valid tax documents"], 1,
 "An altered PDF invoice is a common way to redirect payment; verified records protect you."),
step("Email security that backs up the process", 7, """
<p>Email controls make BEC harder to start and easier to spot. They do not replace the call-back rule, but they close the easiest routes.</p>
<table><thead><tr><th>Control</th><th>What it does</th></tr></thead><tbody>
<tr><td>Multi-factor authentication (MFA)</td><td>On every mailbox, so a stolen password does not hand over your email. Prefer an authenticator app or security key over text messages.</td></tr>
<tr><td>DMARC on your domain</td><td>Once set to quarantine or reject, tells receiving mail servers to quarantine or reject email that fakes your exact domain. It is part of the Cyber Centre's baseline perimeter controls.</td></tr>
<tr><td>SPF and DKIM</td><td>The records DMARC relies on: they tell receiving servers which systems may send your mail and sign it.</td></tr>
<tr><td>External email tag</td><td>Marks messages from outside the company, so a fake "owner" email stands out.</td></tr>
<tr><td>Block automatic forwarding</td><td>Stops mailboxes forwarding mail to outside addresses, the usual sign of a taken-over mailbox.</td></tr>
<tr><td>Alerts on new inbox rules</td><td>Attackers hide replies with rules that move or delete messages; an alert catches them.</td></tr>
</tbody></table>
<h3>What DMARC does not do</h3>
<p>DMARC protects your exact domain. It does not stop look-alike domains, such as <em>coastal-steel-supp1y.com</em>, or a criminal who is sending from a real supplier's taken-over mailbox. That is why the call-back rule still matters even when every email control is in place.</p>
<h3>Signs a mailbox has been taken over</h3>
<ul><li>Inbox rules you did not create, especially ones that forward mail or move messages containing words like "invoice" or "payment".</li>
<li>Sign-ins from unfamiliar locations or devices in the account's activity log.</li>
<li>Customers or suppliers asking about emails you did not send.</li>
<li>Sent items you do not recognize, or missing replies.</li></ul>
<p>If you see any of these, treat it as an incident: reset the password, sign out all sessions, remove the rules and check MFA, as the last module explains.</p>
""", ["MFA on every mailbox is the most important email control against BEC.", "DMARC at quarantine or reject protects your exact domain, but not look-alike domains.", "Block automatic forwarding and alert on new inbox rules to catch taken-over mailboxes."],
 "Ask your IT provider or check your email admin console: is MFA enforced for every mailbox, what is your DMARC policy, and is external forwarding blocked?",
 "Your domain has DMARC set to reject. Which attack does it still NOT stop?", ["Email forged to show your exact domain in the From address", "Email from a look-alike domain one character different", "Fake 'owner' messages using your company's real address", "Spoofed invoices that claim to come from your domain"], 1,
 "DMARC protects your exact domain only; look-alike domains need the call-back rule and staff awareness."),
]

M3 = [
step("Payroll, gift cards and other requests", 6, """
<p>Supplier payments are not the only target. The same tricks work on payroll, on staff who can buy things, and on anyone who can share information.</p>
<h3>Payroll diversion</h3>
<p>An email that appears to come from an employee asks HR or payroll to change their deposit account. The real employee notices only on payday, and by then the money has gone. Protect payroll with the same rule: changes to direct deposit details are confirmed by calling the employee on the number in their HR file, or in person, and the change is confirmed again in the next pay statement. If your payroll system has an employee self-service portal with multi-factor authentication, require changes to be made there rather than by email.</p>
<h3>Gift cards and urgent purchases</h3>
<p>"Are you at your desk? I need you to buy some gift cards for a client, keep it quiet, I'll explain later." Gift cards are popular with criminals because they are hard to trace and cannot be recalled. A simple policy closes this: the business never pays anyone, for any reason, with gift cards bought on request. Staff should know they will be thanked, not blamed, for calling the owner to check.</p>
<h3>Information requests</h3>
<p>Some requests ask for information rather than money: a list of employee tax slips, customer data or an aged receivables report. These feed later fraud and can be a privacy breach. Apply a call-back to unusual requests for personal or financial information too.</p>
<h3>Customers and your own invoices</h3>
<p>Help your customers protect you. Put a short note on every invoice and in your email signature: "We will never change our bank details by email. If you receive such a request, call us on the number on our website." It costs nothing and gives your customers permission to check, which protects your income if your own mailbox is ever taken over.</p>
""", ["Confirm payroll deposit changes by calling the employee on the number in their HR file.", "Never pay anyone with gift cards bought on request.", "Tell customers on every invoice that you never change bank details by email."],
 "Add a 'we never change bank details by email' line to your invoice template and email signature this week.",
 "An email from an employee asks payroll to change their deposit account before Friday's run. What should payroll do?", ["Reply to the email and ask for a void cheque as proof", "Call the employee on the number in their HR file first", "Make the change, since it came from the employee's name", "Make the change and tell the employee on payday"], 1,
 "Payroll changes need the same independent verification as supplier bank changes."),
step("Training people who handle money", 7, """
<p>Everyone in the business should know the call-back rule exists, but the people who can change payee details or release payments need more: practice.</p>
<h3>Who needs it</h3>
<ul><li>Accounts payable and anyone who can edit the vendor master.</li>
<li>Payroll and HR staff who can change deposit details.</li>
<li>Anyone with banking portal access, including the owner.</li>
<li>Executive assistants and office managers, who are often asked to "just handle" urgent requests.</li></ul>
<h3>What works</h3>
<ul><li><strong>Short and regular:</strong> a five-minute topic at a monthly team meeting beats a long annual session.</li>
<li><strong>Real examples:</strong> use the forms from this course, and anonymized requests your own business has received.</li>
<li><strong>Practice the call:</strong> role-play a call-back, including a pushy "supplier" who insists there is no time.</li>
<li><strong>No blame for reporting:</strong> the most important message is that anyone who clicked, replied or paid by mistake should report it immediately. Speed is what gives the bank a chance to recover the money.</li></ul>
<h3>A ten-minute team exercise</h3>
<ol><li>Print a realistic fraudulent supplier email without the answers.</li>
<li>Give it to everyone who can change vendor details or release payments.</li>
<li>Ask: what would you do next, and who would you call?</li>
<li>If anyone would reply to the email or use the phone number in it, walk through the call-back rule together.</li>
<li>Repeat with a new example every quarter.</li></ol>
<h3>Measure it</h3>
<p>Track simple numbers: how many bank-change requests arrived, how many had a call note, and how many suspicious requests were reported. A rising reporting count is good news; it means people are noticing and speaking up.</p>
""", ["People who can change payees or release payments need regular, practical training.", "Practise the call-back, including resisting pressure, and never blame people for reporting.", "Measure call notes and reports; rising reports are a good sign."],
 "Schedule the ten-minute exercise at your next team meeting, using the example email in this course's lab.",
 "What is the most important message in fraud awareness training for finance staff?", ["Delete any suspicious email quietly to avoid alarming others", "Report a click, reply or payment made by mistake at once", "Only managers need training, as they approve payments", "Check spelling closely, since fraud emails have errors"], 1,
 "Fast reporting gives the bank the best chance to stop or recover a payment."),
step("Suppliers, customers and contracts", 6, """
<p>BEC crosses company boundaries. A criminal who has taken over a supplier's mailbox can defraud you, and one who has taken over yours can defraud your customers. Agree the rules with the businesses you pay and the businesses that pay you.</p>
<h3>With suppliers</h3>
<ul><li>Tell key suppliers your rule: you will always call a number already on file before changing bank details, and you will not pay to a new account until that call is done.</li>
<li>Ask them to tell you in writing who is authorized to request bank changes, and to give you a phone number for verification that does not appear in their emails.</li>
<li>When onboarding a new supplier, collect bank details through a verified channel, not from an emailed PDF, and record how they were verified.</li></ul>
<h3>With customers</h3>
<ul><li>State on invoices and your website that you never change bank details by email.</li>
<li>Encourage customers to call you on the number on your website if they get a change request.</li>
<li>If your mailbox may have been used to send requests, warn your customers quickly so they do not pay the criminal.</li></ul>
<h3>Contracts and losses</h3>
<p>When a payment goes to a criminal's account, the question of who carries the loss can be difficult and depends on the contract, the facts and the law. Some businesses now add a clause to supply contracts stating how bank detail changes must be requested and verified. If you want such a clause, ask your lawyer to draft it; this course does not give legal advice.</p>
<h3>Cyber insurance</h3>
<p>Payment fraud losses are often covered only under a specific social engineering or funds transfer fraud clause, in a cyber or commercial crime policy, sometimes with a lower limit and with conditions such as a documented call-back. Read your policy for these terms and keep call notes, because they may be needed for a claim.</p>
""", ["Agree verification rules with suppliers and tell customers you never change bank details by email.", "Collect new suppliers' bank details through a verified channel and record how.", "Check your insurance for social engineering cover, its limit and conditions."],
 "Email your five largest suppliers a short note explaining your call-back rule and asking for their verification phone number and authorized contacts.",
 "Why should you check your cyber insurance policy for a social engineering or funds transfer fraud clause?", ["Insurers always refund fraud if the bank cannot recall it", "Fraud is often covered only under a specific, limited clause", "Cyber policies cover payment fraud with no conditions", "The clause replaces the need for a call-back rule"], 1,
 "Social engineering cover is often separate, limited and conditional, so check the wording before you need it."),
step("Building fraud checks into your systems", 6, """
<p>Policies work best when your accounting and banking systems enforce them, so that the right step is also the easy step.</p>
<h3>In your accounting system</h3>
<ul><li><strong>User roles:</strong> only named people can edit vendor bank details; others can enter invoices but not change payees.</li>
<li><strong>Change audit:</strong> turn on audit logging for vendor master changes and review it monthly.</li>
<li><strong>Required fields:</strong> some systems let you add a mandatory note field to a vendor change; use it for the call-back record.</li>
<li><strong>Payment run report:</strong> before each run, list payments to vendors whose bank details changed in the last 30 days and confirm each has a call note.</li>
<li><strong>Three-way match:</strong> where you buy goods, match the invoice to a purchase order and a receipt before paying; fake invoices for goods never ordered fail the match.</li></ul>
<h3>In your banking portal</h3>
<ul><li>Dual approval above your threshold, and separate roles for creating payees and releasing payments.</li>
<li>Alerts for new payees, large payments and user changes, sent to the owner as well as finance.</li>
<li>A hold period on new payees, if your bank offers one.</li></ul>
<h3>In email</h3>
<ul><li>MFA on every mailbox, external email tagging, blocked external forwarding and alerts on new inbox rules, from the previous module.</li></ul>
<h3>Keep it light</h3>
<p>A small business does not need every control at once. Start with the call-back rule, MFA on email and banking, and dual approval for new payees. Those three close the most common routes to a fraudulent payment. Add the reports and alerts over the following months.</p>
<p>The self-assessment at the end of the course rates your business across eight areas of payment fraud defence.</p>
""", ["Use system roles so only named people can change vendor bank details.", "Review vendor-change audit logs and check recent bank changes before each payment run.", "Start with the call-back rule, MFA and dual approval, then add reports and alerts."],
 "Check who can edit vendor bank details in your accounting system. Remove anyone who does not need that right.",
 "Which report should be checked before each payment run?", ["All suppliers paid last month, sorted by the amount paid", "Payments to vendors whose bank details changed recently", "Invoices older than 90 days that are still unpaid", "Suppliers whose prices went up in the last quarter"], 1,
 "Recent bank changes are the highest-risk payments; each should have a matching verification record."),
]

M4 = [
step("If money has already gone: the first hour", 8, """
<p>When a fraudulent payment is discovered, minutes matter. The chance of stopping or recovering money falls quickly once it has been moved on from the receiving account.</p>
<h3>The first hour</h3>
<ol><li><strong>Call your bank's fraud line immediately</strong> and ask them to recall or freeze the transfer and to contact the receiving bank. Give the date, amount, receiving account and any reference. Speed matters most.</li>
<li><strong>Report it</strong> to your local police and to the Canadian Anti-Fraud Centre (CAFC), online or at 1-888-495-8501. The CAFC says reporting quickly may improve the chance of recovering funds. In May 2026 it worked with a Canadian financial institution to help recover about $3.5 million from a payment redirection fraud against a Quebec business.</li>
<li><strong>Keep the evidence.</strong> Do not delete the emails; save them with their full headers, along with the invoices, bank records and any call notes.</li>
<li><strong>Check your own mailboxes.</strong> Reset the password, sign out all sessions, check for forwarding and inbox rules, and confirm MFA is on.</li>
<li><strong>Report a technical compromise.</strong> If a mailbox was taken over, report it to the Canadian Centre for Cyber Security as well; the RCMP points businesses to the Cyber Centre when a technical compromise may have occurred.</li>
<li><strong>Warn others.</strong> Tell the real supplier, and warn your customers if your mailbox may have been used to send requests.</li>
<li><strong>Call your insurer</strong> if you have cover, and follow its notification requirements.</li></ol>
<h3>Who does what</h3>
<p>Decide this in advance. One person calls the bank, one person handles the mailbox, and the owner handles the insurer and any customer messages. Put the names and numbers on a printed card kept near the finance desk, because a taken-over mailbox may not be safe to use for coordination.</p>
<h3>Privacy duties</h3>
<p>If personal information was exposed, for example employees' details in a payroll diversion or customer data in a taken-over mailbox, PIPEDA requires you to report the breach to the Privacy Commissioner of Canada and notify affected people if it creates a real risk of significant harm, and to keep a record of every breach. Provincial laws may also apply. Get advice quickly.</p>
""", ["Call the bank's fraud line first; speed gives the best chance of recall.", "Report to police and the CAFC, keep the evidence and secure your mailboxes.", "Decide roles in advance and keep a printed contact card."],
 "Make a printed fraud card with your bank's business fraud line, the CAFC, local police, your insurer and your IT provider. Name who calls each.",
 "You discover a payment went to a fraudster's account an hour ago. What is the first action?", ["Email the supplier to ask whether they actually received the money", "Call your bank's fraud line to ask for a recall or freeze", "Report it to the CAFC online and wait for their call", "Delete the fraudulent email so nobody else acts on it"], 1,
 "Your bank is the fastest route to stopping the money; every minute counts."),
step("After the incident: recover and learn", 6, """
<p>Once the urgent steps are done, the work turns to recovery, cleaning up and making sure it does not happen again.</p>
<h3>Clean up</h3>
<ul><li>Find out how the criminal got in: a phished password, a supplier's compromised mailbox, a look-alike domain or a weak process step.</li>
<li>If your mailbox was used, have your IT provider review sign-in logs, rules, connected apps and forwarding for all mailboxes, not just one.</li>
<li>Correct the vendor master and check every bank change made in the previous months against a call note.</li></ul>
<h3>Look after people</h3>
<p>The person who made the payment usually feels terrible. Blaming them teaches everyone to hide mistakes, which makes the next incident worse. Focus the review on the process: which step failed, and what will make it fail-safe next time?</p>
<h3>Lessons learned</h3>
<p>Hold a short review within two weeks with everyone involved:</p>
<ol><li>What happened, in order, with times?</li>
<li>Which control would have stopped it, and why did it not?</li>
<li>What worked well in the response?</li>
<li>What will we change, who owns it, and by when?</li></ol>
<h3>Share it</h3>
<p>Reporting to the CAFC helps others even when your money is not recovered: reports reveal patterns and accounts used for fraud. Telling your industry association or peers, without sensitive details, can stop the same criminal reaching the next business.</p>
""", ["Find the root cause and check all mailboxes and recent vendor changes.", "Review the process, not the person; blame drives mistakes underground.", "Hold a lessons-learned review and assign owners and dates to each fix."],
 "Draft a one-page lessons-learned template with the four questions above and keep it with your incident card.",
 "Why should a fraud review focus on the process rather than blaming the person who paid?", ["Reviews that name people are not allowed under privacy law", "Blame makes staff hide mistakes, which delays reporting", "The person who paid is never responsible for a fraud", "Insurers refuse claims when an employee is named"], 1,
 "A no-blame review keeps people reporting quickly, which is the most valuable defence."),
step("Keeping the controls working", 6, """
<p>Controls decay. New staff join, approvers go on holiday, a supplier is "obviously fine" and someone skips the call. A little regular checking keeps the defences real.</p>
<h3>Monthly</h3>
<ul><li>Review the vendor master change log: every bank change has a call note and two names.</li>
<li>Check banking portal users and roles: no leavers, no shared logins, approval thresholds unchanged.</li>
<li>Five-minute fraud topic at a team meeting.</li></ul>
<h3>Quarterly</h3>
<ul><li>Run the ten-minute exercise with a new example email.</li>
<li>Check MFA is enforced on every mailbox and banking login.</li>
<li>Review email security reports: DMARC reports, inbox rule alerts and blocked forwarding attempts.</li>
<li>Test the fraud card: are the phone numbers still right?</li></ul>
<h3>Yearly</h3>
<ul><li>Review the written rule, limits and exceptions with the owner.</li>
<li>Ask your bank what new fraud services it offers.</li>
<li>Check your insurance wording for social engineering cover, limits and conditions.</li>
<li>Retake the self-assessment at the end of this course.</li></ul>
<h3>A simple scorecard</h3>
<table><thead><tr><th>Measure</th><th>Target</th></tr></thead><tbody>
<tr><td>Bank-detail changes with a call note</td><td>100%</td></tr>
<tr><td>Mailboxes and banking logins with MFA</td><td>100%</td></tr>
<tr><td>New payees approved by a second person</td><td>100%</td></tr>
<tr><td>Staff who handle money trained this quarter</td><td>100%</td></tr>
<tr><td>Suspicious requests reported</td><td>Rising, then steady</td></tr>
</tbody></table>
""", ["Check the vendor change log and banking users every month.", "Run a short exercise and check MFA and email reports every quarter.", "Track a five-line scorecard; the first four targets are 100%."],
 "Put the monthly and quarterly checks in your calendar as recurring tasks with a named owner.",
 "What should the monthly review of the vendor master change log confirm?", ["That supplier names and addresses are spelled correctly", "That every bank change has a call note and two names", "That prices on recent invoices match the price list", "That suppliers are listed in alphabetical order"], 1,
 "Each bank change should be traceable to an independent verification and a second approval."),
step("Your 30-day payment fraud plan", 6, """
<p>You can put strong defences against payment fraud in place in a month without new software. This plan puts the highest-impact steps first.</p>
<h3>Week 1: The rule</h3>
<ul><li>Write the call-back rule in one sentence with its six steps, and have the owner sign it.</li>
<li>Send it to everyone who handles payments, payroll or vendor records.</li>
<li>Tell staff gift cards are never bought on request.</li></ul>
<h3>Week 2: Lock the doors</h3>
<ul><li>Turn on MFA for every mailbox and every banking login.</li>
<li>Set dual approval above a threshold, and separate payee set-up from payment release.</li>
<li>Restrict who can edit vendor bank details.</li></ul>
<h3>Week 3: Back it up</h3>
<ul><li>Call your bank and turn on alerts and any payee verification or hold services.</li>
<li>Ask your IT provider to block external forwarding, tag external email, alert on inbox rules and check your DMARC policy.</li>
<li>Add the "we never change bank details by email" line to invoices and email signatures.</li></ul>
<h3>Week 4: Practise and prepare</h3>
<ul><li>Run the ten-minute team exercise.</li>
<li>Print the fraud card with bank, CAFC, police, insurer and IT numbers.</li>
<li>Email your largest suppliers about your rule and collect their verification numbers.</li>
<li>Take the self-assessment and set the monthly and quarterly checks.</li></ul>
<p>When you finish, take the final exam for your certificate. For a wider view of your cyber security, try the free <a href="../cyber-readiness-assessment.html">Cyber Readiness Assessment</a> on the Chmltech website, which scores your business against the Cyber Centre's baseline controls.</p>
""", ["Week 1: write and sign the call-back rule.", "Week 2: MFA, dual approval and restricted vendor edits.", "Weeks 3–4: bank services, email settings, practice, the fraud card and supplier letters."],
 "Copy the four weeks into your calendar with an owner for each task, starting this Monday.",
 "Which step belongs in the first week of the 30-day plan?", ["Moving all suppliers to a new accounting system", "Writing the call-back rule and having the owner sign it", "Buying cyber insurance with social engineering cover", "Running a phishing simulation for every staff member"], 1,
 "The written rule is free, fast and closes the most common route to a loss, so it comes first."),
]

course = dict(
 id="payment-fraud-and-business-email-compromise",
 title="Payment Fraud and Business Email Compromise for SMEs",
 tagline="Stop fake invoices, supplier bank changes and boss impersonation with a call-back rule, two-person approval and a plan for the first hour.",
 summary="A practical course for owners, finance staff and managers in small and mid-sized businesses on the most common method of cyber attack against Canadian businesses: business email compromise and payment fraud. You will learn the five common forms, how criminals prepare and why AI makes their messages harder to spot, then put in place the controls that block the most common routes to a loss: the call-back rule, two-person approval, a protected vendor master, bank fraud services and email security such as MFA and DMARC. It covers payroll diversion, gift card scams, suppliers and customers, insurance, the first hour after money has gone, keeping controls working and a 30-day plan. It is general guidance, not legal advice.",
 audience=["Owners and general managers of small and mid-sized businesses",
           "Accounts payable, payroll and bookkeeping staff",
           "Office managers and executive assistants who handle urgent requests",
           "The person who looks after IT and email, internally or alongside a provider"],
 outcomes=["Recognize the five common forms of business email compromise and their red flags",
           "Apply the call-back rule to every request that changes where money goes",
           "Set up two-person approval, a protected vendor master and bank fraud services",
           "Use MFA, DMARC and mailbox controls to make email fraud harder",
           "Act in the first hour after a fraudulent payment and learn from it",
           "Keep the controls working with a scorecard and a 30-day plan"],
 modules=[
  dict(title="Know the Fraud", summary="What business email compromise is, its five common forms, how criminals prepare and use AI, and the red flags.", steps=M1),
  dict(title="The Controls That Stop It", summary="The call-back rule, two-person approval and a protected vendor file, bank services, and email security.", steps=M2),
  dict(title="People, Partners and Systems", summary="Payroll and gift card scams, training the people who handle money, suppliers and customers, and building checks into systems.", steps=M3),
  dict(title="Respond and Sustain", summary="The first hour after money has gone, recovery and lessons learned, keeping controls working and a 30-day plan.", steps=M4)],
 labs=[
  dict(id="bec-call-back-or-not", type="classify", title="Normal, call back first, or fraud?", after_step=4,
       intro="Sort twelve requests a small business might receive into normal processing, call back on a known number first, or report as fraud. Then check your answers.",
       config=dict(categories=["Normal processing", "Call back first", "Report as fraud"], items=[
        dict(text="A long-standing supplier, in a real order thread, asks you to pay the next invoice to a new bank account", answer=1, why="Any change to where money goes gets a call-back to a number already on file, however genuine the thread."),
        dict(text="A regular supplier emails its monthly invoice, with the same bank details already in your vendor file", answer=0, why="No change to where money goes; pay from the vendor master as usual after normal approval."),
        dict(text="An email from 'the CEO' asks you to buy gift cards for a client and keep it confidential", answer=2, why="The business never pays with gift cards bought on request; report it."),
        dict(text="An employee emails payroll asking to change their direct deposit account before Friday", answer=1, why="Payroll diversion is common; call the employee on the number in their HR file or confirm in person."),
        dict(text="An invoice for 'annual domain listing' from a company you have never used, due today", answer=2, why="Unsolicited invoices for services you never ordered are a common fake-invoice scam."),
        dict(text="A customer emails a remittance advice for a payment they made to your usual account", answer=0, why="Money coming in to your known account carries no payment risk; reconcile it as usual."),
        dict(text="The owner emails from their usual address while travelling, asking for an urgent transfer to a new payee", answer=1, why="Even a request from the owner's real address gets a call to their known number; their mailbox may be compromised."),
        dict(text="A supplier email from a domain one letter different from usual says not to call because its phones are down", answer=2, why="A look-alike domain plus a reason not to check are strong fraud signs; report it and alert the real supplier."),
        dict(text="A new supplier sends bank details on a PDF attached to its first invoice", answer=1, why="Verify new supplier bank details through an independent channel and record how before the first payment."),
        dict(text="Your accountant asks, in a scheduled meeting, for last month's bank statements to prepare the year end", answer=0, why="An expected request in an established relationship, through a normal channel."),
        dict(text="A 'remittance update' attachment named invoice.pdf.html asks you to sign in to view it", answer=2, why="An HTML file disguised as a PDF usually opens a fake sign-in page to steal your password."),
        dict(text="A customer emails asking whether you really changed your bank account, because they got a request from 'you'", answer=1, why="Call the customer on their known number to confirm your real details, then treat it as a possible incident: check your mailboxes and report the fake request."),
       ])),
  dict(id="bec-control-cost", type="calc", title="What the controls cost against one loss", after_step=7,
       intro="Enter how many bank-detail changes and large payments you handle and what staff time costs, to compare the yearly cost of call-backs and second approvals with a single fraudulent payment.",
       config=dict(calc="fraud_controls", note="An estimate that compares costs only; it does not estimate how likely a fraud is. A real fraud can also bring investigation, legal, customer and reputation costs not counted here, and recovery is never guaranteed.")),
  dict(id="bec-readiness-check", type="assessment", title="Your payment fraud self-assessment", after_step=16,
       intro="Rate your business on eight areas of payment fraud defence. The radar chart shows strengths and gaps, with a next step for each area. Retake it after your 30-day plan.",
       config=dict(scale=["Not started", "Ad hoc", "Defined", "Managed", "Optimized"], dimensions=[
        dict(name="Call-back rule", question="Is there a written, signed rule that every bank change and unusual payment gets a call to a number already on file?", low="Write the one-sentence rule with its six steps and have the owner sign it this week.", high="Audit call notes monthly and extend the rule to information requests."),
        dict(name="Two-person approval", question="Do payments above a threshold, and all new payees, need a second approver, with payee set-up separate from release?", low="Set an approval threshold in online banking and separate payee set-up from payment release.", high="Review thresholds yearly and report exceptions to the owner the same day."),
        dict(name="Vendor master", question="Can only named people edit bank details, with every change logged and reviewed?", low="Restrict vendor edits to two named people and start a change log with call notes.", high="Check payments to recently changed accounts before every payment run."),
        dict(name="Bank services", question="Have you asked your bank about payee verification, alerts and holds, and turned them on?", low="Call your bank with the six questions and turn on new-payee and large-payment alerts.", high="Review new bank fraud services every year and test the fraud line number."),
        dict(name="Email security", question="Is MFA enforced on every mailbox, with DMARC at quarantine or reject and external forwarding blocked?", low="Enforce MFA on every mailbox, then ask IT to block forwarding and alert on inbox rules.", high="Monitor DMARC reports and move administrators to phishing-resistant MFA."),
        dict(name="People and training", question="Do people who handle money practise the call-back and report mistakes quickly without blame?", low="Run the ten-minute exercise and tell staff mistakes must be reported at once.", high="Rotate new examples quarterly and track reports on a scorecard."),
        dict(name="Suppliers and customers", question="Have you agreed verification with key suppliers and told customers you never change bank details by email?", low="Add the 'never by email' line to invoices and write to your top suppliers.", high="Add verification terms to supply contracts with legal advice."),
        dict(name="Response readiness", question="Is there a printed fraud card with roles, and do you know your insurance terms?", low="Print a fraud card with bank, CAFC, police, insurer and IT numbers and named roles.", high="Rehearse the first hour yearly and check social engineering cover and conditions."),
       ])),
 ],
 figures=[
  dict(step=1, type="bars", title="Reported spear phishing losses in Canada", caption="Losses reported to the Canadian Anti-Fraud Centre in the spear phishing category, which includes business email compromise. The 2026 bar covers six months only. The CAFC estimates only 5% to 10% of fraud is reported, so real losses are much higher.",
       config=dict(unit="CA$ million", total=False, items=[dict(label="Full year 2025", value=67.9), dict(label="First half of 2026", value=57.7, highlight=True)],
        note="Sources: CAFC; first-half 2026 figure as reported by the CAFC, about $57.7 million.")),
  dict(step=5, type="flow", title="The call-back rule", caption="Click each step. The check that matters is the number: it comes from your own records, never from the request.",
       config=dict(steps=[
        dict(label="Freeze", text="Do not change the record or pay because of the message. Log the request."),
        dict(label="Known number", text="Use the vendor file, a past invoice or the website typed in by hand."),
        dict(label="Open questions", text="Ask them to state the details; do not read them out for a yes."),
        dict(label="Record", text="Date, who you spoke to, what they confirmed."),
        dict(label="Second approval", text="A second person checks the note and approves the change."),
        dict(label="Confirm first payment", text="Check with the supplier that the first payment arrived.")])),
  dict(step=8, type="compare", title="What DMARC stops and what it does not", caption="Toggle between the two lists. DMARC protects your exact domain; look-alike domains and taken-over mailboxes still need the call-back rule.",
       config=dict(left=dict(title="Not stopped by DMARC: needs the call-back rule", points=["Look-alike domains such as supp1y.com", "Mail sent from a real supplier's taken-over mailbox", "Free email accounts using a supplier's name", "Phone and text requests"]),
                   right=dict(title="Blocked by DMARC at reject", points=["Email forged to come from your exact domain", "Fake 'owner' messages using your real address", "Spoofed invoices claiming your domain"]))),
  dict(step=12, type="stack", title="Layers of payment fraud defence", caption="Click each layer, from the bottom up. Each catches what gets past the layer below.",
       config=dict(top_label="Fraudulent payment stopped", layers=[
        dict(label="Email security", text="MFA, DMARC, external tags and blocked forwarding make fraud harder to start."),
        dict(label="Aware people", text="Staff notice red flags and report quickly without fear of blame."),
        dict(label="The call-back rule", text="Every change to where money goes is verified on a known number."),
        dict(label="Two-person approval", text="A second person checks new payees and large payments."),
        dict(label="Bank services and reconciliation", text="Alerts, holds and weekly checks catch what slips through.")])),
  dict(step=13, type="timeline", title="The first hour after a fraudulent payment", caption="Click each phase to see the actions.",
       config=dict(phases=[
        dict(label="Minutes 0–15", title="Stop the money", items=["Call the bank's fraud line", "Ask for recall or freeze", "Give amount, date, account"]),
        dict(label="Minutes 15–40", title="Report and secure", items=["Police and CAFC report", "Save emails with headers", "Reset passwords, remove rules"]),
        dict(label="Minutes 40–60", title="Warn and notify", items=["Tell the real supplier", "Warn customers if needed", "Call your insurer"])])),
  dict(step=16, type="timeline", title="A 30-day payment fraud plan", caption="Click each week to see its main actions.",
       config=dict(phases=[
        dict(label="Week 1", title="The rule", items=["Write and sign the call-back rule", "Send it to payment staff", "No gift cards on request"]),
        dict(label="Week 2", title="Lock the doors", items=["MFA on mail and banking", "Dual approval and separation", "Restrict vendor edits"]),
        dict(label="Week 3", title="Back it up", items=["Bank alerts and holds", "Email forwarding and DMARC", "'Never by email' on invoices"]),
        dict(label="Week 4", title="Practise and prepare", items=["Ten-minute exercise", "Printed fraud card", "Supplier letters and self-assessment"])])),
 ],
 exam=[
  E("What is business email compromise?", ["A virus that encrypts your email servers and then demands a ransom payment", "Fraud using messages to trick someone into sending money or data", "A breach of a bank's systems that exposes business accounts", "Spam that floods a mailbox so real invoices are missed"], 1, "BEC is social engineering aimed at payments and information, usually without malware."),
  E("According to Statistics Canada, which method of attack affected the largest share of Canadian businesses hit by cyber incidents in 2025?", ["Ransomware", "Scams and fraud", "Identity theft", "Exploited software flaws"], 1, "Statistics Canada found scams and fraud affected 55% of businesses hit by a cyber incident."),
  E("Why is the supplier bank change often the most costly form of BEC?", ["Banks cannot recall payments sent to accounts at another bank", "It uses real invoice amounts, often in a genuine order thread", "It targets the owner, who is allowed to approve larger amounts", "It is usually combined with ransomware on the supplier's side"], 1, "Real amounts in real threads look normal and get paid."),
  E("How does generative AI change the BEC threat?", ["It mainly helps criminals break into bank systems directly", "Fluent, personalized messages and cloned voices are harder to spot", "Email filters can now detect and remove all AI-written messages", "It makes fraud emails longer, so staff can spot them more easily"], 1, "AI removes the usual signs, so decisions must rest on independent checks."),
  E("Which red flag on its own should always trigger a call-back?", ["The email arrives outside normal business hours", "The request changes where money goes", "The sender's email signature looks unfamiliar", "The message asks for a reply within a week"], 1, "Any change to where money goes gets a call-back, regardless of other signs."),
  E("A supplier's email asks you to update its bank details. Which number do you call?", ["The number in the email's signature block", "A number already in your own records", "The number printed on the new invoice", "A number the sender texts you separately"], 1, "Only a number you held beforehand reliably reaches the real party."),
  E("Why ask open questions during a call-back?", ["So the call is shorter and easier to record in your call notes", "So the person states the details instead of just agreeing", "So the supplier can confirm the invoice amount as well", "So the bank accepts the call note as legal evidence"], 1, "Open questions stop a confused or friendly person from just saying yes."),
  E("Which two tasks should be done by different people?", ["Entering invoices and filing the paper copies afterwards", "Changing a payee, and releasing a payment to that payee", "Reconciling the bank and preparing the monthly report", "Approving purchase orders and receiving the goods"], 1, "Separating them means one deceived person cannot move money to a new account alone."),
  E("A vendor master review finds a bank change with no call note. What does that mean?", ["Nothing, if the payment to the new account went through", "The change was not verified and should be checked now", "The supplier forgot to send written confirmation", "The bank has already verified the new account"], 1, "Every bank change should have a call note and two names."),
  E("Why pay suppliers from the vendor master rather than from an emailed invoice?", ["Banks reject payments that reference an emailed invoice", "Emailed bank details can be altered; the master is verified", "The vendor master pays faster because it skips approval", "Invoices sent by email are not valid tax documents"], 1, "Altered invoices are a common redirection method."),
  E("Your domain's DMARC policy is set to reject. Which attack does it NOT stop?", ["Email forged to show your exact domain in the From address", "Email from a look-alike domain one character different", "Fake 'owner' messages using your company's real address", "Spoofed invoices that claim to come from your domain"], 1, "DMARC protects only your exact domain."),
  E("Which mailbox sign suggests an account has been taken over?", ["A full inbox that has reached its maximum storage limit", "Inbox rules you did not create that forward mail", "Newsletters arriving from sites you signed up to", "A new signature you added for the holidays"], 1, "Hidden rules are a common sign of mailbox takeover."),
  E("An employee's email asks payroll to change their deposit account. What should payroll do?", ["Reply to the email and ask for a void cheque", "Call the employee on the number in their HR file", "Make the change since it came from their name", "Make the change and tell them on payday"], 1, "Payroll changes need independent verification."),
  E("What is a simple policy against gift card scams?", ["Gift cards may be bought on request if the amount is under $500", "The business never pays anyone with gift cards bought on request", "Only managers may buy gift cards, and only for client gifts", "Gift cards may be bought if the request came from the owner"], 1, "A blanket rule removes the decision under pressure."),
  E("A clerk realizes they paid a fake invoice yesterday. What should they do?", ["Fix it quietly by asking the supplier for a refund", "Report it to their manager and the bank immediately", "Wait to see whether the supplier complains first", "Delete the email so nobody else pays it by mistake"], 1, "Fast reporting gives the best chance of stopping or recovering a payment."),
  E("What can you add to every invoice to protect your customers and your income?", ["Your bank account number in large, bold type", "A note that you never change bank details by email", "A discount for customers who pay within 10 days", "A request that customers pay only by cheque"], 1, "It gives customers permission and a method to check."),
  E("Why read your insurance policy for a social engineering clause?", ["Insurers always refund fraud if the bank cannot recall it", "Fraud is often covered only under a specific, limited clause", "Cyber policies cover all payment fraud with no conditions", "The clause replaces the need for a call-back rule"], 1, "Social engineering cover is often separate, limited and conditional."),
  E("A fraudulent payment was sent an hour ago. What is the first action?", ["Email the supplier to ask whether they actually received it", "Call your bank's fraud line for a recall or freeze", "Report it to the CAFC online and wait for a call", "Delete the fraudulent email from every mailbox"], 1, "Your bank is the fastest route to a recall, and time is critical."),
  E("Besides your bank and the police, which national body takes payment fraud reports?", ["The Office of the Privacy Commissioner", "The Canadian Anti-Fraud Centre", "The Financial Consumer Agency of Canada", "The Canada Revenue Agency"], 1, "The CAFC collects fraud reports and can help with recovery efforts."),
  E("Which three low-cost steps address the most common ways payment fraud succeeds?", ["New accounting software, a security analyst and website changes", "The call-back rule, MFA on email and banking, dual approval", "Cyber insurance, a firewall upgrade and new staff laptops", "A penetration test, ISO 27001 and a SOC 2 report"], 1, "These three are low cost and address how most BEC losses happen."),
 ],
)

if __name__ == "__main__":
    write(course, "payment-fraud", __file__, balance=True, balance_ex=True, lengths=True)

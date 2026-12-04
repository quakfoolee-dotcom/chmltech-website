/* Cyber Readiness Assessment (cyber-readiness-assessment.html) — Draft V1 (V5.89).
   A short wizard scored against the Canadian Centre for Cyber Security's baseline controls for small and medium organizations.
   Scoring: each scored question gives 0–3 points; "Not sure" scores 0 and is listed as something to find out; "Does not apply"
   is left out. Area score = points / (3 x questions that apply). Overall = area scores weighted by AREAS[].w (plant area only
   when the business runs networked production equipment).
   Report: same form and report service as the Digital Assessment and Funding Match (window.ChmlReportPdf / ChmlReportText),
   sent with report_kind=cyber. Only one report tool may load per page. */
(function () {
  'use strict';
  var root = document.getElementById('cy'); if (!root) return;
  function $(s, r) { return (r || document).querySelector(s); }
  function $$(s, r) { return Array.prototype.slice.call((r || document).querySelectorAll(s)); }
  function esc(s) { return String(s == null ? '' : s).replace(/[&<>"']/g, function (c) { return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c]; }); }
  var P1 = 'post/why-attackers-target-small-businesses-and-what-an-incident-costs', P2 = 'post/cybersecurity-for-small-businesses-tips-and-best-practices',
      P3 = 'post/ransomware-proof-backups-for-small-businesses', COURSE = 'challenge-page/cybersecurity-and-ransomware-basics-for-smes', SITE = 'https://www.chmltech.com/';

  /* ---------- areas ---------- */
  var AREAS = [
    { k: 'gov', n: 'Leadership and planning', w: 8, ctl: 'Organizational controls' },
    { k: 'acc', n: 'Accounts and access', w: 20, ctl: '5, 9, 12' },
    { k: 'dev', n: 'Updates and malware protection', w: 15, ctl: '2, 3' },
    { k: 'net', n: 'Network, devices and media', w: 10, ctl: '4, 8, 9, 13' },
    { k: 'bak', n: 'Backups and recovery', w: 20, ctl: '7' },
    { k: 'pay', n: 'Email and payment fraud', w: 12, ctl: '9' },
    { k: 'ppl', n: 'People and training', w: 8, ctl: '6' },
    { k: 'ir', n: 'Incident readiness', w: 10, ctl: '1' },
    { k: 'sup', n: 'Suppliers, cloud and AI', w: 10, ctl: '5, 10, 11, 12' },
    { k: 'ot', n: 'Plant and control systems', w: 8, ctl: '7, 9, 12' }];
  function area(k) { for (var i = 0; i < AREAS.length; i++) if (AREAS[i].k === k) return AREAS[i]; }

  /* ---------- questions ----------
     o: [value, label, points (null = does not apply), hint]; value 'u' = Not sure.
     act: the action when the answer scores below 3: t title, y why, h how, e effort, c cost, l link [href, text]. */
  var NS = ['u', 'Not sure', 0];
  var Q = {
    prov: { q: 'Where is the business based?', o: [['BC', 'British Columbia'], ['AB', 'Alberta'], ['ON', 'Ontario'], ['QC', 'Quebec'], ['PR', 'Saskatchewan or Manitoba'], ['AT', 'Atlantic Canada'], ['NT', 'A territory']], cols: 2 },
    ind: { q: 'Which best describes the business?', o: [['mfg', 'Manufacturing'], ['proc', 'Process or chemical plant'], ['con', 'Construction and trades'], ['dist', 'Wholesale and distribution'], ['ret', 'Retail and e-commerce'], ['prof', 'Professional services'], ['health', 'Health and care'], ['fin', 'Finance, insurance or real estate'], ['log', 'Transportation and logistics'], ['other', 'Something else']], cols: 2 },
    emp: { q: 'How many people work in the business?', o: [['1', '1 to 9'], ['10', '10 to 49'], ['50', '50 to 99'], ['100', '100 to 249'], ['250', '250 to 499']], cols: 3 },
    it: { q: 'Who looks after your IT?', o: [['msp', 'An outside IT provider'], ['inh', 'Our own IT staff'], ['part', 'A staff member, part time'], ['none', 'Nobody in particular']], cols: 2 },
    suite: { q: 'Which email and office system do you use?', o: [['m365', 'Microsoft 365'], ['gws', 'Google Workspace'], ['both', 'Both, or another provider'], ['onprem', 'Mostly our own servers']], cols: 2 },
    data: { q: 'What sensitive information do you hold?', hint: 'Pick all that apply.', multi: true, excl: 'none', o: [['pi', 'Customer personal information'], ['emp', 'Employee records'], ['card', 'Payment card details'], ['hlth', 'Health information'], ['ip', 'Designs, formulas or other know-how'], ['none', 'None of these']], cols: 2 },
    ot: { q: 'Do you run production equipment controlled by PLCs, SCADA or robots on a network?', o: [['y', 'Yes'], ['n', 'No'], ['u', 'Not sure']], cols: 3 },
    cust: { q: 'Do customers ask you about your cyber security?', o: [['def', 'Yes, we supply or want to supply defence or government'], ['often', 'Yes, larger customers send questionnaires'], ['some', 'Occasionally'], ['no', 'No']], cols: 1 },

    o1: { a: 'gov', w: 2, bc: ['OC'], f: 3, q: 'Is one named person in leadership responsible for cyber security, with a yearly budget for it?', o: [['both', 'Yes, a named person and a budget', 3], ['name', 'A named person, but no set budget', 2], ['inf', 'Informally; whoever has time', 1], ['no', 'No', 0], NS],
      act: { t: 'Name a leader for cyber security and set a yearly budget', y: 'The Cyber Centre\u2019s baseline starts here: someone in leadership owns the risk and the spending is known.', h: 'Name one person in leadership, record yearly IT and security spending, and review progress against this assessment twice a year.', e: 'Low', c: '$', l: [P2, 'Baseline controls'] } },
    o2: { a: 'gov', w: 2, bc: ['OC'], f: 3, q: 'Do you keep an up-to-date list of the computers, devices, cloud services and data you rely on?', o: [['yes', 'Yes, kept up to date', 3], ['part', 'Partly, or out of date', 1], ['no', 'No', 0], NS],
      act: { t: 'Keep a list of your systems, devices and data', y: 'You cannot protect, update or back up what nobody knows about.', h: 'List every computer, phone, server, network device and cloud service, who owns it, what data it holds and how important it is; review it every quarter.', e: 'Low', c: '$', l: [P2, 'Baseline controls'] } },
    o3: { a: 'gov', w: 2, bc: ['OC'], f: 3, dg: ['RISK'], q: 'In the last year, have you worked out which systems and information matter most and what could go wrong?', hint: 'A simple risk assessment: what would hurt most if it were stolen, changed or unavailable.', o: [['yes', 'Yes, written down', 3], ['inf', 'Roughly, not written down', 1], ['no', 'No', 0], NS],
      act: { t: 'Do a simple cyber risk assessment', y: 'Knowing what matters most tells you what to protect and restore first.', h: 'For each important system or data set, note the harm if it were stolen, changed or unavailable, and who would be affected; use it to set restore order and priorities.', e: 'Low', c: '$', l: [P3, 'How much can you lose'] } },
    o4: { a: 'gov', w: 1, bc: ['OC'], f: 3, q: 'Has leadership agreed which systems the plan covers, the main threats you face, and a yearly improvement plan?', o: [['yes', 'Yes, written down', 3], ['part', 'Partly', 1], ['no', 'No', 0], NS],
      act: { t: 'Agree scope, threats and a yearly improvement plan', y: 'The baseline\u2019s organizational controls ask you to set what is in scope, confirm the main threat and commit to steady improvement.', h: 'Write one page: systems in scope (and any left out, with the reason), the main threat (everyday cybercrime for most small businesses) and this year\u2019s improvements.', e: 'Low', c: '$', l: [P2, 'Baseline controls'] } },
    o5: { a: 'gov', w: 1, dg: ['LEAD'], q: 'Has leadership approved a written cyber security policy that says who is responsible for what?', o: [['yes', 'Yes', 3], ['part', 'Some rules are written down', 1], ['no', 'No', 0], NS],
      act: { t: 'Approve a short written security policy', y: 'CAN/DGSI 104, the National Standard used for CyberSecure Canada, adds leadership and accountability requirements to the baseline.', h: 'Write two pages: who is responsible, the rules for passwords and multi-factor, devices, email and payments, backups and reporting incidents; have leadership sign it and review it yearly.', e: 'Low', c: '$', l: ['post/cybersecure-canada-and-cpcsc-certification-for-small-businesses', 'CyberSecure Canada'] } },
    a1: { a: 'acc', w: 3, bc: [5], f: 3, key: 1, cp: ['03.05.03'], q: 'Is multi-factor authentication on for everyone’s email?', hint: 'A code from an app or a security key, as well as the password.', o: [['all', 'Yes, every account, including mine', 3], ['most', 'Most accounts', 2], ['some', 'Only some, or only admins', 1], ['no', 'No', 0], NS],
      act: { t: 'Turn on multi-factor authentication for every email account', y: 'Stolen passwords are one of the commonest ways in; multi-factor stops almost all of them.', h: 'Enable it in the Microsoft 365 or Google admin page, enrol every account including shared mailboxes, and block older sign-in methods that skip it.', e: 'Low', c: '$', l: [P2, 'Baseline controls'] } },
    a2: { a: 'acc', w: 3, bc: [5], f: 3, key: 1, cp: ['03.05.03'], q: 'Is multi-factor on for every administrator account?', hint: 'Microsoft 365 or Google admin, the firewall, servers and the backup console. Every business that uses Microsoft 365 or Google Workspace has admin accounts.', o: [['all', 'Yes, all of them', 3], ['some', 'Some of them', 1], ['no', 'No', 0], NS],
      act: { t: 'Add multi-factor to every administrator account', y: 'One stolen admin password can hand over the whole network, including the backups.', h: 'List every admin login (cloud admin, firewall, servers, backup console) and require multi-factor on each; prefer passkeys or security keys for admins.', e: 'Low', c: '$', l: ['post/identity-and-access-mfa-passwords-and-leavers', 'Identity and access'] } },
    a2b: { a: 'acc', w: 3, bc: [5, 9], f: 3, key: 1, q: 'Is multi-factor on for remote access and online banking?', hint: 'VPN, remote desktop and remote support tools, and the bank\u2019s business portal.', o: [['all', 'Yes, all of them', 3], ['some', 'Some of them', 1], ['no', 'No', 0], ['na', 'We have no remote access and no online banking', null], NS],
      act: { t: 'Add multi-factor to remote access and banking', y: 'Remote access and banking are the doors attackers try first; the baseline asks for two-factor VPN access.', h: 'List every way in from outside and require multi-factor on each; turn off remote desktop that faces the internet; switch on multi-factor in the bank portal.', e: 'Low', c: '$', l: [P1, 'How attacks unfold'] } },
    a3: { a: 'acc', w: 2, bc: [12], f: 3, key: 1, cp: ['03.01.02'], q: 'Who has administrator rights?', o: [['sep', 'Two or three named people, using separate admin accounts', 3], ['few', 'A few people, on their everyday accounts', 1], ['many', 'Most staff can install software or change settings', 0], NS],
      act: { t: 'Separate admin accounts and remove admin rights from everyday use', y: 'If everyday accounts are admins, one phishing click gives the attacker control.', h: 'Give two or three named people a separate admin account used only for admin work, and remove local admin rights from staff computers.', e: 'Medium', c: '$', l: [P2, 'Baseline controls'] } },
    a4: { a: 'acc', w: 2, bc: [12], f: 2, key: 1, cp: ['03.01.01'], cm: 2, q: 'When someone leaves, how quickly is their access removed?', o: [['day', 'The same day, everywhere', 3], ['week', 'Within a week', 2], ['late', 'When someone remembers', 0], NS],
      act: { t: 'Remove leavers’ access on their last day', y: 'Old accounts are unwatched doors, and their passwords may already be for sale.', h: 'Use a leaver checklist covering email, cloud apps, remote access, building access and shared passwords; compare the user list with payroll every quarter.', e: 'Low', c: '$', l: [P2, 'Baseline controls'] } },
    a5: { a: 'acc', w: 1, bc: [5], f: 3, q: 'How are passwords kept?', o: [['pm', 'A password manager for everyone', 3], ['some', 'Some people use one', 1], ['reuse', 'People reuse passwords, or keep them in a file or notebook', 0], NS],
      act: { t: 'Give everyone a business password manager', y: 'Reused passwords let one breach on another website open your systems.', h: 'Roll out a business password manager with shared vaults for team logins, and remove password files and spreadsheets.', e: 'Low', c: '$', l: [COURSE, 'Free course'] } },

    a7: { a: 'acc', w: 1, bc: [12], f: 3, cp: ['03.01.01'], q: 'Are unused accounts disabled, and do screens lock automatically after a few minutes?', o: [['yes', 'Yes, both', 3], ['some', 'One of these', 1], ['no', 'Neither', 0], NS],
      act: { t: 'Disable unused accounts and turn on automatic screen lock', y: 'Unused accounts and unlocked screens are easy, unwatched ways in.', h: 'Review accounts monthly and disable any unused for 90 days; set screens to lock after 5 to 15 minutes on every computer and phone.', e: 'Low', c: '$', l: ['post/identity-and-access-mfa-passwords-and-leavers', 'Identity and access'] } },
    b1: { a: 'dev', w: 3, bc: [2], f: 2, key: 1, cp: ['03.14.01'], cm: 2, q: 'Do updates install automatically on computers and phones?', o: [['chk', 'Yes, and someone checks they install', 3], ['auto', 'Yes, but nobody checks', 2], ['man', 'Updates are manual or irregular', 0], NS],
      act: { t: 'Make updates automatic and check them monthly', y: 'Unpatched software is the most common way ransomware gets in.', h: 'Turn on automatic updates on every computer and phone, and have your IT provider report devices more than 30 days behind each month.', e: 'Low', c: '$', l: [P2, 'Baseline controls'] } },
    b2: { a: 'dev', w: 3, bc: [2], f: 3, key: 1, cp: ['03.14.01'], q: 'Are the firewall, VPN and servers on supported versions and updated?', hint: 'These face the internet, so they matter most.', o: [['yes', 'Yes, updated within a month', 3], ['some', 'Sometimes', 1], ['no', 'We do not know how old they are', 0], NS],
      act: { t: 'Update or replace the firewall, VPN and servers', y: 'Internet-facing devices are scanned by attackers constantly; a missed update is an open door.', h: 'Ask your IT provider for the model, version and end-of-support date of the firewall, VPN and servers, apply updates, and budget to replace anything past support.', e: 'Medium', c: '$$', l: [P1, 'How attacks unfold'] } },
    b3: { a: 'dev', w: 2, bc: [2], f: 3, cp: ['03.14.01'], cm: 1, q: 'Is any computer or device past its end of support?', hint: 'For example PCs still on Windows 10, old servers, or an old firewall.', o: [['none', 'None', 3], ['iso', 'A few, kept off the network or isolated', 1], ['use', 'Several, in everyday use', 0], NS],
      act: { t: 'Replace or isolate devices past end of support', y: 'Devices that no longer get security updates cannot be fixed when a weakness is found.', h: 'List them, replace what you can this year, and isolate the rest on a separate network with no internet access.', e: 'Medium', c: '$$', l: [P2, 'Baseline controls'] } },
    b4: { a: 'dev', w: 2, bc: [3], f: 2, key: 1, cp: ['03.14.02'], cm: 2, q: 'What protects computers and servers from malware?', o: [['edr', 'Endpoint detection with alerts that someone watches', 3], ['av', 'Antivirus on every device', 2], ['some', 'Antivirus on some devices', 1], ['none', 'Nothing in particular', 0], NS],
      act: { t: 'Upgrade to endpoint detection that someone watches', y: 'Attackers use normal admin tools that antivirus does not flag; detection with alerts catches them while they look around.', h: 'Use an endpoint detection product (often included in business plans you already pay for) on every computer and server, and agree who responds to alerts, day and night.', e: 'Medium', c: '$$', l: [P1, 'How attacks unfold'] } },
    n2: { a: 'dev', w: 1, bc: [3], f: 3, q: 'Is the built-in firewall turned on for every computer?', o: [['yes', 'Yes', 3], ['some', 'On some', 1], ['no', 'No', 0], NS],
      act: { t: 'Turn on the built-in firewall on every computer', y: 'The baseline\u2019s security software control includes a software firewall on each device.', h: 'Turn on Windows or macOS firewall through device management, and check it monthly.', e: 'Low', c: '$', l: [P2, 'Baseline controls'] } },
    n1: { a: 'net', w: 2, bc: [4], f: 3, key: 1, q: 'Are default passwords changed and unused features turned off on routers, printers, cameras and other devices?', o: [['yes', 'Yes, on all of them', 3], ['some', 'On some', 1], ['no', 'No', 0], NS],
      act: { t: 'Change default passwords and switch off unused features', y: 'Devices left with factory passwords and settings are found by automated scans within hours.', h: 'List every networked device, change default passwords, turn off unused services and remote management, and apply the maker\u2019s security settings.', e: 'Low', c: '$', l: [P2, 'Baseline controls'] } },
    m2: { a: 'net', w: 1, bc: [8], f: 3, q: 'Are there written rules for phones and laptops used for work: who owns them, apps only from official stores, and no work on public Wi-Fi without a VPN?', o: [['yes', 'Yes', 3], ['part', 'Some rules, not written down', 1], ['no', 'No', 0], NS],
      act: { t: 'Set rules for phones and laptops used for work', y: 'The baseline\u2019s secure mobility control asks for an ownership model, trusted app sources and care on public networks.', h: 'Decide company-owned or personal devices, keep work data separate, allow apps only from official stores and require a VPN on public Wi-Fi.', e: 'Low', c: '$', l: [P2, 'Baseline controls'] } },
    b5: { a: 'net', w: 1, bc: [8], f: 3, q: 'Are laptops and phones encrypted, with remote wipe if lost?', o: [['yes', 'Yes', 3], ['part', 'Some of them', 1], ['no', 'No', 0], NS],
      act: { t: 'Encrypt laptops and phones and set up remote wipe', y: 'A lost laptop with customer data is a reportable breach unless the data is encrypted.', h: 'Turn on disk encryption and manage devices centrally so a lost one can be locked and wiped.', e: 'Low', c: '$', l: [P2, 'Baseline controls'] } },

    a6: { a: 'acc', w: 2, bc: [12], f: 3, cp: ['03.05.01'], q: 'Does everyone sign in with their own account?', o: [['own', 'Yes, no shared logins', 3], ['some', 'A few shared logins remain', 1], ['shared', 'Shared logins are common', 0], NS],
      act: { t: 'Give everyone their own login and retire shared accounts', y: 'With shared logins you cannot tell who did what, or remove one person without disrupting everyone.', h: 'Create a named account for each person; move shared passwords into a password manager vault; disable the shared logins.', e: 'Low', c: '$', l: [P2, 'Baseline controls'] } },
    b6: { a: 'net', w: 2, bc: [8], f: 3, cp: ['03.05.02', '03.01.20'], q: 'Can only company-managed devices connect to your systems and network?', o: [['yes', 'Yes, it is enforced', 3], ['rules', 'Personal devices are allowed, with some rules', 1], ['any', 'Any device can connect', 0], NS],
      act: { t: 'Allow only managed devices, or set clear rules for personal ones', y: 'An unmanaged laptop or phone can bring malware in or take data out without anyone knowing.', h: 'Manage company devices centrally; for personal phones, use app protection that separates work data; keep personal devices off the office network.', e: 'Medium', c: '$', l: [P2, 'Baseline controls'] } },
    p1: { a: 'net', w: 2, bc: [9], f: 3, kf: 2, key: 1, cp: ['03.13.01'], cm: 2, q: 'How is your network protected where it meets the internet?', o: [['full', 'A business firewall, DNS filtering, WPA2 or WPA3 Wi-Fi and a separate guest Wi-Fi', 3], ['fw', 'A business firewall', 2], ['isp', 'Only the router from the internet provider', 0], NS],
      act: { t: 'Strengthen the network edge', y: 'The Cyber Centre\u2019s perimeter controls ask for a dedicated firewall, DNS filtering, secure Wi-Fi and guest Wi-Fi kept apart from the office network.', h: 'Install a supported business firewall, turn on DNS filtering, put guests on a separate Wi-Fi network and use WPA2 or WPA3 security.', e: 'Medium', c: '$$', l: [P2, 'Baseline controls'] } },
    p2: { a: 'net', w: 1, bc: [9], f: 3, key: 1, dg: ['POS'], q: 'Are card terminals, point-of-sale systems and the computers used for banking and payroll kept separate from general office use?', o: [['yes', 'Yes, on a separate network or dedicated computers', 3], ['part', 'Partly', 1], ['no', 'No, all on the same network and computers', 0], ['na', 'We take no card payments and do banking and payroll only through a separate service', null], NS],
      act: { t: 'Separate card terminals, point of sale and banking or payroll computers from general office use', y: 'Card systems are a target, and the baseline controls ask for them to be isolated by a firewall.', h: 'Put payment terminals and point-of-sale systems on their own network segment, follow your card processor\u2019s PCI DSS requirements, and prefer terminals that keep card data off your systems. Use a dedicated computer or browser profile for banking and payroll.', e: 'Medium', c: '$', l: [P2, 'Baseline controls'] } },
    m1: { a: 'net', w: 1, bc: [13], f: 3, key: 1, q: 'Which USB drives and other portable media can be used?', o: [['enc', 'Only company-owned, encrypted drives, kept on a list', 3], ['some', 'Company drives, but not encrypted or not listed', 1], ['any', 'Any USB drive', 0], ['none', 'USB storage is blocked entirely', 3], NS],
      act: { t: 'Allow only company-owned, encrypted USB drives', y: 'Lost or personal USB drives are a common, avoidable way to lose data or bring in malware.', h: 'Allow only encrypted company drives and keep a list of them, or block USB storage; give staff a secure way to share files instead.', e: 'Low', c: '$', l: [P2, 'Baseline controls'] } },
    m1b: { a: 'net', w: 1, bc: [13], f: 3, key: 1, cp: ['03.08.03'], q: 'Are old computers, phones and drives wiped or destroyed before disposal?', o: [['yes', 'Yes, every time, with a record kept', 3], ['some', 'Usually, but no record', 1], ['no', 'No, or not sure what happens to them', 0], NS],
      act: { t: 'Wipe or destroy devices before disposal and keep a record', y: 'Old computers sold or recycled with data still on them are a common breach.', h: 'Wipe drives with a proper tool or have them shredded by a certified provider, and keep a record of each device and how it was handled.', e: 'Low', c: '$', l: [P2, 'Baseline controls'] } },
    ph1: { a: 'net', w: 1, cp: ['03.10.01'], q: 'Is there a list of who may enter the office and any server or network cupboard, with access removed when people leave?', o: [['yes', 'Yes, reviewed at least yearly', 3], ['part', 'Roughly; not written down or not reviewed', 1], ['no', 'No', 0], NS],
      act: { t: 'Keep a list of who may enter areas with your systems', y: 'CPCSC Level 1 includes physical access authorizations: a list of who may enter, kept up to date.', h: 'Write down who has keys, cards or codes for the office and equipment rooms, review it yearly and remove access when people leave.', e: 'Low', c: '$', l: ['post/cybersecure-canada-and-cpcsc-certification-for-small-businesses', 'CPCSC Level 1'] } },
    ph1b: { a: 'net', w: 1, cp: ['03.10.07'], q: 'Are the server or network cupboard locked, codes changed when people leave, and visitors signed in and escorted?', o: [['yes', 'Yes', 3], ['some', 'Some of these', 1], ['no', 'No', 0], NS],
      act: { t: 'Lock up the equipment and control visitors', y: 'Physical access to a server or network cupboard can undo every other control.', h: 'Lock the cupboard, change codes when people leave, sign visitors in and keep them escorted near equipment.', e: 'Low', c: '$', l: ['post/cybersecure-canada-and-cpcsc-certification-for-small-businesses', 'CPCSC Level 1'] } },
    c1: { a: 'bak', w: 2, bc: [7], f: 2, q: 'What is backed up regularly?', o: [['all', 'Servers, Microsoft 365 or Google, laptops and our cloud apps', 3], ['srv', 'Servers and shared files only', 2], ['some', 'Some files', 1], ['none', 'Nothing regular', 0], NS],
      act: { t: 'Back up everything you would need to restart', y: 'Gaps are found on the worst possible day: mail, laptops, cloud apps, network settings, plant programs.', h: 'Use the checklist in Part 3 of the series and add a separate backup for Microsoft 365 or Google Workspace if you rely on them.', e: 'Medium', c: '$$', l: [P3, 'Backups that survive ransomware'] } },
    c2: { a: 'bak', w: 3, bc: [7], f: 2, key: 1, q: 'Is one copy offline or immutable, out of an attacker’s reach?', hint: 'Immutable means locked so nobody can change or delete it until a set date. The Cyber Centre baseline asks for long-term backups to be kept offline; an immutable copy with its own login is a widely used equivalent.', o: [['sep', 'Yes, with its own login and multi-factor', 3], ['yes', 'Yes', 2], ['no', 'No, only a network drive, a synced folder or the same system', 0], NS],
      act: { t: 'Keep one backup copy offline or immutable', y: 'Attackers delete reachable backups before they encrypt; this copy is what lets you recover without paying.', h: 'Add an immutable cloud or appliance backup with its own login and multi-factor, plus a weekly offline copy kept off site.', e: 'Medium', c: '$$', l: [P3, 'Backups that survive ransomware'] } },
    c3: { a: 'bak', w: 3, bc: [7], f: 2, key: 1, q: 'When did you last restore a whole system from backup, as a test?', o: [['q', 'In the last three months', 3], ['y', 'In the last year', 2], ['never', 'Never, or I do not know', 0], NS],
      act: { t: 'Test a full restore every quarter', y: 'Backups that have never been restored often fail when they are needed.', h: 'Restore one system to a test machine each quarter, time it, check it as a user would, and write down the result.', e: 'Low', c: '$', l: [P3, 'How to test a restore'] } },
    c4: { a: 'bak', w: 2, bc: [7], f: 1, q: 'Do you know how long a full restore would take, compared with how long you can be down?', o: [['yes', 'Yes, and it meets our needs', 3], ['est', 'We have a rough idea', 1], ['no', 'No', 0], NS],
      act: { t: 'Work out restore times against how long you can be down', y: 'Restoring terabytes from the cloud over office internet can take days.', h: 'Set a target for each important system with the people who use it, and check it with the restore-time calculator in Part 3.', e: 'Low', c: '$', l: [P3, 'Restore-time calculator'] } },

    c5: { a: 'bak', w: 1, bc: [7], f: 3, q: 'Are backups encrypted, with access limited to one or two people?', o: [['yes', 'Yes', 3], ['part', 'One of these', 1], ['no', 'No', 0], NS],
      act: { t: 'Encrypt backups and limit who can reach them', y: 'The baseline asks for backups to be stored encrypted with access restricted; a stolen backup is a full data breach.', h: 'Turn on backup encryption, keep the key safe offline, and give backup console access to one or two named people with multi-factor.', e: 'Low', c: '$', l: [P3, 'Backups that survive ransomware'] } },
    d1: { a: 'pay', w: 3, q: 'If a supplier emails new bank details, what happens?', o: [['call', 'We always call them on a number we already have', 3], ['usu', 'Usually checked, but there is no written rule', 1], ['none', 'Accounts staff update the details', 0], NS],
      act: { t: 'Adopt a call-back rule for any change of bank details', y: 'Fake bank-change emails are the most common fraud against small businesses, and the money is rarely recovered.', h: 'Write the rule down: every change is confirmed by phone to a number already on file, by a second person, before any payment.', e: 'Low', c: '$', l: [P1, 'Payment fraud'] } },
    d2: { a: 'pay', w: 2, q: 'How are large payments approved?', o: [['two', 'Two people approve payments above a set amount', 3], ['own', 'The owner approves every payment', 2], ['one', 'One person can set up and release a payment', 0], NS],
      act: { t: 'Require two people for large payments', y: 'One person who can both set up and release a payment is the single point a fraudster needs to fool.', h: 'Set an amount above which a second person approves in the banking portal, and keep set-up and release with different people.', e: 'Low', c: '$', l: [P1, 'Payment fraud'] } },
    d3: { a: 'pay', w: 2, bc: [9], f: 3, key: 1, q: 'How is your email protected against fake and phishing messages?', o: [['dmarc', 'Filtering, plus DMARC set up on our domain', 3], ['filt', 'Filtering only', 2], ['none', 'Nothing beyond the basics', 0], NS],
      act: { t: 'Set up email filtering and DMARC on your domain', y: 'DMARC stops others sending email that pretends to come from you; filtering removes most phishing.', h: 'Ask your IT provider to set SPF, DKIM and DMARC records and turn on advanced phishing protection in your email system.', e: 'Low', c: '$', l: [P2, 'Baseline controls'] } },

    e1: { a: 'ppl', w: 2, bc: [6], f: 3, kf: 1, key: 1, q: 'How often do staff get cyber security training?', o: [['yr', 'At least yearly, with practice phishing emails', 3], ['once', 'Once, when they start', 1], ['never', 'Never', 0], NS],
      act: { t: 'Run short training at least yearly, with practice phishing', y: 'Most fraud and many attacks start with one person clicking or paying.', h: 'Use short lessons on phishing, payment fraud and AI-made fakes, with practice emails a few times a year; the free Chmltech course is a start.', e: 'Low', c: '$', l: [COURSE, 'Free course'] } },
    e2: { a: 'ppl', w: 1, bc: [6], f: 1, q: 'Do staff know how to report a suspicious email or a mistake?', o: [['yes', 'Yes, there is a report button or a named person', 3], ['inf', 'Informally', 1], ['no', 'No', 0], NS],
      act: { t: 'Make reporting easy and blame-free', y: 'An early report turns a breach into a near miss.', h: 'Add a report-phishing button, name one person to contact, and thank people who report, including their own mistakes.', e: 'Low', c: '$', l: [COURSE, 'Free course'] } },

    f1: { a: 'ir', w: 3, bc: [1], f: 2, key: 1, q: 'Is there a written incident response plan with phone numbers, kept on paper?', o: [['test', 'Yes, and we have practised it', 3], ['yes', 'Yes', 2], ['no', 'No, it is in someone’s head', 0], NS],
      act: { t: 'Write a one-page incident plan and print it', y: 'In an attack your systems and contact lists may be locked; decisions made in advance save days.', h: 'Name who decides, list numbers for your IT provider, bank, insurer, lawyer and the Cyber Centre, say how to isolate a device, and keep printed copies.', e: 'Low', c: '$', l: [P2, 'If something goes wrong'] } },
    f2: { a: 'ir', w: 1, bc: [1], f: 2, q: 'Do you have cyber insurance?', o: [['yes', 'Yes, and we know what the policy requires', 3], ['unsure', 'Yes, but I am not sure what it requires', 1], ['dec', 'No, we decided against it and wrote down why', 3], ['no', 'No, never considered it', 0], NS],
      act: { t: 'Review cyber insurance and what the policy requires', y: 'Policies can refuse a claim when required controls such as multi-factor or backups were not in place.', h: 'Ask your broker for the policy’s security requirements and the incident hotline, check each requirement, or record why you chose not to insure.', e: 'Low', c: '$', l: [P1, 'Five beliefs'] } },
    f3: { a: 'ir', w: 2, bc: [1], f: 1, q: 'Do you know when a breach must be reported, and to whom?', o: [['yes', 'Yes', 3], ['rough', 'Roughly', 1], ['no', 'No', 0], NS],
      act: { t: 'Learn your breach reporting duties', y: 'Privacy law can require you to report some breaches to the regulator and the people affected, and to keep a record.', h: 'Check which privacy law applies in your province and sector, and add the reporting steps and the regulator’s contact to your incident plan.', e: 'Low', c: '$', l: [P2, 'If something goes wrong'] } },

    l1: { a: 'ir', w: 1, dg: ['LOG'], q: 'Are sign-in, admin and firewall logs kept for at least 90 days, and does someone review alerts?', o: [['yes', 'Yes, and alerts are reviewed', 3], ['kept', 'Kept, but nobody reviews them', 1], ['no', 'No, or not sure they are kept', 0], NS],
      act: { t: 'Keep logs for 90 days and have someone review alerts', y: 'Logs show how an attacker got in; log management is a common certification and insurer requirement.', h: 'Turn on audit logging in Microsoft 365 or Google, the firewall and servers, keep logs at least 90 days and agree who reviews alerts.', e: 'Medium', c: '$', l: ['post/one-page-cyber-incident-response-plan-for-small-businesses', 'Incident response'] } },
    g1: { a: 'sup', w: 2, bc: [10], f: 3, q: 'Do you have a list of your cloud apps and who has admin access to each?', o: [['yes', 'Yes, kept up to date', 3], ['part', 'Partly', 1], ['no', 'No', 0], NS],
      act: { t: 'List your cloud apps and their admins', y: 'You cannot protect, back up or remove access to systems nobody knows about.', h: 'List every cloud service (accounting, CRM, payroll, file sharing, e-commerce), who owns it, who is admin, whether multi-factor is on and where the data is kept.', e: 'Low', c: '$', l: [P2, 'Baseline controls'] } },
    g2: { a: 'sup', w: 2, bc: [10, 12], f: 3, key: 1, cp: ['03.01.20'], dg: ['VEND'], q: 'How does your IT provider or software vendor get into your systems?', o: [['own', 'Named accounts with multi-factor, and access is logged', 3], ['part', 'Named accounts, but no multi-factor or no log', 1], ['shared', 'A shared login or always-on remote tool', 0], ['na', 'We have no outside IT provider', null], NS],
      act: { t: 'Control how your IT provider and vendors get in', y: 'Attackers target IT providers to reach all their clients at once.', h: 'Require named accounts with multi-factor for every outside technician, remove always-on remote tools, and ask for a log of access.', e: 'Low', c: '$', l: [P1, 'Why small businesses are targeted'] } },
    g3: { a: 'sup', w: 2, q: 'Are there rules for using AI tools such as chatbots at work?', o: [['pol', 'Yes, a written policy and approved tools', 3], ['inf', 'Informal guidance', 1], ['none', 'No rules; staff use free tools', 0], NS],
      act: { t: 'Write a one-page AI use policy', y: 'Staff pasting customer or company data into free AI tools can expose it outside your control.', h: 'Name the approved AI tools, what must never be pasted in (personal, customer and confidential data), and who to ask; prefer business accounts with data protection.', e: 'Low', c: '$', l: ['post/agent-security-and-identity-prompt-injection-least-privilege-credentials-audit', 'AI agent security'] } },
    g4: { a: 'sup', w: 1, bc: [11], f: 3, key: 1, q: 'Is your website or online store kept updated and secure?', o: [['yes', 'Yes, updated regularly and checked against common web weaknesses (such as the OWASP Top 10), in a contract or done ourselves', 3], ['some', 'It is updated, but nobody is clearly responsible or it is not security-checked', 1], ['unsure', 'I am not sure who looks after it', 0], ['na', 'We have no website, or it holds no data or logins', null], NS],
      act: { t: 'Put website security and updates into a contract', y: 'Out-of-date website plugins are a common way in, and an online store holds customer data.', h: 'Ask your developer or host who applies updates, how often, and how the site is backed up, and write it into the agreement.', e: 'Low', c: '$', l: [P2, 'Baseline controls'] } },

    g5: { a: 'sup', w: 1, bc: [10], f: 3, dg: ['VEND'], q: 'Before using a cloud service or IT provider, do you check its security (for example a SOC 2 or SOC 3 report) and where it keeps your data?', o: [['yes', 'Yes, for the important ones', 3], ['some', 'Sometimes', 1], ['no', 'No', 0], NS],
      act: { t: 'Check cloud providers\u2019 security and data location', y: 'The baseline asks you to require security assurance from cloud and outsourced IT providers and to know where data is kept.', h: 'For each important provider, ask for its SOC 2 or SOC 3 report (or similar), where your data is stored and how it is protected, and keep the answers on file.', e: 'Low', c: '$', l: [P2, 'Baseline controls'] } },
    g6: { a: 'sup', w: 2, bc: [10, 5], f: 3, key: 1, q: 'Do cloud admin accounts use multi-factor, and are they separate from your everyday accounts and from your internal (on-site) admin accounts?', o: [['yes', 'Yes', 3], ['part', 'One of these', 1], ['no', 'No', 0], NS],
      act: { t: 'Protect cloud admin accounts with multi-factor and keep them separate', y: 'Cloud admin accounts control your email, files and backups; the baseline asks for two-factor and separate passwords on them.', h: 'Use dedicated admin accounts for each cloud service with multi-factor (passkeys if available), separate from daily accounts.', e: 'Low', c: '$', l: ['post/identity-and-access-mfa-passwords-and-leavers', 'Identity and access'] } },
    w1: { a: 'sup', w: 1, cp: ['03.01.22'], q: 'Does someone check what is posted on your website and social media, so nothing confidential is published?', o: [['yes', 'Yes, posts are reviewed', 3], ['inf', 'Informally', 1], ['no', 'No', 0], ['na', 'We have no website or social media', null], NS],
      act: { t: 'Review what goes on your website and social media', y: 'Photos, documents and posts can expose drawings, customer names, floor plans or system details.', h: 'Name who approves public posts, check photos and documents before publishing, and remove anything sensitive already online.', e: 'Low', c: '$', l: ['post/' + 'cybersecure-canada-and-cpcsc-certification-for-small-businesses', 'CPCSC Level 1'] } },
    h1: { a: 'ot', w: 3, bc: [9], f: 3, key: 1, cp: ['03.13.01'], q: 'Is the plant network separated from the office network?', o: [['yes', 'Yes, with a firewall between them', 3], ['part', 'Partly', 1], ['no', 'No', 0], NS],
      act: { t: 'Separate the plant network from the office network', y: 'Ransomware that spreads from an office PC to the control network can stop production.', h: 'Put a firewall between office and plant, allow only the connections production needs, and keep plant machines off email and web browsing.', e: 'High', c: '$$', l: [P2, 'Plants and operational technology'] } },
    h2: { a: 'ot', w: 2, bc: [9, 12], f: 3, q: 'How do equipment vendors reach PLCs and HMIs remotely?', o: [['ctl', 'Only on request, with multi-factor, and logged', 3], ['part', 'On request, but without multi-factor or a log', 1], ['on', 'An always-on connection or modem', 0], ['na', 'Vendors never connect remotely', null], NS],
      act: { t: 'Control vendor remote access to plant equipment', y: 'Always-on vendor connections are a known way into control systems.', h: 'Switch remote access on only when needed, with multi-factor and a named person watching, and log every session.', e: 'Medium', c: '$', l: ['post/management-of-change-for-small-plants', 'Management of change'] } },
    h3: { a: 'ot', w: 2, bc: [7], f: 3, q: 'Are there offline copies of PLC, HMI and robot programs?', o: [['yes', 'Yes, updated after every change', 3], ['some', 'For some equipment', 1], ['no', 'No', 0], NS],
      act: { t: 'Keep offline copies of control programs', y: 'Without the current program, a wiped controller can take days or weeks to rebuild.', h: 'Save every PLC, HMI and robot program after each change to an offline, labelled location, as part of your management of change.', e: 'Low', c: '$', l: [P3, 'What to back up'] } }
  };

  var SCREENS = [
    { n: 'Your business', qs: ['prov', 'ind', 'emp'] },
    { n: 'Your IT', qs: ['it', 'suite', 'data', 'ot', 'cust'] },
    { n: 'Leadership', qs: ['o1', 'o5', 'o2', 'o3', 'o4'] },
    { n: 'Accounts and access', qs: ['a1', 'a2', 'a2b', 'a3', 'a4', 'a5', 'a6', 'a7'] },
    { n: 'Updates and malware', qs: ['b1', 'b2', 'b3', 'b4', 'n2'] },
    { n: 'Network and devices', qs: ['p1', 'n1', 'p2', 'b6', 'b5', 'm2'] },
    { n: 'Media and premises', qs: ['m1', 'm1b', 'ph1', 'ph1b'] },
    { n: 'Backups', qs: ['c1', 'c2', 'c3', 'c4', 'c5'] },
    { n: 'Email and payments', qs: ['d1', 'd2', 'd3'] },
    { n: 'People', qs: ['e1', 'e2'] },
    { n: 'Readiness', qs: ['f1', 'f2', 'f3', 'l1'] },
    { n: 'Suppliers, cloud and AI', qs: ['g1', 'g5', 'g6', 'g2', 'g3', 'g4', 'w1'] },
    { n: 'Plant', qs: ['h1', 'h2', 'h3'], when: function () { return ans.ot === 'y'; } }];

  var ans = {}, idx = 0, RES = null, REP = null;
  var intro = $('#cy-intro'), quiz = $('#cy-quiz'), result = $('#cy-result'), qbox = $('#cy-qbox'), next = $('#cy-next'), back = $('#cy-back');
  function visible() { return SCREENS.filter(function (s) { return !s.when || s.when(); }); }
  function opt(k, v) { var o = Q[k].o; for (var i = 0; i < o.length; i++) if (o[i][0] === v) return o[i]; }

  document.addEventListener('click', function (e) {
    var t = e.target.closest('[data-cy]'); if (!t) return;
    var a = t.dataset.cy;
    if (a === 'start' || a === 'restart') {
      e.preventDefault(); ans = {}; idx = 0; RES = null; REP = null;
      var f = $('#cy-result form'); if (f) { f.reset(); var st = f.querySelector('.form-status'); if (st) st.textContent = ''; }
      intro.hidden = true; result.hidden = true; quiz.hidden = false; show.ready = true; show(); $('#assess').scrollIntoView({ behavior: 'smooth' });
    }
  });

  function show() {
    var list = visible(), s = list[idx];
    $('#cy-steps').innerHTML = list.map(function (x, i) { return '<li' + (i === idx ? ' aria-current="step"' : '') + ' class="' + (i === idx ? 'on' : i < idx ? 'done' : '') + '">' + (i + 1) + '. ' + x.n + '</li>'; }).join('');
    $('#cy-bar').style.width = (idx / list.length * 100) + '%';
    $('#cy-qcount').textContent = 'Step ' + (idx + 1) + ' of ' + list.length + ': ' + s.n;
    qbox.innerHTML = s.qs.map(function (k) {
      var q = Q[k], sel = ans[k] || (q.multi ? [] : ''), id = 'cyq-' + k;
      return '<fieldset class="cy-q" data-k="' + k + '"' + (q.hint ? ' aria-describedby="cyh-' + k + '"' : '') + '><legend class="cy-qt" id="' + id + '">' + esc(q.q) + '</legend>' + (q.hint ? '<p class="cy-qh" id="cyh-' + k + '">' + esc(q.hint) + '</p>' : '') +
        '<div class="cy-opts cy-cols' + (q.cols || (q.a ? 1 : 2)) + '">' + q.o.map(function (o) {
          var on = q.multi ? sel.indexOf(o[0]) >= 0 : sel === o[0];
          return '<label class="finder-opt cy-opt' + (o[0] === 'u' ? ' cy-unsure' : '') + '"><input type="' + (q.multi ? 'checkbox' : 'radio') + '" name="cq_' + k + '" value="' + esc(o[0]) + '"' + (on ? ' checked' : '') + '><span>' + esc(o[1]) + '</span></label>';
        }).join('') + '</div></fieldset>';
    }).join('');
    back.disabled = idx === 0;
    next.textContent = idx === list.length - 1 ? 'See my results →' : 'Next →';
    update();
    if (show.ready) { var h = $('#cy-qcount'); h.tabIndex = -1; h.focus({ preventScroll: true }); }
  }
  function update() {
    var list = visible(), s = list[idx];
    var done = s.qs.every(function (k) { var v = ans[k]; return Q[k].multi ? v && v.length : !!v; });
    next.disabled = !done;
    var left = s.qs.filter(function (k) { var v = ans[k]; return !(Q[k].multi ? v && v.length : v); }).length;
    $('#cy-left').textContent = left ? left + (left === 1 ? ' question' : ' questions') + ' left on this step' : '';
  }
  qbox.addEventListener('change', function (e) {
    var fs = e.target.closest('.cy-q'); if (!fs) return;
    var k = fs.dataset.k, q = Q[k];
    if (q.multi) {
      var v = e.target.value, cur = $$('input:checked', fs).map(function (i) { return i.value; });
      if (q.excl && v === q.excl && e.target.checked) { $$('input', fs).forEach(function (i) { if (i.value !== q.excl) i.checked = false; }); cur = [q.excl]; }
      else if (q.excl && v !== q.excl) { var x = $('input[value="' + q.excl + '"]', fs); if (x && x.checked) { x.checked = false; cur = cur.filter(function (c) { return c !== q.excl; }); } }
      ans[k] = cur;
    } else ans[k] = e.target.value;
    if (k === 'ot') { var l2 = visible(); $('#cy-steps').innerHTML = l2.map(function (x, i) { return '<li' + (i === idx ? ' aria-current="step"' : '') + ' class="' + (i === idx ? 'on' : i < idx ? 'done' : '') + '">' + (i + 1) + '. ' + x.n + '</li>'; }).join(''); $('#cy-qcount').textContent = 'Step ' + (idx + 1) + ' of ' + l2.length + ': ' + l2[idx].n; }
    update();
  });
  next.addEventListener('click', function () {
    var list = visible();
    if (idx < list.length - 1) { idx++; show(); quiz.scrollIntoView({ behavior: 'smooth', block: 'start' }); }
    else finish();
  });
  back.addEventListener('click', function () { if (idx > 0) { idx--; show(); } });

  /* ---------- scoring ---------- */
  function evaluate() {
    var areas = {}, acts = [], unknown = [];
    AREAS.forEach(function (A) { areas[A.k] = { pts: 0, max: 0, n: 0 }; });
    Object.keys(Q).forEach(function (k) {
      var q = Q[k]; if (!q.a) return;
      if (q.a === 'ot' && ans.ot !== 'y') return;
      var v = ans[k]; if (!v) return;
      var o = opt(k, v); if (!o || o[2] === null) return;
      var A = areas[q.a]; A.pts += o[2]; A.max += 3; A.n++;
      if (v === 'u') unknown.push(k);
      if (o[2] < 3) acts.push({ k: k, q: q, gap: (3 - o[2]) / 3, pr: q.w * (3 - o[2]) / 3 + (v === 'u' ? 0.15 : 0) + area(q.a).w / 200, unsure: v === 'u' });
    });
    if (ans.ot === 'u') unknown.push('ot');
    var tw = 0, ts = 0;
    AREAS.forEach(function (A) { var x = areas[A.k]; x.score = x.max ? Math.round(x.pts / x.max * 100) : null; if (x.score !== null) { tw += A.w; ts += A.w * x.score; } });
    var overall = tw ? Math.round(ts / tw) : 0;
    acts.sort(function (a, b) { return b.pr - a.pr; });
    var lv = level(overall); if (!acts.length && !unknown.length) lv = { n: 'Strong', c: 'good', d: 'Your answers show the baseline in place. Keep testing it: restore a backup, run a phishing exercise and review admin accounts every quarter.' };
    var R0 = { areas: areas, overall: overall, acts: acts, unknown: unknown, level: lv };
    R0.std = standards();
    return R0;
  }
  function level(s) {
    return s >= 80 ? { n: 'Strong', c: 'good', d: 'Most of the baseline is in place. Keep testing it and close the remaining gaps.' } :
      s >= 60 ? { n: 'Managed', c: 'ok', d: 'A solid start with some important gaps. The priorities below close most of the remaining risk.' } :
      s >= 40 ? { n: 'Basic', c: 'warn', d: 'Some protections are in place, but an ordinary attack could still succeed. Start with the top priorities this month.' } :
      { n: 'Exposed', c: 'bad', d: 'Key protections are missing. A common attack or a fake invoice could do serious harm. The first few priorities are urgent and mostly low cost.' };
  }
  var INS = [['a1', 3, 'Multi-factor on email'], ['a2', 3, 'Multi-factor on administrator accounts'], ['a2b', 3, 'Multi-factor on remote access and banking'], ['c2', 2, 'An offline or immutable backup'], ['c3', 2, 'Restores tested in the last year'],
    ['b4', 3, 'Endpoint detection with alerts'], ['b1', 2, 'Automatic updates'], ['e1', 3, 'Yearly training with practice phishing'], ['f1', 2, 'A written incident response plan']];
  function plan(R) {
    var A = R.acts.slice(), out = [[], [], []];
    var unk = R.unknown.length;
    var quick = A.filter(function (x) { return !x.unsure && x.q.act.e === 'Low'; });
    var rest = A.filter(function (x) { return !x.unsure && x.q.act.e !== 'Low'; });
    quick.slice(0, 3).forEach(function (x) { out[0].push(x.q.act.t); });
    quick.slice(3, 6).concat(rest.slice(0, 2)).forEach(function (x) { out[1].push(x.q.act.t); });
    quick.slice(6).concat(rest.slice(2)).slice(0, 6).forEach(function (x) { out[2].push(x.q.act.t); });
    if (unk) out[0].unshift('Find out the ' + (unk === 1 ? 'answer' : unk + ' answers') + ' you were not sure about (see \u201cThings to find out\u201d); ask your IT provider');
    if (unk > 3) out[1].push('Confirm the remaining answers with your IT provider, then take this assessment again');
    out[2].push('Take this assessment again and compare the scores');
    out.forEach(function (l) { if (!l.length) l.push('Keep what you have in place and check it is still working'); });
    return out;
  }
  function duties() {
    var d = ans.data || [], out = [], pv = ans.prov, pi = d.indexOf('pi') >= 0 || d.indexOf('hlth') >= 0, em = d.indexOf('emp') >= 0;
    if (pi || em) {
      var t = 'Personal information: protect it and plan for breaches. ';
      if (pv === 'QC') t += 'Quebec’s private-sector law (as amended by Law 25) requires you to promptly notify the Commission d’accès à l’information and the people affected of a confidentiality incident that presents a risk of serious injury, and to keep a register of confidentiality incidents.';
      else if (pv === 'AB') t += 'Alberta’s Personal Information Protection Act requires you to report a breach that creates a real risk of significant harm to the Information and Privacy Commissioner of Alberta without unreasonable delay; the Commissioner can require you to notify the people affected.';
      else if (pv === 'BC') t += 'British Columbia’s Personal Information Protection Act has no mandatory breach notification for private organizations, but the B.C. Commissioner encourages voluntary reporting and notifying people at risk of significant harm. The federal law (PIPEDA) can also apply, for example to personal information that crosses provincial or national borders.';
      else t += 'Under the federal law (PIPEDA), a breach that creates a real risk of significant harm must be reported to the Privacy Commissioner of Canada and the people affected must be told as soon as feasible, and every breach must be recorded for 24 months.' + (em && !pi ? ' Employee records of provincially regulated employers are generally not covered by PIPEDA; check which law applies to yours.' : '');
      out.push(t);
    }
    if (d.indexOf('card') >= 0) out.push('Payment cards: your card processor requires you to meet the PCI DSS standard. Taking payments through a hosted payment page or terminal keeps most card data out of your systems and reduces what you must secure.');
    if (d.indexOf('hlth') >= 0) out.push('Health information: provincial health information laws may apply in addition to general privacy law. Check with your regulator or professional body.');
    if (d.indexOf('ip') >= 0) out.push('Designs, formulas and know-how: these are often what attackers steal to threaten publication. Limit who can reach them and check your backups cover them.');
    if (ans.cust === 'def') out.push('Defence and government work: the Canadian Program for Cyber Security Certification (CPCSC) applies to defence contracts that require it. Level 1 is an annual self-assessment of 13 controls, recorded in your CanadaBuys supplier profile. It is required at contract award; completing it before you bid avoids delays.');
    else if (ans.cust === 'often') out.push('Customer questionnaires: CyberSecure Canada certification, against the National Standard of Canada CAN/DGSI 104 and run under the Standards Council of Canada, is built on the same Cyber Centre baseline controls this assessment uses, plus some additional requirements. Ask your customers whether they accept it as evidence.');
    return out;
  }

  /* ---------- Government of Canada standards ----------
     BC: the Cyber Centre's Baseline Cyber Security Controls for Small and Medium Organizations (organizational controls
     plus 13 baseline controls), on which CAN/DGSI 104, the National Standard of Canada used for CyberSecure Canada, is built.
     CP: the 13 CPCSC Level 1 controls from ITSP.10.171 (Public Services and Procurement Canada). */
  var BC = [['OC', 'Section 2: Organizational controls (scope, value of systems, threat, leader and investment)'], [1, '3.1 Develop an incident response plan'], [2, '3.2 Automatically patch operating systems and applications'],
    [3, '3.3 Enable security software'], [4, '3.4 Securely configure devices'], [5, '3.5 Use strong user authentication'], [6, '3.6 Provide employee awareness training'],
    [7, '3.7 Back up and encrypt data'], [8, '3.8 Secure mobility'], [9, '3.9 Establish basic perimeter defences'], [10, '3.10 Secure cloud and outsourced IT services'],
    [11, '3.11 Secure websites'], [12, '3.12 Implement access control and authorization'], [13, '3.13 Secure portable media']];
  var CP = [['03.01.01', 'Account management'], ['03.01.02', 'Access enforcement'], ['03.01.20', 'Use of external systems'], ['03.01.22', 'Publicly accessible content'],
    ['03.05.01', 'User identification and authentication'], ['03.05.02', 'Device identification and authentication'], ['03.05.03', 'Multifactor authentication'],
    ['03.08.03', 'Media sanitization'], ['03.10.01', 'Physical access authorizations'], ['03.10.07', 'Physical access control'], ['03.13.01', 'Boundary protection'],
    ['03.14.01', 'Flaw remediation'], ['03.14.02', 'Malicious code protection']];
  var DG = [['LEAD', 'Leadership and accountability (written policy, named responsibilities)', ['o5', 'o1']], ['RISK', 'Cyber security risk assessment', ['o3']],
    ['POS', 'Point-of-sale and financial systems kept separate', ['p2']], ['LOG', 'Log management', ['l1']], ['VEND', 'Supplier and cloud provider security', ['g5', 'g2']]];
  /* Status rules (V2, after red team): each mapped answer is compared with the minimum that meets the requirement
     (q.f for baseline controls, q.cm or 3 for CPCSC). A known answer below the minimum on a key question makes the control a gap;
     below the minimum on another question makes it partly in place; any "Not sure" with no known failure shows "Not sure". */
  function judge(list, minOf, keyOf) {
    var n = 0, unk = 0, fail = 0, keyfail = 0;
    list.forEach(function (k) {
      var q = Q[k]; if (!q || (q.a === 'ot' && ans.ot !== 'y')) return;
      var v = ans[k]; if (!v) return; var o = opt(k, v); if (!o || o[2] === null) return;
      n++; if (v === 'u') { unk++; return; }
      if (o[2] < minOf(q)) { fail++; if (keyOf(q) && o[2] < (q.kf != null ? q.kf : minOf(q))) keyfail++; }
    });
    return n === 0 ? 'na' : keyfail ? 'gap' : fail ? (fail === n - unk && !unk ? 'gap' : 'part') : unk ? 'unk' : 'met';
  }
  function keysWith(field, id) { return Object.keys(Q).filter(function (k) { return Q[k][field] && Q[k][field].indexOf(id) >= 0; }); }
  function standards() {
    var bc = BC.map(function (c) { return { id: c[0], n: c[1], st: judge(keysWith('bc', c[0]), function (q) { return q.f == null ? 3 : q.f; }, function (q) { return q.key; }) }; });
    var cp = CP.map(function (c) { return { id: c[0], n: c[1], st: judge(keysWith('cp', c[0]), function (q) { return q.cm == null ? 3 : q.cm; }, function () { return true; }) }; });
    var dg = DG.map(function (c) { return { id: c[0], n: c[1], st: judge(c[2], function (q) { return q.f == null ? 3 : q.f; }, function () { return true; }) }; });
    function met(a) { return a.filter(function (x) { return x.st === 'met'; }).length; }
    return { bc: bc, cp: cp, dg: dg, bcMet: met(bc), cpMet: met(cp), dgMet: met(dg) };
  }
  var STL = { met: 'In place', part: 'Partly in place', gap: 'Gap', unk: 'Not sure', na: 'Not assessed' };

  /* ---------- results ---------- */
  function bar(s, cls) { return '<span class="cy-meter ' + (cls || '') + '"><span style="width:' + (s || 0) + '%"></span></span>'; }
  function cls(s) { return s >= 80 ? 'good' : s >= 60 ? 'ok' : s >= 40 ? 'warn' : 'bad'; }
  function finish() {
    RES = evaluate(); var R = RES;
    quiz.hidden = true; result.hidden = false;
    $('#cy-score').innerHTML = '<div class="cy-dial ' + R.level.c + '" role="img" aria-label="Overall score ' + R.overall + ' out of 100, ' + R.level.n + '"><svg viewBox="0 0 120 120" aria-hidden="true"><circle cx="60" cy="60" r="50" class="trk"/><circle cx="60" cy="60" r="50" class="val"' + (R.overall ? '' : ' style="stroke-linecap:butt"') + ' stroke-dasharray="' + (R.overall / 100 * 314.16).toFixed(1) + ' 314.16" transform="rotate(-90 60 60)"/></svg><span class="n">' + R.overall + '</span><span class="u">out of 100</span></div>' +
      '<div class="stack" style="gap:8px"><p class="eyebrow">Overall readiness</p><h3 class="h-md cy-lvl ' + R.level.c + '">' + R.level.n + '</h3><p>' + esc(R.level.d) + '</p>' +
      (R.unknown.length ? '<p class="cy-unk">You answered &ldquo;Not sure&rdquo; to ' + R.unknown.length + (R.unknown.length === 1 ? ' question' : ' questions') + '. They score zero until you find out.</p>' : '') + '</div>';
    $('#cy-areas').innerHTML = '<h3 class="h-md" style="font-size:22px">Score by area</h3><div class="cy-arealist">' + AREAS.filter(function (A) { return R.areas[A.k].score !== null; }).map(function (A) {
      var s = R.areas[A.k].score; return '<div class="cy-area"><span class="cy-an">' + esc(A.n) + '<small>' + (A.k === 'gov' ? 'Organizational controls' : 'Baseline control' + (A.ctl.indexOf(',') >= 0 ? 's ' : ' ') + A.ctl) + '</small></span>' + bar(s, cls(s)) + '<span class="cy-as">' + s + '%</span></div>';
    }).join('') + '</div>';
    var S = R.std;
    $('#cy-std').innerHTML = '<h3 class="h-md" style="font-size:22px">Government of Canada baseline controls</h3><p class="cy-small" style="margin-top:6px">Your answers against the Canadian Centre for Cyber Security&rsquo;s <em>Baseline Cyber Security Controls for Small and Medium Organizations</em> (V1.2), the controls on which CAN/DGSI 104 and CyberSecure Canada certification were built. <strong>' + S.bcMet + ' of ' + S.bc.filter(function (c) { return c.st !== 'na'; }).length + '</strong> that apply in place (organizational controls plus the 13 baseline controls). Each control shows whether your answers meet its key requirements; the assessment does not test every sub-requirement.</p>' +
      '<table class="cy-std"><thead><tr><th>Control</th><th>Status</th></tr></thead><tbody>' + S.bc.map(function (c) { return '<tr><td>' + esc(c.n) + '</td><td><span class="cy-st ' + c.st + '">' + STL[c.st] + '</span></td></tr>'; }).join('') + '</tbody></table>' +
      '<details class="cy-cpcsc"' + (ans.cust === 'def' ? ' open' : '') + '><summary>CPCSC Level 1 readiness: ' + S.cpMet + ' of ' + S.cp.filter(function (c) { return c.st !== 'na'; }).length + ' controls that apply look fully in place' + (ans.cust === 'def' ? '' : ' (for defence suppliers)') + '</summary>' +
      '<p class="cy-small">The 13 controls of the Canadian Program for Cyber Security Certification, Level 1 (from ITSP.10.171). A self-assessment attests that each is fully implemented, so anything less than full shows as a gap. This is a readiness check, not the official self-assessment.</p>' +
      '<table class="cy-std"><thead><tr><th>Control</th><th>Status</th></tr></thead><tbody>' + S.cp.map(function (c) { return '<tr><td><b>' + c.id + '</b> ' + esc(c.n) + '</td><td><span class="cy-st ' + c.st + '">' + STL[c.st] + '</span></td></tr>'; }).join('') + '</tbody></table></details>' +
      '<details class="cy-cpcsc"><summary>CAN/DGSI 104 additions (indicative): ' + S.dgMet + ' of ' + S.dg.filter(function (c) { return c.st !== 'na'; }).length + ' look in place</summary><p class="cy-small">CAN/DGSI 104, the National Standard of Canada used for CyberSecure Canada certification, is built on the baseline controls above and at two levels, adds requirements such as leadership and accountability, a cyber security risk assessment and supplier security. This is an indicative check of related areas, not a gap assessment against the standard.</p>' +
      '<table class="cy-std"><thead><tr><th>Area</th><th>Status</th></tr></thead><tbody>' + S.dg.map(function (c) { return '<tr><td>' + esc(c.n) + '</td><td><span class="cy-st ' + c.st + '">' + STL[c.st] + '</span></td></tr>'; }).join('') + '</tbody></table></details>';
    var top = R.acts.slice(0, 6);
    $('#cy-top').innerHTML = '<h3 class="h-md" style="font-size:22px">Your top priorities</h3>' + (top.length ? '<ol class="cy-acts">' + top.map(function (x) {
      var a = x.q.act;
      return '<li class="cy-act"><div class="cy-acth"><strong>' + esc(x.unsure ? 'Find out, then: ' + a.t.charAt(0).toLowerCase() + a.t.slice(1) : a.t) + '</strong><span class="cy-tags"><span>' + esc(area(x.q.a).n) + '</span><span>Effort: ' + a.e + '</span><span>Cost: ' + a.c + '</span></span></div>' +
        '<p><b>Why:</b> ' + esc(a.y) + '</p><p><b>How:</b> ' + esc(a.h) + '</p><p class="cy-more"><a href="' + a.l[0] + '">' + esc(a.l[1]) + ' →</a></p></li>';
    }).join('') + '</ol>' : '<p>No gaps found in your answers. Keep testing: restore a backup, run a phishing exercise and review admin accounts every quarter.</p>') +
      (R.acts.length > 6 ? '<details class="cy-also"><summary>' + (R.acts.length - 6) + ' more items on your list</summary><ul>' + R.acts.slice(6).map(function (x) { return '<li>' + esc(x.q.act.t) + '</li>'; }).join('') + '</ul></details>' : '');
    $('#cy-unknown').innerHTML = R.unknown.length ? '<h3 class="h-md" style="font-size:22px">Things to find out</h3><p class="cy-small" style="margin-top:6px">You answered \u201cNot sure\u201d to these. Ask your IT provider, then take the assessment again.</p><ul class="cy-duty">' + R.unknown.map(function (k) { return '<li>' + esc(k === 'ot' ? 'Is any production equipment (PLCs, SCADA, robots) connected to a network?' : Q[k].q) + '</li>'; }).join('') + '</ul>' : '';
    var P = plan(R), when = ['Weeks 1 to 2', 'Weeks 3 to 6', 'Months 2 to 3'];
    $('#cy-plan').innerHTML = '<h3 class="h-md" style="font-size:22px">Your 90-day plan</h3><div class="cy-plan">' + P.map(function (l, i) {
      return '<div class="cy-pc"><p class="eyebrow">' + when[i] + '</p><ul>' + (l.length ? l.map(function (t) { return '<li>' + esc(t) + '</li>'; }).join('') : '<li>Keep what you have in place; review it.</li>') + '</ul></div>';
    }).join('') + '</div>';
    $('#cy-ins').innerHTML = '<h3 class="h-md" style="font-size:22px">Controls cyber insurers commonly ask about</h3><ul class="cy-ins">' + INS.map(function (x) {
      var v = ans[x[0]], o = v && opt(x[0], v), na = o && o[2] === null, ok = o && o[2] !== null && o[2] >= x[1];
      return '<li class="' + (na ? 'na' : ok ? 'y' : 'n') + '"><span aria-hidden="true">' + (na ? '–' : ok ? '✓' : '✗') + '</span> ' + esc(x[2]) + '<span class="visually-hidden">' + (na ? ': not applicable' : ok ? ': in place' : ': not in place') + '</span></li>';
    }).join('') + '</ul><p class="cy-small">Applications differ by insurer. Ask your broker for the exact requirements of your policy.</p>';
    var D = duties();
    $('#cy-duty').innerHTML = D.length ? '<h3 class="h-md" style="font-size:22px">Obligations to check</h3><ul class="cy-duty">' + D.map(function (t) { return '<li>' + esc(t) + '</li>'; }).join('') + '</ul><p class="cy-small">General information, not legal advice.</p>' : '';
    REP = report();
    result.focus({ preventScroll: true });
    $('#assess').scrollIntoView({ behavior: 'smooth' });
  }

  /* ---------- report text and PDF (same report service as the Digital Assessment) ---------- */
  function lab(k) { var v = ans[k]; if (!v) return ''; if (Q[k].multi) return v.map(function (x) { return opt(k, x)[1]; }).join('; '); var o = opt(k, v); return o ? o[1] : v; }
  function report() {
    var R = RES, secs = [];
    secs.push(['1. About your business', ['Location: ' + lab('prov'), 'Industry: ' + lab('ind'), 'Employees: ' + lab('emp'), 'IT looked after by: ' + lab('it'), 'Email and office system: ' + lab('suite'),
      'Sensitive information: ' + lab('data'), 'Networked production equipment: ' + lab('ot'), 'Customers ask about security: ' + lab('cust')].join('\n')]);
    secs.push(['2. Your score', 'Overall readiness: ' + R.overall + ' out of 100 (' + R.level.n + ')\n' + R.level.d + '\n\n' + AREAS.filter(function (A) { return R.areas[A.k].score !== null; }).map(function (A) {
      return '- ' + A.n + ': ' + R.areas[A.k].score + '% (' + (A.k === 'gov' ? 'Organizational controls' : 'baseline control' + (A.ctl.indexOf(',') >= 0 ? 's ' : ' ') + A.ctl) + ')'; }).join('\n') + (R.unknown.length ? '\n\nYou answered "Not sure" to ' + R.unknown.length + (R.unknown.length === 1 ? ' question; it scores' : ' questions; they score') + ' zero until you find out.' : '')]);
    secs.push(['5. Your top priorities', R.acts.slice(0, 6).map(function (x, i) {
      var a = x.q.act; return (i + 1) + '. ' + (x.unsure ? 'Find out, then: ' : '') + a.t + ' (' + area(x.q.a).n + '; effort ' + a.e.toLowerCase() + ', cost ' + a.c + ')\n   Why: ' + a.y + '\n   How: ' + a.h + '\n   ' + SITE + a.l[0];
    }).join('\n\n') || 'No gaps found in your answers.']);
    var S = R.std;
    secs.push(['3. Government of Canada baseline controls', S.bcMet + ' of ' + S.bc.filter(function (c) { return c.st !== 'na'; }).length + ' that apply in place (Canadian Centre for Cyber Security, Baseline Cyber Security Controls for Small and Medium Organizations V1.2: organizational controls plus the 13 baseline controls).\n' +
      S.bc.map(function (c) { return '- ' + c.n + ': ' + STL[c.st]; }).join('\n') + '\nEach control shows whether your answers meet its key requirements; not every sub-requirement is tested.']);
    secs.push(['4. CPCSC Level 1 and CAN/DGSI 104 readiness', S.cpMet + ' of ' + S.cp.filter(function (c) { return c.st !== 'na'; }).length + ' controls that apply look fully in place (Canadian Program for Cyber Security Certification, Level 1, from ITSP.10.171). Readiness check only, not the official self-assessment.\n' +
      S.cp.map(function (c) { return '- ' + c.id + ' ' + c.n + ': ' + STL[c.st]; }).join('\n') +
      '\n\nCAN/DGSI 104 additions (indicative, not a gap assessment against the standard): ' + S.dgMet + ' of ' + S.dg.filter(function (c) { return c.st !== 'na'; }).length + ' look in place.\n' + S.dg.map(function (c) { return '- ' + c.n + ': ' + STL[c.st]; }).join('\n')]);
    var n = 6;
    if (R.acts.length > 6) secs.push([(n++) + '. Also on your list', R.acts.slice(6).map(function (x) { return '- ' + x.q.act.t; }).join('\n')]);
    if (R.unknown.length) secs.push([(n++) + '. Things to find out', R.unknown.map(function (k) { return '- ' + (k === 'ot' ? 'Is any production equipment (PLCs, SCADA, robots) connected to a network?' : Q[k].q); }).join('\n') + '\nAsk your IT provider, then take the assessment again.']);
    var P = plan(R), when = ['Weeks 1 to 2', 'Weeks 3 to 6', 'Months 2 to 3'];
    secs.push([(n++) + '. Your 90-day plan', P.map(function (l, i) { return when[i] + ':\n' + l.map(function (t) { return '- ' + t; }).join('\n'); }).join('\n\n')]);
    secs.push([(n++) + '. Controls cyber insurers commonly ask about', INS.map(function (x) { var v = ans[x[0]], o = v && opt(x[0], v), na = o && o[2] === null, ok = o && o[2] !== null && o[2] >= x[1]; return '- ' + (na ? 'Not applicable: ' : ok ? 'In place: ' : 'Not in place: ') + x[2]; }).join('\n') + '\nApplications differ by insurer; ask your broker for the requirements of your policy.']);
    var D = duties(); if (D.length) secs.push([(n++) + '. Obligations to check', D.map(function (t) { return '- ' + t; }).join('\n') + '\nGeneral information, not legal advice.']);
    secs.push([(n++) + '. Further reading', ['- Part 1: Why attackers target small businesses, and what one bad week costs ' + SITE + P1, '- Part 2: The baseline controls that stop most attacks ' + SITE + P2,
      '- Part 3: Backups that survive ransomware ' + SITE + P3, '- Part 8: CyberSecure Canada, CPCSC and customer questionnaires ' + SITE + 'post/cybersecure-canada-and-cpcsc-certification-for-small-businesses', '- Free course: Cybersecurity and Ransomware Basics for SMEs ' + SITE + COURSE, '- Canadian Centre for Cyber Security, baseline controls https://cyber.gc.ca/en/guidance/baseline-cyber-security-controls-small-and-medium-organizations'].join('\n')]);
    secs.push([(n++) + '. Important', 'This is a self-assessment based on your answers, built on the Canadian Centre for Cyber Security’s baseline controls for small and medium organizations and mapped to the 13 CPCSC Level 1 controls. It is not a CyberSecure Canada audit, not the official CPCSC self-assessment, not a certification and not legal advice, and it cannot find technical weaknesses you are not aware of. Chmltech is not affiliated with the Government of Canada.']);
    secs.sort(function (a, b) { return parseInt(a[0], 10) - parseInt(b[0], 10); });
    return { secs: secs };
  }
  function loadJsPDF() {
    if (window.jspdf) return Promise.resolve(window.jspdf);
    return new Promise(function (ok, no) { var sc = document.createElement('script'); sc.src = 'assets/js/vendor/jspdf.umd.min.js'; sc.onload = function () { window.jspdf ? ok(window.jspdf) : no(); }; sc.onerror = no; document.head.appendChild(sc); });
  }
  function logoData() {
    var im = document.querySelector('.brand img'); if (!im || !im.naturalWidth) return null;
    try { var c = document.createElement('canvas'); c.width = im.naturalWidth; c.height = im.naturalHeight; c.getContext('2d').drawImage(im, 0, 0); return { d: c.toDataURL('image/png'), r: im.naturalWidth / im.naturalHeight }; } catch (e) { return null; }
  }
  function pdfTxt(x) { return String(x).replace(/→/g, 'to').replace(/✓/g, '').replace(/✗/g, '').replace(/[^\x00-\xff–—‘’“”•…€™]/g, ''); }
  function makePdf() {
    if (!REP) return Promise.reject();
    return loadJsPDF().then(function (J) {
      var doc = new J.jsPDF({ unit: 'mm', format: 'a4' }), W = 210, M = 18, CW = W - 2 * M, y = 0, logo = logoData();
      var NAVY = [11, 42, 90], MUT = [90, 100, 117], LINE = [214, 220, 230], TINT = [232, 238, 247];
      var LC = { good: [77, 127, 18], ok: [11, 111, 164], warn: [194, 119, 18], bad: [180, 62, 62] };
      var who = ($('#cy-name') || {}).value || '', co = ($('#cy-co') || {}).value || '';
      var date = new Date().toLocaleDateString('en-CA', { year: 'numeric', month: 'long', day: 'numeric' });
      function col(c) { doc.setTextColor(c[0], c[1], c[2]); }
      function head() {
        if (logo) doc.addImage(logo.d, 'PNG', M, 9, 12 * logo.r, 12, 'chmllogo', 'FAST');
        doc.setFont('helvetica', 'normal'); doc.setFontSize(8.5); col(MUT);
        doc.text('Cyber Readiness Assessment  |  Report', W - M, 15, { align: 'right' }); doc.text(date, W - M, 19, { align: 'right' });
        doc.setDrawColor(NAVY[0], NAVY[1], NAVY[2]); doc.setLineWidth(0.6); doc.line(M, 24, W - M, 24); y = 32;
      }
      function room(h) { if (y + h > 274) { doc.addPage(); head(); } }
      function para(txt, o) {
        o = o || {}; var size = o.size || 9.6, lh = size * 0.47, x = M + (o.ind || 0), w = CW - (o.ind || 0);
        doc.setFontSize(size); doc.setFont('helvetica', o.bold ? 'bold' : 'normal');
        var lines = doc.splitTextToSize(txt, w - (o.hang || 0));
        room(lh * lines.length + 1); doc.setFontSize(size); doc.setFont('helvetica', o.bold ? 'bold' : 'normal');
        lines.forEach(function (ln, i) { col(o.color || [40, 48, 62]); doc.text(ln, x + (i && o.hang ? o.hang : 0), y); y += lh; });
      }
      head();
      doc.setFillColor(NAVY[0], NAVY[1], NAVY[2]); doc.rect(M, y - 4, CW, 30, 'F');
      doc.setFont('helvetica', 'bold'); doc.setFontSize(21); doc.setTextColor(255, 255, 255); doc.text('Your Cyber Readiness Report', M + 7, y + 7);
      doc.setFont('helvetica', 'normal'); doc.setFontSize(10.5);
      var pf = doc.splitTextToSize(pdfTxt('Prepared for ' + ([who, co].filter(Boolean).join(', ') || 'your business') + '  |  ' + lab('ind')), CW - 14); doc.text(pf[0] + (pf.length > 1 ? '...' : ''), M + 7, y + 15);
      doc.text(pdfTxt('Based on the Canadian Centre for Cyber Security baseline controls  |  ' + date), M + 7, y + 21);
      y += 34;
      function drawScore() {
      var R = RES, c = LC[R.level.c];
      doc.setFont('helvetica', 'bold'); doc.setFontSize(30); doc.setTextColor(c[0], c[1], c[2]); doc.text(String(R.overall), M, y + 8);
      doc.setFontSize(12); doc.text(R.level.n, M + 22, y + 3); doc.setFont('helvetica', 'normal'); doc.setFontSize(9); col(MUT); doc.text('out of 100, overall readiness', M + 22, y + 8.5);
      y += 15;
      AREAS.forEach(function (A) {
        var s = R.areas[A.k].score; if (s === null) return; var cc = LC[cls(s)];
        doc.setFontSize(9.4); col([40, 48, 62]); doc.text(A.n, M, y + 3);
        doc.setFillColor(236, 233, 225); doc.rect(M + 58, y, 100, 4, 'F'); doc.setFillColor(cc[0], cc[1], cc[2]); doc.rect(M + 58, y, s, 4, 'F');
        doc.setFont('helvetica', 'bold'); doc.text(s + '%', M + 162, y + 3.4); doc.setFont('helvetica', 'normal'); y += 6.4;
      });
      y += 2;
      }
      REP.secs.forEach(function (sec, si) {
        room(si === 1 ? 70 : 28); y += 3; doc.setFont('helvetica', 'bold'); doc.setFontSize(13); col(NAVY); doc.text(pdfTxt(sec[0]), M, y);
        doc.setDrawColor(LINE[0], LINE[1], LINE[2]); doc.setLineWidth(0.3); doc.line(M, y + 2, W - M, y + 2); y += 8;
        if (si === 1) { drawScore(); if (RES.unknown.length) para('You answered "Not sure" to ' + RES.unknown.length + (RES.unknown.length === 1 ? ' question; it scores' : ' questions; they score') + ' zero until you find out.', { color: MUT, size: 9 }); y += 2; return; }
        String(sec[1]).split('\n').forEach(function (ln) {
          if (!ln.trim()) { y += 2.5; return; }
          var t = pdfTxt(ln), u = /^\s*(https?:\/\/\S+)\s*$/.exec(ln);
          if (u) { room(6); doc.setFontSize(9.6); doc.setFont('helvetica', 'bold'); doc.setTextColor(11, 111, 164); doc.textWithLink('Read more', M + 5, y, { url: u[1] }); y += 4.5; return; }
          if (/^\d+\. /.test(t) && !/^\s/.test(ln)) { room(30); y += 1; para(t, { bold: true, color: NAVY, size: 10, hang: 4 }); return; }
          if (/^(Weeks|Months) /.test(t)) { room(14); para(t, { bold: true, color: NAVY, size: 10 }); return; }
          if (/^- /.test(t)) { var uu = /(https?:\/\/\S+)$/.exec(t); para('•  ' + (uu ? t.slice(2, uu.index).replace(/\s+$/, '') : t.slice(2)), { ind: 2, hang: 4 }); if (uu) { room(6); doc.setFontSize(9); doc.setFont('helvetica', 'bold'); doc.setTextColor(11, 111, 164); doc.textWithLink(uu[1].replace('https://', ''), M + 6, y, { url: uu[1] }); y += 4.5; } return; }
          para(t.trim(), { ind: /^\s{3}/.test(ln) ? 5 : 0 });
        });
        y += 2;
      });
      room(30); y += 4;
      doc.setFillColor(TINT[0], TINT[1], TINT[2]); doc.rect(M, y, CW, 20, 'F');
      doc.setFont('helvetica', 'bold'); doc.setFontSize(11); col(NAVY); doc.text('Turn the priorities into a plan', M + 6, y + 8);
      doc.setFont('helvetica', 'normal'); doc.setFontSize(9.5); doc.text('Free 30-minute cyber readiness review:  www.chmltech.com/book   |   info@chmltech.com', M + 6, y + 14.5);
      doc.link(M, y, CW, 20, { url: SITE + 'book' });
      var np = doc.getNumberOfPages();
      for (var i = 1; i <= np; i++) {
        doc.setPage(i); doc.setDrawColor(LINE[0], LINE[1], LINE[2]); doc.setLineWidth(0.3); doc.line(M, 283, W - M, 283);
        doc.setFont('helvetica', 'normal'); doc.setFontSize(8); col(MUT);
        doc.text('Chmltech Ltd.  |  Vancouver, BC  |  www.chmltech.com', M, 288); doc.text('Page ' + i + ' of ' + np, W - M, 288, { align: 'right' });
      }
      doc.setProperties({ title: 'Your Cyber Readiness Report — Chmltech', author: 'Chmltech Ltd.', subject: 'Cyber Readiness Assessment report' });
      var slug = (co || 'Report').normalize('NFD').replace(/[̀-ͯ]/g, '').replace(/[^A-Za-z0-9]+/g, '_').replace(/^_|_$/g, '').slice(0, 40) || 'Report';
      return { doc: doc, file: 'Chmltech_Cyber_Readiness_' + slug + '.pdf' };
    });
  }
  window.ChmlReportText = function () { return REP ? REP.secs.map(function (x) { return x[0] + '\n' + x[1]; }).join('\n\n') : ''; };
  window.ChmlReportIndustry = function () { return lab('ind'); };
  window.ChmlReportPdf = function () { return makePdf().then(function (o) { return { blob: o.doc.output('blob'), file: o.file }; }); };
  if (/[?&]cytest=1/.test(location.search)) window.ChmlCyberTest = { Q: Q, AREAS: AREAS, setAnswers: function (a) { ans = a; }, finish: finish, res: function () { return RES; }, report: function () { return REP; }, pdf: makePdf };
})();

/**
 * chmltech-report — Cloudflare Worker (V37)
 * Receives Digital Assessment, Funding Match, Cyber Readiness, AI Leadership Readiness, Business Strategy Toolkit and Digital & AI Adoption Toolkit reports (PDF + text; report_kind=funding for Funding Match,
 * report_kind=aileader for the AI Leadership Readiness Scorecard, added in V30; report_kind=cyber for the Cyber Readiness Assessment, added in V28; V28 also checks the Turnstile hostname; V29 fails closed on a missing hostname, rate-limits by IP and email when an RL binding exists, and rejects PDFs with active content)
 * from www.chmltech.com and emails them via Resend:
 *   1) to the visitor (PDF attached), reply-to info@chmltech.com
 *   2) a copy to Chmltech (full text report + PDF), reply-to the visitor
 *
 * Secrets (Cloudflare → Worker → Settings → Variables and Secrets):
 *   RESEND_API_KEY    Resend API key with "Sending access" for mail.chmltech.com
 *   TURNSTILE_SECRET  Turnstile widget secret key
 * Optional plain variables: FROM, OWNER, ALLOWED_ORIGINS (comma-separated)
 *
 * V31 (Dec 2026): course certificates (report_kind=certificate) and certificate verification.
 *   POST report_kind=certificate: name, email, newsletter (yes/no), course_path, course_id, completed (YYYY-MM-DD),
 *     cert_id, report_pdf, Turnstile token. The worker reads the course title from the live course page on
 *     SITE (so nobody can invent a course), recomputes the certificate number the course page shows, emails
 *     the PDF to the learner and a copy to OWNER (unless CERT_OWNER_COPY = off), and stores the record.
 *   GET ?verify=CHM-...: looks the number up and returns name, course and date (never the email).
 *   Optional KV binding CERTS (Workers KV namespace) holds the certificate records. Without it, emails still
 *   go out and verification answers "unavailable".
 *   Optional plain variables: SITE (default https://www.chmltech.com), CERT_OWNER_COPY (on/off).
 *
 * V32 (Dec 2026): exam certificates of achievement. POST report_kind=certificate with cert_type=exam: name, email,
 *   newsletter, exam_path (/exams/<category>/<file>), exam_id, completed, correct, total, cert_id, report_pdf,
 *   Turnstile token. The worker reads the exam id and title from the live exam page (<script id="exam-cert-data">,
 *   added by content/gen/exam_cert.py), requires 70% or more, recomputes the certificate number and stores the
 *   score with the record. Verification shows the score for exam certificates.
 *
 * V33 (Dec 2026): Business Strategy Toolkit reports (report_kind=strategy). Same fields, checks and two emails as the
 *   other reports (visitor gets the PDF; OWNER gets the PDF and the full text). No new secrets or bindings.
 * V34 (Dec 2026): Digital & AI Adoption Toolkit reports (report_kind=aiadopt), same pattern as V33. No new secrets or bindings.
 * V35 (Dec 2026): Operations Excellence Toolkit reports (report_kind=opsex), same pattern as V33. No new secrets or bindings.
 * V36 (Dec 2026): Financial Health & Cash Toolkit reports (report_kind=cash), same pattern as V33. No new secrets or bindings.
 * V37 (Dec 2026): Investment Business Case (invest), Corporate Strategy & Growth (growth), Strategic Planning & Execution
 *   (execplan) and Market & Customer (market) toolkit reports, same pattern as V33. No new secrets or bindings.
 */
const DEFAULTS = {
  FROM: 'Chmltech <reports@mail.chmltech.com>',
  OWNER: 'info@chmltech.com',
  ALLOWED_ORIGINS: 'https://www.chmltech.com,https://chmltech.com',
  SITE: 'https://www.chmltech.com',
  CERT_OWNER_COPY: 'on',
};
const CERT_ID_RE = /^CHM-[A-Z0-9]{1,5}-\d{2}-[A-Z0-9]{6}$/;
const CERT_OPTIN_TEXT = 'Also send me occasional Chmltech insights and new free courses (optional). I can unsubscribe at any time.';
const MAX_PDF = 2 * 1024 * 1024;     // 2 MB
const MAX_TEXT = 40000;              // characters of report text
const EMAIL_RE = /^[^\s@<>"]{1,64}@[^\s@<>"]{1,190}\.[A-Za-z]{2,24}$/;

function cfg(env, k) { return (env && env[k]) || DEFAULTS[k]; }
function esc(s) { return String(s).replace(/[&<>"']/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c])); }
function clean(s, n) { return String(s || '').replace(/[\r\n\t]+/g, ' ').trim().slice(0, n); }

function cors(origin, env) {
  const ok = cfg(env, 'ALLOWED_ORIGINS').split(',').map(s => s.trim()).includes(origin);
  return ok ? { 'Access-Control-Allow-Origin': origin, 'Access-Control-Allow-Methods': 'GET, POST, OPTIONS', 'Access-Control-Allow-Headers': 'Content-Type', 'Vary': 'Origin' } : null;
}
function json(body, status, headers) {
  return new Response(JSON.stringify(body), { status, headers: Object.assign({ 'Content-Type': 'application/json' }, headers || {}) });
}
function toBase64(buf) {
  const bytes = new Uint8Array(buf); let bin = '';
  for (let i = 0; i < bytes.length; i += 0x8000) bin += String.fromCharCode.apply(null, bytes.subarray(i, i + 0x8000));
  return btoa(bin);
}
async function sendEmail(env, payload) {
  const r = await fetch('https://api.resend.com/emails', {
    method: 'POST',
    headers: { 'Authorization': 'Bearer ' + env.RESEND_API_KEY, 'Content-Type': 'application/json' },
    body: JSON.stringify(payload),
  });
  if (!r.ok) throw new Error('resend ' + r.status + ' ' + (await r.text()).slice(0, 300));
  return r.json();
}

// ---------- PDF check (shared by reports and certificates) ----------
async function readPdf(pdf) {
  if (!pdf || typeof pdf === 'string' || pdf.size > MAX_PDF || pdf.size < 1000) return null;
  const buf = await pdf.arrayBuffer();
  if (new TextDecoder().decode(buf.slice(0, 5)) !== '%PDF-') return null;
  // V29: our jsPDF files never contain scripts, launch actions or embedded files (jsPDF does add a harmless /OpenAction zoom)
  const body = new TextDecoder('latin1').decode(new Uint8Array(buf));
  if (/\/(JavaScript|JS|Launch|EmbeddedFile|AA)\b/.test(body)) return null;
  return buf;
}

// ---------- V31: certificates ----------
function unesc(s) {
  return String(s).replace(/&(amp|lt|gt|quot|#39|#x27|nbsp);/g, (m, k) => ({ amp: '&', lt: '<', gt: '>', quot: '"', '#39': "'", '#x27': "'", nbsp: ' ' }[k]));
}
// Same rules as assets/js/course.js (initCert): course code = initials of the main words of the title before any colon.
function courseCode(title) {
  const t = String(title).split(':')[0].replace(/\([^)]*\)/g, ' ');
  return t.split(/[\s-]+/).filter(w => w && !/^(for|and|the|of|via|your|a|an|to|in|&)$/i.test(w))
    .map(w => w.charAt(0)).join('').toUpperCase().slice(0, 5) || 'CRS';
}
// Certificate number: CHM-<course code>-<yy>-<6-character FNV-1a check code of course id | name | date>.
function certNumber(courseId, title, name, ymd) {
  const s = courseId + '|' + name.toLowerCase().replace(/\s+/g, ' ') + '|' + ymd;
  let h = 2166136261;
  for (let i = 0; i < s.length; i++) { h ^= s.charCodeAt(i); h = Math.imul(h, 16777619) >>> 0; }
  return 'CHM-' + courseCode(title) + '-' + ymd.slice(2, 4) + '-' + ('000000' + h.toString(36).toUpperCase()).slice(-6);
}
// Reads the course id and certificate title from the live course page, so only real courses get certificates.
async function courseInfo(env, path) {
  const m = /^\/challenge-page\/([a-z0-9-]{3,90})(?:\.html)?$/.exec(path || '');
  if (!m) return null;
  const url = cfg(env, 'SITE') + '/challenge-page/' + m[1];
  const r = await fetch(url, { cf: { cacheTtl: 3600, cacheEverything: true } }).catch(() => null);
  if (!r || !r.ok) return null;
  const html = await r.text();
  const dm = /<script type="application\/json" id="course-data">([\s\S]*?)<\/script>/.exec(html);
  const tm = /<p class="cert-course">([^<]{3,300})<\/p>/.exec(html);
  if (!dm || !tm) return null;
  let data; try { data = JSON.parse(dm[1]); } catch (e) { return null; }
  if (!data || !data.id) return null;
  return { id: String(data.id), title: unesc(tm[1]).trim(), url };
}
function validDate(ymd) {
  if (!/^\d{4}-\d{2}-\d{2}$/.test(ymd)) return false;
  const t = Date.parse(ymd + 'T12:00:00Z');
  if (isNaN(t) || new Date(t).toISOString().slice(0, 10) !== ymd) return false;
  const now = Date.now();
  return t <= now + 2 * 86400000 && t >= now - 5 * 366 * 86400000;
}
function longDate(ymd) {
  return new Date(ymd + 'T12:00:00Z').toLocaleDateString('en-CA', { year: 'numeric', month: 'long', day: 'numeric', timeZone: 'UTC' });
}
function verifyUrl(env, id) { return cfg(env, 'SITE') + '/verify-certificate?id=' + encodeURIComponent(id); }
function linkedInUrl(env, rec) {
  const p = new URLSearchParams({ startTask: 'CERTIFICATION_NAME', name: rec.course, organizationName: 'Chmltech Ltd.',
    issueYear: rec.completed.slice(0, 4), issueMonth: String(Number(rec.completed.slice(5, 7))), certUrl: verifyUrl(env, rec.id), certId: rec.id });
  return 'https://www.linkedin.com/profile/add?' + p.toString();
}

// ---------- V32: exam certificates ----------
const EXAM_PASS = 0.7;
// Same rules as assets/js/exam-cert.js: initials of the title's main words (before any colon), numbers and "Exam"/"Quiz" left out.
function examCode(title) {
  const t = String(title).split(':')[0].replace(/\([^)]*\)/g, ' ');
  return t.split(/[\s\-\/&]+/).filter(w => w && !/^(for|and|the|of|via|your|a|an|to|in|on|exam|quiz|test|&)$/i.test(w) && !/^\d+q?$/i.test(w))
    .map(w => w.charAt(0)).join('').toUpperCase().replace(/[^A-Z0-9]/g, '').slice(0, 5) || 'EXM';
}
function examNumber(examId, title, name, ymd, correct, total) {
  const s = examId + '|' + name.toLowerCase().replace(/\s+/g, ' ') + '|' + ymd + '|' + correct + '/' + total;
  let h = 2166136261;
  for (let i = 0; i < s.length; i++) { h ^= s.charCodeAt(i); h = Math.imul(h, 16777619) >>> 0; }
  return 'CHM-' + examCode(title) + '-' + ymd.slice(2, 4) + '-' + ('000000' + h.toString(36).toUpperCase()).slice(-6);
}
// Reads the exam id and title from the live exam page, so only real exams get certificates.
async function examInfo(env, path) {
  const m = /^\/exams\/([a-z0-9-]{2,40})\/([A-Za-z0-9_.-]{3,140}?)(?:\.html)?$/.exec(path || '');
  if (!m) return null;
  const url = cfg(env, 'SITE') + '/exams/' + m[1] + '/' + m[2];
  const r = await fetch(url, { cf: { cacheTtl: 3600, cacheEverything: true } }).catch(() => null);
  if (!r || !r.ok) return null;
  const html = await r.text();
  const dm = /<script type="application\/json" id="exam-cert-data">([\s\S]*?)<\/script>/.exec(html);
  if (!dm) return null;
  let data; try { data = JSON.parse(dm[1]); } catch (e) { return null; }
  if (!data || data.id !== m[1] + '/' + m[2] || !data.title) return null;
  return { id: String(data.id), title: String(data.title).slice(0, 200), url };
}

async function verifyCert(request, env, ch) {
  const id = String(new URL(request.url).searchParams.get('verify') || '').trim().toUpperCase();
  if (!CERT_ID_RE.test(id)) return json({ ok: true, found: false }, 200, ch);
  if (!env.CERTS) return json({ ok: false, error: 'unavailable' }, 503, ch);
  const raw = await env.CERTS.get(id);
  if (!raw) return json({ ok: true, found: false }, 200, ch);
  let rec; try { rec = JSON.parse(raw); } catch (e) { return json({ ok: true, found: false }, 200, ch); }
  return json({ ok: true, found: true, id: rec.id, kind: rec.kind || 'course', name: rec.name, course: rec.course, course_url: rec.course_url, completed: rec.completed, issued: rec.issued,
    score: rec.kind === 'exam' ? { correct: rec.correct, total: rec.total, pct: rec.pct } : undefined }, 200,
    Object.assign({ 'Cache-Control': 'no-store' }, ch));
}

async function handleCert(request, env, ch, fd) {
  const name = clean(fd.get('name'), 80), email = clean(fd.get('email'), 254);
  const optin = fd.get('newsletter') === 'yes';
  const ymd = clean(fd.get('completed'), 10), sentId = clean(fd.get('cert_id'), 30).toUpperCase();
  if (name.length < 2 || !EMAIL_RE.test(email) || !validDate(ymd) || !CERT_ID_RE.test(sentId)) return json({ ok: false, error: 'invalid fields' }, 400, ch);

  const isExam = clean(fd.get('cert_type'), 10) === 'exam';
  let course, id, extra = {};
  if (isExam) {
    // V32: exam certificate of achievement
    course = await examInfo(env, clean(fd.get('exam_path'), 200));
    if (!course || course.id !== clean(fd.get('exam_id'), 200)) return json({ ok: false, error: 'exam' }, 400, ch);
    const correct = parseInt(clean(fd.get('correct'), 6), 10), total = parseInt(clean(fd.get('total'), 6), 10);
    if (!(total >= 5 && total <= 500 && correct >= 0 && correct <= total)) return json({ ok: false, error: 'invalid fields' }, 400, ch);
    if (correct / total < EXAM_PASS) return json({ ok: false, error: 'score' }, 400, ch);
    id = examNumber(course.id, course.title, name, ymd, correct, total);
    extra = { kind: 'exam', correct, total, pct: Math.round(100 * correct / total) };
  } else {
    course = await courseInfo(env, clean(fd.get('course_path'), 120));
    if (!course || course.id !== clean(fd.get('course_id'), 120)) return json({ ok: false, error: 'course' }, 400, ch);
    id = certNumber(course.id, course.title, name, ymd);
    extra = { kind: 'course' };
  }
  if (id !== sentId) return json({ ok: false, error: 'cert id' }, 400, ch);
  const what = isExam ? 'exam' : 'course', doc = isExam ? 'certificate of achievement' : 'certificate of completion';

  const buf = await readPdf(fd.get('report_pdf'));
  if (!buf) return json({ ok: false, error: 'pdf' }, 400, ch);
  if (env.RL && typeof env.RL.limit === 'function') {
    const ip = request.headers.get('CF-Connecting-IP') || 'unknown';
    const { success } = await env.RL.limit({ key: ip + '|' + email.toLowerCase() });
    if (!success) return json({ ok: false, error: 'rate' }, 429, ch);
  }

  const issued = new Date().toISOString();
  const rec = Object.assign({ id, name, course: course.title, course_url: course.url, completed: ymd, issued }, extra);
  const fileName = 'Chmltech_Certificate_' + id + '.pdf';
  const attachment = [{ filename: fileName, content: toBase64(buf) }];
  const vUrl = verifyUrl(env, id), liUrl = linkedInUrl(env, rec);
  const first = name.split(' ')[0];
  const a = 'color:#0B2A5A;font-weight:bold';

  const learnerHtml =
    '<div style="font-family:Arial,Helvetica,sans-serif;font-size:15px;line-height:1.55;color:#1d2433;max-width:560px">' +
    '<p>Hi ' + esc(first) + ',</p>' +
    '<p>Congratulations on ' + (isExam ? 'passing' : 'completing') + ' <b>' + esc(course.title) + '</b>' + (isExam ? ' with a score of ' + extra.pct + '%' : '') + '. Your ' + doc + ' is attached as a PDF.</p>' +
    '<table style="border-collapse:collapse;font-size:14px;margin:6px 0 14px"><tr><td style="padding:3px 14px 3px 0;color:#5a6475">Certificate no.</td><td><b>' + esc(id) + '</b></td></tr>' +
    '<tr><td style="padding:3px 14px 3px 0;color:#5a6475">' + (isExam ? 'Date passed' : 'Date completed') + '</td><td>' + esc(longDate(ymd)) + '</td></tr>' +
    (isExam ? '<tr><td style="padding:3px 14px 3px 0;color:#5a6475">Score</td><td>' + extra.pct + '% (' + extra.correct + ' of ' + extra.total + ')</td></tr>' : '') + '</table>' +
    '<p>Anyone can confirm it at <a href="' + esc(vUrl) + '" style="' + a + '">chmltech.com/verify-certificate</a>. ' +
    'You can also <a href="' + esc(liUrl) + '" style="' + a + '">add it to your LinkedIn profile</a> under Licences &amp; certifications.</p>' +
    '<p>Keep learning with the ' + (isExam ? '<a href="' + esc(cfg(env, 'SITE')) + '/training" style="' + a + '">free practice exams</a> and ' : 'other ') + '<a href="' + esc(cfg(env, 'SITE')) + '/courses" style="' + a + '">free Chmltech courses</a>, or ' +
    '<a href="' + esc(cfg(env, 'SITE')) + '/book" style="' + a + '">book a free 30-minute call</a> to talk about putting the course into practice in your business.</p>' +
    '<p>Regards,<br>Quak Foo Lee<br>Chmltech Ltd. | Vancouver, BC<br><a href="' + esc(cfg(env, 'SITE')) + '" style="color:#0B2A5A">www.chmltech.com</a></p>' +
    '<p style="font-size:12px;color:#5a6475">You received this email because you requested your certificate on chmltech.com. ' +
    (optin ? 'You also asked for occasional Chmltech insights and new free courses; reply "unsubscribe" at any time to stop them.' : 'We will not send you marketing emails unless you ask for them.') + '</p></div>';

  try {
    await sendEmail(env, { from: cfg(env, 'FROM'), to: [email], reply_to: cfg(env, 'OWNER'),
      subject: 'Your Chmltech certificate: ' + course.title, html: learnerHtml, attachments: attachment });
  } catch (e) {
    console.log('certificate send failed', String(e));
    return json({ ok: false, error: 'send' }, 502, ch);
  }

  if (env.CERTS) {
    try { await env.CERTS.put(id, JSON.stringify(rec)); } catch (e) { console.log('cert store failed', String(e)); }
  }

  if (String(cfg(env, 'CERT_OWNER_COPY')).toLowerCase() !== 'off') {
    const ownerHtml =
      '<div style="font-family:Arial,Helvetica,sans-serif;font-size:14px;color:#1d2433">' +
      '<p><b>New ' + what + ' certificate</b> (PDF attached, also sent to the learner)</p>' +
      '<p>Name: ' + esc(name) + '<br>Email: ' + esc(email) + '<br>' + (isExam ? 'Exam' : 'Course') + ': ' + esc(course.title) +
      (isExam ? '<br>Score: ' + extra.pct + '% (' + extra.correct + ' of ' + extra.total + ')' : '') +
      '<br>Certificate no.: ' + esc(id) + '<br>' + (isExam ? 'Date passed' : 'Date completed') + ': ' + esc(ymd) + '<br>Issued: ' + esc(issued) + ' (UTC)</p>' +
      '<p><b>Newsletter opt-in: ' + (optin ? 'YES' : 'no') + '</b>' +
      (optin ? '<br>Consent wording shown: "' + esc(CERT_OPTIN_TEXT) + '"<br>Given on ' + esc(course.url) + ' at ' + esc(issued) + ' (UTC)' : '') + '</p>' +
      '<p><a href="' + esc(vUrl) + '">Verification page</a>' + (env.CERTS ? '' : ' (not stored: add the CERTS KV binding to enable verification)') + '</p></div>';
    try {
      await sendEmail(env, { from: cfg(env, 'FROM'), to: [cfg(env, 'OWNER')], reply_to: email,
        subject: (isExam ? 'Exam certificate issued — ' : 'Certificate issued — ') + name + ' — ' + course.title + (optin ? ' [opt-in]' : ''), html: ownerHtml, attachments: attachment });
    } catch (e) { console.log('owner copy failed', String(e)); }
  }

  return json({ ok: true, id, verify_url: vUrl, linkedin_url: liUrl, stored: !!env.CERTS }, 200, ch);
}

export default {
  async fetch(request, env) {
    const origin = request.headers.get('Origin') || '';
    const ch = cors(origin, env);
    if (request.method === 'OPTIONS') return ch ? new Response(null, { status: 204, headers: ch }) : new Response(null, { status: 403 });
    if (request.method === 'GET' && new URL(request.url).searchParams.has('verify')) {
      if (!ch) return json({ ok: false, error: 'origin' }, 403);
      return verifyCert(request, env, ch);
    }
    if (request.method !== 'POST') return json({ ok: false, error: 'method' }, 405, ch);
    if (!ch) return json({ ok: false, error: 'origin' }, 403);

    let fd;
    try { fd = await request.formData(); } catch (e) { return json({ ok: false, error: 'bad form' }, 400, ch); }

    // honeypot
    if (fd.get('botcheck')) return json({ ok: true }, 200, ch);

    // Turnstile
    const token = fd.get('cf-turnstile-response');
    if (!token) return json({ ok: false, error: 'verification missing' }, 400, ch);
    const tv = await fetch('https://challenges.cloudflare.com/turnstile/v0/siteverify', {
      method: 'POST',
      body: new URLSearchParams({ secret: env.TURNSTILE_SECRET, response: String(token), remoteip: request.headers.get('CF-Connecting-IP') || '' }),
    }).then(r => r.json()).catch(() => ({ success: false }));
    if (!tv.success) return json({ ok: false, error: 'verification failed' }, 403, ch);
    // V28: the Turnstile token must have been issued on one of our own pages
    const hosts = cfg(env, 'ALLOWED_ORIGINS').split(',').map(o => o.trim().replace(/^https?:\/\//, ''));
    if (!tv.hostname || !hosts.includes(tv.hostname)) return json({ ok: false, error: 'verification failed' }, 403, ch);

    // V31: course certificates have their own fields and email
    if (clean(fd.get('report_kind'), 20) === 'certificate') return handleCert(request, env, ch, fd);

    // fields
    const name = clean(fd.get('name'), 120), email = clean(fd.get('email'), 254), company = clean(fd.get('company'), 160);
    if (!name || !EMAIL_RE.test(email) || fd.get('consent') !== 'yes') return json({ ok: false, error: 'invalid fields' }, 400, ch);
    const text = String(fd.get('report_text') || '').slice(0, MAX_TEXT);
    const industry = clean(fd.get('industry'), 120);
    const rk = clean(fd.get('report_kind'), 20);
    const kind = rk === 'funding' || rk === 'cyber' || rk === 'aileader' || rk === 'strategy' || rk === 'aiadopt' || rk === 'opsex' || rk === 'cash' || rk === 'invest' || rk === 'growth' || rk === 'execplan' || rk === 'market' ? rk : 'digital';
    const KINDS = {
      funding: { tool: 'Funding Match', doc: 'Funding Match', covers: 'best-fit grants, tax credits and loans for your project, a funding stack to explore, near misses to plan for and a readiness checklist', review: 'funding review', subj: 'Your Funding Match from Chmltech', owner: 'Funding match report', def: 'Chmltech_Funding_Match.pdf', note: 'Results are a starting point, not a decision on eligibility; confirm each program on its official page.' },
      cyber: { tool: 'Cyber Readiness Assessment', doc: 'Cyber Readiness Report', covers: 'your score by area, your top priorities with how to fix them, a 90-day plan, the controls insurers commonly ask about and the obligations to check', review: 'cyber readiness review', subj: 'Your Cyber Readiness Report from Chmltech', owner: 'Cyber readiness report', def: 'Chmltech_Cyber_Readiness.pdf', note: 'This is a self-assessment based on your answers, not an audit, a certification or legal advice.' },
      aileader: { tool: 'AI Leadership Readiness Scorecard', doc: 'AI Leadership Readiness Report', covers: 'your score in six areas of AI leadership, your top priorities with how to fix them, a 90-day plan and links to the AI Leadership series', review: 'AI leadership review', subj: 'Your AI Leadership Readiness Report from Chmltech', owner: 'AI leadership readiness report', def: 'Chmltech_AI_Leadership.pdf', note: 'This is a self-assessment based on your answers, not an audit, a certification or legal advice.' },
      strategy: { tool: 'Business Strategy Toolkit', doc: 'Strategy on a Page', covers: 'your three-year goal, your strategic priorities (up to three) with first 90-day actions and owners, where you stand (SWOT), the forces to watch, your market and competitive position, and all your strategy options', review: 'strategy review', subj: 'Your Strategy on a Page from Chmltech', owner: 'Business strategy toolkit report', def: 'Chmltech_Strategy_on_a_Page.pdf', note: 'This is a planning aid based on your answers, not financial, legal or tax advice.' },
      aiadopt: { tool: 'Digital &amp; AI Adoption Toolkit', doc: 'AI Pilot Plan', covers: 'your readiness check, your AI pilots (up to three) with approach, owner, measure and guardrails, a 90-day plan for each, and all the use cases you scored', review: 'AI adoption review', subj: 'Your AI Pilot Plan from Chmltech', owner: 'Digital and AI adoption toolkit report', def: 'Chmltech_AI_Pilot_Plan.pdf', note: 'This is a planning aid based on your answers; hours and dollar values are rough estimates. It is not legal, privacy or financial advice.' },
      opsex: { tool: 'Operations Excellence Toolkit', doc: 'Operations Improvement Plan', covers: 'your OEE results and the value of reaching your target, your waste walk hot spots, the root causes you found with 5-Why, your improvement actions with owners and dates, and a 90-day plan', review: 'operations review', subj: 'Your Operations Improvement Plan from Chmltech', owner: 'Operations excellence toolkit report', def: 'Chmltech_Operations_Improvement_Plan.pdf', note: 'This is a planning aid based on your answers; OEE values and dollar figures are estimates from the numbers you entered. It is not engineering, safety or financial advice.' },
      cash: { tool: 'Financial Health &amp; Cash Toolkit', doc: 'Cash Health Plan', covers: 'your key numbers, your cash conversion cycle and the cash your targets free, the eight-ratio health check, your 13-week cash low point, your actions and a 90-day plan', review: 'cash and financing review', subj: 'Your Cash Health Plan from Chmltech', owner: 'Financial health and cash toolkit report', def: 'Chmltech_Cash_Health_Plan.pdf', note: 'This is a planning aid based on the numbers you entered; the ratio bands are general rules of thumb, not industry benchmarks or lender covenants. It is not accounting, tax, legal or financial advice.' },
      invest: { tool: 'Investment Business Case Toolkit', doc: 'Investment Business Case', covers: 'your NPV, IRR, payback and ROI, your best, likely and worst cases and the assumptions that matter most, your break-even benefit, the effect of grants, tax credits and a loan, your risks and mitigations, your go/no-go recommendation and a 90-day plan', review: 'business case review', subj: 'Your Investment Business Case from Chmltech', owner: 'Investment business case toolkit report', def: 'Chmltech_Investment_Business_Case.pdf', note: 'This is a planning aid based on the numbers you entered; tax is simplified (no capital cost allowance), and grant, tax credit and loan figures are your assumptions, not program or lender commitments. It is not accounting, tax, legal or financial advice.' },
      growth: { tool: 'Corporate Strategy &amp; Growth Toolkit', doc: 'Growth Plan', covers: 'your growth goal and the gap to fill, your product portfolio on a growth-share matrix, your growth options ranked on the Ansoff matrix, your export markets with Canada\'s trade agreements, a make, buy or partner recommendation, your first three moves with owners and dates, the KPIs to watch and a 90-day plan', review: 'growth strategy review', subj: 'Your Growth Plan from Chmltech', owner: 'Corporate strategy and growth toolkit report', def: 'Chmltech_Growth_Plan.pdf', note: 'This is a planning aid based on your own scores and estimates; the quadrant lines, risk weights and market defaults are rules of thumb, and trade agreement details change. It is not legal, tax, investment or financial advice.' },
      execplan: { tool: 'Strategic Planning &amp; Execution Toolkit', doc: 'Execution Plan', covers: 'your strategy priorities, your objectives and key results with their Balanced Scorecard perspective and quality check, your KPI tree and biggest lever, your 90-day initiatives and risks, your meeting rhythm, your quarterly review scores and a 90-day plan', review: 'execution planning review', subj: 'Your Execution Plan from Chmltech', owner: 'Strategic planning and execution toolkit report', def: 'Chmltech_Execution_Plan.pdf', note: 'This is a planning aid based on your answers; the quality, balance and scoring checks are rules of thumb, and the KPI tree holds all other drivers fixed, so its effects are estimates, not forecasts. It is not legal, financial or tax advice.' },
      market: { tool: 'Market &amp; Customer Toolkit', doc: 'Market Plan', covers: 'your focus customer segment and how your segments rank, your value proposition and the fit check, your pricing check and planned price move, the sales funnel stage to fix first with CAC and lifetime value, your actions with owners and dates, the KPIs to track and a 90-day plan', review: 'market and pricing review', subj: 'Your Market Plan from Chmltech', owner: 'Market and customer toolkit report', def: 'Chmltech_Market_Plan.pdf', note: 'This is a planning aid based on your ratings and the numbers you entered; segment scores are your own judgment, and the 3 : 1 LTV:CAC figure and pricing midpoint are rules of thumb, not industry benchmarks. It is not legal, tax or financial advice.' },
      digital: { tool: 'Digital Needs Assessment', doc: 'Digital Roadmap', covers: 'your technology priorities, a first project, software options with demo questions, a 90-day action plan, AI tools to try and funding', review: 'roadmap review', subj: 'Your Digital Roadmap from Chmltech', owner: 'Digital Assessment report', def: 'Chmltech_Digital_Roadmap.pdf', note: 'Scores are our analyst rating from vendor information; confirm them in a demo.' } };
    const K = KINDS[kind];

    // PDF
    const pdf = fd.get('report_pdf');
    const buf = await readPdf(pdf);
    if (!buf) return json({ ok: false, error: 'pdf' }, 400, ch);
    // V29: optional Cloudflare Rate Limiting binding "RL" (e.g. 3 requests per hour per IP and email)
    if (env.RL && typeof env.RL.limit === 'function') {
      const ip = request.headers.get('CF-Connecting-IP') || 'unknown';
      const { success } = await env.RL.limit({ key: ip + '|' + email.toLowerCase() });
      if (!success) return json({ ok: false, error: 'rate' }, 429, ch);
    }
    const fileName = clean(pdf.name, 80).replace(/[^A-Za-z0-9_.-]/g, '_') || K.def;
    const attachment = [{ filename: fileName.endsWith('.pdf') ? fileName : fileName + '.pdf', content: toBase64(buf) }];

    const first = name.split(' ')[0];
    const visitorHtml =
      '<div style="font-family:Arial,Helvetica,sans-serif;font-size:15px;line-height:1.55;color:#1d2433;max-width:560px">' +
      '<p>Hi ' + esc(first) + ',</p>' +
      '<p>Thank you for completing the Chmltech ' + K.tool + '. Your ' + K.doc + ' is attached as a PDF.</p>' +
      '<p>It covers ' + K.covers + '.</p>' +
      '<p>Want to talk it through? <a href="https://www.chmltech.com/book" style="color:#0B2A5A;font-weight:bold">Book a free 30-minute ' + K.review + '</a>, or simply reply to this email.</p>' +
      '<p>Regards,<br>Quak Foo Lee<br>Chmltech Ltd. | Vancouver, BC<br><a href="https://www.chmltech.com" style="color:#0B2A5A">www.chmltech.com</a></p>' +
      '<p style="font-size:12px;color:#5a6475">' + K.note + ' You received this email because you requested your report on chmltech.com.</p></div>';

    const ownerHtml =
      '<div style="font-family:Arial,Helvetica,sans-serif;font-size:14px;color:#1d2433">' +
      '<p><b>New ' + K.owner + '</b> (PDF attached, also sent to the visitor)</p>' +
      '<p>Name: ' + esc(name) + '<br>Email: ' + esc(email) + '<br>Company: ' + esc(company || '-') + '<br>Industry: ' + esc(industry || '-') + '</p>' +
      '<div style="white-space:pre-wrap;font-family:Arial,Helvetica,sans-serif;font-size:13.5px;line-height:1.5;background:#f5f7fa;padding:14px;border-radius:6px">' + esc(text) + '</div></div>';

    try {
      await sendEmail(env, {
        from: cfg(env, 'FROM'), to: [email], reply_to: cfg(env, 'OWNER'),
        subject: K.subj, html: visitorHtml, attachments: attachment,
      });
    } catch (e) {
      console.log('visitor send failed', String(e));
      return json({ ok: false, error: 'send' }, 502, ch);
    }
    try {
      await sendEmail(env, {
        from: cfg(env, 'FROM'), to: [cfg(env, 'OWNER')], reply_to: email,
        subject: K.owner + ' — ' + name + (company ? ' (' + company + ')' : ''), html: ownerHtml, attachments: attachment,
      });
    } catch (e) { console.log('owner copy failed', String(e)); }

    return json({ ok: true }, 200, ch);
  },
};

"""Builds verify-certificate.html (V5.126): the public page that checks a course certificate number
against the chmltech-report worker (GET ?verify=ID). The site shell (head, menu, footer) is taken from
privacy.html so it matches the rest of the site; run seo_pass.py afterwards.
Run from the site root: python3 content/gen/verify_cert_page.py"""
import re

shell = open('privacy.html', encoding='utf-8').read()
TITLE = 'Verify a Chmltech course certificate'
DESC = 'Check that a Chmltech course certificate of completion or practice-exam certificate of achievement is genuine: enter the certificate number to see the name, course or exam, score and date.'

head_end = shell.index('</head>')
head = shell[:head_end]
head = re.sub(r'<title>.*?</title>', f'<title>{TITLE} | Chmltech Ltd.</title>', head, flags=re.S)
head = re.sub(r'<meta name="description" content="[^"]*">', f'<meta name="description" content="{DESC}">', head)
# seo_pass.py writes canonical, Open Graph, Twitter and JSON-LD tags; drop privacy's copies.
head = re.sub(r'<link rel="canonical"[^>]*>\n?', '', head)
head = re.sub(r'<meta (property|name)="(og|twitter):[^"]*" content="[^"]*">\n?', '', head)
head = re.sub(r'<script type="application/ld\+json" data-seo="v1">.*?</script>\n?', '', head, flags=re.S)

main = '''<main id="main">
<section class="page-hero dark">
  <div class="container stack-lg">
    <p class="crumbs"><a href="./">Home</a> / <a href="courses">Courses</a> / Verify a certificate</p>
    <p class="eyebrow">Free courses</p>
    <h1 class="h-xl">Verify a Chmltech certificate</h1>
    <p class="lead">Check that a certificate for a free Chmltech course or practice exam is genuine.</p>
  </div>
</section>
<section class="section"><div class="container" style="max-width:820px">
  <form class="panel form vc-form" data-verify-form novalidate>
    <div class="field"><label for="vc-id">Certificate number</label>
      <input id="vc-id" name="id" autocomplete="off" spellcheck="false" placeholder="CHM-OEE-26-AB12CD" maxlength="30" required style="text-transform:uppercase"></div>
    <p class="hint" style="font-size:14px;margin:0">The number is printed at the bottom right of the certificate, for example CHM-OEE-26-AB12CD.</p>
    <div class="btn-row"><button class="btn" type="submit">Verify</button></div>
  </form>
  <div class="vc-result" data-verify-result aria-live="polite"></div>
  <article class="prose" style="margin-top:40px">
    <h2>What a Chmltech certificate shows</h2>
    <p>A Chmltech <strong>certificate of completion</strong> confirms that the person named finished every lesson of a free, self-paced Chmltech course and passed its final exam with a score of 70% or higher. A Chmltech <strong>certificate of achievement</strong> confirms that the person named scored 70% or higher on one of the free Chmltech practice exams, taken in timed Exam mode; the page shows the score.</p>
    <p>The exams are taken online and are not supervised, so these certificates record training completed and practice results. They are not professional licences, supervised examinations or accredited qualifications.</p>
    <p>This page shows the name, course and completion date recorded when the certificate was issued. It never shows the holder's email address. Certificates issued before December 2026 were not recorded and cannot be checked here; for those, write to <a href="mailto:info@chmltech.com">info@chmltech.com</a>.</p>
    <p><a href="courses">Browse the free Chmltech courses</a></p>
  </article>
</div></section>
</main>'''

body_start = shell.index('<body>')
pre_main = shell[body_start:shell.index('<main id="main">')]
post_main = shell[shell.index('</main>') + len('</main>'):]
post_main = post_main.replace('</body>', '<script src="assets/js/verify-cert.js" defer></script>\n</body>', 1)
out = head + '<link rel="stylesheet" href="assets/css/verify-cert.css">\n</head>\n' + pre_main + main + post_main
open('verify-certificate.html', 'w', encoding='utf-8').write(out)
print('wrote verify-certificate.html')

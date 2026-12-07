"""Exam certificates (V5.131): add the shared certificate script to practice exams.

Each exam page gets, just before </body>:
    <!--exam-cert--><script type="application/json" id="exam-cert-data">{"id": ..., "title": ...}</script>
    <script src="../../assets/js/exam-cert.js" defer></script><!--/exam-cert-->
id is the exam's path without .html (for example "ai-use-cases/AI_Use_Case_in_Finance_Accounting_Exam_100Q_V2"),
title its name in content/gen/exam_cats.json. The chmltech-report worker reads this block from the live
page to check the exam and its title before it issues a certificate, so keep the format.

Usage (from the site root):
    python3 content/gen/exam_cert.py .                 # every exam in exam_cats.json
    python3 content/gen/exam_cert.py . --only a/B c/D  # only these exams (paths as in exam_cats.json, .html optional)
    python3 content/gen/exam_cert.py . --remove        # take the block out again
Safe to run any number of times.
"""
import json
import os
import re
import sys

BLOCK_RE = re.compile(r'\r?\n?<!--exam-cert-->.*?<!--/exam-cert-->\r?\n?', re.S)
VER_RE = re.compile(r'(exam-cert\.js)\?v=[0-9a-f]+')


def catalogue(root):
    cats = json.load(open(os.path.join(root, 'content/gen/exam_cats.json'), encoding='utf-8'))
    out = {}
    for c in cats:
        for e in c['exams']:
            out[e[1]] = e[0]
    return out


def block(exam_id, title):
    data = json.dumps({'id': exam_id, 'title': title}, ensure_ascii=False).replace('</', '<\\/')
    return ('\n<!--exam-cert--><script type="application/json" id="exam-cert-data">' + data + '</script>\n'
            '<script src="../../assets/js/exam-cert.js" defer></script><!--/exam-cert-->')


def run(root, only=None, remove=False):
    cat = catalogue(root)
    if only:
        want = {o if o.endswith('.html') else o + '.html' for o in only}
        missing = want - set(cat)
        if missing:
            sys.exit('not in exam_cats.json: ' + ', '.join(sorted(missing)))
        cat = {k: v for k, v in cat.items() if k in want}
    changed = 0
    for rel, title in sorted(cat.items()):
        path = os.path.join(root, 'exams', rel)
        if not os.path.exists(path):
            print('missing file:', rel)
            continue
        s = open(path, encoding='utf-8', newline='').read()
        new = BLOCK_RE.sub('', s)
        if not remove:
            i = new.rfind('</body>')
            if i < 0:
                print('no </body>:', rel)
                continue
            nl = '\r\n' if '\r\n' in new else '\n'
            new = new[:i].rstrip('\r\n') + block(rel[:-5], title).replace('\n', nl) + nl + new[i:]
        # seo_pass.py stamps ?v=… on the script link after this runs: an existing block that differs only by that stamp is left alone
        if VER_RE.sub(r'\1', new) != VER_RE.sub(r'\1', s):
            open(path, 'w', encoding='utf-8', newline='').write(new)
            changed += 1
    return changed


if __name__ == '__main__':
    args = sys.argv[1:]
    root = args[0] if args and not args[0].startswith('--') else '.'
    only = args[args.index('--only') + 1:] if '--only' in args else None
    n = run(root, only, '--remove' in args)
    print('exam certificate block:', n, 'pages changed')

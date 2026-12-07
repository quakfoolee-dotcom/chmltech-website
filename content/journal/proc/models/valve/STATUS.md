# Issue 34 build status — red-team revision (Dec 6 2026)

First build finished (24 runs). Red team (content/cfd/redteam/journal_i34.md): 6 majors, 16 minors. Revision in progress.

Runs launched for the revision (all resumable: rerun the same command after a restart):
- M1 matched schemes: `python3 cavqueue.py trim c 500 350,60,30,250 full cavll` (log /tmp/vq/cavll.log) -> cases/cavll_trim_full_c_500_*
- M2 iterate on: `MAXIT=8000 python3 run.py cases/trim_full_m 1e9`, then `.../trim_full_f`, then
  `MAXIT=6000 python3 run.py cases/trim_full_c_upw 1e9` (steady coarse trim with the cavitating runs' schemes; M1 check)
- M3 developed inlet: pipe precursors cases/pipe_{c,m,f} done (U_axis/U_bulk 1.15); then
  `python3 run.py cases/orificedev_{c,m,f} 1e9` (queued after the steady runs; log /tmp/vq/odev.log)
Code changed: case.py (pipe precursor, developed inlet, cavll schemes), meshes.py (pipe layout), run.py (MAXIT env), cavqueue.py (mode).
Remaining: summarise for new cases; text for M1-M6 and m1-m16; figures; verify; rebuild; headless.

Progress (revision):
- trim_full_m continued: converged at 6,000 iterations.
- cavll_trim_full_c_500_350 finished (K_v back to the steady value, ~34.9); 60, 30, 250 running in that order.
- reach.py written and run for the first sweeps (reach.json per cavitating run; rerun after the cavll runs finish).
- Paper text revised for M1-M6 and the minors (paper_v106_i34.py "revision after the red team" block, Section 5 rewritten,
  Method 4.1/4.2/4.3, captions); summarise.py extended (orifice_dev, scheme_check, cav_ll, drift extrapolation, trim F_L_sp);
  figures 2-6 and the live figure updated in code. Still to do once runs finish: summarise, export new fields, figures,
  appendix example pair, verify_numbers extension, rebuild, PDF, preview, zip, headless.
- (Dec 6, takeover after restart) Relaunched: cavll 30,250 (/tmp/vq/cavll.log); steady chain trim_full_f (MAXIT 8000) -> trim_full_c_upw (MAXIT 6000) -> orificedev_c,m,f (/tmp/vq/steady.log). Same commands resume after a restart.
- cavll 30 and 250 finished. trim_full_f continuing alone to 8000; trim_full_c_upw and orificedev_c,m,f moved to a second chain (/tmp/vq/steady2.log).
- All revision runs finished (Dec 6). Next: summarise, export, figures, build, verify, PDF, zip, headless, renumber to Issue 34.
- Revision runs summarised; text, figures, verify (PASS) done. Next: renumber to Issue 34, PDF, preview, zip, headless.
- (Dec 6) DONE: renumbered to Issue 34 (paper_v106_i34.py, vlv34.*, issue34 PDF, journal_i34 preview and red-team file); summarise, figures, build OK (4,799 words), verify_numbers PASS, PDF 22 pages, zip 3.2 MB with clean-unzip test passing, headless 1280/390 clean. Ready for a red-team confirmation pass.
- (Dec 6) Confirmation-pass items n1-n4 fixed; verify PASS (39 checks); JSON, PDF (23 pp), preview, zip rebuilt; clean unzip reproduces results.json; headless 1280/390 clean, onset band on full lift only. Issue number to be set at integration.
- (Dec 7) Integration: renumbered from Issue 32 to Issue 34 (32 and 33 taken on main); lines above mentioning Issue 34 originally said Issue 32.

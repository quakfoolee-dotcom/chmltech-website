/* Homepage 15-second intro video (V5.101): opens the video in a dialog from the hero button. */
(function () {
  var btn = document.getElementById('intro-open'), dlg = document.getElementById('intro-dialog');
  if (!btn || !dlg || typeof dlg.showModal !== 'function') { if (btn) btn.hidden = true; return; }
  var vid = document.getElementById('intro-video'), close = document.getElementById('intro-close');
  btn.addEventListener('click', function () {
    dlg.showModal();
    try { var p = vid.play(); if (p && p.catch) p.catch(function () {}); } catch (e) {}
    if (window.clarity) try { window.clarity('event', 'intro_video_open'); } catch (e) {}
  });
  close.addEventListener('click', function () { dlg.close(); });
  dlg.addEventListener('click', function (e) { if (e.target === dlg) dlg.close(); });
  dlg.addEventListener('close', function () { vid.pause(); btn.focus(); });
  vid.addEventListener('ended', function () { dlg.querySelector('.intro-foot a').focus(); });
})();

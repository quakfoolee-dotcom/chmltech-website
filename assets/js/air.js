/* AI Readiness series: marks tables and figures that scroll sideways so phones show a hint and the keyboard can reach them */
(function(){function mark(){document.querySelectorAll('.air .tbl,.air .fig-body').forEach(function(e){var s=e.scrollWidth>e.clientWidth+4;e.classList.toggle('scr',s);
 if(s){e.tabIndex=0;e.setAttribute('role','region');e.setAttribute('aria-label','Scrollable '+(e.classList.contains('tbl')?'table':'figure'))}else{e.removeAttribute('tabindex');e.removeAttribute('role');e.removeAttribute('aria-label')}})}
mark();addEventListener('load',mark);addEventListener('resize',mark)})();

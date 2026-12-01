// Primary PE page (Playground): sample-lesson tabs, the zoom views and the phone sticky trial bar.
(function () {
  // Sample-lesson tabs (arrow keys move between them, as for any tab list)
  var tabs = [].slice.call(document.querySelectorAll('.l-tab'));
  function select(tab) {
    tabs.forEach(function (t) {
      var on = t === tab;
      t.setAttribute('aria-selected', String(on));
      t.tabIndex = on ? 0 : -1;
      document.getElementById(t.getAttribute('aria-controls')).hidden = !on;
    });
  }
  tabs.forEach(function (t, i) {
    t.addEventListener('click', function () { select(t); });
    t.addEventListener('keydown', function (e) {
      var d = e.key === 'ArrowRight' ? 1 : e.key === 'ArrowLeft' ? -1 : 0;
      if (!d) return;
      var n = tabs[(i + d + tabs.length) % tabs.length];
      select(n); n.focus(); e.preventDefault();
    });
  });

  // Zoom views: a lesson plan, the Assessment Snapshot, the knowledge organiser and the poster open at a
  // readable size in place, under the thing that was clicked.
  function controls(id) { return [].slice.call(document.querySelectorAll('[aria-controls="' + id + '"]')); }
  function setZoom(fig, open) {
    fig.hidden = !open;
    controls(fig.id).forEach(function (b) {
      b.setAttribute('aria-expanded', String(open));
      if (b.classList.contains('zoom-link')) b.textContent = open ? 'Close the lesson plan' : 'View the lesson plan at full size';
    });
  }
  [].slice.call(document.querySelectorAll('.zoom-btn, .zoom-link')).forEach(function (b) {
    b.addEventListener('click', function () {
      var fig = document.getElementById(b.getAttribute('aria-controls'));
      var open = fig.hidden;
      // only one zoom open in a section at a time
      [].slice.call(fig.parentNode.querySelectorAll('.zoom')).forEach(function (f) { if (f !== fig) setZoom(f, false); });
      setZoom(fig, open);
      if (open) fig.scrollIntoView({ behavior: 'smooth', block: 'nearest' });
    });
  });
  [].slice.call(document.querySelectorAll('.zoom-close')).forEach(function (b) {
    b.addEventListener('click', function () {
      var fig = b.closest('.zoom');
      setZoom(fig, false);
      var opener = controls(fig.id)[0];
      if (opener) opener.focus();
    });
  });

  // Phone sticky trial bar: shows once the hero trial button has scrolled away; hides while a clip
  // plays and from the final trial section down (as on the Active Blasts and Dance pages).
  var bar = document.getElementById('sticky-trial');
  var hero = document.getElementById('hero-cta'), fin = document.getElementById('final-cta');
  if (!bar || !hero || !('IntersectionObserver' in window)) return;
  var heroGone = false, finalSeen = false;
  function update() { bar.hidden = !heroGone || finalSeen || !!document.querySelector('.cf-lightbox'); }
  new IntersectionObserver(function (es) { heroGone = !es[0].isIntersecting && es[0].boundingClientRect.top < 0; update(); }).observe(hero);
  var seen = new Map();
  var io = new IntersectionObserver(function (es) {
    es.forEach(function (e) { seen.set(e.target, e.isIntersecting); });
    finalSeen = Array.from(seen.values()).some(Boolean); update();
  });
  [fin, document.querySelector('.site-footer')].forEach(function (el) { if (el) io.observe(el); });
  new MutationObserver(update).observe(document.body, { childList: true });
})();

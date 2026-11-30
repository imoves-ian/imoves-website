// Active Blasts pilot page (Playground): type tabs, "more ideas" clips, phone sticky trial bar.
(function () {
  // Type tabs (arrow keys move between them, as for any tab list)
  var tabs = [].slice.call(document.querySelectorAll('.type-tab'));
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

  // "More ... ideas": show that clip as the featured one
  document.addEventListener('click', function (e) {
    var b = e.target.closest && e.target.closest('.more-btn');
    if (!b) return;
    var panel = b.closest('.type-panel'), n = b.getAttribute('data-item');
    panel.querySelectorAll('[data-item]').forEach(function (el) {
      var match = el.getAttribute('data-item') === n;
      el.hidden = el.classList.contains('more-btn') ? match : !match;
    });
    var title = panel.querySelector('.feat-title:not([hidden])');
    if (title) { title.setAttribute('tabindex', '-1'); title.focus(); }
  });

  // Phone sticky trial bar: shows once the hero trial button has scrolled away; hides while a clip
  // plays and while the final trial section is on screen.
  var bar = document.getElementById('sticky-trial');
  var hero = document.getElementById('hero-cta'), fin = document.getElementById('final-cta');
  if (!bar || !hero || !('IntersectionObserver' in window)) return;
  var heroGone = false, finalSeen = false;
  function update() { bar.hidden = !heroGone || finalSeen || !!document.querySelector('.cf-lightbox'); }
  new IntersectionObserver(function (es) { heroGone = !es[0].isIntersecting && es[0].boundingClientRect.top < 0; update(); }).observe(hero);
  // hidden from the final trial section down to the end of the footer
  var seen = new Map();
  var io = new IntersectionObserver(function (es) {
    es.forEach(function (e) { seen.set(e.target, e.isIntersecting); });
    finalSeen = Array.from(seen.values()).some(Boolean); update();
  });
  [fin, document.querySelector('.site-footer')].forEach(function (el) { if (el) io.observe(el); });
  new MutationObserver(update).observe(document.body, { childList: true });
})();

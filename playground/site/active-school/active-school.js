// Active School page (Playground): the "Different moments" tabs (desktop) and card with previous and
// next buttons, dots and swipe (phone). The phone trial bar is shared (shared.js).
(function () {
  var tabs = [].slice.call(document.querySelectorAll('.m-tab'));
  var dots = [].slice.call(document.querySelectorAll('.m-dots span'));
  if (!tabs.length) return;
  var current = 0;
  function select(i, focusTab) {
    current = (i + tabs.length) % tabs.length;
    tabs.forEach(function (t, k) {
      var on = k === current;
      t.setAttribute('aria-selected', String(on));
      t.tabIndex = on ? 0 : -1;
      document.getElementById(t.getAttribute('aria-controls')).hidden = !on;
      if (dots[k]) dots[k].className = on ? 'on' : '';
    });
    if (focusTab) tabs[current].focus();
  }
  tabs.forEach(function (t, i) {
    t.addEventListener('click', function () { select(i); });
    t.addEventListener('keydown', function (e) {
      var d = e.key === 'ArrowRight' ? 1 : e.key === 'ArrowLeft' ? -1 : 0;
      if (!d) return;
      select(i + d, true); e.preventDefault();
    });
  });
  // Phone: previous / next buttons inside each card; focus moves to the same button in the new card.
  [].slice.call(document.querySelectorAll('.m-step button')).forEach(function (b) {
    b.addEventListener('click', function () {
      var cls = b.className;
      select(parseInt(b.getAttribute('data-go'), 10));
      var nb = document.querySelector('#m-panel' + current + ' .' + cls);
      if (nb) nb.focus();
    });
  });
  // Phone: swipe the card left or right.
  var x0 = null, y0 = null, box = document.querySelector('.m-panels');
  box.addEventListener('touchstart', function (e) { x0 = e.touches[0].clientX; y0 = e.touches[0].clientY; }, { passive: true });
  box.addEventListener('touchend', function (e) {
    if (x0 === null) return;
    var dx = e.changedTouches[0].clientX - x0, dy = e.changedTouches[0].clientY - y0;
    if (Math.abs(dx) > 50 && Math.abs(dx) > Math.abs(dy) * 1.5) select(current + (dx < 0 ? 1 : -1));
    x0 = null;
  }, { passive: true });
})();

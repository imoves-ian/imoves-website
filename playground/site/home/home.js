// Homepage (Playground): tab sets (the moments; the subscription comparison on phones), the moments'
// previous and next buttons and swipe (phones), the reviews one at a time (phones) and the Active Advent
// doors. The phone trial bar is shared (shared.js).
(function () {
  function tabset(tabSel, onSelect) {
    var tabs = [].slice.call(document.querySelectorAll(tabSel));
    if (!tabs.length) return null;
    var state = { current: 0 };
    function select(i, focusTab) {
      state.current = (i + tabs.length) % tabs.length;
      tabs.forEach(function (t, k) {
        var on = k === state.current;
        t.setAttribute('aria-selected', String(on));
        t.tabIndex = on ? 0 : -1;
        document.getElementById(t.getAttribute('aria-controls')).hidden = !on;
      });
      if (focusTab) tabs[state.current].focus();
      if (onSelect) onSelect(state.current);
    }
    tabs.forEach(function (t, i) {
      t.addEventListener('click', function () { select(i); });
      t.addEventListener('keydown', function (e) {
        var d = e.key === 'ArrowRight' ? 1 : e.key === 'ArrowLeft' ? -1 : 0;
        if (!d) return;
        select(i + d, true); e.preventDefault();
      });
    });
    state.select = select;
    return state;
  }

  // Different moments: tabs, plus previous / next inside each card (focus stays on the same button).
  var m = tabset('.hm-mtab', function (i) {
    var t = document.getElementById('mt-tab' + i);
    if (t && t.scrollIntoView && window.matchMedia('(max-width:640px)').matches) {
      t.parentNode.scrollTo({ left: t.offsetLeft - 20, behavior: 'smooth' });
    }
  });
  if (m) {
    [].slice.call(document.querySelectorAll('.hm-m-step button')).forEach(function (b) {
      b.addEventListener('click', function () {
        var cls = b.className;
        m.select(parseInt(b.getAttribute('data-go'), 10));
        var nb = document.querySelector('#mt-panel' + m.current + ' .' + cls);
        if (nb) nb.focus();
      });
    });
    var x0 = null, y0 = null, box = document.querySelector('.hm-mpanels');
    box.addEventListener('touchstart', function (e) { x0 = e.touches[0].clientX; y0 = e.touches[0].clientY; }, { passive: true });
    box.addEventListener('touchend', function (e) {
      if (x0 === null) return;
      var dx = e.changedTouches[0].clientX - x0, dy = e.changedTouches[0].clientY - y0;
      if (Math.abs(dx) > 50 && Math.abs(dx) > Math.abs(dy) * 1.5) m.select(m.current + (dx < 0 ? 1 : -1));
      x0 = null;
    }, { passive: true });
  }

  // Which is right for your school? (phones): one subscription at a time.
  tabset('.hm-chip');

  // Reviews: one at a time on phones, with previous / next (all three show without JavaScript).
  var wrap = document.querySelector('.hm-quotes'), step = document.querySelector('.hm-q-step');
  if (wrap && step) {
    var qs = [].slice.call(wrap.querySelectorAll('.hm-quote')), q = 0, n = step.querySelector('.hm-qn');
    function show(i) {
      q = (i + qs.length) % qs.length;
      qs.forEach(function (el, k) { el.classList.toggle('on', k === q); });
      n.textContent = (q + 1) + ' of ' + qs.length;
    }
    wrap.classList.add('js'); step.hidden = false; show(0);
    step.querySelector('.hm-qprev').addEventListener('click', function () { show(q - 1); });
    step.querySelector('.hm-qnext').addEventListener('click', function () { show(q + 1); });
  }

  // Active Advent doors: tap to open or close.
  document.addEventListener('click', function (e) {
    var b = e.target.closest('.aa-door button');
    if (!b) return;
    b.setAttribute('aria-pressed', b.getAttribute('aria-pressed') === 'true' ? 'false' : 'true');
  });
})();

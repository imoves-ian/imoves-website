// imoves shared components (Playground, P0.12): header menus, FAQ accordion, member-benefit expiry.
(function () {
  // Header: "What we offer" drop-down and the phone menu. Buttons carry aria-expanded.
  function toggle(btn, force) {
    var open = force !== undefined ? force : btn.getAttribute('aria-expanded') !== 'true';
    btn.setAttribute('aria-expanded', String(open));
    var t = document.getElementById(btn.getAttribute('aria-controls'));
    if (!t) return;
    if (t.classList.contains('sub')) t.classList.toggle('is-open', open); else t.hidden = !open;
  }
  document.addEventListener('click', function (e) {
    var btn = e.target.closest && e.target.closest('[data-toggle]');
    document.querySelectorAll('.site-header [data-toggle="sub"][aria-expanded="true"]').forEach(function (b) {
      if (b !== btn) toggle(b, false);
    });
    if (btn) { e.preventDefault(); toggle(btn); }
  });
  document.addEventListener('keydown', function (e) {
    if (e.key !== 'Escape') return;
    document.querySelectorAll('.site-header [data-toggle][aria-expanded="true"]').forEach(function (b) { toggle(b, false); b.focus(); });
  });

  // FAQ accordion: each question is a button with aria-expanded; the first starts open (set in the HTML).
  document.addEventListener('click', function (e) {
    var q = e.target.closest && e.target.closest('.faq-q');
    if (!q) return;
    var open = q.getAttribute('aria-expanded') !== 'true';
    q.setAttribute('aria-expanded', String(open));
    document.getElementById(q.getAttribute('aria-controls')).hidden = !open;
  });

  // Member benefits: hide every instance once the offer's expiry date has passed (end of that day, UK).
  document.querySelectorAll('[data-member-benefit][data-expires]').forEach(function (el) {
    var end = new Date(el.getAttribute('data-expires') + 'T23:59:59Z');
    if (!isNaN(end) && Date.now() > end.getTime()) el.hidden = true;
  });
})();

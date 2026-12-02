/* Pricing page (v3): the school-type choice switches every price, label and Buy now link; on phones,
   "Compare two subscriptions" shows the two chosen columns, and a bar keeps the school-type choice in
   reach once the hero's choice has scrolled away. Without JavaScript the page shows Primary prices. */
(function () {
  var picks = document.querySelectorAll('input[data-type-pick]');
  function setType(type) {
    picks.forEach(function (i) { i.checked = i.value === type; });
    document.querySelectorAll('[data-price]').forEach(function (el) { el.textContent = '£' + el.getAttribute('data-' + type); });
    document.querySelectorAll('[data-tword]').forEach(function (el) { el.textContent = el.getAttribute('data-' + type); });
    document.querySelectorAll('[data-buy]').forEach(function (el) {
      el.setAttribute('aria-label', el.getAttribute('data-label-' + type));
      var h = el.getAttribute('data-href-' + type);   // per-school-type checkout routes, when they exist
      if (h) el.href = h;
    });
  }
  picks.forEach(function (i) { i.addEventListener('change', function () { if (i.checked) setType(i.value); }); });

  // phones: compare two subscriptions
  var table = document.getElementById('cmp-table');
  document.querySelectorAll('.two-pick').forEach(function (fs) {
    var slot = fs.getAttribute('data-slot');
    fs.addEventListener('change', function (e) { if (table && e.target.checked) table.setAttribute('data-' + slot, e.target.value); });
  });

  // phones: the school-type bar appears once the hero's choice is out of view
  var bar = document.getElementById('type-bar'), hero = document.getElementById('hero-pick');
  var footer = document.querySelector('.site-footer');
  if (bar && hero && 'IntersectionObserver' in window) {
    var heroGone = false, footerIn = false;
    var update = function () {
      var show = heroGone && !footerIn;
      bar.hidden = !show;
      document.body.classList.toggle('has-type-bar', show);
    };
    new IntersectionObserver(function (es) {
      es.forEach(function (e) { heroGone = !e.isIntersecting && e.boundingClientRect.top < 0; });
      update();
    }).observe(hero);
    if (footer) new IntersectionObserver(function (es) { es.forEach(function (e) { footerIn = e.isIntersecting; }); update(); }).observe(footer);
  }
})();

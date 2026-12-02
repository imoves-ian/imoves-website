// Research evidence page (Playground): on phones, a switch between the two lesson charts.
(function () {
  var btns = [].slice.call(document.querySelectorAll('.cs-btn'));
  btns.forEach(function (b) {
    b.addEventListener('click', function () {
      btns.forEach(function (o) {
        var on = o === b;
        o.setAttribute('aria-pressed', String(on));
        document.getElementById(o.getAttribute('data-show')).classList.toggle('cs-off', !on);
      });
    });
  });
  if (btns[1]) document.getElementById(btns[1].getAttribute('data-show')).classList.add('cs-off');
})();

(function () {
  var q = document.getElementById('q');
  var tiles = [].slice.call(document.querySelectorAll('.tile'));

  // fade-in animation on scroll
  if ('IntersectionObserver' in window) {
    var io = new IntersectionObserver(function (es) {
      es.forEach(function (e) {
        if (e.isIntersecting) { e.target.classList.add('in'); io.unobserve(e.target); }
      });
    }, { rootMargin: '60px' });
    tiles.forEach(function (t, i) { t.style.transitionDelay = (i % 12) * 25 + 'ms'; io.observe(t); });
  } else {
    tiles.forEach(function (t) { t.classList.add('in'); });
  }

  // search
  var home = document.getElementById('home');
  function filter(v) {
    v = v.trim().toLowerCase();
    var shown = 0;
    tiles.forEach(function (t) {
      var ok = !v || t.getAttribute('data-title').indexOf(v) > -1;
      t.classList.toggle('hide', !ok);
      if (ok) shown++;
    });
    document.querySelectorAll('[data-section]').forEach(function (s) {
      s.classList.toggle('hide', !!v && s.getAttribute('data-section') !== 'all');
    });
    var none = document.getElementById('none');
    if (none) none.classList.toggle('hide', shown > 0);
  }
  if (q) {
    q.addEventListener('input', function () { if (home) filter(q.value); });
    q.addEventListener('keydown', function (e) {
      if (e.key === 'Enter' && !home) {
        location.href = q.getAttribute('data-home') + '?q=' + encodeURIComponent(q.value);
      }
    });
    if (home) {
      var p = new URLSearchParams(location.search).get('q');
      if (p) { q.value = p; filter(p); }
    }
  }

  // fullscreen button
  var fs = document.querySelector('.fs');
  if (fs) {
    fs.addEventListener('click', function () {
      var el = document.getElementById('player');
      var request = el.requestFullscreen || el.webkitRequestFullscreen;
      if (request) request.call(el);
    });
  }
})();

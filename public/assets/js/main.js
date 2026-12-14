/* Menu mobile & formulir kontak */
(function () {
  var b = document.querySelector('.burger'), m = document.getElementById('menu');
  if (b && m) b.addEventListener('click', function () {
    var o = m.classList.toggle('open'); b.setAttribute('aria-expanded', o ? 'true' : 'false');
  });
  var f = document.getElementById('contact-form');
  if (f) f.addEventListener('submit', function (e) {
    e.preventDefault();
    if (!f.reportValidity()) return;
    var d = new FormData(f);
    var t = 'Halo Adindra Office,%0A%0ANama: ' + enc(d.get('nama')) + '%0AEmail: ' + enc(d.get('email')) +
      '%0AWhatsApp: ' + enc(d.get('wa')) + '%0ATopik: ' + enc(d.get('topik')) + '%0APesan: ' + enc(d.get('pesan'));
    var wa = document.querySelector('.wa-float').href.match(/wa\.me\/(\d+)/)[1];
    window.open('https://wa.me/' + wa + '?text=' + t, '_blank', 'noopener');
  });
  function enc(v) { return encodeURIComponent(v || '-'); }
})();

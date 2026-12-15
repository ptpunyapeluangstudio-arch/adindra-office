/* Halaman pemesanan: hitung total, validasi, lalu arahkan ke pembayaran */
(function () {
  var cfg = window.ADINDRA, cat = cfg.catalog;
  var $ = function (id) { return document.getElementById(id); };
  var sel = $('produk'), qty = $('qty'), tgl = $('tanggal'), form = $('order-form');

  function rp(v) { return v == null ? (cfg.empty_label || '[IDR CALL]') : 'Rp' + v.toLocaleString('id-ID'); }
  function cur() { return cat.find(function (p) { return p.id === sel.value; }); }

  // pilih produk dari ?produk=
  var q = new URLSearchParams(location.search).get('produk');
  if (q && cat.some(function (p) { return p.id === q; })) sel.value = q;

  // tanggal minimal = besok
  var t = new Date(); t.setDate(t.getDate() + 1);
  tgl.min = t.toISOString().slice(0, 10);

  function update() {
    var p = cur(); if (!p) return;
    $('qty-label').textContent = p.qty_label;
    qty.max = p.max;
    if (+qty.value > p.max) qty.value = p.max;
    if (+qty.value < 1) qty.value = 1;
    $('jam-wrap').classList.toggle('hidden', p.unit !== 'jam' && p.group !== 'Konsultasi Akuntansi & Pajak' && p.id !== 'mr-halfday');
    $('s-name').textContent = p.name;
    $('s-price').textContent = rp(p.price) + ' / ' + p.unit;
    $('s-qty').textContent = qty.value + ' ' + p.unit;
    $('s-total').textContent = p.price == null ? rp(null) : rp(p.price * +qty.value);
  }
  sel.addEventListener('change', update); qty.addEventListener('input', update); update();

  function online(p) { return !!(p && p.bayar_online && p.price != null && /^https?:$/.test(location.protocol)); }
  function setBtn() {
    var b = $('pay-btn'); if (b.disabled) return;
    b.textContent = online(cur()) ? 'Lanjut ke Pembayaran' : 'Kirim Pesanan via WhatsApp';
  }
  sel.addEventListener('change', setBtn); setBtn();

  function waLink(p, d, id) {
    var lines = [
      'Halo Adindra Office, saya ingin memesan:', '',
      'No. Pesanan: ' + id,
      'Layanan: ' + p.name,
      'Jumlah: ' + qty.value + ' ' + p.unit,
      'Tanggal: ' + d.get('tanggal') + (!$('jam-wrap').classList.contains('hidden') ? ' pukul ' + d.get('jam') : ''),
      'Total: ' + (p.price == null ? rp(null) : rp(p.price * +qty.value)), '',
      'Nama: ' + d.get('nama'),
      'Perusahaan: ' + (d.get('perusahaan') || '-'),
      'Email: ' + d.get('email'),
      'WhatsApp: ' + d.get('wa'),
      'Catatan: ' + (d.get('catatan') || '-'), '',
      'Saya menyetujui Syarat & Ketentuan dan Kebijakan Refund. Mohon kirimkan tautan pembayaran.'
    ];
    return 'https://wa.me/' + cfg.wa + '?text=' + encodeURIComponent(lines.join('\n'));
  }

  function showDone(id, msg, href, label) {
    $('order-id').textContent = id;
    $('done-msg').textContent = msg;
    $('order-wa').href = href;
    $('order-wa').textContent = label;
    $('order-done').classList.remove('hidden');
    $('order-done').scrollIntoView({ behavior: 'smooth', block: 'center' });
  }

  function showWa(p, d, id, note) {
    showDone(id, (note ? note + ' ' : '') + 'Klik tombol di bawah untuk mengirim pesanan ke tim kami. Tagihan/tautan pembayaran akan dikirim ke WhatsApp dan email Anda.',
      waLink(p, d, id), 'Kirim pesanan via WhatsApp');
  }

  form.addEventListener('submit', function (e) {
    e.preventDefault();
    var err = $('form-error'); err.classList.add('hidden');
    if (!form.checkValidity()) {
      err.textContent = 'Mohon lengkapi semua kolom bertanda * dan centang persetujuan Syarat & Ketentuan.';
      err.classList.remove('hidden'); form.reportValidity(); return;
    }
    var p = cur(), d = new FormData(form);
    var localId = 'ADO-' + new Date().toISOString().slice(0, 10).replace(/-/g, '') + '-' + Math.random().toString(36).slice(2, 8).toUpperCase();
    if (!online(p)) { showWa(p, d, localId); return; }

    var btn = $('pay-btn'); btn.disabled = true; btn.textContent = 'Membuat halaman pembayaran…';
    var body = {};
    d.forEach(function (v, k) { body[k] = v; });
    body.setuju = $('setuju').checked;
    if ($('jam-wrap').classList.contains('hidden')) body.jam = '';
    fetch('api/checkout.php', { method: 'POST', headers: { 'Content-Type': 'application/json' }, body: JSON.stringify(body) })
      .then(function (r) { return r.json().catch(function () { return { ok: false, fallback: true }; }); })
      .then(function (res) {
        btn.disabled = false; setBtn();
        if (res.ok && res.link) {
          showDone(res.order_id, 'Anda akan diarahkan ke halaman pembayaran Mayar. Jika tidak terbuka otomatis, klik tombol di bawah.', res.link, 'Buka halaman pembayaran');
          setTimeout(function () { location.href = res.link; }, 1200);
        } else if (res.fallback) {
          showWa(p, d, res.order_id || localId, res.message);
        } else {
          err.textContent = res.message || 'Terjadi kesalahan. Silakan coba lagi.';
          err.classList.remove('hidden');
        }
      })
      .catch(function () { btn.disabled = false; setBtn(); showWa(p, d, localId, 'Koneksi ke sistem pembayaran gagal.'); });
  });
})();

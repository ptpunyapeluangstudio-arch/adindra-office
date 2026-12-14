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

  form.addEventListener('submit', function (e) {
    e.preventDefault();
    var err = $('form-error'); err.classList.add('hidden');
    if (!form.checkValidity()) {
      err.textContent = 'Mohon lengkapi semua kolom bertanda * dan centang persetujuan Syarat & Ketentuan.';
      err.classList.remove('hidden'); form.reportValidity(); return;
    }
    var p = cur(), d = new FormData(form);
    var id = 'ADO-' + new Date().toISOString().slice(0, 10).replace(/-/g, '') + '-' + Math.random().toString(36).slice(2, 6).toUpperCase();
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
    var wa = 'https://wa.me/' + cfg.wa + '?text=' + encodeURIComponent(lines.join('\n'));
    $('order-id').textContent = id;
    $('order-wa').href = wa;
    $('order-done').classList.remove('hidden');
    $('order-done').scrollIntoView({ behavior: 'smooth', block: 'center' });
    // Jika tautan pembayaran tersedia & jumlah = 1, langsung buka halaman pembayaran
    if (p.pay_link && +qty.value === 1) window.open(p.pay_link, '_blank', 'noopener');
  });
})();

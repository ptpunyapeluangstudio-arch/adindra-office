#!/usr/bin/env python3
"""
Generator website statis Adindra Office.

Cara pakai:
  1. Ubah data di bagian COMPANY dan CATALOG di bawah ini.
  2. Jalankan:  python3 build.py
  3. Semua halaman HTML di folder public/ akan dibuat ulang.

Tanpa Python pun bisa: buka file .html di folder public/ lalu cari-dan-ganti
teks placeholder (mis. "[NAMA PT]") langsung di editor teks.
"""
import json
from pathlib import Path

OUT = Path(__file__).parent / "public"
UPDATED = "14 Desember 2026"

# ---------------------------------------------------------------------------
# 1. DATA PERUSAHAAN  (ganti semua teks dalam [KURUNG SIKU])
# ---------------------------------------------------------------------------
COMPANY = {
    "brand": "Adindra Office",
    "legal": "[NAMA PT]",                     # mis. PT Adindra Nusantara Indonesia
    "nib": "[NIB]",
    "npwp": "[NPWP PERUSAHAAN]",
    "building": "Ciputra World 2 Jakarta",
    "unit": "[LANTAI & NOMOR UNIT]",
    "street": "Jl. Prof. DR. Satrio Kav. 11",
    "area": "Karet Semanggi, Setiabudi, Jakarta Selatan, DKI Jakarta 12930",
    "phone": "+62 821-5451-2266",
    "wa": "6282154512266",
    "email": "admin@adindraoffice.id",
    "hours": "[JAM OPERASIONAL, mis. Senin–Jumat 08.00–17.00 WIB]",
    "maps": "https://maps.app.goo.gl/g7UcF1B32wgZwtFC6",
    "domain": "https://adindraoffice.id",
}
C = COMPANY
ADDRESS = f'{C["building"]}, {C["unit"]}, {C["street"]}, {C["area"]}'

# ---------------------------------------------------------------------------
# 2. KATALOG LAYANAN & HARGA
#    price = angka rupiah (tanpa titik). None = belum ada harga -> tampil [HARGA]
#    pay_link = tautan pembayaran (Payment Link / Invoice) dari payment gateway.
#               Kosongkan "" bila belum ada: pesanan dikirim via WhatsApp/email.
# ---------------------------------------------------------------------------
CATALOG = [
    {"id": "vo-bronze", "group": "Virtual Office", "name": "Virtual Office – Paket Bronze",
     "price": 2000000, "unit": "tahun", "qty_label": "Durasi (tahun)", "max": 3, "pay_link": ""},
    {"id": "vo-silver", "group": "Virtual Office", "name": "Virtual Office – Paket Silver",
     "price": 3000000, "unit": "tahun", "qty_label": "Durasi (tahun)", "max": 3, "pay_link": ""},
    {"id": "vo-gold", "group": "Virtual Office", "name": "Virtual Office – Paket Gold",
     "price": 5000000, "unit": "tahun", "qty_label": "Durasi (tahun)", "max": 3, "pay_link": ""},
    {"id": "mr-small", "group": "Meeting Room", "name": "Meeting Room – kapasitas [X] orang",
     "price": None, "unit": "jam", "qty_label": "Durasi (jam)", "max": 10, "pay_link": "", "min": 1},
    {"id": "mr-halfday", "group": "Meeting Room", "name": "Meeting Room – Paket Setengah Hari (4 jam)",
     "price": None, "unit": "sesi", "qty_label": "Jumlah sesi", "max": 5, "pay_link": ""},
    {"id": "cw-day", "group": "Coworking Space", "name": "Coworking – Day Pass",
     "price": None, "unit": "hari", "qty_label": "Jumlah hari", "max": 30, "pay_link": ""},
    {"id": "cw-month", "group": "Coworking Space", "name": "Coworking – Membership Bulanan",
     "price": None, "unit": "bulan", "qty_label": "Durasi (bulan)", "max": 12, "pay_link": ""},
    {"id": "bf-consult", "group": "Konsultasi Akuntansi & Pajak", "name": "Sesi Konsultasi Akuntansi / Perpajakan (60 menit)",
     "price": None, "unit": "sesi", "qty_label": "Jumlah sesi", "max": 10, "pay_link": ""},
]
TAX_NOTE = "[KETERANGAN PAJAK: harga sudah/belum termasuk PPN 11%]"

VO_FEATURES = [
    # (fitur, bronze, silver, gold)
    ("Alamat bisnis di Ciputra World 2 Jakarta", "✓", "✓", "✓"),
    ("Surat keterangan domisili gedung", "✓", "✓", "✓"),
    ("Layanan resepsionis", "✓", "✓", "✓"),
    ("Penerimaan surat & paket", "✓", "✓", "✓"),
    ("Private hour (ruang kerja privat)", "96 jam/tahun", "192 jam/tahun", "240 jam/tahun"),
    ("Meeting room", "–", "–", "96 jam/tahun"),
    ("High-speed internet saat di lokasi", "✓", "✓", "✓"),
    ("Complimentary drink & amenities", "✓", "✓", "✓"),
    ("Konsultasi keuangan & akuntansi", "✓", "✓", "✓"),
    ("Konsultasi perpajakan", "–", "✓", "✓"),
    ("Training akuntansi & perpajakan", "–", "✓", "✓"),
    ("Penyusunan laporan keuangan 12 bulan", "–", "–", "✓"),
    ("Coaching bisnis", "–", "–", "✓"),
]


def rp(v):
    return "[HARGA]" if v is None else "Rp" + f"{v:,.0f}".replace(",", ".")


def item(pid):
    return next(p for p in CATALOG if p["id"] == pid)


def price_of(pid):
    p = item(pid)
    return f'{rp(p["price"])} <span class="muted small">/ {p["unit"]}</span>'


WA_ICON = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M12 2a10 10 0 0 0-8.6 15.1L2 22l5-1.3A10 10 0 1 0 12 2Zm0 18.2a8.2 8.2 0 0 1-4.2-1.1l-.3-.2-3 .8.8-2.9-.2-.3A8.2 8.2 0 1 1 12 20.2Zm4.5-6.1c-.2-.1-1.5-.7-1.7-.8-.2-.1-.4-.1-.6.1l-.8 1c-.1.2-.3.2-.5.1a6.7 6.7 0 0 1-3.3-2.9c-.3-.4.3-.4.7-1.4.1-.2 0-.3 0-.4l-.8-1.8c-.2-.5-.4-.4-.6-.4h-.5a1 1 0 0 0-.7.3 3 3 0 0 0-.9 2.2 5.2 5.2 0 0 0 1.1 2.7 11.8 11.8 0 0 0 4.5 4c1.7.7 2.3.8 3.2.7a2.7 2.7 0 0 0 1.8-1.3 2.2 2.2 0 0 0 .2-1.3c-.1-.1-.3-.2-.5-.3Z"/></svg>'

NAV = [
    ("index.html", "Beranda", None),
    ("#", "Layanan", [
        ("virtual-office.html", "Virtual Office"),
        ("coworking-space.html", "Coworking Space"),
        ("meeting-room.html", "Meeting Room"),
        ("konsultasi-bisnis.html", "Konsultasi Akuntansi & Pajak"),
    ]),
    ("harga.html", "Harga"),
    ("tentang-kami.html", "Tentang Kami"),
    ("faq.html", "FAQ"),
    ("kontak.html", "Kontak"),
]


def header(active):
    items = []
    for entry in NAV:
        href, label = entry[0], entry[1]
        sub = entry[2] if len(entry) > 2 else None
        cur = ' aria-current="page"' if href == active else ""
        if sub:
            subs = "".join(
                f'<li><a href="{h}"{" aria-current=page" if h == active else ""}>{l}</a></li>' for h, l in sub)
            items.append(f'<li><a href="virtual-office.html">{label} ▾</a><ul class="sub">{subs}</ul></li>')
        else:
            items.append(f'<li><a href="{href}"{cur}>{label}</a></li>')
    return f'''<a class="skip" href="#main">Lewati ke konten</a>
<div class="topbar"><div class="container">
  <span class="addr">📍 {C["building"]}, Kuningan – Jakarta Selatan</span>
  <span>☎ <a href="tel:{C["wa"]}">{C["phone"]}</a> &nbsp;·&nbsp; ✉ <a href="mailto:{C["email"]}">{C["email"]}</a></span>
</div></div>
<header class="site-header"><div class="container nav">
  <a class="brand" href="index.html"><img src="assets/img/logo.png" alt="{C["brand"]}" width="440" height="211"></a>
  <nav aria-label="Menu utama"><ul class="menu" id="menu">{"".join(items)}<li class="only-mobile"><a href="pesan.html">Pesan Sekarang</a></li></ul></nav>
  <div class="nav-cta">
    <a class="btn btn-primary" href="pesan.html">Pesan Sekarang</a>
    <button class="burger" aria-label="Buka menu" aria-controls="menu" aria-expanded="false"><span></span><span></span><span></span></button>
  </div>
</div></header>'''


def footer():
    return f'''<footer class="site-footer"><div class="container">
  <div class="foot-grid">
    <div>
      <img src="assets/img/logo-white.png" alt="{C["brand"]}" width="180" height="86" style="height:64px;width:auto;margin-bottom:16px">
      <p>{C["brand"]} menyediakan virtual office, coworking space, meeting room, serta konsultasi akuntansi &amp; perpajakan di {C["building"]}.</p>
      <p class="small"><b style="color:#fff">{C["brand"]}</b> dioperasikan oleh <b style="color:#fff">{C["legal"]}</b><br>NIB {C["nib"]} · NPWP {C["npwp"]}</p>
    </div>
    <div><h4>Layanan</h4><ul>
      <li><a href="virtual-office.html">Virtual Office</a></li>
      <li><a href="coworking-space.html">Coworking Space</a></li>
      <li><a href="meeting-room.html">Meeting Room</a></li>
      <li><a href="konsultasi-bisnis.html">Konsultasi Akuntansi &amp; Pajak</a></li>
      <li><a href="harga.html">Daftar Harga</a></li>
      <li><a href="pesan.html">Pesan Layanan</a></li>
    </ul></div>
    <div><h4>Informasi</h4><ul>
      <li><a href="tentang-kami.html">Tentang Kami</a></li>
      <li><a href="faq.html">FAQ</a></li>
      <li><a href="kontak.html">Kontak</a></li>
      <li><a href="syarat-ketentuan.html">Syarat &amp; Ketentuan</a></li>
      <li><a href="kebijakan-privasi.html">Kebijakan Privasi</a></li>
      <li><a href="kebijakan-refund.html">Kebijakan Pembatalan &amp; Refund</a></li>
    </ul></div>
    <div><h4>Hubungi Kami</h4>
      <p>{ADDRESS}</p>
      <p>Telepon/WA: <a href="https://wa.me/{C["wa"]}">{C["phone"]}</a><br>Email: <a href="mailto:{C["email"]}">{C["email"]}</a><br>{C["hours"]}</p>
      <h4 style="margin-top:18px">Metode Pembayaran</h4>
      <div class="pay-methods"><span>Virtual Account</span><span>QRIS</span><span>E-Wallet</span><span>Kartu Kredit/Debit</span><span>Transfer Bank</span></div>
    </div>
  </div>
  <div class="foot-legal">
    <span>© 2026 {C["brand"]} · {C["legal"]}. Seluruh hak dilindungi.</span>
    <span><a href="syarat-ketentuan.html">S&amp;K</a> · <a href="kebijakan-privasi.html">Privasi</a> · <a href="kebijakan-refund.html">Refund</a></span>
  </div>
</div></footer>
<a class="wa-float" href="https://wa.me/{C["wa"]}?text=Halo%20Adindra%20Office%2C%20saya%20ingin%20bertanya%20tentang%20layanan." target="_blank" rel="noopener">{WA_ICON}<span class="t">Chat WhatsApp</span></a>'''


def page(fname, title, desc, body, active=None, scripts=""):
    org = {
        "@context": "https://schema.org", "@type": "LocalBusiness", "name": C["brand"],
        "legalName": C["legal"], "url": C["domain"], "telephone": C["phone"], "email": C["email"],
        "image": C["domain"] + "/assets/img/ruang-kantor-view.jpg",
        "address": {"@type": "PostalAddress", "streetAddress": f'{C["building"]}, {C["street"]}',
                    "addressLocality": "Jakarta Selatan", "addressRegion": "DKI Jakarta",
                    "postalCode": "12930", "addressCountry": "ID"},
    }
    html = f'''<!DOCTYPE html>
<html lang="id">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
<link rel="canonical" href="{C["domain"]}/{"" if fname == "index.html" else fname}">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:image" content="{C["domain"]}/assets/img/ruang-kantor-view.jpg">
<meta property="og:type" content="website">
<link rel="icon" href="assets/img/favicon-32.png" sizes="32x32">
<link rel="apple-touch-icon" href="assets/img/favicon.png">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@400;500;600;700;800&display=swap" rel="stylesheet">
<link rel="stylesheet" href="assets/css/style.css">
<script type="application/ld+json">{json.dumps(org, ensure_ascii=False)}</script>
</head>
<body>
{header(active or fname)}
<main id="main">
{body}
</main>
{footer()}
<script src="assets/js/main.js"></script>{scripts}
</body>
</html>
'''
    (OUT / fname).write_text(html, encoding="utf-8")


def page_hero(title, lead, crumb):
    return f'''<section class="page-hero"><div class="container">
  <div class="crumbs"><a href="index.html">Beranda</a> / {crumb}</div>
  <h1>{title}</h1><p class="lead">{lead}</p>
</div></section>'''


def cta(title="Siap memulai?", text="Pilih paket, isi data, dan bayar online. Tim kami akan mengonfirmasi pesanan Anda di hari kerja yang sama."):
    return f'''<section class="section tight"><div class="container"><div class="cta">
  <div><h2>{title}</h2><p style="margin:0">{text}</p></div>
  <div class="btn-row"><a class="btn btn-primary" href="pesan.html">Pesan Sekarang</a><a class="btn btn-white" href="https://wa.me/{C["wa"]}" target="_blank" rel="noopener">Tanya via WhatsApp</a></div>
</div></div></section>'''


def faq(items):
    return '<div class="faq">' + "".join(
        f"<details><summary>{q}</summary><div>{a}</div></details>" for q, a in items) + "</div>"


def checklist(items):
    out = []
    for i in items:
        if i.startswith("-"):
            out.append(f'<li class="no">{i[1:]}</li>')
        else:
            out.append(f"<li>{i}</li>")
    return '<ul class="checklist">' + "".join(out) + "</ul>"


def vo_plans():
    plans = [("vo-bronze", "Bronze", "Untuk usaha baru yang butuh alamat bisnis resmi.", False, 1),
             ("vo-silver", "Silver", "Ditambah konsultasi & training perpajakan.", True, 2),
             ("vo-gold", "Gold", "Paket lengkap dengan laporan keuangan & meeting room.", False, 3)]
    out = []
    for pid, name, sub, feat, col in plans:
        feats = []
        for row in VO_FEATURES:
            v = row[col]
            if v == "–":
                feats.append("-" + row[0])
            elif v == "✓":
                feats.append(row[0])
            else:
                feats.append(f"{row[0]}: <b>{v}</b>")
        p = item(pid)
        out.append(f'''<div class="plan{' featured' if feat else ''}">{'<span class="tag">PALING DIMINATI</span>' if feat else ''}
  <h3>Paket {name}</h3><p class="muted small" style="margin:0">{sub}</p>
  <p class="price">{rp(p["price"])}</p><p class="per">per {p["unit"]} · {TAX_NOTE}</p>
  {checklist(feats)}
  <a class="btn {'btn-primary' if feat else 'btn-navy'} btn-block" href="pesan.html?produk={pid}">Pilih Paket {name}</a>
</div>''')
    return '<div class="pricing">' + "".join(out) + "</div>"


def vo_table():
    rows = "".join(f"<tr><td>{f}</td><td>{b}</td><td>{s}</td><td>{g}</td></tr>" for f, b, s, g in VO_FEATURES)
    return f'''<div class="table-wrap"><table class="price-table">
<thead><tr><th>Fasilitas</th><th>Bronze<br>{rp(item("vo-bronze")["price"])}/thn</th><th>Silver<br>{rp(item("vo-silver")["price"])}/thn</th><th>Gold<br>{rp(item("vo-gold")["price"])}/thn</th></tr></thead>
<tbody>{rows}</tbody></table></div>'''


def price_rows(group):
    rows = []
    for p in CATALOG:
        if p["group"] == group:
            rows.append(f'<tr><td>{p["name"]}</td><td class="num">{rp(p["price"])} / {p["unit"]}</td>'
                        f'<td><a class="btn btn-navy" style="padding:.55em 1.1em" href="pesan.html?produk={p["id"]}">Pesan</a></td></tr>')
    return ('<div class="table-wrap"><table class="price-table"><thead><tr><th>Layanan</th><th>Harga</th><th></th></tr></thead><tbody>'
            + "".join(rows) + "</tbody></table></div>")


def gallery(imgs):
    return '<div class="gallery">' + "".join(
        f'<figure><img src="assets/img/{f}" alt="{c}" loading="lazy" width="600" height="600"><figcaption>{c}</figcaption></figure>'
        for f, c in imgs) + "</div>"


GALLERY_MAIN = [
    ("papan-ciputra-world-2.jpg", "Kawasan Ciputra World 2 Jakarta"),
    ("lobi-akses.jpg", "Lobi & akses gedung"),
    ("pintu-adindra-office.jpg", "Pintu masuk Adindra Office"),
    ("ruang-kerja-jendela.jpg", "Ruang kerja dengan pemandangan kota"),
    ("ruang-kerja-privat.jpg", "Ruang kerja privat"),
    ("area-kerja-bersama.jpg", "Area kerja bersama"),
    ("logo-dinding.jpg", "Area resepsionis"),
    ("gedung-ciputra-world-2.jpg", "Gedung perkantoran"),
]

MERCHANT_BLOCK = f'''<div class="merchant"><dl>
  <dt>Nama usaha</dt><dd>{C["brand"]}</dd>
  <dt>Badan usaha</dt><dd>{C["legal"]}</dd>
  <dt>NIB</dt><dd>{C["nib"]}</dd>
  <dt>NPWP</dt><dd>{C["npwp"]}</dd>
  <dt>Alamat</dt><dd>{ADDRESS}</dd>
  <dt>Telepon / WhatsApp</dt><dd>{C["phone"]}</dd>
  <dt>Email</dt><dd>{C["email"]}</dd>
  <dt>Jam operasional</dt><dd>{C["hours"]}</dd>
</dl></div>'''


# ---------------------------------------------------------------------------
# 3. HALAMAN
# ---------------------------------------------------------------------------
def build_index():
    services = [
        ("virtual-office.html", "ruang-kerja-jendela.jpg", "Virtual Office",
         "Alamat bisnis resmi di Ciputra World 2 lengkap dengan surat domisili gedung, resepsionis, dan penerimaan surat.",
         "Mulai " + rp(item("vo-bronze")["price"]) + " / tahun"),
        ("coworking-space.html", "area-kerja-bersama.jpg", "Coworking Space",
         "Meja kerja siap pakai dengan internet cepat. Tersedia day pass dan membership bulanan.",
         "Mulai " + rp(item("cw-day")["price"]) + " / hari"),
        ("meeting-room.html", "ruang-kerja-privat.jpg", "Meeting Room",
         "Ruang rapat privat untuk meeting klien, interview, presentasi, dan training. Sewa per jam.",
         "Mulai " + rp(item("mr-small")["price"]) + " / jam"),
        ("konsultasi-bisnis.html", "adindra-co.jpg", "Konsultasi Akuntansi & Pajak",
         "Konsultasi pembukuan, laporan keuangan, dan kepatuhan pajak untuk UMKM dan perusahaan.",
         "Mulai " + rp(item("bf-consult")["price"]) + " / sesi"),
    ]
    cards = "".join(f'''<article class="card service"><img src="assets/img/{img}" alt="{t}" loading="lazy" width="900" height="560">
  <div class="body"><h3>{t}</h3><p class="muted">{d}</p><p class="price-from">{pr}</p>
  <div class="btn-row"><a class="btn btn-navy" href="{h}">Lihat Detail</a></div></div></article>''' for h, img, t, d, pr in services)
    body = f'''
<section class="hero"><div class="container hero-grid">
  <div>
    <span class="eyebrow">Virtual Office · Coworking · Meeting Room</span>
    <h1>Kantor profesional di <span class="hl">Ciputra World 2 Jakarta</span>, tanpa biaya sewa kantor penuh.</h1>
    <p class="lead">Dapatkan alamat bisnis resmi, ruang kerja siap pakai, dan ruang meeting di kawasan Kuningan – Jakarta Selatan. Harga transparan, pesan dan bayar online.</p>
    <div class="btn-row"><a class="btn btn-primary" href="harga.html">Lihat Paket &amp; Harga</a><a class="btn btn-outline" href="pesan.html?produk=mr-small">Booking Meeting Room</a></div>
    <div class="trust"><span>Surat domisili gedung</span><span>Pembayaran online aman</span><span>Kebijakan refund jelas</span></div>
  </div>
  <div class="hero-media">
    <img src="assets/img/ruang-kantor-view.jpg" alt="Ruang kerja Adindra Office dengan pemandangan kota Jakarta" width="1600" height="1014" fetchpriority="high">
    <div class="hero-badge"><span class="icon" style="margin:0">📍</span><div><b>{C["building"]}</b><span class="small muted">{C["street"]}, Kuningan</span></div></div>
  </div>
</div></section>

<section class="section"><div class="container">
  <div class="center"><span class="eyebrow">Layanan Kami</span><h2>Pilih layanan sesuai kebutuhan bisnis Anda</h2>
  <p class="lead">Semua layanan memiliki harga dan ketentuan yang jelas, dan dapat dipesan langsung dari website ini.</p></div>
  <div class="grid g4" style="margin-top:36px">{cards}</div>
</div></section>

<section class="section alt"><div class="container split">
  <div>
    <span class="eyebrow">Mengapa Adindra Office</span>
    <h2>Alamat bergengsi, fasilitas lengkap, biaya efisien</h2>
    <p class="muted">Kami berlokasi di {C["building"]}, kompleks perkantoran dan komersial di koridor Jl. Prof. DR. Satrio, Kuningan, dekat kawasan Sudirman dan Rasuna Said.</p>
    {checklist(["Alamat bisnis resmi untuk legalitas &amp; korespondensi", "Ruang kerja fully furnished, langsung pakai", "Resepsionis profesional untuk tamu, surat, dan paket", "Internet cepat dan minuman gratis selama di lokasi", "Paket fleksibel: per jam, harian, bulanan, tahunan"])}
    <a class="btn btn-navy" href="tentang-kami.html">Tentang Kami</a>
  </div>
  <img src="assets/img/lobi-gedung.jpg" alt="Lobi gedung Ciputra World 2" loading="lazy" width="1400" height="888">
</div></section>

<section class="section"><div class="container">
  <div class="center"><span class="eyebrow">Paket Virtual Office</span><h2>Harga jelas, tanpa biaya tersembunyi</h2></div>
  <div style="margin-top:40px">{vo_plans()}</div>
  <p class="center small muted" style="margin-top:20px">Harga Meeting Room, Coworking, dan Konsultasi tersedia di halaman <a href="harga.html">Daftar Harga</a>.</p>
</div></section>

<section class="section alt"><div class="container">
  <div class="center"><span class="eyebrow">Cara Pemesanan</span><h2>Pesan dalam 4 langkah</h2></div>
  <div class="steps" style="margin-top:36px">
    <div class="step"><h3>Pilih layanan</h3><p class="muted">Pilih paket dan durasi di halaman pemesanan.</p></div>
    <div class="step"><h3>Isi data</h3><p class="muted">Lengkapi data pemesan dan setujui Syarat &amp; Ketentuan.</p></div>
    <div class="step"><h3>Bayar online</h3><p class="muted">Bayar melalui Virtual Account, QRIS, e-wallet, atau kartu.</p></div>
    <div class="step"><h3>Aktivasi</h3><p class="muted">Tim kami mengonfirmasi dan mengaktifkan layanan Anda.</p></div>
  </div>
</div></section>

<section class="section"><div class="container">
  <div class="center"><span class="eyebrow">Galeri</span><h2>Lihat lokasi dan fasilitas kami</h2></div>
  <div style="margin-top:36px">{gallery(GALLERY_MAIN)}</div>
</div></section>

<section class="section alt"><div class="container" style="max-width:860px">
  <div class="center"><span class="eyebrow">FAQ</span><h2>Pertanyaan yang sering diajukan</h2></div>
  <div style="margin-top:32px">{faq(FAQ_GENERAL[:5])}</div>
  <p class="center"><a href="faq.html">Lihat semua FAQ →</a></p>
</div></section>
{cta()}'''
    page("index.html", "Adindra Office – Virtual Office, Coworking & Meeting Room di Ciputra World 2 Jakarta",
         "Virtual office, coworking space, dan meeting room di Ciputra World 2, Kuningan, Jakarta Selatan. Harga transparan, pesan dan bayar online.",
         body)


FAQ_GENERAL = [
    ("Apa itu virtual office?", "Virtual office adalah layanan alamat bisnis resmi beserta fasilitas penunjang kantor (resepsionis, penerimaan surat, ruang kerja/meeting sesuai kuota) tanpa harus menyewa ruang kantor penuh."),
    ("Apakah alamat virtual office bisa dipakai untuk NIB dan legalitas usaha?", "Alamat dapat digunakan sebagai domisili usaha sesuai ketentuan gedung dan peraturan yang berlaku di wilayah DKI Jakarta. Kami menerbitkan surat keterangan domisili gedung setelah dokumen Anda diverifikasi. Kesesuaian zonasi dan KBLI usaha Anda tetap menjadi tanggung jawab pemohon; tim kami siap membantu mengecek sebelum Anda membayar."),
    ("Dokumen apa yang diperlukan untuk virtual office?", "KTP penanggung jawab, NPWP, dan akta pendirian/SK Kemenkumham (untuk badan usaha). Untuk usaha perorangan cukup KTP dan NPWP."),
    ("Bagaimana cara membayar?", "Setelah mengisi formulir pemesanan, Anda dapat membayar melalui Virtual Account bank, QRIS, e-wallet, atau kartu kredit/debit melalui mitra payment gateway berizin Bank Indonesia. Transfer bank manual juga tersedia."),
    ("Apakah bisa refund jika batal?", 'Bisa, sesuai <a href="kebijakan-refund.html">Kebijakan Pembatalan &amp; Refund</a>. Contohnya, pembatalan meeting room paling lambat 24 jam sebelum jadwal mendapat refund penuh.'),
    ("Berapa lama aktivasi virtual office?", "Maksimal 2 hari kerja setelah pembayaran diterima dan dokumen lengkap."),
    ("Apakah surat dan paket saya akan diberitahukan?", "Ya. Setiap surat/paket yang diterima akan kami informasikan melalui WhatsApp atau email, dan dapat diambil di resepsionis pada jam operasional."),
    ("Apakah meeting room bisa disewa oleh non-member?", "Bisa. Meeting room dapat disewa per jam oleh perusahaan maupun perorangan, sesuai ketersediaan jadwal."),
    ("Apakah tersedia faktur/invoice resmi?", f"Ya. Setiap pembayaran mendapat invoice atas nama {C['legal']}. Faktur pajak tersedia untuk pelanggan PKP sesuai ketentuan perpajakan."),
    ("Bagaimana jika saya ingin memperpanjang atau upgrade paket?", "Anda dapat memperpanjang atau upgrade kapan saja. Untuk upgrade, Anda cukup membayar selisih harga secara proporsional sisa masa layanan."),
]


def build_vo():
    body = page_hero("Virtual Office di Ciputra World 2 Jakarta",
                     "Alamat bisnis resmi lengkap dengan surat domisili gedung, resepsionis, dan penerimaan surat. Cocok untuk PT, CV, startup, UMKM, dan profesional.",
                     "Virtual Office") + f'''
<section class="section"><div class="container split">
  <div>
    <span class="eyebrow">Apa yang Anda dapatkan</span>
    <h2>Tampil profesional tanpa sewa kantor penuh</h2>
    <p class="muted">Gunakan alamat {C["building"]} di kartu nama, website, dan dokumen bisnis Anda. Tamu disambut resepsionis kami, surat dan paket kami terima atas nama perusahaan Anda, dan saat butuh ruang kerja atau meeting, fasilitasnya siap dipakai.</p>
    {checklist(["Alamat bisnis lengkap: " + C["building"] + ", " + C["unit"], "Surat keterangan domisili gedung", "Resepsionis &amp; layanan penerimaan tamu", "Penerimaan surat dan paket + notifikasi", "Kuota ruang kerja privat dan meeting room (sesuai paket)", "Konsultasi akuntansi &amp; perpajakan (sesuai paket)"])}
  </div>
  <img src="assets/img/pintu-adindra-office.jpg" alt="Pintu masuk Adindra Office" loading="lazy" width="900" height="900">
</div></section>

<section class="section alt" id="paket"><div class="container">
  <div class="center"><span class="eyebrow">Paket &amp; Harga</span><h2>Pilih paket virtual office</h2><p class="lead">Harga per tahun. {TAX_NOTE}</p></div>
  <div style="margin-top:40px">{vo_plans()}</div>
  <h3 style="margin-top:56px">Perbandingan lengkap</h3>
  {vo_table()}
</div></section>

<section class="section"><div class="container">
  <div class="center"><span class="eyebrow">Proses</span><h2>Cara berlangganan virtual office</h2></div>
  <div class="steps" style="margin-top:36px">
    <div class="step"><h3>Pilih paket</h3><p class="muted">Bronze, Silver, atau Gold, lalu isi formulir pemesanan.</p></div>
    <div class="step"><h3>Bayar online</h3><p class="muted">Bayar melalui VA, QRIS, e-wallet, atau kartu.</p></div>
    <div class="step"><h3>Kirim dokumen</h3><p class="muted">KTP, NPWP, dan akta/SK (untuk badan usaha) untuk verifikasi.</p></div>
    <div class="step"><h3>Aktif</h3><p class="muted">Alamat aktif dan surat domisili terbit maksimal 2 hari kerja.</p></div>
  </div>
  <div class="note" style="margin-top:28px"><b>Penting:</b> alamat virtual office tidak boleh digunakan untuk kegiatan yang melanggar hukum. Kami berhak menolak atau menghentikan layanan sesuai <a href="syarat-ketentuan.html">Syarat &amp; Ketentuan</a>.</div>
</div></section>

<section class="section alt"><div class="container" style="max-width:860px">
  <h2 class="center">FAQ Virtual Office</h2>
  {faq([FAQ_GENERAL[0], FAQ_GENERAL[1], FAQ_GENERAL[2], FAQ_GENERAL[5], FAQ_GENERAL[6], FAQ_GENERAL[9]])}
</div></section>
{cta("Mulai gunakan alamat bisnis Anda", "Pilih paket dan bayar online. Aktivasi maksimal 2 hari kerja setelah dokumen lengkap.")}'''
    page("virtual-office.html", "Virtual Office Jakarta Selatan – Ciputra World 2 | Adindra Office",
         "Virtual office di Ciputra World 2 Jakarta mulai Rp2 juta/tahun: alamat bisnis, surat domisili gedung, resepsionis, penerimaan surat.", body)


def build_cowork():
    body = page_hero("Coworking Space di Kuningan, Jakarta Selatan",
                     "Meja kerja siap pakai dengan internet cepat dan suasana profesional. Datang, buka laptop, langsung kerja.",
                     "Coworking Space") + f'''
<section class="section"><div class="container split">
  <img src="assets/img/area-kerja-bersama.jpg" alt="Area coworking Adindra Office" loading="lazy" width="900" height="900">
  <div>
    <span class="eyebrow">Fasilitas</span><h2>Semua yang Anda butuhkan untuk bekerja</h2>
    {checklist(["Meja &amp; kursi ergonomis (hot desk)", "Wi-Fi berkecepatan tinggi", "Stopkontak di setiap meja", "Minuman gratis (kopi, teh, air mineral)", "Akses resepsionis dan area tunggu tamu", "Diskon pemakaian meeting room untuk member bulanan", "Jam pemakaian: " + C["hours"]])}
  </div>
</div></section>
<section class="section alt"><div class="container">
  <div class="center"><span class="eyebrow">Harga</span><h2>Paket coworking</h2><p class="lead">{TAX_NOTE}</p></div>
  <div class="grid g2" style="margin-top:36px;max-width:860px;margin-left:auto;margin-right:auto">
    <div class="plan"><h3>Day Pass</h3><p class="muted small">Akses 1 hari kerja, cocok untuk pekerja lepas dan tamu.</p><p class="price">{rp(item("cw-day")["price"])}</p><p class="per">per hari</p>
      {checklist(["1 meja hot desk", "Wi-Fi &amp; minuman", "Berlaku pada tanggal yang dipilih"])}<a class="btn btn-navy btn-block" href="pesan.html?produk=cw-day">Pesan Day Pass</a></div>
    <div class="plan featured"><span class="tag">HEMAT</span><h3>Membership Bulanan</h3><p class="muted small">Akses setiap hari kerja selama 1 bulan.</p><p class="price">{rp(item("cw-month")["price"])}</p><p class="per">per bulan</p>
      {checklist(["Akses hot desk setiap hari kerja", "Wi-Fi &amp; minuman", "Diskon meeting room", "Penerimaan paket pribadi"])}<a class="btn btn-primary btn-block" href="pesan.html?produk=cw-month">Pesan Membership</a></div>
  </div>
</div></section>
<section class="section"><div class="container" style="max-width:860px"><h2 class="center">FAQ Coworking</h2>
{faq([("Apakah perlu booking dulu?", "Disarankan memesan minimal 1 hari sebelumnya agar meja tersedia. Pemesanan dan pembayaran dapat dilakukan langsung dari halaman Pesan."),
      ("Bisakah membawa tamu?", "Bisa, tamu dapat menunggu di area lobi. Untuk pertemuan, gunakan meeting room agar lebih privat."),
      ("Bagaimana jika berhalangan hadir?", 'Day pass dapat dijadwalkan ulang paling lambat H-1. Lihat <a href="kebijakan-refund.html">Kebijakan Refund</a>.')])}
</div></section>
{cta()}'''
    page("coworking-space.html", "Coworking Space Kuningan Jakarta – Day Pass & Bulanan | Adindra Office",
         "Coworking space di Ciputra World 2, Kuningan, Jakarta Selatan. Day pass dan membership bulanan dengan Wi-Fi cepat dan minuman gratis.", body)


def build_meeting():
    body = page_hero("Sewa Meeting Room per Jam",
                     "Ruang rapat privat dan representatif untuk meeting klien, interview, presentasi, dan training di Ciputra World 2 Jakarta.",
                     "Meeting Room") + f'''
<section class="section"><div class="container split">
  <div>
    <span class="eyebrow">Spesifikasi</span><h2>Ruang meeting siap pakai</h2>
    <div class="table-wrap"><table class="price-table"><tbody>
      <tr><th>Kapasitas</th><td>[KAPASITAS, mis. 4–8 orang]</td></tr>
      <tr><th>Fasilitas</th><td>Meja rapat, kursi, layar/TV presentasi [konfirmasi], whiteboard, Wi-Fi, AC</td></tr>
      <tr><th>Termasuk</th><td>Air mineral, kopi/teh, sambutan tamu oleh resepsionis</td></tr>
      <tr><th>Jam pemakaian</th><td>{C["hours"]}</td></tr>
      <tr><th>Minimal sewa</th><td>1 jam</td></tr>
    </tbody></table></div>
  </div>
  <img src="assets/img/ruang-kerja-privat.jpg" alt="Ruang meeting Adindra Office" loading="lazy" width="900" height="900">
</div></section>
<section class="section alt"><div class="container" style="max-width:900px">
  <div class="center"><span class="eyebrow">Harga</span><h2>Tarif meeting room</h2><p class="lead">{TAX_NOTE}</p></div>
  {price_rows("Meeting Room")}
  <div class="info" style="margin-top:20px">Pembatalan paling lambat 24 jam sebelum jadwal mendapat refund penuh atau dapat dijadwalkan ulang. Detail di <a href="kebijakan-refund.html">Kebijakan Pembatalan &amp; Refund</a>.</div>
</div></section>
<section class="section"><div class="container" style="max-width:860px"><h2 class="center">FAQ Meeting Room</h2>
{faq([FAQ_GENERAL[7], ("Bagaimana cara memastikan jadwal tersedia?", "Pilih tanggal dan jam di formulir pemesanan. Tim kami mengonfirmasi ketersediaan sebelum pembayaran diproses; jika jadwal penuh, Anda dapat memilih jadwal lain atau mendapat refund penuh."),
      ("Apakah bisa menambah durasi saat sedang meeting?", "Bisa, jika jadwal berikutnya kosong. Tambahan durasi ditagihkan sesuai tarif per jam.")])}
</div></section>
{cta("Booking meeting room sekarang", "Pilih tanggal dan jam, lalu bayar online. Konfirmasi dikirim melalui WhatsApp dan email.")}'''
    page("meeting-room.html", "Sewa Meeting Room per Jam di Kuningan Jakarta | Adindra Office",
         "Sewa meeting room per jam di Ciputra World 2 Jakarta untuk meeting klien, interview, dan presentasi. Pesan dan bayar online.", body)


def build_bf():
    body = page_hero("Konsultasi Akuntansi & Perpajakan",
                     "Pendampingan pembukuan, laporan keuangan, dan kepatuhan pajak untuk UMKM, startup, dan perusahaan.",
                     "Konsultasi Akuntansi &amp; Pajak") + f'''
<section class="section"><div class="container split">
  <div>
    <span class="eyebrow">Lingkup layanan</span><h2>Fondasi keuangan yang rapi untuk bisnis Anda</h2>
    {checklist(["Konsultasi pembukuan dan penyusunan laporan keuangan", "Konsultasi kewajiban perpajakan badan dan perorangan (PPh, PPN)", "Pendampingan pelaporan SPT", "Training dasar akuntansi dan perpajakan untuk tim Anda", "Coaching pengelolaan bisnis untuk pemilik usaha"])}
    <div class="note"><b>Catatan:</b> layanan ini adalah jasa konsultasi akuntansi dan perpajakan. Kami <b>tidak</b> menawarkan produk investasi, pinjaman, penghimpunan dana, atau pengelolaan dana nasabah.</div>
  </div>
  <img src="assets/img/adindra-co.jpg" alt="Ruang konsultasi" loading="lazy" width="900" height="900">
</div></section>
<section class="section alt"><div class="container" style="max-width:900px">
  <div class="center"><span class="eyebrow">Harga</span><h2>Tarif konsultasi</h2><p class="lead">{TAX_NOTE}</p></div>
  {price_rows("Konsultasi Akuntansi & Pajak")}
  <p class="small muted" style="margin-top:14px">Konsultasi akuntansi dan perpajakan juga sudah termasuk dalam paket Virtual Office Silver dan Gold. Untuk kebutuhan berkelanjutan (bulanan), hubungi kami untuk penawaran tertulis.</p>
</div></section>
{cta("Jadwalkan sesi konsultasi", "Pilih jadwal, bayar online, dan konsultan kami akan menghubungi Anda.")}'''
    page("konsultasi-bisnis.html", "Konsultasi Akuntansi & Perpajakan Jakarta | Adindra Office",
         "Jasa konsultasi akuntansi, laporan keuangan, dan perpajakan untuk UMKM dan perusahaan di Ciputra World 2 Jakarta.", body)


def build_harga():
    body = page_hero("Daftar Harga Layanan", f"Semua harga dalam Rupiah. {TAX_NOTE}", "Harga") + f'''
<section class="section"><div class="container">
  <h2>Virtual Office</h2>
  {vo_plans()}
  <div style="margin-top:32px">{vo_table()}</div>
</div></section>
<section class="section alt"><div class="container" style="max-width:960px">
  <h2>Meeting Room</h2>{price_rows("Meeting Room")}
  <h2 style="margin-top:48px">Coworking Space</h2>{price_rows("Coworking Space")}
  <h2 style="margin-top:48px">Konsultasi Akuntansi &amp; Pajak</h2>{price_rows("Konsultasi Akuntansi & Pajak")}
  <div class="info" style="margin-top:32px">Pembayaran diproses melalui mitra payment gateway berizin Bank Indonesia (Virtual Account, QRIS, e-wallet, kartu kredit/debit) atau transfer bank ke rekening atas nama <b>{C["legal"]}</b>. Ketentuan pembatalan: <a href="kebijakan-refund.html">Kebijakan Pembatalan &amp; Refund</a>.</div>
</div></section>
{cta()}'''
    page("harga.html", "Daftar Harga Virtual Office, Meeting Room & Coworking | Adindra Office",
         "Daftar harga lengkap virtual office, meeting room, coworking space, dan konsultasi di Adindra Office, Ciputra World 2 Jakarta.", body)


def build_about():
    body = page_hero("Tentang Adindra Office",
                     "Ekosistem ruang kerja dan layanan penunjang bisnis di Ciputra World 2 Jakarta.", "Tentang Kami") + f'''
<section class="section"><div class="container split">
  <div>
    <span class="eyebrow">Profil perusahaan</span><h2>Lebih dari sekadar tempat bekerja</h2>
    <p>{C["brand"]} menyediakan virtual office, coworking space, meeting room, dan konsultasi akuntansi &amp; perpajakan bagi profesional, entrepreneur, startup, UMKM, dan perusahaan yang sedang berkembang.</p>
    <p>Kami percaya tempat bekerja berperan penting dalam membangun citra, produktivitas, dan perkembangan bisnis. Karena itu kami menghadirkan ruang, fasilitas, dan layanan profesional dalam satu lokasi strategis, dengan harga yang transparan dan proses yang mudah.</p>
    <p>{C["brand"]} dioperasikan oleh <b>{C["legal"]}</b>, badan usaha yang terdaftar dengan NIB <b>{C["nib"]}</b>.</p>
  </div>
  <img src="assets/img/logo-dinding.jpg" alt="Resepsionis Adindra Office" loading="lazy" width="900" height="900">
</div></section>
<section class="section alt"><div class="container">
  <div class="grid g4">
    <div class="card"><div class="icon">🏢</div><h3>Lokasi strategis</h3><p class="muted">{C["building"]}, Kuningan, dekat Sudirman, Rasuna Said, dan pusat bisnis Jakarta Selatan.</p></div>
    <div class="card"><div class="icon">🪑</div><h3>Fully furnished</h3><p class="muted">Ruang kerja dan meeting room siap pakai tanpa biaya setup kantor.</p></div>
    <div class="card"><div class="icon">🤝</div><h3>Layanan terintegrasi</h3><p class="muted">Ruang kerja, alamat bisnis, dan konsultasi keuangan dalam satu tempat.</p></div>
    <div class="card"><div class="icon">💳</div><h3>Transparan</h3><p class="muted">Harga, syarat, dan kebijakan refund dipublikasikan secara terbuka.</p></div>
  </div>
</div></section>
<section class="section"><div class="container">
  <h2>Informasi legal perusahaan</h2>{MERCHANT_BLOCK}
</div></section>
<section class="section alt"><div class="container"><h2 class="center">Galeri</h2>{gallery(GALLERY_MAIN)}</div></section>
{cta()}'''
    page("tentang-kami.html", "Tentang Kami | Adindra Office", f"Profil {C['brand']}, penyedia virtual office, coworking, dan meeting room di Ciputra World 2 Jakarta.", body)


def build_faq():
    body = page_hero("Pertanyaan yang Sering Diajukan", "Belum menemukan jawaban? Hubungi kami melalui WhatsApp atau email.", "FAQ") + f'''
<section class="section"><div class="container" style="max-width:860px">{faq(FAQ_GENERAL)}</div></section>{cta()}'''
    page("faq.html", "FAQ | Adindra Office", "Jawaban atas pertanyaan umum seputar virtual office, coworking, meeting room, pembayaran, dan refund di Adindra Office.", body)


def build_contact():
    q = "Ciputra+World+2+Jakarta"
    body = page_hero("Hubungi Kami", "Kami siap membantu memilih layanan yang paling sesuai. Kunjungan lokasi dapat dijadwalkan terlebih dahulu.", "Kontak") + f'''
<section class="section"><div class="container split" style="align-items:start">
  <div>
    <h2>Informasi kontak</h2>{MERCHANT_BLOCK}
    <div class="btn-row" style="margin-top:20px"><a class="btn btn-primary" href="https://wa.me/{C["wa"]}" target="_blank" rel="noopener">Chat WhatsApp</a><a class="btn btn-outline" href="{C["maps"]}" target="_blank" rel="noopener">Buka di Google Maps</a></div>
  </div>
  <div class="card">
    <h2 style="font-size:1.5rem">Kirim pesan / jadwalkan kunjungan</h2>
    <form class="form" id="contact-form">
      <div class="row"><div><label for="cn">Nama lengkap <span class="req">*</span></label><input id="cn" name="nama" required></div>
      <div><label for="ce">Email <span class="req">*</span></label><input id="ce" name="email" type="email" required></div></div>
      <div class="row"><div><label for="cp">No. WhatsApp <span class="req">*</span></label><input id="cp" name="wa" type="tel" required></div>
      <div><label for="cs">Topik</label><select id="cs" name="topik"><option>Virtual Office</option><option>Coworking Space</option><option>Meeting Room</option><option>Konsultasi Akuntansi &amp; Pajak</option><option>Jadwalkan kunjungan</option><option>Lainnya</option></select></div></div>
      <div><label for="cm">Pesan</label><textarea id="cm" name="pesan"></textarea></div>
      <button class="btn btn-navy" type="submit">Kirim via WhatsApp</button>
      <p class="small muted" style="margin:0">Data Anda diproses sesuai <a href="kebijakan-privasi.html">Kebijakan Privasi</a>.</p>
    </form>
  </div>
</div></section>
<section class="section tight"><div class="container">
  <iframe class="map" title="Peta lokasi {C["building"]}" loading="lazy" referrerpolicy="no-referrer-when-downgrade" src="https://www.google.com/maps?q={q}&output=embed"></iframe>
</div></section>'''
    page("kontak.html", "Kontak | Adindra Office", f"Alamat, telepon, email, dan peta lokasi {C['brand']} di {C['building']}.", body)


def build_order():
    groups = {}
    for p in CATALOG:
        groups.setdefault(p["group"], []).append(p)
    opts = "".join(
        f'<optgroup label="{g}">' + "".join(f'<option value="{p["id"]}">{p["name"]} – {rp(p["price"])}/{p["unit"]}</option>' for p in ps) + "</optgroup>"
        for g, ps in groups.items())
    body = page_hero("Pesan Layanan", "Isi formulir di bawah ini. Total harga dihitung otomatis sebelum Anda melanjutkan ke pembayaran.", "Pesan") + f'''
<section class="section"><div class="container order-grid">
  <form class="card form" id="order-form" novalidate>
    <h2 style="font-size:1.4rem;margin:0">1. Pilih layanan</h2>
    <div><label for="produk">Layanan <span class="req">*</span></label><select id="produk" name="produk" required>{opts}</select></div>
    <div class="row">
      <div><label for="qty" id="qty-label">Durasi</label><input id="qty" name="qty" type="number" min="1" value="1" required></div>
      <div><label for="tanggal">Tanggal mulai / tanggal pemakaian <span class="req">*</span></label><input id="tanggal" name="tanggal" type="date" required></div>
    </div>
    <div id="jam-wrap" class="hidden"><label for="jam">Jam mulai <span class="req">*</span></label><input id="jam" name="jam" type="time" min="08:00" max="17:00" value="09:00"></div>

    <h2 style="font-size:1.4rem;margin:12px 0 0">2. Data pemesan</h2>
    <div class="row"><div><label for="nama">Nama lengkap <span class="req">*</span></label><input id="nama" name="nama" required autocomplete="name"></div>
    <div><label for="perusahaan">Nama perusahaan / usaha</label><input id="perusahaan" name="perusahaan" autocomplete="organization"></div></div>
    <div class="row"><div><label for="email">Email <span class="req">*</span></label><input id="email" name="email" type="email" required autocomplete="email"></div>
    <div><label for="wa">No. WhatsApp <span class="req">*</span></label><input id="wa" name="wa" type="tel" required autocomplete="tel" placeholder="08xxxxxxxxxx"></div></div>
    <div><label for="catatan">Catatan</label><textarea id="catatan" name="catatan" placeholder="mis. jumlah peserta meeting, kebutuhan khusus"></textarea></div>

    <h2 style="font-size:1.4rem;margin:12px 0 0">3. Persetujuan</h2>
    <label class="check"><input type="checkbox" id="setuju" required> <span>Saya telah membaca dan menyetujui <a href="syarat-ketentuan.html" target="_blank">Syarat &amp; Ketentuan</a>, <a href="kebijakan-refund.html" target="_blank">Kebijakan Pembatalan &amp; Refund</a>, dan <a href="kebijakan-privasi.html" target="_blank">Kebijakan Privasi</a>.</span></label>
    <p id="form-error" class="note hidden" role="alert"></p>
    <button class="btn btn-primary btn-block" type="submit" id="pay-btn">Lanjut ke Pembayaran</button>
  </form>

  <aside class="summary">
    <div class="card">
      <h2 style="font-size:1.3rem">Ringkasan pesanan</h2>
      <dl>
        <dt>Layanan</dt><dd id="s-name">–</dd>
        <dt>Harga satuan</dt><dd id="s-price">–</dd>
        <dt>Jumlah</dt><dd id="s-qty">–</dd>
      </dl>
      <div class="summary total" style="position:static;display:flex;justify-content:space-between"><span>Total</span><span id="s-total">–</span></div>
      <p class="small muted" style="margin-top:12px">{TAX_NOTE}</p>
      <h3 style="font-size:1rem;margin-top:18px">Metode pembayaran</h3>
      <div class="pay-methods"><span>Virtual Account</span><span>QRIS</span><span>E-Wallet</span><span>Kartu Kredit/Debit</span><span>Transfer Bank</span></div>
      <p class="small muted" style="margin-top:12px">Pembayaran diproses oleh mitra payment gateway berizin Bank Indonesia. Kami tidak menyimpan data kartu Anda.</p>
    </div>
    <div id="order-done" class="success hidden" style="margin-top:20px">
      <h3>Pesanan tercatat ✓</h3>
      <p>Nomor pesanan: <b id="order-id"></b></p>
      <p class="small">Jika halaman pembayaran tidak terbuka otomatis, klik tombol di bawah untuk mengirim pesanan ke tim kami. Tautan pembayaran/invoice akan dikirim ke WhatsApp dan email Anda.</p>
      <a class="btn btn-primary btn-block" id="order-wa" target="_blank" rel="noopener" href="#">Kirim pesanan via WhatsApp</a>
    </div>
  </aside>
</div></section>'''
    page("pesan.html", "Pesan Layanan | Adindra Office", "Formulir pemesanan virtual office, meeting room, coworking, dan konsultasi Adindra Office dengan pembayaran online.",
         body, scripts='\n<script src="assets/js/catalog.js"></script>\n<script src="assets/js/order.js"></script>')


def build_thanks():
    body = page_hero("Terima Kasih, Pembayaran Anda Sedang Diproses",
                     "Konfirmasi pembayaran dan detail aktivasi akan dikirim ke email dan WhatsApp Anda.", "Terima Kasih") + f'''
<section class="section"><div class="container" style="max-width:760px">
  <div class="card">
    <h2>Langkah berikutnya</h2>
    <ol>
      <li>Simpan bukti pembayaran dari payment gateway.</li>
      <li>Untuk Virtual Office: kirim foto KTP, NPWP, dan akta/SK (badan usaha) ke <a href="mailto:{C["email"]}">{C["email"]}</a> atau WhatsApp kami.</li>
      <li>Tim kami mengonfirmasi pesanan dalam 1×24 jam kerja.</li>
    </ol>
    <div class="btn-row"><a class="btn btn-primary" href="https://wa.me/{C["wa"]}" target="_blank" rel="noopener">Hubungi via WhatsApp</a><a class="btn btn-outline" href="index.html">Kembali ke Beranda</a></div>
  </div>
</div></section>'''
    page("terima-kasih.html", "Terima Kasih | Adindra Office", "Konfirmasi pesanan Adindra Office.", body)


def legal(fname, title, crumb, desc, content):
    body = page_hero(title, f"Terakhir diperbarui: {UPDATED}", crumb) + f'''
<section class="section"><div class="container legal">{content}</div></section>'''
    page(fname, f"{title} | Adindra Office", desc, body)


def build_legal():
    legal("syarat-ketentuan.html", "Syarat & Ketentuan", "Syarat &amp; Ketentuan",
          "Syarat dan ketentuan penggunaan layanan Adindra Office.", f'''
<p>Syarat &amp; Ketentuan ini mengatur pemesanan dan penggunaan layanan {C["brand"]} yang dioperasikan oleh <b>{C["legal"]}</b> ("Kami"). Dengan melakukan pemesanan atau pembayaran, Anda ("Pelanggan") menyatakan telah membaca, memahami, dan menyetujui seluruh ketentuan ini.</p>
<h2>1. Identitas penyedia layanan</h2>{MERCHANT_BLOCK}
<h2>2. Layanan</h2>
<ol>
<li><b>Virtual Office</b>: penggunaan alamat bisnis di {C["building"]}, surat keterangan domisili gedung, layanan resepsionis, penerimaan surat/paket, serta fasilitas lain sesuai paket yang dipilih.</li>
<li><b>Coworking Space</b>: penggunaan meja kerja bersama (hot desk) pada jam operasional sesuai paket (harian atau bulanan).</li>
<li><b>Meeting Room</b>: penggunaan ruang rapat privat berdasarkan jadwal dan durasi yang dipesan.</li>
<li><b>Konsultasi Akuntansi &amp; Perpajakan</b>: jasa konsultasi profesional. Layanan ini bukan produk investasi, pinjaman, atau pengelolaan dana, dan hasil konsultasi bukan jaminan atas keputusan otoritas pajak.</li>
</ol>
<h2>3. Pemesanan</h2>
<ol>
<li>Pemesanan dilakukan melalui formulir di website, WhatsApp, atau email resmi Kami.</li>
<li>Pelanggan wajib memberikan data yang benar dan lengkap. Pesanan dianggap sah setelah pembayaran diterima dan dikonfirmasi oleh Kami.</li>
<li>Pemesanan meeting room dan coworking bergantung pada ketersediaan jadwal. Jika jadwal yang dipilih tidak tersedia, Kami akan menawarkan jadwal pengganti atau mengembalikan dana secara penuh.</li>
</ol>
<h2>4. Harga dan pembayaran</h2>
<ol>
<li>Harga yang berlaku adalah harga yang tercantum di website pada saat pemesanan, dalam mata uang Rupiah. {TAX_NOTE}</li>
<li>Pembayaran dapat dilakukan melalui Virtual Account, QRIS, e-wallet, kartu kredit/debit melalui mitra payment gateway berizin Bank Indonesia, atau transfer bank ke rekening atas nama {C["legal"]}. Kami tidak pernah meminta pembayaran ke rekening pribadi.</li>
<li>Invoice/bukti pembayaran resmi dikirim ke email Pelanggan.</li>
<li>Biaya layanan yang dikenakan oleh bank atau penyedia pembayaran (jika ada) ditampilkan sebelum pembayaran dilakukan.</li>
</ol>
<h2>5. Ketentuan khusus Virtual Office</h2>
<ol>
<li>Aktivasi dilakukan maksimal 2 (dua) hari kerja setelah pembayaran diterima dan dokumen lengkap: KTP penanggung jawab, NPWP, dan akta pendirian/SK Kemenkumham untuk badan usaha.</li>
<li>Kami berhak menolak permohonan apabila dokumen tidak valid atau kegiatan usaha bertentangan dengan hukum, kesusilaan, atau ketentuan gedung. Dalam hal penolakan sebelum aktivasi, dana dikembalikan penuh.</li>
<li>Alamat dilarang digunakan untuk kegiatan yang melanggar hukum, termasuk penipuan, perjudian, investasi ilegal, pinjaman online ilegal, atau kegiatan lain yang dilarang peraturan perundang-undangan. Pelanggaran mengakibatkan penghentian layanan tanpa pengembalian dana dan dapat dilaporkan kepada pihak berwenang.</li>
<li>Kesesuaian zonasi dan KBLI usaha Pelanggan untuk keperluan perizinan (OSS) merupakan tanggung jawab Pelanggan.</li>
<li>Setelah masa layanan berakhir dan tidak diperpanjang, Pelanggan wajib menghentikan penggunaan alamat dan memperbarui domisili usahanya dalam waktu 30 hari. Surat/paket yang diterima setelah masa layanan berakhir akan dikembalikan kepada pengirim.</li>
<li>Kuota jam (private hour/meeting room) berlaku selama masa paket, tidak dapat diuangkan, dan sisa kuota tidak dapat diakumulasikan ke periode berikutnya.</li>
</ol>
<h2>6. Tata tertib penggunaan ruang</h2>
<ul>
<li>Pelanggan wajib mematuhi peraturan gedung {C["building"]}, menjaga kebersihan, dan tidak mengganggu pengguna lain.</li>
<li>Dilarang merokok, membawa barang berbahaya, atau melakukan kegiatan yang melanggar hukum di area Kami.</li>
<li>Kerusakan fasilitas akibat kelalaian Pelanggan menjadi tanggung jawab Pelanggan.</li>
<li>Pemakaian melebihi durasi yang dipesan dikenakan biaya tambahan sesuai tarif yang berlaku.</li>
</ul>
<h2>7. Pembatalan dan pengembalian dana</h2>
<p>Pembatalan, penjadwalan ulang, dan pengembalian dana diatur dalam <a href="kebijakan-refund.html">Kebijakan Pembatalan &amp; Refund</a> yang merupakan bagian tidak terpisahkan dari Syarat &amp; Ketentuan ini.</p>
<h2>8. Batasan tanggung jawab</h2>
<ol>
<li>Kami tidak bertanggung jawab atas kehilangan barang pribadi Pelanggan di area bersama.</li>
<li>Tanggung jawab Kami atas kerugian yang timbul dari layanan terbatas pada nilai pembayaran untuk layanan yang bersangkutan.</li>
<li>Kami tidak bertanggung jawab atas keterlambatan atau kegagalan layanan akibat keadaan kahar (force majeure), termasuk bencana alam, gangguan listrik/internet dari penyedia, kebijakan pemerintah, atau penutupan gedung.</li>
</ol>
<h2>9. Data pribadi</h2>
<p>Pengolahan data pribadi Pelanggan dilakukan sesuai <a href="kebijakan-privasi.html">Kebijakan Privasi</a> dan Undang-Undang Nomor 27 Tahun 2022 tentang Pelindungan Data Pribadi.</p>
<h2>10. Perubahan ketentuan</h2>
<p>Kami dapat mengubah Syarat &amp; Ketentuan ini sewaktu-waktu. Perubahan berlaku sejak dipublikasikan di website dan tidak berlaku surut terhadap pesanan yang sudah dibayar.</p>
<h2>11. Hukum yang berlaku dan penyelesaian sengketa</h2>
<p>Syarat &amp; Ketentuan ini tunduk pada hukum Republik Indonesia. Sengketa diselesaikan secara musyawarah; apabila tidak tercapai kesepakatan dalam 30 hari, diselesaikan melalui Pengadilan Negeri Jakarta Selatan.</p>
<h2>12. Kontak</h2>
<p>Pertanyaan dan keluhan dapat disampaikan ke <a href="mailto:{C["email"]}">{C["email"]}</a> atau WhatsApp {C["phone"]}. Kami menanggapi keluhan paling lambat 2 hari kerja.</p>''')

    legal("kebijakan-privasi.html", "Kebijakan Privasi", "Kebijakan Privasi",
          "Kebijakan privasi dan pelindungan data pribadi Adindra Office.", f'''
<p>{C["legal"]} ("Kami"), selaku pengelola {C["brand"]}, berkomitmen melindungi data pribadi Anda sesuai Undang-Undang Nomor 27 Tahun 2022 tentang Pelindungan Data Pribadi (UU PDP). Kebijakan ini menjelaskan data apa yang Kami kumpulkan, untuk apa, dan bagaimana Anda dapat menggunakan hak Anda.</p>
<h2>1. Data yang Kami kumpulkan</h2>
<ul>
<li><b>Data identitas &amp; kontak</b>: nama, email, nomor telepon/WhatsApp, nama perusahaan.</li>
<li><b>Dokumen verifikasi</b> (khusus Virtual Office): KTP, NPWP, akta pendirian/SK Kemenkumham.</li>
<li><b>Data transaksi</b>: layanan yang dipesan, nominal, waktu, dan status pembayaran. Data kartu dan rekening diproses langsung oleh mitra payment gateway; Kami <b>tidak</b> menyimpan nomor kartu Anda.</li>
<li><b>Data teknis</b>: alamat IP, jenis perangkat, dan statistik kunjungan website yang dikumpulkan secara agregat.</li>
</ul>
<h2>2. Tujuan penggunaan data</h2>
<ul>
<li>Memproses pemesanan, pembayaran, invoice, dan aktivasi layanan.</li>
<li>Menerbitkan surat keterangan domisili dan memenuhi kewajiban verifikasi pelanggan (KYC).</li>
<li>Mengirim notifikasi surat/paket, jadwal, dan informasi layanan.</li>
<li>Memenuhi kewajiban hukum, termasuk perpajakan dan permintaan instansi berwenang.</li>
<li>Mengirim informasi promosi, hanya dengan persetujuan Anda dan dapat dihentikan kapan saja.</li>
</ul>
<h2>3. Dasar pemrosesan</h2>
<p>Kami memproses data berdasarkan pelaksanaan perjanjian layanan dengan Anda, persetujuan Anda, serta pemenuhan kewajiban hukum.</p>
<h2>4. Berbagi data dengan pihak ketiga</h2>
<p>Kami tidak menjual data pribadi Anda. Data hanya dibagikan seperlunya kepada:</p>
<ul>
<li>Mitra payment gateway dan bank untuk memproses pembayaran;</li>
<li>Pengelola gedung {C["building"]} untuk keperluan akses dan domisili;</li>
<li>Instansi pemerintah apabila diwajibkan oleh peraturan perundang-undangan.</li>
</ul>
<h2>5. Penyimpanan dan keamanan</h2>
<p>Data disimpan selama Anda menjadi pelanggan dan paling lama 5 tahun setelah layanan berakhir untuk keperluan hukum dan perpajakan, kemudian dihapus atau dianonimkan. Kami menerapkan pengamanan teknis dan organisasi yang wajar, termasuk koneksi terenkripsi (HTTPS) dan pembatasan akses dokumen.</p>
<h2>6. Hak Anda</h2>
<p>Sesuai UU PDP, Anda berhak mengakses, memperbaiki, meminta salinan, menarik persetujuan, dan meminta penghapusan data pribadi Anda (dengan memperhatikan kewajiban penyimpanan menurut hukum). Ajukan permintaan ke <a href="mailto:{C["email"]}">{C["email"]}</a>; Kami menanggapi paling lambat 3 x 24 jam kerja.</p>
<h2>7. Cookie</h2>
<p>Website ini dapat menggunakan cookie dan layanan pihak ketiga (seperti Google Maps dan Google Fonts) untuk menampilkan konten. Anda dapat menonaktifkan cookie melalui pengaturan peramban.</p>
<h2>8. Perubahan kebijakan</h2>
<p>Perubahan Kebijakan Privasi akan dipublikasikan di halaman ini dengan tanggal pembaruan terbaru.</p>
<h2>9. Kontak</h2>{MERCHANT_BLOCK}''')

    legal("kebijakan-refund.html", "Kebijakan Pembatalan & Refund", "Kebijakan Refund",
          "Ketentuan pembatalan, penjadwalan ulang, dan pengembalian dana layanan Adindra Office.", f'''
<p>Kebijakan ini menjelaskan ketentuan pembatalan, penjadwalan ulang, dan pengembalian dana (refund) untuk seluruh layanan {C["brand"]} ({C["legal"]}).</p>
<h2>1. Ringkasan</h2>
<div class="table-wrap"><table class="price-table">
<thead><tr><th>Layanan</th><th>Refund penuh</th><th>Tidak dapat direfund</th></tr></thead>
<tbody>
<tr><td>Meeting Room</td><td>Dibatalkan ≥ 24 jam sebelum jadwal</td><td>Dibatalkan &lt; 24 jam sebelum jadwal atau tidak hadir (dapat dijadwalkan ulang 1 kali, paling lambat 7 hari)</td></tr>
<tr><td>Coworking Day Pass</td><td>Dibatalkan paling lambat H-1</td><td>Pada hari pemakaian atau tidak hadir</td></tr>
<tr><td>Coworking Bulanan</td><td>Dibatalkan sebelum tanggal mulai</td><td>Setelah masa membership dimulai</td></tr>
<tr><td>Virtual Office</td><td>Sebelum aktivasi (sebelum surat domisili terbit), atau permohonan ditolak oleh Kami</td><td>Setelah aktivasi / surat domisili terbit</td></tr>
<tr><td>Konsultasi</td><td>Dibatalkan ≥ 24 jam sebelum jadwal</td><td>Dibatalkan &lt; 24 jam atau tidak hadir (dapat dijadwalkan ulang 1 kali)</td></tr>
</tbody></table></div>
<h2>2. Kondisi refund penuh tanpa potongan</h2>
<ul>
<li>Layanan tidak dapat Kami sediakan (jadwal penuh, ruang tidak tersedia, atau permohonan Virtual Office ditolak);</li>
<li>Pembayaran ganda atau kelebihan pembayaran;</li>
<li>Gangguan fasilitas dari pihak Kami yang membuat layanan tidak dapat digunakan.</li>
</ul>
<h2>3. Penjadwalan ulang</h2>
<p>Meeting room, day pass, dan sesi konsultasi dapat dijadwalkan ulang tanpa biaya apabila diajukan paling lambat 24 jam sebelum jadwal, sesuai ketersediaan.</p>
<h2>4. Cara mengajukan pembatalan/refund</h2>
<ol>
<li>Kirim email ke <a href="mailto:{C["email"]}">{C["email"]}</a> atau WhatsApp {C["phone"]} dengan menyertakan nomor pesanan, nama pemesan, dan alasan pembatalan.</li>
<li>Kami memverifikasi pengajuan paling lambat 2 hari kerja.</li>
<li>Refund yang disetujui dikembalikan melalui metode pembayaran semula atau ke rekening atas nama pemesan dalam 7–14 hari kerja, tergantung proses bank/penyedia pembayaran.</li>
</ol>
<h2>5. Ketentuan lain</h2>
<ul>
<li>Biaya transaksi pihak ketiga yang tidak dapat ditarik kembali (jika ada) dapat dipotong dari nominal refund, kecuali pembatalan disebabkan oleh pihak Kami.</li>
<li>Layanan yang dihentikan karena pelanggaran <a href="syarat-ketentuan.html">Syarat &amp; Ketentuan</a> tidak berhak atas refund.</li>
<li>Kuota jam yang tidak terpakai pada paket Virtual Office tidak dapat diuangkan.</li>
</ul>
<h2>6. Kontak</h2>{MERCHANT_BLOCK}''')


def build_misc():
    pages = ["index.html", "virtual-office.html", "coworking-space.html", "meeting-room.html", "konsultasi-bisnis.html",
             "harga.html", "tentang-kami.html", "faq.html", "kontak.html", "pesan.html",
             "syarat-ketentuan.html", "kebijakan-privasi.html", "kebijakan-refund.html"]
    urls = "".join(f"<url><loc>{C['domain']}/{'' if p == 'index.html' else p}</loc></url>" for p in pages)
    (OUT / "sitemap.xml").write_text(
        f'<?xml version="1.0" encoding="UTF-8"?><urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">{urls}</urlset>\n')
    (OUT / "robots.txt").write_text(f"User-agent: *\nDisallow: /terima-kasih.html\nSitemap: {C['domain']}/sitemap.xml\n")
    cat = [{k: p[k] for k in ("id", "group", "name", "price", "unit", "qty_label", "max", "pay_link")} for p in CATALOG]
    (OUT / "assets/js/catalog.js").write_text(
        "/* Dibuat otomatis oleh build.py — ubah harga & tautan pembayaran di build.py */\n"
        f"window.ADINDRA = {json.dumps({'wa': C['wa'], 'email': C['email'], 'catalog': cat}, ensure_ascii=False, indent=1)};\n",
        encoding="utf-8")
    (OUT / "404.html").write_text("")  # diisi di bawah
    body = page_hero("Halaman tidak ditemukan", "Maaf, halaman yang Anda cari tidak tersedia.", "404") + \
        '<section class="section"><div class="container center"><a class="btn btn-primary" href="index.html">Kembali ke Beranda</a></div></section>'
    page("404.html", "Halaman tidak ditemukan | Adindra Office", "Halaman tidak ditemukan.", body)


if __name__ == "__main__":
    (OUT / "assets/js").mkdir(parents=True, exist_ok=True)
    build_index(); build_vo(); build_cowork(); build_meeting(); build_bf(); build_harga()
    build_about(); build_faq(); build_contact(); build_order(); build_thanks(); build_legal(); build_misc()
    print("Selesai:", ", ".join(sorted(p.name for p in OUT.glob("*.html"))))

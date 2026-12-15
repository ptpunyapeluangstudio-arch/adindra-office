#!/usr/bin/env python3
"""
Generator website statis Adindra Office.

Konten diambil dari folder content/ (bisa diedit lewat dashboard admin /admin
atau langsung di GitHub):
  content/pengaturan/perusahaan.yml   data perusahaan & legalitas
  content/pengaturan/layanan.yml      daftar layanan, harga, tautan pembayaran
  content/pengaturan/virtual-office.yml  paket & tabel fasilitas virtual office
  content/pengaturan/beranda.yml      teks & foto beranda, galeri
  content/pengaturan/faq.yml          FAQ
  content/pengaturan/meeting-room.yml spesifikasi meeting room
  content/legal/*.md                  S&K, Privasi, Refund
  content/artikel/*.md                artikel blog

Jalankan:  python3 build.py   -> hasil di folder public/ (Netlify menjalankannya otomatis)
"""
import json
import re
import shutil
from datetime import date
from pathlib import Path

import markdown as md_lib
import yaml

ROOT = Path(__file__).parent
OUT = ROOT / "public"
CONTENT = ROOT / "content"
BULAN = ["Januari", "Februari", "Maret", "April", "Mei", "Juni", "Juli", "Agustus",
         "September", "Oktober", "November", "Desember"]


def load(name):
    return yaml.safe_load((CONTENT / "pengaturan" / name).read_text(encoding="utf-8")) or {}


def read_md(path):
    text = path.read_text(encoding="utf-8")
    fm, body = {}, text
    if text.startswith("---"):
        _, fm_text, body = text.split("---", 2)
        fm = yaml.safe_load(fm_text) or {}
    return fm, body.strip()


def tgl(v):
    if not v:
        return ""
    if isinstance(v, str):
        v = date.fromisoformat(v[:10])
    return f"{v.day} {BULAN[v.month - 1]} {v.year}"


def mdh(text, inline=False):
    h = md_lib.markdown(text or "", extensions=["tables", "sane_lists"])
    if inline and h.startswith("<p>") and h.endswith("</p>") and h.count("<p>") == 1:
        h = h[3:-4]
    return h


def src(path):
    """Path gambar dari CMS ('/assets/..') dijadikan relatif agar jalan juga saat dibuka lokal."""
    return (path or "").lstrip("/")


COMPANY = load("perusahaan.yml")
C = COMPANY
TAX_NOTE = C.get("tax_note", "")
ADDRESS = (", ".join(x for x in [C.get("building"), C.get("unit"), C.get("street"), C.get("area")] if x)
           + (" " + str(C["postal"]) if C.get("postal") else ""))
HOURS = C.get("hours") or ""


def opt(text, wrap="{}"):
    """Tampilkan teks hanya jika diisi."""
    return wrap.format(text) if text else ""
CATALOG = load("layanan.yml").get("items", [])
VO = load("virtual-office.yml")
HOME = load("beranda.yml")
FAQ = load("faq.yml").get("items", [])
MEETING = load("meeting-room.yml")


PRICE_EMPTY = C.get("price_empty_label") or "[IDR CALL]"


def rp(v):
    return PRICE_EMPTY if v in (None, "") else "Rp" + f"{int(v):,.0f}".replace(",", ".")


def item(pid):
    for p in CATALOG:
        if p["id"] == pid:
            return p
    return {"id": pid, "name": pid, "price": None, "unit": "-"}


def faq_for(tag):
    return [f for f in FAQ if tag in (f.get("tampil_di") or [])]


def load_articles():
    arts = []
    for f in sorted((CONTENT / "artikel").glob("*.md")):
        fm, body = read_md(f)
        if fm.get("draft"):
            continue
        fm["slug"] = f.stem
        fm["body"] = body
        fm["date"] = str(fm.get("date") or "")[:10]
        arts.append(fm)
    return sorted(arts, key=lambda a: a["date"], reverse=True)


ARTICLES = load_articles()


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
    ("artikel.html", "Artikel"),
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
  <span>☎ <a href="tel:+{C["wa"]}">{C["phone"]}</a> &nbsp;·&nbsp; ✉ <a href="mailto:{C["email"]}">{C["email"]}</a></span>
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
      <p class="small"><b style="color:#fff">{C["brand"]}</b> dioperasikan oleh <b style="color:#fff">{C["legal"]}</b>{opt(" · ".join(x for x in [opt(C.get("nib"),"NIB {}"), opt(C.get("npwp"),"NPWP {}")] if x), "<br>{}")}</p>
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
      <li><a href="artikel.html">Artikel</a></li>
      <li><a href="faq.html">FAQ</a></li>
      <li><a href="kontak.html">Kontak</a></li>
      <li><a href="syarat-ketentuan.html">Syarat &amp; Ketentuan</a></li>
      <li><a href="kebijakan-privasi.html">Kebijakan Privasi</a></li>
      <li><a href="kebijakan-refund.html">Kebijakan Pembatalan &amp; Refund</a></li>
    </ul></div>
    <div><h4>Hubungi Kami</h4>
      <p>{ADDRESS}</p>
      <p>Telepon/WA: <a href="https://wa.me/{C["wa"]}">{C["phone"]}</a><br>Email: <a href="mailto:{C["email"]}">{C["email"]}</a>{opt(HOURS, "<br>{}")}</p>
      <h4 style="margin-top:18px">Metode Pembayaran</h4>
      <div class="pay-methods"><span>Virtual Account</span><span>QRIS</span><span>E-Wallet</span><span>Alfamart</span></div>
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
                    "addressLocality": C.get("city", "Jakarta Selatan"), "addressRegion": "DKI Jakarta",
                    "postalCode": str(C.get("postal", "")), "addressCountry": "ID"},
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
    out = []
    for f in items:
        q, a = (f["q"], f["a"]) if isinstance(f, dict) else f
        out.append(f"<details><summary>{q}</summary><div>{mdh(fill_tokens(str(a)), inline=True)}</div></details>")
    return '<div class="faq">' + "".join(out) + "</div>"


def checklist(items):
    out = []
    for i in items:
        if i.startswith("-"):
            out.append(f'<li class="no">{i[1:]}</li>')
        else:
            out.append(f"<li>{i}</li>")
    return '<ul class="checklist">' + "".join(out) + "</ul>"


def _vo_cell(v):
    return str(v if v is not None else "").strip()


def vo_plans():
    cols = ["bronze", "silver", "gold"]
    out = []
    for i, plan in enumerate(VO.get("plans", [])):
        col = cols[i] if i < len(cols) else cols[-1]
        name, pid, feat = plan["title"], plan["id"], plan.get("featured")
        feats = []
        for row in VO.get("features", []):
            v = _vo_cell(row.get(col))
            if v in ("–", "-", ""):
                feats.append("-" + row["name"])
            elif v == "✓":
                feats.append(row["name"])
            else:
                feats.append(f'{row["name"]}: <b>{v}</b>')
        p = item(pid)
        out.append(f'''<div class="plan{' featured' if feat else ''}">{'<span class="tag">PALING DIMINATI</span>' if feat else ''}
  <h3>Paket {name}</h3><p class="muted small" style="margin:0">{plan.get("subtitle", "")}</p>
  <p class="price">{rp(p["price"])}</p><p class="per">per {p["unit"]}{opt(TAX_NOTE, " · {}")}</p>
  {checklist(feats)}
  <a class="btn {'btn-primary' if feat else 'btn-navy'} btn-block" href="pesan.html?produk={pid}">Pilih Paket {name}</a>
</div>''')
    return '<div class="pricing">' + "".join(out) + "</div>"


def vo_table():
    plans = VO.get("plans", [])[:3]
    cols = ["bronze", "silver", "gold"][:len(plans)]
    head = "".join(f'<th>{p["title"]}<br>{rp(item(p["id"])["price"])}/{item(p["id"])["unit"]}</th>' for p in plans)
    rows = "".join("<tr><td>" + r["name"] + "</td>" + "".join(f"<td>{_vo_cell(r.get(c)) or '–'}</td>" for c in cols) + "</tr>"
                   for r in VO.get("features", []))
    return f'''<div class="table-wrap"><table class="price-table">
<thead><tr><th>Fasilitas</th>{head}</tr></thead>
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
        f'<figure><img src="{src(g["image"])}" alt="{g.get("caption", "")}" loading="lazy" width="600" height="600"><figcaption>{g.get("caption", "")}</figcaption></figure>'
        for g in imgs) + "</div>"


GALLERY_MAIN = HOME.get("gallery", [])

MERCHANT_BLOCK = f'''<div class="merchant"><dl>
  <dt>Nama usaha</dt><dd>{C["brand"]}</dd>
  <dt>Badan usaha</dt><dd>{C["legal"]}</dd>
{opt(C.get("nib"), "  <dt>NIB</dt><dd>{}</dd>")}
{opt(C.get("npwp"), "  <dt>NPWP</dt><dd>{}</dd>")}
  <dt>Alamat</dt><dd>{ADDRESS}</dd>
  <dt>Telepon / WhatsApp</dt><dd>{C["phone"]}</dd>
  <dt>Email</dt><dd>{C["email"]}</dd>
{opt(HOURS, "  <dt>Jam operasional</dt><dd>{}</dd>")}
</dl></div>'''


# ---------------------------------------------------------------------------
# 3. HALAMAN
# ---------------------------------------------------------------------------
def build_index():
    H = HOME
    services = [
        ("virtual-office.html", "virtual-office-resepsionis.jpg", "Virtual Office",
         "Alamat bisnis resmi di Ciputra World 2 lengkap dengan surat domisili gedung, resepsionis, dan penerimaan surat.",
         "Mulai " + rp(item("vo-bronze")["price"]) + " / " + item("vo-bronze")["unit"]),
        ("coworking-space.html", "coworking-space.jpg", "Coworking Space",
         "Meja kerja siap pakai dengan internet cepat. Tersedia day pass dan membership bulanan.",
         "Mulai " + rp(item("cw-day")["price"]) + " / " + item("cw-day")["unit"]),
        ("meeting-room.html", "meeting-room.jpg", "Meeting Room",
         "Ruang rapat privat untuk meeting klien, interview, presentasi, dan training. Sewa per jam.",
         "Mulai " + rp(item("mr-small")["price"]) + " / " + item("mr-small")["unit"]),
        ("konsultasi-bisnis.html", "adindra-co.jpg", "Konsultasi Akuntansi & Pajak",
         "Konsultasi pembukuan, laporan keuangan, dan kepatuhan pajak untuk UMKM dan perusahaan.",
         "Mulai " + rp(item("bf-consult")["price"]) + " / " + item("bf-consult")["unit"]),
    ]
    cards = "".join(f'''<article class="card service"><img src="assets/img/{img}" alt="{t}" loading="lazy" width="900" height="560">
  <div class="body"><h3>{t}</h3><p class="muted">{d}</p><p class="price-from">{pr}</p>
  <div class="btn-row"><a class="btn btn-navy" href="{h}">Lihat Detail</a></div></div></article>''' for h, img, t, d, pr in services)
    body = f'''
<section class="hero"><div class="container hero-grid">
  <div>
    <span class="eyebrow">{H["hero_eyebrow"]}</span>
    <h1>{H["hero_title"]} <span class="hl">{H["hero_highlight"]}</span>{H["hero_title_after"]}</h1>
    <p class="lead">{H["hero_lead"]}</p>
    <div class="btn-row"><a class="btn btn-primary" href="harga.html">Lihat Paket &amp; Harga</a><a class="btn btn-outline" href="pesan.html?produk=mr-small">Booking Meeting Room</a></div>
    <div class="trust">{"".join(f"<span>{t}</span>" for t in H.get("trust", []))}</div>
  </div>
  <div class="hero-media">
    <img src="{src(H["hero_image"])}" alt="Ruang kerja {C["brand"]}" width="1600" height="1014" fetchpriority="high">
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
    <h2>{H["why_title"]}</h2>
    <p class="muted">{H["why_text"]}</p>
    {checklist(H.get("why_points", []))}
    <a class="btn btn-navy" href="tentang-kami.html">Tentang Kami</a>
  </div>
  <img src="{src(H["why_image"])}" alt="{H["why_title"]}" loading="lazy" width="1400" height="888">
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
    <div class="step"><h3>Bayar online</h3><p class="muted">Bayar melalui Virtual Account, QRIS, e-wallet, atau Alfamart.</p></div>
    <div class="step"><h3>Aktivasi</h3><p class="muted">Tim kami mengonfirmasi dan mengaktifkan layanan Anda.</p></div>
  </div>
</div></section>

<section class="section"><div class="container">
  <div class="center"><span class="eyebrow">Galeri</span><h2>Lihat lokasi dan fasilitas kami</h2></div>
  <div style="margin-top:36px">{gallery(GALLERY_MAIN)}</div>
</div></section>

{latest_articles()}
<section class="section alt"><div class="container" style="max-width:860px">
  <div class="center"><span class="eyebrow">FAQ</span><h2>Pertanyaan yang sering diajukan</h2></div>
  <div style="margin-top:32px">{faq(faq_for("beranda"))}</div>
  <p class="center"><a href="faq.html">Lihat semua FAQ →</a></p>
</div></section>
{cta()}'''
    page("index.html", "Adindra Office – Virtual Office, Coworking & Meeting Room di Ciputra World 2 Jakarta",
         "Virtual office, coworking space, dan meeting room di Ciputra World 2, Kuningan, Jakarta Selatan. Harga transparan, pesan dan bayar online.",
         body)


def build_vo():
    body = page_hero("Virtual Office di Ciputra World 2 Jakarta",
                     "Alamat bisnis resmi lengkap dengan surat domisili gedung, resepsionis, dan penerimaan surat. Cocok untuk PT, CV, startup, UMKM, dan profesional.",
                     "Virtual Office") + f'''
<section class="section"><div class="container split">
  <div>
    <span class="eyebrow">Apa yang Anda dapatkan</span>
    <h2>Tampil profesional tanpa sewa kantor penuh</h2>
    <p class="muted">Gunakan alamat {C["building"]} di kartu nama, website, dan dokumen bisnis Anda. Tamu disambut resepsionis kami, surat dan paket kami terima atas nama perusahaan Anda, dan saat butuh ruang kerja atau meeting, fasilitasnya siap dipakai.</p>
    {checklist(["Alamat bisnis lengkap di " + C["building"], "Surat keterangan domisili gedung", "Resepsionis &amp; layanan penerimaan tamu", "Penerimaan surat dan paket + notifikasi", "Kuota ruang kerja privat dan meeting room (sesuai paket)", "Konsultasi akuntansi &amp; perpajakan (sesuai paket)"])}
  </div>
  <img src="assets/img/virtual-office-resepsionis.jpg" alt="Resepsionis Virtual Office Adindra Office" loading="lazy" width="933" height="1400">
</div></section>

<section class="section alt" id="paket"><div class="container">
  <div class="center"><span class="eyebrow">Paket &amp; Harga</span><h2>Pilih paket virtual office</h2><p class="lead">Harga per tahun.{opt(TAX_NOTE, " {}")}</p></div>
  <div style="margin-top:40px">{vo_plans()}</div>
  <h3 style="margin-top:56px">Perbandingan lengkap</h3>
  {vo_table()}
</div></section>

<section class="section"><div class="container">
  <div class="center"><span class="eyebrow">Proses</span><h2>Cara berlangganan virtual office</h2></div>
  <div class="steps" style="margin-top:36px">
    <div class="step"><h3>Pilih paket</h3><p class="muted">Bronze, Silver, atau Gold, lalu isi formulir pemesanan.</p></div>
    <div class="step"><h3>Bayar online</h3><p class="muted">Bayar melalui VA, QRIS, e-wallet, atau Alfamart.</p></div>
    <div class="step"><h3>Kirim dokumen</h3><p class="muted">KTP, NPWP, dan akta/SK (untuk badan usaha) untuk verifikasi.</p></div>
    <div class="step"><h3>Aktif</h3><p class="muted">Alamat aktif dan surat domisili terbit maksimal 2 hari kerja.</p></div>
  </div>
  <div class="note" style="margin-top:28px"><b>Penting:</b> alamat virtual office tidak boleh digunakan untuk kegiatan yang melanggar hukum. Kami berhak menolak atau menghentikan layanan sesuai <a href="syarat-ketentuan.html">Syarat &amp; Ketentuan</a>.</div>
</div></section>

<section class="section alt"><div class="container" style="max-width:860px">
  <h2 class="center">FAQ Virtual Office</h2>
  {faq(faq_for("virtual-office"))}
</div></section>
{cta("Mulai gunakan alamat bisnis Anda", "Pilih paket dan bayar online. Aktivasi maksimal 2 hari kerja setelah dokumen lengkap.")}'''
    page("virtual-office.html", "Virtual Office Jakarta Selatan – Ciputra World 2 | Adindra Office",
         "Virtual office di Ciputra World 2 Jakarta mulai Rp2 juta/tahun: alamat bisnis, surat domisili gedung, resepsionis, penerimaan surat.", body)


def build_cowork():
    body = page_hero("Coworking Space di Kuningan, Jakarta Selatan",
                     "Meja kerja siap pakai dengan internet cepat dan suasana profesional. Datang, buka laptop, langsung kerja.",
                     "Coworking Space") + f'''
<section class="section"><div class="container split">
  <img src="assets/img/coworking-space.jpg" alt="Coworking space Adindra Office dengan pemandangan kota Jakarta" loading="lazy" width="1050" height="1400">
  <div>
    <span class="eyebrow">Fasilitas</span><h2>Semua yang Anda butuhkan untuk bekerja</h2>
    {checklist(["Meja &amp; kursi ergonomis (hot desk)", "Wi-Fi berkecepatan tinggi", "Stopkontak di setiap meja", "Minuman gratis (kopi, teh, air mineral)", "Akses resepsionis dan area tunggu tamu", "Diskon pemakaian meeting room untuk member bulanan"] + ([f"Jam pemakaian: {HOURS}"] if HOURS else []))}
  </div>
</div></section>
<section class="section alt"><div class="container">
  <div class="center"><span class="eyebrow">Harga</span><h2>Paket coworking</h2>{opt(TAX_NOTE, '<p class="lead">{}</p>')}</div>
  <div class="grid g2" style="margin-top:36px;max-width:860px;margin-left:auto;margin-right:auto">
    <div class="plan"><h3>Day Pass</h3><p class="muted small">Akses 1 hari kerja, cocok untuk pekerja lepas dan tamu.</p><p class="price">{rp(item("cw-day")["price"])}</p><p class="per">per hari</p>
      {checklist(["1 meja hot desk", "Wi-Fi &amp; minuman", "Berlaku pada tanggal yang dipilih"])}<a class="btn btn-navy btn-block" href="pesan.html?produk=cw-day">Pesan Day Pass</a></div>
    <div class="plan featured"><span class="tag">HEMAT</span><h3>Membership Bulanan</h3><p class="muted small">Akses setiap hari kerja selama 1 bulan.</p><p class="price">{rp(item("cw-month")["price"])}</p><p class="per">per bulan</p>
      {checklist(["Akses hot desk setiap hari kerja", "Wi-Fi &amp; minuman", "Diskon meeting room", "Penerimaan paket pribadi"])}<a class="btn btn-primary btn-block" href="pesan.html?produk=cw-month">Pesan Membership</a></div>
  </div>
</div></section>
<section class="section"><div class="container" style="max-width:860px"><h2 class="center">FAQ Coworking</h2>
{faq(faq_for("coworking"))}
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
      {"".join(f'<tr><th>{r["label"]}</th><td>{r["value"]}</td></tr>' for r in MEETING.get("specs", []))}
      {opt(HOURS, "<tr><th>Jam pemakaian</th><td>{}</td></tr>")}
    </tbody></table></div>
  </div>
  <img src="assets/img/meeting-room.jpg" alt="Meeting room Adindra Office dengan pemandangan kota Jakarta" loading="lazy" width="960" height="1280">
</div></section>
<section class="section alt"><div class="container" style="max-width:900px">
  <div class="center"><span class="eyebrow">Harga</span><h2>Tarif meeting room</h2>{opt(TAX_NOTE, '<p class="lead">{}</p>')}</div>
  {price_rows("Meeting Room")}
  <div class="info" style="margin-top:20px">Pembatalan paling lambat 24 jam sebelum jadwal mendapat refund penuh atau dapat dijadwalkan ulang. Detail di <a href="kebijakan-refund.html">Kebijakan Pembatalan &amp; Refund</a>.</div>
</div></section>
<section class="section"><div class="container" style="max-width:860px"><h2 class="center">FAQ Meeting Room</h2>
{faq(faq_for("meeting-room"))}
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
  <div class="center"><span class="eyebrow">Harga</span><h2>Tarif konsultasi</h2>{opt(TAX_NOTE, '<p class="lead">{}</p>')}</div>
  {price_rows("Konsultasi Akuntansi & Pajak")}
  <p class="small muted" style="margin-top:14px">Konsultasi akuntansi dan perpajakan juga sudah termasuk dalam paket Virtual Office Silver dan Gold. Untuk kebutuhan berkelanjutan (bulanan), hubungi kami untuk penawaran tertulis.</p>
</div></section>
{cta("Jadwalkan sesi konsultasi", "Pilih jadwal, bayar online, dan konsultan kami akan menghubungi Anda.")}'''
    page("konsultasi-bisnis.html", "Konsultasi Akuntansi & Perpajakan Jakarta | Adindra Office",
         "Jasa konsultasi akuntansi, laporan keuangan, dan perpajakan untuk UMKM dan perusahaan di Ciputra World 2 Jakarta.", body)


def build_harga():
    body = page_hero("Daftar Harga Layanan", "Semua harga dalam Rupiah." + opt(TAX_NOTE, " {}"), "Harga") + f'''
<section class="section"><div class="container">
  <h2>Virtual Office</h2>
  {vo_plans()}
  <div style="margin-top:32px">{vo_table()}</div>
</div></section>
<section class="section alt"><div class="container" style="max-width:960px">
  <h2>Meeting Room</h2>{price_rows("Meeting Room")}
  <h2 style="margin-top:48px">Coworking Space</h2>{price_rows("Coworking Space")}
  <h2 style="margin-top:48px">Konsultasi Akuntansi &amp; Pajak</h2>{price_rows("Konsultasi Akuntansi & Pajak")}
  <div class="info" style="margin-top:32px">Pembayaran online diproses secara aman melalui <b>Mayar</b> (Virtual Account, QRIS, e-wallet, Alfamart) atas nama <b>{C["legal"]}</b>. Ketentuan pembatalan: <a href="kebijakan-refund.html">Kebijakan Pembatalan &amp; Refund</a>.</div>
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
    <p>{C["brand"]} dioperasikan oleh <b>{C["legal"]}</b>, badan usaha yang terdaftar dan berdomisili di {C["building"]}{opt(C.get("nib"), ", NIB <b>{}</b>")}.</p>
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
<section class="section"><div class="container" style="max-width:860px">{faq(FAQ)}</div></section>{cta()}'''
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
    <div class="hidden" aria-hidden="true"><label for="website">Website</label><input id="website" name="website" tabindex="-1" autocomplete="off"></div>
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
      {opt(TAX_NOTE, '<p class="small muted" style="margin-top:12px">{}</p>')}
      <h3 style="font-size:1rem;margin-top:18px">Metode pembayaran</h3>
      <div class="pay-methods"><span>Virtual Account</span><span>QRIS</span><span>E-Wallet</span><span>Alfamart</span></div>
      <p class="small muted" style="margin-top:12px">Pembayaran diproses secara aman melalui Mayar (mayar.id). Layanan tanpa harga atau yang perlu konfirmasi jadwal dikirim ke tim kami via WhatsApp.</p>
    </div>
    <div id="order-done" class="success hidden" style="margin-top:20px">
      <h3>Pesanan tercatat ✓</h3>
      <p>Nomor pesanan: <b id="order-id"></b></p>
      <p class="small" id="done-msg"></p>
      <a class="btn btn-primary btn-block" id="order-wa" rel="noopener" href="#">Lanjut</a>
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
      <li>Simpan bukti pembayaran dari Mayar (juga dikirim ke email Anda).</li>
      <li>Untuk Virtual Office: kirim foto KTP, NPWP, dan akta/SK (badan usaha) ke <a href="mailto:{C["email"]}">{C["email"]}</a> atau WhatsApp kami.</li>
      <li>Tim kami mengonfirmasi pesanan dalam 1×24 jam kerja.</li>
    </ol>
    <div class="btn-row"><a class="btn btn-primary" href="https://wa.me/{C["wa"]}" target="_blank" rel="noopener">Hubungi via WhatsApp</a><a class="btn btn-outline" href="index.html">Kembali ke Beranda</a></div>
  </div>
</div></section>'''
    page("terima-kasih.html", "Terima Kasih | Adindra Office", "Konfirmasi pesanan Adindra Office.", body)


def fill_tokens(text):
    tokens = {"brand": C["brand"], "nama_pt": C["legal"], "nib": C.get("nib") or "", "npwp": C.get("npwp") or "",
              "gedung": C["building"], "alamat": ADDRESS, "email": C["email"], "telepon": C["phone"],
              "jam": HOURS, "pajak": TAX_NOTE}
    for k, v in tokens.items():
        text = text.replace("{{" + k + "}}", str(v))
    return text


def build_legal():
    for f in sorted((CONTENT / "legal").glob("*.md")):
        fm, body = read_md(f)
        html = mdh(fill_tokens(body)).replace("<p>{{identitas}}</p>", MERCHANT_BLOCK).replace("{{identitas}}", MERCHANT_BLOCK)
        html = html.replace("<table>", '<div class="table-wrap"><table class="price-table">').replace("</table>", "</table></div>")
        title = fm.get("title", f.stem)
        hero = page_hero(title, f"Terakhir diperbarui: {tgl(fm.get('updated'))}", title.replace("&", "&amp;"))
        page(f"{f.stem}.html", f"{title} | {C['brand']}", fm.get("description", f"{title} {C['brand']}."),
             hero + f'<section class="section"><div class="container legal">{html}</div></section>')


def article_card(a):
    img = f'<img src="{src(a.get("image"))}" alt="{a["title"]}" loading="lazy" width="900" height="560">' if a.get("image") else ""
    return f'''<article class="card service">{img}<div class="body">
  <p class="small muted" style="margin:0 0 6px">{tgl(a["date"])}</p>
  <h3><a href="artikel-{a["slug"]}.html" style="color:inherit">{a["title"]}</a></h3>
  <p class="muted">{a.get("description", "")}</p>
  <div class="btn-row" style="margin-top:auto"><a class="btn btn-outline" href="artikel-{a["slug"]}.html">Baca Artikel</a></div></div></article>'''


def latest_articles():
    if not ARTICLES:
        return ""
    cards = "".join(article_card(a) for a in ARTICLES[:3])
    return f'''<section class="section"><div class="container">
  <div class="center"><span class="eyebrow">Artikel</span><h2>Insight untuk pertumbuhan bisnis Anda</h2></div>
  <div class="grid g3" style="margin-top:36px">{cards}</div>
  <p class="center" style="margin-top:24px"><a href="artikel.html">Lihat semua artikel →</a></p>
</div></section>'''


def build_articles():
    cards = "".join(article_card(a) for a in ARTICLES) or '<p class="muted">Belum ada artikel.</p>'
    page("artikel.html", f"Artikel & Berita | {C['brand']}", "Artikel seputar virtual office, coworking, meeting room, dan pengelolaan bisnis.",
         page_hero("Artikel &amp; Berita", "Insight seputar ruang kerja, legalitas, dan pengelolaan bisnis.", "Artikel")
         + f'<section class="section"><div class="container"><div class="grid g3">{cards}</div></div></section>' + cta())
    for a in ARTICLES:
        img = f'<img src="{src(a["image"])}" alt="{a["title"]}" style="border-radius:18px;margin-bottom:28px;width:100%;aspect-ratio:16/9;object-fit:cover">' if a.get("image") else ""
        body = page_hero(a["title"], tgl(a["date"]), '<a href="artikel.html">Artikel</a>') + f'''
<section class="section"><div class="container legal">{img}{mdh(a["body"])}
  <p style="margin-top:40px"><a href="artikel.html">← Semua artikel</a></p></div></section>{cta()}'''
        page(f'artikel-{a["slug"]}.html', f'{a["title"]} | {C["brand"]}', a.get("description", ""), body, active="artikel.html")


def build_misc():
    pages = ["index.html", "virtual-office.html", "coworking-space.html", "meeting-room.html", "konsultasi-bisnis.html",
             "harga.html", "tentang-kami.html", "faq.html", "kontak.html", "pesan.html", "artikel.html",
             "syarat-ketentuan.html", "kebijakan-privasi.html", "kebijakan-refund.html"]
    pages += [f'artikel-{a["slug"]}.html' for a in ARTICLES]
    urls = "".join(f"<url><loc>{C['domain']}/{'' if p == 'index.html' else p}</loc></url>" for p in pages)
    (OUT / "sitemap.xml").write_text(
        f'<?xml version="1.0" encoding="UTF-8"?><urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">{urls}</urlset>\n')
    (OUT / "robots.txt").write_text(f"User-agent: *\nDisallow: /terima-kasih.html\nDisallow: /admin/\nSitemap: {C['domain']}/sitemap.xml\n")
    # Redirect URL artikel lama WordPress (/slug/) ke halaman artikel baru
    redirects = ["/berita-artikel/*  /artikel.html  301"]
    redirects += [f'/{a["slug"]}/*  /artikel-{a["slug"]}.html  301' for a in ARTICLES]
    (OUT / "_redirects").write_text("\n".join(redirects) + "\n")
    # .htaccess untuk hosting Apache/cPanel (Netlify memakai _redirects & netlify.toml)
    old_pages = [("layanan/virtual-office", "virtual-office.html"), ("layanan/coworking-space", "coworking-space.html"),
                 ("layanan/meeting-room", "meeting-room.html"), ("layanan/business-financial", "konsultasi-bisnis.html"),
                 ("layanan", "harga.html"), ("tentang-kami", "tentang-kami.html"), ("kontak-kami", "kontak.html"),
                 ("berita-artikel", "artikel.html")] + [(a["slug"], f'artikel-{a["slug"]}.html') for a in ARTICLES]
    ht = ["# Dibuat otomatis oleh build.py", "Options -Indexes", "DirectoryIndex index.html", "ErrorDocument 404 /404.html",
          "", "# File catatan upload otomatis (GitHub Actions) tidak untuk publik",
          '<Files ".ftp-deploy-sync-state.json">', "Require all denied", "</Files>",
          "", "<IfModule mod_rewrite.c>", "RewriteEngine On",
          "# Paksa HTTPS", "RewriteCond %{HTTPS} !=on", "RewriteRule ^ https://%{HTTP_HOST}%{REQUEST_URI} [L,R=301]",
          "# Redirect www ke tanpa www", "RewriteCond %{HTTP_HOST} ^www\\.(.+)$ [NC]", "RewriteRule ^ https://%1%{REQUEST_URI} [L,R=301]",
          "# URL lama WordPress"]
    ht += [f"RewriteRule ^{re.escape(o)}/?$ /{n} [L,R=301]" for o, n in old_pages]
    ht += ["RewriteRule ^wp-admin(/.*)?$ /admin/ [L,R=302]", "</IfModule>", "",
           "<IfModule mod_expires.c>", "ExpiresActive On", 'ExpiresByType image/jpeg "access plus 7 days"',
           'ExpiresByType image/png "access plus 7 days"', 'ExpiresByType text/css "access plus 7 days"',
           'ExpiresByType application/javascript "access plus 7 days"', "</IfModule>", "",
           "<IfModule mod_headers.c>", 'Header set X-Content-Type-Options "nosniff"',
           'Header set X-Frame-Options "SAMEORIGIN"', 'Header set Referrer-Policy "strict-origin-when-cross-origin"', "</IfModule>"]
    (OUT / ".htaccess").write_text("\n".join(ht) + "\n")
    keys = ("id", "group", "name", "price", "unit", "qty_label", "max")
    cat = []
    for p in CATALOG:
        row = {k: p.get(k) for k in keys}
        row["price"] = int(p["price"]) if p.get("price") not in (None, "") else None
        row["bayar_online"] = bool(p.get("bayar_online", True)) and row["price"] is not None
        cat.append(row)
    (OUT / "assets/js/catalog.js").write_text(
        "/* Dibuat otomatis oleh build.py dari content/pengaturan/layanan.yml */\n"
        f"window.ADINDRA = {json.dumps({'wa': C['wa'], 'email': C['email'], 'empty_label': PRICE_EMPTY, 'catalog': cat}, ensure_ascii=False, indent=1)};\n",
        encoding="utf-8")
    (OUT / "api").mkdir(exist_ok=True)
    (OUT / "api/catalog.json").write_text(json.dumps({"items": cat}, ensure_ascii=False, indent=1), encoding="utf-8")
    body = page_hero("Halaman tidak ditemukan", "Maaf, halaman yang Anda cari tidak tersedia.", "404") + \
        '<section class="section"><div class="container center"><a class="btn btn-primary" href="index.html">Kembali ke Beranda</a></div></section>'
    page("404.html", f"Halaman tidak ditemukan | {C['brand']}", "Halaman tidak ditemukan.", body)
    p404 = OUT / "404.html"  # 404 bisa tampil di URL bersubfolder: pakai base "/"
    p404.write_text(p404.read_text(encoding="utf-8").replace("<head>", '<head>\n<base href="/">', 1), encoding="utf-8")


def prepare_output():
    if OUT.exists():
        shutil.rmtree(OUT)
    shutil.copytree(ROOT / "static", OUT)
    shutil.copytree(ROOT / "admin", OUT / "admin")


if __name__ == "__main__":
    prepare_output()
    build_index(); build_vo(); build_cowork(); build_meeting(); build_bf(); build_harga()
    build_about(); build_faq(); build_contact(); build_order(); build_thanks(); build_legal(); build_articles(); build_misc()
    print("Selesai:", len(list(OUT.glob("*.html"))), "halaman")

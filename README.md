# Website Adindra Office (HTML statis)

Website baru pengganti versi WordPress (tema Finovate + Elementor). Disusun agar memenuhi
persyaratan umum verifikasi merchant payment gateway (Midtrans, Xendit, DOKU, Duitku, dll.):
identitas usaha jelas, produk dan harga jelas, alur pemesanan, serta halaman S&K, Privasi,
dan Refund.

## Isi folder

```
build.py              ← generator: data perusahaan, harga, dan isi semua halaman
public/               ← FOLDER INI YANG DI-UPLOAD ke hosting (public_html)
  index.html                 Beranda
  virtual-office.html        Virtual Office + paket + tabel perbandingan
  coworking-space.html       Coworking (day pass & bulanan)
  meeting-room.html          Meeting room (per jam & setengah hari)
  konsultasi-bisnis.html     Konsultasi akuntansi & pajak
  harga.html                 Daftar harga lengkap
  pesan.html                 Formulir pemesanan + ringkasan total (checkout)
  terima-kasih.html          Halaman tujuan setelah bayar (redirect URL payment gateway)
  tentang-kami.html, faq.html, kontak.html
  syarat-ketentuan.html, kebijakan-privasi.html, kebijakan-refund.html
  404.html, sitemap.xml, robots.txt
  assets/css, assets/js, assets/img
```

## 1. WAJIB: ganti placeholder sebelum go-live

| Placeholder | Isi dengan |
|---|---|
| `[NAMA PT]` | Nama badan usaha sesuai akta/NIB (mis. PT ...). **Harus sama** dengan nama di akun payment gateway & rekening bank |
| `[NIB]` | Nomor Induk Berusaha |
| `[NPWP PERUSAHAAN]` | NPWP badan usaha |
| `[LANTAI & NOMOR UNIT]` | Lantai/unit di Ciputra World 2 |
| `[JAM OPERASIONAL, mis. ...]` | Jam buka, mis. `Senin–Jumat, 08.00–17.00 WIB` |
| `[HARGA]` | Harga meeting room, coworking, konsultasi (lihat CATALOG di build.py) |
| `[KETERANGAN PAJAK: ...]` | mis. `Harga belum termasuk PPN 11%` |
| `[KAPASITAS, mis. 4–8 orang]` | Kapasitas meeting room (meeting-room.html) |

Juga konfirmasi dengan client:
- Nama gedung **Ciputra World 2 Jakarta** (diambil dari foto papan gedung di website lama
  dan alamat Jl. Prof. DR. Satrio Kav. 11) dan kode pos 12930.
- "Layar/TV presentasi [konfirmasi]" di halaman Meeting Room.
- Angka di Kebijakan Refund (24 jam, 7–14 hari kerja, aktivasi 2 hari kerja) dan isi S&K /
  Privasi. Ini draf standar; sebaiknya ditinjau client/legal.
- Periode harga Virtual Office ditulis **per tahun** (mengikuti "96 jam/tahun" di website lama).

### Cara mengganti
**Opsi A (disarankan): pakai build.py.** Ubah `COMPANY`, `CATALOG`, dan `TAX_NOTE` di bagian
atas `build.py`, lalu jalankan:

```bash
python3 build.py
```

**Opsi B: tanpa Python.** Buka folder `public/` di VS Code, lalu gunakan *Find & Replace in
Files* (Ctrl+Shift+H) untuk tiap placeholder. Harga di halaman pesan diambil dari
`public/assets/js/catalog.js`, jadi ubah juga file itu.

## 2. Alur pembayaran

Website statis tidak punya server, jadi pembayaran memakai **Payment Link / Invoice** dari
payment gateway (contoh: Xendit Payment Link, Midtrans Payment Link, Duitku Pop/Link).

1. Setelah akun merchant aktif, buat satu Payment Link per produk berharga tetap
   (mis. VO Bronze 1 tahun).
2. Isi URL-nya di `pay_link` pada CATALOG di build.py, lalu jalankan build ulang.
3. Atur *redirect URL / success URL* di dashboard payment gateway ke
   `https://adindraoffice.id/terima-kasih.html`.

Perilaku halaman `pesan.html`:
- Pelanggan memilih layanan, durasi, dan tanggal, mengisi data, lalu mencentang persetujuan
  S&K, Refund, dan Privasi.
- Total dihitung otomatis dan nomor pesanan (`ADO-YYYYMMDD-XXXX`) dibuat.
- Jika `pay_link` tersedia dan jumlahnya 1, halaman pembayaran langsung terbuka.
- Jika tidak, pesanan lengkap dikirim ke WhatsApp admin, lalu admin membuat invoice dari
  dashboard payment gateway dan mengirimkan tautannya. Alur ini juga yang dipakai selama
  verifikasi berlangsung.

Jika nanti dibutuhkan checkout otomatis penuh (nominal dinamis, status lunas otomatis),
diperlukan backend kecil (mis. PHP di hosting yang sama) yang memanggil API payment gateway.

## 3. Checklist sebelum mengajukan verifikasi payment gateway

- [ ] Semua placeholder sudah diganti (cari tanda `[` di semua file .html)
- [ ] Nama PT di website = nama di NIB = nama pemilik rekening = nama di akun payment gateway
- [ ] KBLI di NIB mencakup layanan yang dijual (jasa penunjang kantor / penyewaan ruang /
      konsultasi). Cek di OSS
- [ ] Bukti hak menyewakan ruang di gedung (perjanjian sewa/kerja sama dengan pengelola)
- [ ] Website online dengan HTTPS dan domain sendiri, website lama WordPress sudah diganti
- [ ] Semua harga terisi (tidak ada `[HARGA]`)
- [ ] Halaman S&K, Privasi, dan Refund dapat diakses dari footer
- [ ] Email domain (admin@adindraoffice.id) aktif dan bisa menerima email
- [ ] Tambahkan link sosial media resmi jika ada (sengaja dihapus karena di website lama
      hanya menuju facebook.com / x.com)

## 4. Deploy ke Netlify (dari GitHub)

1. Login ke https://app.netlify.com, lalu pilih **Add new site → Import an existing project → GitHub**.
2. Pilih repository ini. Pengaturan build terbaca otomatis dari `netlify.toml`
   (publish directory `public`, tanpa build command), lalu klik **Deploy**.
3. Setiap ada push ke branch `main`, Netlify otomatis memperbarui website.
4. Domain: **Domain management → Add a domain** → `adindraoffice.id`, lalu arahkan DNS
   sesuai instruksi Netlify. HTTPS aktif otomatis.

Setelah mengubah `build.py`, jalankan `python3 build.py`, lalu commit folder `public/`
yang ikut berubah.

## 5. Upload ke hosting biasa (alternatif Netlify)

Upload **isi** folder `public/` ke `public_html` (cPanel File Manager atau FTP). Backup
WordPress lama terlebih dahulu. Alternatifnya, pindahkan WordPress ke subfolder lalu nonaktifkan.

Jika ingin mempertahankan URL lama, tambahkan redirect di `.htaccess`:

```
Redirect 301 /layanan/virtual-office/ /virtual-office.html
Redirect 301 /layanan/coworking-space/ /coworking-space.html
Redirect 301 /layanan/meeting-room/ /meeting-room.html
Redirect 301 /layanan/business-financial/ /konsultasi-bisnis.html
Redirect 301 /tentang-kami/ /tentang-kami.html
Redirect 301 /kontak-kami/ /kontak.html
ErrorDocument 404 /404.html
```

## 6. Foto

Foto yang dipakai adalah foto asli dari website lama (gedung, lobi, ruang kerja), sudah
dikompres. Foto stok/AI (resepsionis AI, kalkulator, dll.) sengaja tidak dipakai. Untuk hasil
terbaik, tambahkan foto asli meeting room dan area resepsionis. Simpan di `public/assets/img/`
dengan nama yang sama untuk mengganti foto yang ada.

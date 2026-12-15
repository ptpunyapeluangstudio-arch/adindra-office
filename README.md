# Website Adindra Office (HTML statis)

**Panduan:** [PANDUAN-DEPLOY.md](PANDUAN-DEPLOY.md) (upload ke hosting & aktivasi dashboard) ·
[PANDUAN-ADMIN-KLIEN.md](PANDUAN-ADMIN-KLIEN.md) (cara client mengedit website)

Website baru pengganti versi WordPress (tema Finovate + Elementor). Disusun agar memenuhi
persyaratan umum verifikasi merchant payment gateway (Midtrans, Xendit, DOKU, Duitku, dll.):
identitas usaha jelas, produk dan harga jelas, alur pemesanan, serta halaman S&K, Privasi,
dan Refund.

## Isi folder

```
content/                 ← SEMUA KONTEN (diedit lewat dashboard /admin atau GitHub)
  pengaturan/perusahaan.yml     data perusahaan, NIB, alamat, kontak, keterangan pajak
  pengaturan/layanan.yml        layanan, harga, tautan pembayaran
  pengaturan/virtual-office.yml paket & tabel fasilitas virtual office
  pengaturan/beranda.yml        teks & foto beranda, galeri
  pengaturan/faq.yml            FAQ (+ pilihan halaman tempat tampil)
  pengaturan/meeting-room.yml   spesifikasi meeting room
  legal/*.md                    Syarat & Ketentuan, Privasi, Refund
  artikel/*.md                  artikel blog
static/assets/           ← CSS, JS, gambar (uploads/ = gambar dari dashboard)
admin/                   ← dashboard admin (Decap CMS) → /admin
build.py                 ← membuat website di public/ dari content/ + static/
netlify.toml, requirements.txt  ← Netlify menjalankan `python3 build.py` otomatis
public/                  ← HASIL build (tidak disimpan di git)
```

## Dashboard admin (/admin)

Client membuka `https://<domain>/admin`, klik **Login with GitHub**, lalu bisa mengedit:
Artikel, Data Perusahaan, Layanan & Harga, Paket Virtual Office, Beranda, FAQ,
Spesifikasi Meeting Room, dan Halaman Legal. Setiap **Publish** membuat commit ke GitHub,
dan Netlify otomatis membangun ulang website (±1 menit).

Syarat:
1. OAuth GitHub terpasang di Netlify (Project configuration → Access & security → OAuth →
   GitHub), memakai GitHub OAuth App dengan callback `https://api.netlify.com/auth/done`.
2. Akun GitHub client diundang sebagai collaborator (Write) di repository ini.
3. Jika domain berubah, sesuaikan `site_domain`, `site_url`, dan `display_url` di
   `admin/config.yml`. `site_domain` tetap boleh `adindra-office.netlify.app`.

Teks halaman layanan (Virtual Office, Coworking, Meeting Room, Konsultasi, Tentang Kami,
Kontak) masih ditulis di `build.py`. Perubahan di bagian itu dikerjakan developer.

## 1. WAJIB: ganti placeholder sebelum go-live

| Placeholder | Isi dengan |
|---|---|
| `[LANTAI & NOMOR UNIT]` | Lantai/unit di Ciputra World 2 |
| `[JAM OPERASIONAL, mis. ...]` | Jam buka, mis. `Senin–Jumat, 08.00–17.00 WIB` |
| `[IDR CALL]` | Tampil untuk layanan yang belum ada harganya (meeting room, coworking, konsultasi). Isi harga di dashboard → Layanan & Harga |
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
Paling mudah lewat dashboard **/admin**: menu *Pengaturan Website → Data Perusahaan*
dan *Layanan & Harga*. Bisa juga dengan mengedit file di `content/pengaturan/` langsung di
GitHub. Untuk build lokal:

```bash
pip install -r requirements.txt && python3 build.py
```

## 2. Alur pembayaran

Website statis tidak punya server, jadi pembayaran memakai **Payment Link / Invoice** dari
payment gateway (contoh: Xendit Payment Link, Midtrans Payment Link, Duitku Pop/Link).

1. Setelah akun merchant aktif, buat satu Payment Link per produk berharga tetap
   (mis. VO Bronze 1 tahun).
2. Isi URL-nya di kolom **Tautan pembayaran** (dashboard → Layanan & Harga).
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
- [ ] Semua harga terisi (tidak ada `[IDR CALL]`)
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

Netlify menjalankan `python3 build.py` sendiri. Folder `public/` tidak perlu di-commit.

## 5. Upload ke hosting biasa (alternatif Netlify)

Jalankan build, lalu upload **isi** folder `public/` ke `public_html` (cPanel File Manager atau FTP). Backup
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
terbaik, tambahkan foto asli meeting room dan area resepsionis. Upload lewat dashboard, atau simpan di
`static/assets/img/` dengan nama yang sama untuk mengganti foto yang ada.

## Pembayaran online (Mayar)
Lihat `PANDUAN-PEMBAYARAN-MAYAR.md`. Endpoint: `api/checkout.php`, `api/webhook.php`. Konfigurasi rahasia di luar public_html: `~/adindra-config/mayar.php`.

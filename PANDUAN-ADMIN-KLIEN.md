# Panduan Mengedit Website Adindra Office

Website **adindraoffice.id** bisa Anda edit sendiri lewat dashboard admin, tanpa coding.

## Masuk ke dashboard

1. Buka **https://adindraoffice.id/admin**
2. Klik **Login with GitHub**, masukkan akun GitHub Anda, lalu klik **Authorize** (hanya saat pertama kali).
3. Menu dashboard ada di sebelah kiri:
   - **Artikel**: tulis dan kelola artikel blog
   - **Pengaturan Website**: data perusahaan, harga, paket, beranda, FAQ, meeting room
   - **Halaman Legal**: Syarat & Ketentuan, Kebijakan Privasi, Kebijakan Refund

## Cara menyimpan perubahan

Setelah mengedit, klik **Publish** (kanan atas) lalu pilih **Publish now**.
Perubahan tampil di website dalam **1–3 menit**. Jika belum terlihat, tekan **Ctrl+F5**
(atau tarik untuk refresh di HP).

> Selama belum klik **Publish**, perubahan belum tersimpan.

---

## Tugas yang sering dilakukan

### Mengubah harga
**Pengaturan Website → Layanan & Harga** → klik layanan yang ingin diubah.
- **Harga**: tulis angka saja tanpa titik, mis. `150000` untuk Rp150.000.
- Kosongkan harga bila belum ada; website akan menampilkan label "harga kosong" (default `[IDR CALL]`).
- **Jangan ubah "Kode layanan"** pada layanan yang sudah ada.
- **Tautan pembayaran**: tempel Payment Link dari payment gateway bila sudah tersedia.

### Menambah layanan baru
Di **Layanan & Harga**, klik **Add Daftar layanan** di bagian bawah, lalu isi semua kolom.
Untuk **Kode layanan**, gunakan huruf kecil dan tanda hubung, mis. `mr-besar`.

### Menulis artikel
**Artikel → New Artikel**
1. Isi **Judul**, **Tanggal**, dan **Ringkasan** (1–2 kalimat, tampil di Google).
2. **Gambar utama**: klik *Choose an image → Upload*. Gunakan foto mendatar dengan ukuran di bawah 500 KB.
3. Tulis **Isi artikel**. Untuk subjudul pilih **Heading 2** dari tombol judul di toolbar, **B** untuk
   huruf tebal, dan ikon rantai untuk link.
4. Ingin disimpan dulu tanpa tampil? Aktifkan **Simpan sebagai draf**.
5. Klik **Publish**. Artikel terbaru otomatis tampil di beranda (3 artikel terbaru).

Untuk menghapus artikel, buka artikelnya lalu klik tombol **Delete** (kanan atas).

### Mengganti foto & teks beranda
**Pengaturan Website → Beranda**: judul besar, paragraf pembuka, foto utama, poin keunggulan,
dan **Galeri foto**. Galeri ini juga tampil di halaman Tentang Kami.

### Mengubah data perusahaan / kontak
**Pengaturan Website → Data Perusahaan & Legalitas**: nama PT, NIB, NPWP, alamat, telepon,
WhatsApp, email, dan jam operasional. Data ini otomatis dipakai di footer, halaman Kontak,
Tentang Kami, dan halaman legal.
- **Nomor WhatsApp** wajib berformat `628xxxxxxxxxx` (tanpa +, spasi, atau tanda hubung).
- Kolom yang dikosongkan (mis. jam operasional) tidak akan ditampilkan di website.

### Mengubah FAQ
**Pengaturan Website → FAQ**. Pada *Tampilkan juga di halaman*, pilih halaman tempat
pertanyaan itu ikut muncul. Semua pertanyaan selalu tampil di halaman FAQ.

### Mengubah Syarat & Ketentuan / Privasi / Refund
**Halaman Legal** → pilih halaman. Tulisan seperti `{{nama_pt}}` atau `{{email}}` adalah
**kode otomatis** yang diganti dengan data perusahaan. Jangan dihapus kecuali memang ingin diganti
teks biasa. Setelah mengubah isi, perbarui juga **Terakhir diperbarui**.

---

## Penting

- Jaga kerahasiaan akun GitHub dan aktifkan **verifikasi dua langkah** (GitHub → Settings →
  Password and authentication).
- Perubahan harga, Syarat & Ketentuan, dan Kebijakan Refund sebaiknya diinformasikan ke tim, karena
  isinya menjadi acuan saat verifikasi payment gateway.
- Setiap perubahan tercatat di GitHub, jadi versi lama masih bisa dikembalikan oleh developer bila terjadi kesalahan.
- Perubahan desain, tata letak, atau teks halaman layanan (Virtual Office, Coworking, Meeting
  Room, Konsultasi, Tentang Kami, Kontak) dilakukan oleh developer.

Butuh bantuan? Hubungi developer website Anda.

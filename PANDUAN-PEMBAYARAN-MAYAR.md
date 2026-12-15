PANDUAN PEMBAYARAN ONLINE (MAYAR.ID) & VERIFIKASI BISNIS
Website: https://adindraoffice.id
=========================================================

CARA KERJA SINGKAT
------------------
1. Pelanggan mengisi form di halaman Pesan (pesan.html).
2. Website membuat tagihan (invoice) di Mayar secara otomatis, lalu pelanggan
   diarahkan ke halaman bayar Mayar (VA bank, QRIS, e-wallet, Alfamart).
3. Setelah pelanggan membayar, Mayar memberi tahu website (webhook). Website
   mengecek ulang ke Mayar bahwa tagihan benar-benar LUNAS, lalu mengirim email:
   - ke admin   : "[LUNAS] Pesanan ADO-..."
   - ke pelanggan: konfirmasi pembayaran.
4. Layanan TANPA harga ([IDR CALL]) atau yang "Bisa dibayar online" dimatikan
   di dashboard /admin tetap dipesan lewat WhatsApp seperti biasa.
5. Selama pembayaran online BELUM diaktifkan (langkah B di bawah), semua
   pesanan otomatis lewat WhatsApp. Website tetap berjalan normal.

PENTING SOAL KEAMANAN
- API Key Mayar JANGAN dikirim lewat chat/WA/email, dan JANGAN ditaruh di
  GitHub atau di folder public_html. Simpan HANYA di file konfigurasi di luar
  public_html (langkah B).
- Data pesanan & log tersimpan di luar public_html, jadi tidak bisa dibuka publik.


A. DAFTAR & VERIFIKASI AKUN MAYAR
---------------------------------
⚠ BACA DULU: KEBIJAKAN MAYAR
Mayar adalah "Merchant of Record" yang fokus pada produk digital. Di
kebijakan penggunaannya (Acceptable Use) tertulis bahwa mereka TIDAK mendukung
"layanan yang sepenuhnya jasa manusia, misalnya konsultasi". Artinya:
- Konsultasi akuntansi/pajak sangat mungkin DITOLAK. Karena itu di website
  layanan konsultasi sudah diset "via WhatsApp" (tidak lewat Mayar).
- Virtual office, coworking, dan meeting room belum jelas diterima atau tidak.

SARAN: sebelum mengajukan verifikasi, hubungi CS Mayar dulu (chat di
mayar.id / dashboard). Contoh pesan:

  "Halo Mayar, kami PT Adindra Berkah Semesta (adindraoffice.id), penyedia
   virtual office (alamat bisnis & domisili usaha), coworking space, dan sewa
   meeting room di Ciputra World 2 Jakarta. Pembayaran berupa paket langganan
   dengan harga tetap. Apakah jenis usaha ini bisa menggunakan Mayar?"

Kalau Mayar menolak, pelanggaran kebijakan bisa membuat akun ditutup dan
pencairan dana ditahan. Jadi pastikan jawaban "bisa" sebelum go-live.
(Kalau ditolak, website tetap aman pakai WhatsApp, dan integrasi bisa
dialihkan ke payment gateway lain.)

LANGKAH DAFTAR
1. Buka https://mayar.id lalu daftar (bisa pakai akun Google, sebaiknya
   email perusahaan, misal admin@adindraoffice.id).
2. Isi detail bisnis, pilih jenis akun BADAN USAHA / PT.
3. Isi rekening bank ATAS NAMA PT (bukan rekening pribadi).
4. Ajukan verifikasi (KYB). Status: Pending, Revision Required, Verified,
   atau Rejected.

DOKUMEN UNTUK PT (siapkan scan/foto jelas, PDF/JPG)
[ ] KTP Direktur (sesuai akta)
[ ] NPWP Perusahaan
[ ] NIB, cetakan OSS dengan KBLI yang sesuai
[ ] Akta pendirian/perubahan terakhir yang memuat pengangkatan Direktur
[ ] SK Kemenkumham atas akta tersebut
[ ] Halaman depan buku tabungan / screenshot m-banking (nama PT + no. rek)
[ ] (Opsional) izin lain, misal surat kerja sama/izin pengelola gedung

DATA YANG DIISI DI FORM
- Nama Direktur & NIK      : sesuai KTP
- Nama perusahaan          : PT ADINDRA BERKAH SEMESTA
- Website                  : https://adindraoffice.id
- Alamat                   : Ciputra World 2 Jakarta, Jl. Prof. DR. Satrio
                             Kav. 11, Karet Semanggi, Setiabudi, Jakarta
                             Selatan 12930
- Deskripsi usaha (contoh) :
  "PT Adindra Berkah Semesta (Adindra Office) menyediakan layanan virtual
   office (alamat bisnis, domisili usaha, penerimaan surat & resepsionis),
   coworking space, dan sewa meeting room di Ciputra World 2 Jakarta.
   Layanan dijual dalam bentuk paket dengan harga tetap yang tercantum di
   https://adindraoffice.id/harga.html, dengan syarat & ketentuan dan
   kebijakan refund yang dipublikasikan di website."

TIPS AGAR CEPAT LOLOS
- Nama PT, alamat, email & telepon di website SAMA PERSIS dengan dokumen.
  NIB & NPWP sengaja tidak ditampilkan di website (permintaan klien);
  cukup diunggah sebagai dokumen di form verifikasi Mayar.
- Lengkapi harga yang masih [IDR CALL] (lewat /admin > Pengaturan > Layanan
  & Harga). Reviewer suka melihat harga jelas.
- Isi placeholder kapasitas meeting room yang masih tersisa.
- Halaman Syarat & Ketentuan, Refund, Privasi, Kontak sudah tersedia, jangan
  dihapus.


B. MENGAKTIFKAN PEMBAYARAN DI WEBSITE (dilakukan sekali)
--------------------------------------------------------
B1. Ambil API Key
    Dashboard Mayar > Integration (Integrasi) > API Key > buat/salin key.
    Untuk uji coba pakai SANDBOX: https://web.mayar.io (akun terpisah),
    key sandbox berbeda dengan key production.

B2. Buat password webhook sendiri
    Buat teks acak panjang, misal 32 huruf/angka (bebas, tanpa spasi dan
    tanpa simbol & ? # /). Contoh format: k8Fq2LmZ7xRt4VbN9sPd3HwY6cJe1UaG
    (JANGAN pakai contoh ini, buat sendiri).

B3. Buat file konfigurasi di cPanel
    1. Login cPanel > File Manager.
    2. Masuk ke folder HOME (folder yang BERISI public_html, BUKAN di dalam
       public_html). Biasanya /home/NAMAUSER/.
    3. Klik "+ Folder", beri nama:  adindra-config
    4. Masuk ke adindra-config, klik "+ File", beri nama:  mayar.php
    5. Klik kanan mayar.php > Edit, tempel isi berikut, lalu ganti nilainya:

<?php
return [
    'mode'                 => 'sandbox',          // ganti 'production' saat live
    'api_key'              => 'TEMPEL_API_KEY_MAYAR_DI_SINI',
    'webhook_key'          => 'TEMPEL_PASSWORD_WEBHOOK_B2',
    'admin_email'          => 'admin@adindraoffice.id',
    'from_email'           => 'admin@adindraoffice.id',
    'invoice_expiry_hours' => 24,
];

    6. Save. Lalu klik kanan folder adindra-config > Permissions > 750,
       dan file mayar.php > Permissions > 640.

    Struktur akhirnya:
      /home/NAMAUSER/
        adindra-config/
          mayar.php        <- rahasia, di luar website
          data/            <- dibuat otomatis (pesanan & log)
        public_html/       <- website (di-update otomatis dari GitHub)

B4. Pasang Webhook di Mayar
    Dashboard Mayar > Integration > Webhook, isi URL:

      https://adindraoffice.id/api/webhook.php?key=PASSWORD_WEBHOOK_B2

    Simpan, lalu klik "Test" (boleh). Webhook test tidak mengubah apa pun.

B5. Uji coba (mode sandbox)
    1. Buka https://adindraoffice.id/pesan.html, pilih Virtual Office Bronze,
       isi form, klik "Lanjut ke Pembayaran".
    2. Anda dibawa ke halaman bayar Mayar sandbox, lakukan pembayaran simulasi.
    3. Cek email admin@adindraoffice.id: harus ada email "Pesanan baru" dan
       "[LUNAS]". Email pelanggan juga menerima konfirmasi.
    4. Kalau tidak masuk, cek folder spam, lalu cek log di
       /home/NAMAUSER/adindra-config/data/logs/ (File Manager).

B6. Go-live (production)
    Setelah akun Mayar production VERIFIED:
    1. Ambil API Key PRODUCTION (dashboard mayar.id, bukan mayar.io).
    2. Edit mayar.php: 'mode' => 'production', ganti 'api_key'.
    3. Pasang webhook yang sama (B4) di dashboard production.
    4. Lakukan 1 transaksi nyata kecil untuk tes.


C. PENGELOLAAN SEHARI-HARI
--------------------------
- Daftar transaksi & pencairan dana: dashboard Mayar.
- Detail pesanan (tanggal mulai, jam, catatan pelanggan): email admin, atau
  file di adindra-config/data/orders/ADO-xxxx.json.
- Matikan pembayaran online untuk layanan tertentu: /admin > Pengaturan >
  Layanan & Harga > hilangkan centang "Bisa dibayar online via Mayar".
  Layanan tanpa harga otomatis lewat WhatsApp.
- Matikan pembayaran online sementara (semua layanan): rename mayar.php
  menjadi mayar.php.off. Semua pesanan kembali lewat WhatsApp.
- Refund: proses dari dashboard Mayar / hubungi CS Mayar, sesuai Kebijakan
  Refund di website.
- Jika API Key bocor: buat key baru di Mayar, hapus yang lama, perbarui
  mayar.php.

Metode bayar yang tersedia di Mayar: Virtual Account (BNI, BRI, Mandiri,
CIMB, Permata, BJB, BSI), QRIS, e-wallet (DANA, GoPay, LinkAja, ShopeePay,
Jenius), dan Alfamart. Kartu kredit tidak tersedia.

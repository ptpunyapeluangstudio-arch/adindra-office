# Panduan Deploy: Hosting cPanel + Domain adindraoffice.id

Panduan ini memindahkan website baru ke hosting client (menggantikan WordPress), lalu
mengaktifkan upload otomatis supaya hasil edit client di **adindraoffice.id/admin** langsung
tampil di website.

**Gambaran alurnya:**

```
Client edit di /admin ──► commit ke GitHub ──► GitHub Actions: build + upload FTP ──► adindraoffice.id
                          (login via OAuth Netlify)                                    (hosting cPanel)
```

> Domain **adindraoffice.id** saat ini sudah mengarah ke hosting cPanel (WordPress lama ada di
> sana). Jadi **DNS tidak perlu diubah**. Cukup ganti isi `public_html`.

Perkiraan waktu: 30–45 menit.

---

## Langkah 1: Backup WordPress lama (wajib)

1. Login ke **cPanel** hosting client.
2. Buka **Files → Backup** (atau *Backup Wizard*):
   - **Download a Home Directory Backup**, simpan file `.tar.gz` di komputer Anda.
   - Di bagian **Download a MySQL Database Backup**, klik nama database WordPress lalu simpan.
3. Jika hosting memakai fitur backup lain (JetBackup, Softaculous), backup lewat fitur itu juga boleh.

Backup ini dipakai bila suatu saat perlu kembali ke WordPress.

---

## Langkah 2: Buat akun FTP khusus untuk upload otomatis

1. Di cPanel buka **Files → FTP Accounts**.
2. Isi form **Add FTP Account**:
   - **Log In**: `deploy` (hasilnya `deploy@adindraoffice.id`)
   - **Password**: klik *Password Generator*, lalu salin dan simpan di tempat aman
   - **Directory**: hapus isian otomatis, lalu isi **`public_html`**
   - **Quota**: Unlimited
3. Klik **Create FTP Account**.
4. Di daftar FTP Accounts, klik **Configure FTP Client** pada akun `deploy`. Catat
   **FTP Server** (biasanya `ftp.adindraoffice.id`) dan **Port** (biasanya `21`).

> Akun ini hanya bisa mengakses `public_html`, jadi lebih aman daripada akun cPanel utama.

---

## Langkah 3: Simpan data FTP di GitHub (Secrets)

1. Buka https://github.com/ptpunyapeluangstudio-arch/adindra-office
2. **Settings → Secrets and variables → Actions**.
3. Di tab **Secrets**, klik **New repository secret** tiga kali:

   | Name | Secret |
   |---|---|
   | `FTP_SERVER` | `ftp.adindraoffice.id` (sesuai Langkah 2) |
   | `FTP_USERNAME` | `deploy@adindraoffice.id` |
   | `FTP_PASSWORD` | password akun FTP |

4. (Opsional) Di tab **Variables**, isi bila perlu:
   - `FTP_PROTOCOL` = `ftp`, **hanya** jika nanti upload gagal karena hosting tidak mendukung FTPS.
   - `FTP_PORT` diisi bila port FTP bukan 21.
   - `FTP_SERVER_DIR` = `public_html/`, **hanya** jika di Langkah 2 direktori akun FTP bukan
     `public_html` (misalnya Anda memakai akun FTP utama).

> Jangan kirim password FTP lewat chat/WhatsApp. Cukup simpan di GitHub Secrets.

---

## Langkah 4: Kosongkan public_html (pindahkan WordPress lama)

1. cPanel → **File Manager** → buka `public_html`.
2. Klik **Settings** (kanan atas), lalu centang **Show Hidden Files (dotfiles)** dan klik **Save**.
3. Klik **+ Folder** dan buat folder baru di **home** (di luar public_html), misalnya `/home/USER/wp-lama`.
4. Di `public_html`, klik **Select All**, lalu **Move**, dan isi tujuan `/wp-lama`.
   **Kecuali** folder yang dipakai hosting, misalnya `.well-known` (SSL) dan `cgi-bin`. Biarkan keduanya.

> Mulai langkah ini sampai Langkah 5 selesai (±5 menit), website akan kosong sementara.
> Lakukan di jam sepi.

---

## Langkah 5: Upload pertama

### Cara otomatis (disarankan)
1. Di GitHub buka tab **Actions** → pilih **Deploy ke hosting** (menu kiri).
2. Klik **Run workflow** → branch `main` → **Run workflow**.
3. Tunggu sampai tanda hijau ✅ (±1–3 menit; upload pertama paling lama).
4. Jika merah ❌, klik job-nya untuk melihat pesan error, lalu cek bagian *Masalah umum*.

### Cara manual (cadangan)
1. Upload `adindraoffice-upload-public_html.zip` ke `public_html` lewat File Manager → **Upload**.
2. Klik kanan file zip → **Extract** → ke `/public_html`.
3. Pastikan `index.html` dan **`.htaccess`** ada langsung di `public_html` (bukan di subfolder),
   lalu hapus file zip-nya.

> Setelah upload otomatis aktif, upload manual tidak diperlukan lagi.

---

## Langkah 6: Aktifkan SSL (HTTPS)

1. cPanel → **Security → SSL/TLS Status**.
2. Pastikan `adindraoffice.id` dan `www.adindraoffice.id` berstatus hijau (AutoSSL).
   Jika belum, klik **Run AutoSSL**.
3. File `.htaccess` sudah otomatis mengarahkan `http://` ke `https://` dan `www` ke tanpa www.

---

## Langkah 7: Cek website

Buka di browser (sebaiknya mode Incognito):

- [ ] https://adindraoffice.id menampilkan website baru
- [ ] http://www.adindraoffice.id diarahkan ke https://adindraoffice.id
- [ ] https://adindraoffice.id/layanan/virtual-office/ diarahkan ke halaman Virtual Office
- [ ] https://adindraoffice.id/halaman-ngawur menampilkan halaman 404 Adindra
- [ ] Form di **Pesan Sekarang** membuka WhatsApp dengan detail pesanan
- [ ] Email `admin@adindraoffice.id` masih bisa menerima email (tidak terpengaruh)

Jika website lama masih muncul: hapus cache browser. Jika hosting memakai LiteSpeed Cache
atau Cloudflare, lakukan *Purge All*.

---

## Langkah 8: Aktifkan dashboard admin untuk client

Login ke `/admin` memakai akun GitHub melalui layanan OAuth Netlify.
**Jangan hapus project Netlify** `adindra-office`, karena layanan login ini membutuhkannya.

1. **Perbarui GitHub OAuth App:**
   GitHub → foto profil → **Settings → Developer settings → OAuth Apps → Adindra Office CMS**
   - **Homepage URL**: `https://adindraoffice.id`
   - **Authorization callback URL**: tetap `https://api.netlify.com/auth/done`
   - Klik **Update application**.
2. **Pastikan provider GitHub terpasang di Netlify:**
   Netlify → project **adindra-office** → **Project configuration → Access & security → OAuth**.
   GitHub harus tercantum di *Authentication providers* (berisi Client ID & Secret dari OAuth App).
3. **Undang client ke repository:**
   - Client membuat akun gratis di https://github.com/signup (pakai email kantor).
   - Anda buka repo → **Settings → Collaborators → Add people**, masukkan username/email client,
     pilih **Write**.
   - Client membuka email undangan dari GitHub lalu klik **Accept invitation**.
4. **Uji login:** buka https://adindraoffice.id/admin, klik **Login with GitHub**, lalu
   **Authorize**. Dashboard harus muncul.
5. **Uji edit:** *Pengaturan Website → Data Perusahaan*, ubah sedikit (mis. tambah spasi lalu
   hapus lagi, atau isi jam operasional), lalu klik **Publish → Publish now**. Cek tab **Actions** di
   GitHub: workflow *Deploy ke hosting* harus berjalan dan hijau. Setelah 1–3 menit, refresh website.

Setelah itu, berikan file **PANDUAN-ADMIN-KLIEN.md** kepada client.

---

## Langkah 9: Bersih-bersih (setelah 1–2 minggu stabil)

- Hapus folder `wp-lama` dan database WordPress lama (cPanel → **MySQL Databases**), setelah
  memastikan backup Langkah 1 tersimpan aman.
- Netlify tetap dibiarkan untuk login dashboard. Deploy di Netlify (`adindra-office.netlify.app`) boleh tetap
  aktif sebagai cadangan/preview.

---

## Masalah umum

| Gejala | Penyebab & solusi |
|---|---|
| Actions error `ECONNREFUSED` / `Timeout` | `FTP_SERVER` atau port salah. Cek *Configure FTP Client* di cPanel. Beberapa hosting memakai nama server seperti `srvXX.namahosting.com` |
| Actions error terkait TLS/SSL/`AUTH TLS` | Hosting tidak mendukung FTPS. Tambahkan Variable `FTP_PROTOCOL` = `ftp` |
| Actions error `530 Login authentication failed` | Username/password salah. Username FTP biasanya lengkap: `deploy@adindraoffice.id` |
| File masuk ke `public_html/public_html/` | Direktori akun FTP sudah `public_html`. Hapus Variable `FTP_SERVER_DIR` |
| Website tampil tanpa gaya/CSS | Upload belum selesai atau cache. Tunggu Actions hijau, lalu refresh (Ctrl+F5) |
| Error 500 setelah upload | Modul Apache tertentu dinonaktifkan hosting. Hubungi support hosting, atau hapus sementara blok `<IfModule mod_headers.c>` di `.htaccess` |
| /admin: "Login with GitHub" gagal / popup tertutup | Provider GitHub belum terpasang di Netlify, atau Client ID/Secret salah. Jika "Visitor access" Netlify aktif dan login tetap gagal, matikan proteksinya |
| /admin: "Not Found" / tidak bisa menyimpan | Akun GitHub client belum menerima undangan collaborator (akses **Write**) |
| Edit di /admin tidak muncul di website | Cek tab **Actions** di GitHub: apakah workflow berjalan dan hijau, lalu purge cache |
| Workflow selesai dengan peringatan "FTP_SERVER belum diisi" | Secrets di Langkah 3 belum diisi |

/* Dashboard Admin Adindra Office: bahasa Indonesia + inisialisasi Decap CMS */
(function () {
  var ID = {
    auth: {
      login: 'Masuk', loggingIn: 'Sedang masuk…', loginWithGitHub: 'Masuk ke Dashboard',
      errors: { email: 'Masukkan email Anda.', password: 'Masukkan kata sandi Anda.' }
    },
    app: {
      header: { content: 'Konten', media: 'Galeri Media', quickAdd: 'Tambah Baru', workflow: 'Alur Kerja' },
      app: { errorHeader: 'Gagal memuat konfigurasi dashboard', configErrors: 'Kesalahan konfigurasi',
        checkConfigYml: 'Periksa file config.yml.', loadingConfig: 'Memuat dashboard…', waitingBackend: 'Menghubungkan…' },
      notFoundPage: { header: 'Halaman tidak ditemukan' }
    },
    collection: {
      sidebar: { collections: 'Menu', allCollections: 'Semua menu', searchAll: 'Cari konten…', searchIn: 'Cari di' },
      collectionTop: { sortBy: 'Urutkan', viewAs: 'Tampilan', viewAsList: 'Tampilan daftar', viewAsGrid: 'Tampilan kotak',
        newButton: '＋ Tambah %{collectionLabel}', newButtonAriaLabel: 'Tambah %{collectionLabel}',
        ascending: 'A → Z / Terlama', descending: 'Z → A / Terbaru',
        searchResults: 'Hasil pencarian "%{searchTerm}"', searchResultsInCollection: 'Hasil pencarian "%{searchTerm}" di %{collection}',
        filterBy: 'Saring', groupBy: 'Kelompokkan' },
      entries: { loadingEntries: 'Memuat konten…', cachingEntries: 'Menyiapkan konten…', longerLoading: 'Mohon tunggu sebentar',
        noEntries: 'Belum ada konten', unpublishedHeader: 'Belum diterbitkan' },
      groups: { other: 'Lainnya', negateLabel: 'Bukan %{label}' },
      defaultFields: { author: { label: 'Penulis' }, updatedOn: { label: 'Diubah' } }
    },
    editor: {
      editorControl: { field: { optional: 'opsional', widgetLabel: 'kolom %{widgetLabel}' } },
      editorControlPane: { widget: {
        required: '%{fieldLabel} wajib diisi.', regexPattern: '%{fieldLabel} tidak sesuai format: %{pattern}.',
        processing: '%{fieldLabel} sedang diproses.', range: '%{fieldLabel} harus antara %{minValue} dan %{maxValue}.',
        min: '%{fieldLabel} minimal %{minValue}.', max: '%{fieldLabel} maksimal %{maxValue}.',
        rangeCount: '%{fieldLabel} harus berisi %{minCount}–%{maxCount} item.', rangeCountExact: '%{fieldLabel} harus berisi tepat %{count} item.',
        rangeMin: '%{fieldLabel} minimal %{minCount} item.', rangeMax: '%{fieldLabel} maksimal %{maxCount} item.',
        invalidPath: "'%{path}' bukan alamat yang valid", pathExists: "Alamat '%{path}' sudah dipakai" } },
      editor: {
        onLeavePage: 'Yakin ingin meninggalkan halaman ini? Perubahan yang belum disimpan akan hilang.',
        onPublishing: 'Terbitkan perubahan ini ke website?',
        onDeletePublishedEntry: 'Yakin ingin menghapus konten ini dari website?',
        onDeleteWithUnsavedChanges: 'Yakin ingin menghapus konten ini beserta perubahan yang belum disimpan?',
        loadingEntry: 'Memuat…', confirmLoadBackup: 'Ada salinan cadangan yang belum disimpan untuk konten ini. Pakai salinan tersebut?'
      },
      editorInterface: { togglePreview: 'Tampilkan/sembunyikan pratinjau', toggleScrollSync: 'Sinkronkan gulir', toggleI18n: 'Bahasa', toggleNotes: 'Catatan' },
      editorToolbar: {
        publishing: 'Menerbitkan…', publish: 'Terbitkan', published: 'Sudah terbit', unpublish: 'Batalkan terbit',
        duplicate: 'Duplikat', unpublishing: 'Membatalkan…', publishAndCreateNew: 'Terbitkan & buat baru',
        publishAndDuplicate: 'Terbitkan & duplikat', deleteEntry: 'Hapus', deletePublishedEntry: 'Hapus dari website',
        deleteUnpublishedChanges: 'Hapus perubahan', deleteUnpublishedEntry: 'Hapus draf',
        saving: 'Menyimpan…', save: 'Simpan', deleting: 'Menghapus…', updating: 'Memperbarui…',
        backCollection: ' Mengedit: %{collectionLabel}', unsavedChanges: 'Belum disimpan', changesSaved: 'Tersimpan',
        draft: 'Draf', inReview: 'Ditinjau', ready: 'Siap', publishNow: 'Terbitkan sekarang',
        deployButtonLabel: 'Lihat di website', deployPreviewButtonLabel: 'Lihat pratinjau', deployPreviewPendingButtonLabel: 'Cek pratinjau'
      },
      editorWidgets: {
        markdown: { bold: 'Tebal', italic: 'Miring', strikethrough: 'Coret', code: 'Kode', link: 'Tautan',
          linkPrompt: 'Masukkan alamat tautan (URL)', headings: 'Judul', quote: 'Kutipan', bulletedList: 'Daftar poin',
          numberedList: 'Daftar bernomor', addComponent: 'Tambah komponen', richText: 'Teks biasa', markdown: 'Markdown',
          toggleMode: { rich: 'Ganti ke mode teks biasa', markdown: 'Ganti ke mode markdown' } },
        image: { choose: 'Pilih gambar', chooseMultiple: 'Pilih gambar', chooseUrl: 'Pakai URL gambar', replaceUrl: 'Ganti dengan URL',
          promptUrl: 'Masukkan URL gambar', chooseDifferent: 'Ganti gambar', addMore: 'Tambah gambar', remove: 'Hapus gambar', removeAll: 'Hapus semua gambar' },
        file: { choose: 'Pilih file', chooseUrl: 'Pakai URL file', chooseMultiple: 'Pilih file', replaceUrl: 'Ganti dengan URL',
          promptUrl: 'Masukkan URL file', chooseDifferent: 'Ganti file', addMore: 'Tambah file', remove: 'Hapus file', removeAll: 'Hapus semua file' },
        headingOptions: { headingOne: 'Judul 1', headingTwo: 'Judul 2', headingThree: 'Judul 3', headingFour: 'Judul 4', headingFive: 'Judul 5', headingSix: 'Judul 6' },
        datetime: { now: 'Sekarang', clear: 'Kosongkan', setToNow: 'Isi %{fieldLabel} dengan waktu sekarang' },
        list: { add: 'Tambah %{item}', addType: 'Tambah %{item}' },
        object: { expand: 'Buka', collapse: 'Tutup' }
      }
    },
    mediaLibrary: {
      mediaLibraryCard: { draft: 'Draf', copy: 'Salin', copyUrl: 'Salin URL', copyPath: 'Salin alamat', copyName: 'Salin nama', copied: 'Tersalin' },
      mediaLibrary: { onDelete: 'Yakin ingin menghapus file yang dipilih?', fileTooLarge: 'File terlalu besar.\nMaksimal %{size} kB.' },
      mediaLibraryModal: { loading: 'Memuat…', close: 'Tutup', noResults: 'Tidak ditemukan.', noAssetsFound: 'Belum ada file.',
        noImagesFound: 'Belum ada gambar.', private: 'Privat ', images: 'Gambar', mediaAssets: 'File media', search: 'Cari…',
        uploading: 'Mengunggah…', upload: 'Unggah', download: 'Unduh', deleting: 'Menghapus…', deleteSelected: 'Hapus yang dipilih', chooseSelected: 'Pakai yang dipilih' }
    },
    ui: {
      default: { goBackToSite: 'Kembali ke website' },
      settingsDropdown: { logOut: 'Keluar', account: 'Menu akun' },
      toast: {
        onFailToLoadEntries: 'Gagal memuat konten: %{details}', onFailToPersist: 'Gagal menyimpan: %{details}',
        onFailToDelete: 'Gagal menghapus: %{details}', onFailToProcessMedia: 'Gambar %{name} tidak bisa dioptimalkan, file asli yang diunggah.',
        missingRequiredField: 'Ada kolom wajib yang belum diisi. Lengkapi dulu sebelum menyimpan.',
        entrySaved: 'Tersimpan. Website diperbarui dalam ±2 menit.', entryPublished: 'Diterbitkan. Website diperbarui dalam ±2 menit.',
        entryPublishing: 'Tersimpan · sedang diterbitkan…', entryUnpublished: 'Batal diterbitkan', entryUpdated: 'Status diperbarui',
        onFailToPublishEntry: 'Gagal menerbitkan: %{details}', viewSite: 'Lihat', viewEntry: 'Lihat konten',
        onLoggedOut: 'Sesi Anda berakhir. Silakan masuk kembali.', onBackendDown: 'Layanan sedang gangguan. Info: %{details}'
      }
    }
  };
  function merge(base, over) {
    var out = {};
    Object.keys(base).forEach(function (k) { out[k] = base[k]; });
    Object.keys(over).forEach(function (k) {
      out[k] = (over[k] && typeof over[k] === 'object' && base[k] && typeof base[k] === 'object') ? merge(base[k], over[k]) : over[k];
    });
    return out;
  }
  var CMS = window.CMS;
  if (!CMS) return;
  try { CMS.registerLocale('id', merge(CMS.getLocale('en') || {}, ID)); } catch (e) { console.error(e); }
  CMS.registerPreviewStyle('/assets/css/style.css');
  CMS.init();
})();

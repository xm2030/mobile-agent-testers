# Contoh penerapan

[English](../../../docs/examples.md) · [简体中文](../../zh-CN/docs/examples.md) · [日本語](../../ja/docs/examples.md) · [Español](../../es/docs/examples.md) · [Português](../../pt-BR/docs/examples.md) · [Tiếng Việt](../../vi/docs/examples.md) · [Türkçe](../../tr/docs/examples.md) · [Deutsch](../../de/docs/examples.md) · [हिन्दी](../../hi/docs/examples.md) · [한국어](../../ko/docs/examples.md) · [العربية](../../ar/docs/examples.md) · [Русский](../../ru/docs/examples.md) · Bahasa Indonesia · [Italiano](../../it/docs/examples.md) · [Svenska](../../sv/docs/examples.md) · [Polski](../../pl/docs/examples.md) · [Shqip](../../sq/docs/examples.md)

Sesi nyata pada aplikasi open source, tanpa yang ditanam. Setiap angka berasal dari [sesi-sesi ini](../../../docs/runs/), tempat setiap laporan dirinci per perangkat.

## Bukan hanya aksesibilitas

Teks besar menghasilkan tangkapan layar paling mencolok, tapi itu hanya sebagian kecil dari yang dilaporkan agen. Setiap persona memiliki tujuan ("menyelesaikan satu tugas tanpa bahasa Inggris", "mengisi setiap kolom teks dengan karakter Turki, emoji, dan teks yang sangat panjang", "keluar dari aplikasi di tengah jalan, lalu kembali lagi") dan mencoba mencapainya seperti pengguna baru, sehingga agen melaporkan apa pun yang menghalangi:

- **Alur yang rusak dan kegagalan senyap**: daftar perangkat yang memuat tanpa henti dan tidak pernah mengatakan tidak ada yang ditemukan (12 dari 20 ponsel), pengiriman gagal yang hanya mengatakan "Error", dialog yang menunggu selamanya saat sebuah alamat tidak merespons, dialog teks yang membuang apa yang Anda ketik setelah satu ketukan yang salah.
- **Onboarding dan izin**: AnkiDroid memblokir penyiapan sampai Anda memberikan akses semua file pada halaman sistem, tanpa penjelasan (8 dari 10 agennya).
- **Terjemahan**: "Get started" tetap berbahasa Inggris pada ponsel berbahasa Portugis, Spanyol, dan Jepang, tab # diberi label "Jogo da velha" (tic-tac-toe) dalam bahasa Portugis, ukuran ditulis "B 14" dalam bahasa Arab, tanggal format ISO alih-alih format ponsel, kebijakan privasi hanya dalam bahasa Inggris.
- **Teks**: typo pada contoh resmi Flutter, pesan teks dihitung sebagai "Files: 1", "#16 #15" di layar beranda tanpa penjelasan.
- **Perangkat**: tablet yang menampilkan tata letak ponsel dalam kolom sempit, keyboard menutupi Cancel dan Confirm, bilah navigasi Android menutupi item terakhir sebuah daftar, aplikasi yang mengabaikan mode gelap.
- **Data**: tidak ada yang tersimpan setelah relaunch (pada aplikasi demo).

Pada LocalSend, 34 dari 46 bug tidak ada hubungannya dengan ukuran teks atau aksesibilitas. Setiap laporan juga diakhiri dengan opini persona dan skor dari 10 (apakah mereka akan tetap memakai aplikasi ini?), jadi satu sesi menunjukkan di mana pengguna baru tersesat, bukan hanya apa yang rusak.

## LocalSend: 20 agen, 20 perangkat, 14 bahasa

<p align="center"><img src="../../../assets/real-findings-localsend-20.png" alt="Empat layar LocalSend dengan garis overflow Flutter, masing-masing dikotak merah: Pixel 7 pada teks 200% di mana keenam tombol Send meluap, iPhone SE berbahasa Swedia dengan ukuran teks terbesar di mana dialog pesan meluap 149 piksel dan menyembunyikan kolom teks serta Confirm, iPad Air berbahasa Jerman di mana tombol Add meluap 114 piksel dari kartunya, dan iPhone SE berbahasa Prancis pada ukuran teks default di mana sebuah baris meluap 28 piksel" width="100%"></p>

[LocalSend](https://github.com/localsend/localsend) adalah aplikasi Flutter dengan 100 ribu bintang. Yang ditemukan agen:

- iPhone SE berbahasa Swedia pada ukuran teks terbesar iOS: dialog pesan meluap 149 px, sehingga kolom teks dan Confirm berada di luar layar dan Anda sama sekali tidak bisa mengirim teks.
- Pixel 7 pada font 200% Android: keenam tombol Send meluap dan memotong label-labelnya menjadi setengah. Sama halnya pada iPhone 16 Plus berbahasa Italia pada ukuran aksesibilitas pertama.
- iPad Air berbahasa Jerman dengan teks besar: "Hinzufügen" melebihi kartunya sejauh 114 px, dan nilai Settings putus di tengah kata.
- iPhone SE berbahasa Prancis pada ukuran teks default: "Recevoir via un lien" meluap 28 px dan menyembunyikan sebuah checkbox.
- Pixel Tablet berbahasa Spanyol: keyboard menutupi Cancel dan Confirm pada dialog alamat.
- Pengiriman manual yang gagal hanya mengatakan "Error", "Erreur", "Fehler", "エラー", "Hata", atau "Erro", tanpa alasan. Pada iOS, alamat yang tidak merespons membuat dialog menunggu tanpa indikator progres (tiga agen).

Total 103 laporan (1 penghambat, 15 utama). Dikelompokkan secara manual, jumlahnya menjadi 46 bug berbeda, dan sebagian besar hanya terlihat oleh satu ponsel:

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="../../../assets/bugs-per-phone-dark.svg">
  <img src="../../../assets/bugs-per-phone-light.svg" alt="29 dari 46 bug LocalSend hanya terlihat oleh satu ponsel, termasuk satu-satunya penghambat. 6 bug terlihat oleh 2 ponsel, 6 oleh 3, dan masing-masing satu oleh 4, 5, 6, 10, dan 12 ponsel: tombol Send yang meluap pada teks besar, tombol ikon tanpa label aksesibilitas, pengiriman gagal yang hanya mengatakan Error, nilai setelan yang terpotong di tengah kata, dan daftar perangkat yang memuat tanpa henti. Tidak ada bug yang terlihat oleh lebih dari 12 dari 20 ponsel." width="100%">
</picture>

69 menit dari awal hingga laporan terakhir (paket Free menjalankan 5 job macOS sekaligus), $4.62 biaya model untuk ke-20 ponsel. Setiap laporan, per perangkat: [docs/runs/localsend-20.md](../../../docs/runs/localsend-20.md). Jalankan sendiri:

```bash
gh workflow run agent-testers.yml -f source_repo=localsend/localsend -f app_dir=app \
  -f app_id=org.localsend.localsend_app -f android_personas=all -f ios_personas=all -f record_video=true
```

## AnkiDroid: 10 agen, langsung dari APK rilis

<p align="center"><img src="../../../assets/real-findings-ankidroid.png" alt="Empat layar AnkiDroid, setiap masalah dikotak merah: Pixel 7 pada teks 200% di mana tombol Again, Hard, Good, dan Easy terpotong setengah (ditampilkan diperbesar), halaman Statistik ponsel yang sama di mana garis-garisnya keluar dari tepi kanan, dan layar selamat datang dalam bahasa Portugis serta Jepang di mana tombol Get started masih berbahasa Inggris" width="100%"></p>

[AnkiDroid](https://github.com/ankidroid/Anki-Android) adalah aplikasi Kotlin dengan 12 ribu bintang. 10 agen pada 10 emulator Android, dari APK rilis GitHub-nya, tanpa build:

- Pixel 7 pada font 200% Android: tombol Again / Hard / Good / Easy terpotong setengah, dan teks Statistik keluar dari tepi kanan. Agen kedua menemukan tombol-tombol itu masih terpotong pada versi alpha 2.26 mereka, di kedua baris, saat "Show large answer buttons" diaktifkan.
- Layar selamat datang mengatakan "Get started" dalam bahasa Inggris pada perangkat yang disetel ke bahasa Portugis, Spanyol, dan Jepang, sementara sisa layar sudah diterjemahkan (tiga agen, masing-masing secara independen).

83 laporan, yang dikelompokkan menjadi 43 masalah berbeda (dua di antaranya berasal dari WebView sistem yang usang pada image emulator Android 10 dan 11, bukan dari aplikasinya). Kurang dari 10 menit dari awal hingga laporan terakhir, $4.69 biaya model untuk ke-10 agen. Setiap laporan: [docs/runs/ankidroid-10.md](../../../docs/runs/ankidroid-10.md). Jalankan sendiri:

```bash
gh workflow run agent-testers.yml -f app_dir=. -f app_id=com.ichi2.anki -f brief=briefs/ankidroid.md \
  -f android_build="curl -fsSL -o anki.apk https://github.com/ankidroid/Anki-Android/releases/download/v2.25.3/AnkiDroid-2.25.3-full-universal.apk" \
  -f apk_path=anki.apk -f android_personas=all -f ios_personas=none -f block_hosts="ankiweb.net www.google-analytics.com"
```

## Contoh animasi resmi Flutter

<p align="center"><img src="../../../assets/real-finding-flutter.png" alt="Dua ponsel pada layar yang sama dari aplikasi contoh animasi Flutter, sebuah Pixel 7 dan iPhone SE berbahasa Prancis, dengan judul Streamling your courses yang dilingkari: kedua agen melaporkan typo ini secara independen" width="100%"></p>

Pada [aplikasi contoh flutter/packages](https://github.com/flutter/packages/tree/main/packages/animations/example), seorang agen pada Pixel 7 dan agen lain pada iPhone SE berbahasa Prancis masing-masing melaporkan typo yang sama, "Streamling your courses" ([baris 110](https://github.com/flutter/packages/blob/main/packages/animations/example/lib/shared_axis_transition.dart#L110)), dan agen Android menyadari aplikasi tersebut mengabaikan mode gelap. 19 menit, $0.47 biaya model.

Sudah menjalankannya pada aplikasi Anda? [Bagikan apa yang ditemukannya](https://github.com/pierridotite/mobile-agent-testers/issues/new?title=Finding:%20) dan itu akan masuk ke [daftar sesi](../../../docs/runs/). Jika Anda mengelola salah satu aplikasi ini dan menganggap sebuah temuan keliru, buka sebuah issue dan temuan itu akan diperbaiki lalu dijalankan ulang.

# FAQ

[English](../../../docs/faq.md) · [简体中文](../../zh-CN/docs/faq.md) · [日本語](../../ja/docs/faq.md) · [Español](../../es/docs/faq.md) · [Português](../../pt-BR/docs/faq.md) · [Tiếng Việt](../../vi/docs/faq.md) · [Türkçe](../../tr/docs/faq.md) · [Deutsch](../../de/docs/faq.md) · [हिन्दी](../../hi/docs/faq.md) · [한국어](../../ko/docs/faq.md) · [العربية](../../ar/docs/faq.md) · [Русский](../../ru/docs/faq.md) · Bahasa Indonesia · [Italiano](../../it/docs/faq.md) · [Svenska](../../sv/docs/faq.md) · [Polski](../../pl/docs/faq.md) · [Shqip](../../sq/docs/faq.md)

## Apakah 20 agen hanya menemukan bug yang sama 20 kali?

Tidak. Pada LocalSend, 103 laporan setara dengan 46 bug berbeda, dan 29 di antaranya hanya ditemukan oleh satu agen, termasuk si penghambat ([diagram](examples.md#localsend-20-agen-20-perangkat-14-bahasa)). Bug kanan-ke-kiri hanya berasal dari dua persona Arab, dan bug tablet hanya dari keempat tablet. Duplikatnya adalah kondisi yang berlaku di seluruh aplikasi dan dialami semua orang, seperti daftar perangkat yang kosong.

## Berapa biayanya?

Runner GitHub gratis untuk repo publik, termasuk macOS. Penggunaan model pada [sesi-sesi ini](../../../docs/runs/) adalah $0.15 hingga $0.55 per agen, jadi sekitar $5 untuk 20 ponsel. Dengan langganan Claude, sesi dihitung dari kuota penggunaan paket Anda, bukan tagihan terpisah. Untuk mengeluarkan lebih sedikit biaya, jalankan `model=haiku` atau model penyedia lain: [docs/cheaper-models.md](../../../docs/cheaper-models.md).

## Berapa lama satu sesi berlangsung?

Setiap agen menjelajah selama 1 hingga 18 menit. 10 agen Android AnkiDroid membutuhkan waktu kurang dari 10 menit dari awal hingga laporan terakhir. 20 perangkat LocalSend membutuhkan 69 menit, termasuk build, karena paket Free menjalankan 5 job macOS sekaligus.

## Apakah saya memerlukan Mac?

Tidak. Semuanya berjalan di runner GitHub: Linux untuk Android, macOS untuk iOS. Anda memerlukan CLI `gh` dan langganan Claude atau API key, dan `./setup.sh` (`.\setup.ps1` di Windows) akan mengurus sisanya.

## Apakah dua sesi akan memberikan hasil yang sama?

Tidak. Setiap agen menjelajah sendiri, jadi dua sesi tidak pernah menempuh jalur yang sama: harapkan jenis bug yang serupa, bukan daftar yang sama persis. Simpan tes berskrip (Maestro, Appium) untuk regresi, lihat [perbandingannya](../../../docs/compare.md).

## Apakah laporan saya bersifat publik?

Tidak. Log repo publik bersifat publik, jadi laporan, tangkapan layar, dan video dienkripsi dengan key Anda sebelum meninggalkan runner, dan hanya Anda yang bisa mendekripsinya. Host analitik diblokir di dalam ponsel. Gunakan akun uji coba, jangan pernah akun asli. Selengkapnya di [PRIVACY.md](../../../PRIVACY.md).

## Bisakah saya menguji aplikasi closed source?

Bisa. Jalankan workflow dari repo privat, dengan `SOURCE_REPO_TOKEN` yang hanya bisa dibaca untuk repo aplikasi Anda, atau arahkan `android_build` dan `ios_build` ke APK atau .app yang sudah dibangun sebelumnya. Repo privat memakai menit Actions Anda, dan menit macOS dihitung sepuluh kali lipat.

## Bisakah saya membuat persona saya sendiri?

Bisa. Sebuah persona hanyalah beberapa baris di [personas.json](../../../personas.json): perangkat, versi OS, bahasa, ukuran teks, mode gelap, lokasi, siapa mereka, dan apa yang mereka coba lakukan. Pengaturan opsional di `device`: `"increase_contrast": true` (Increase Contrast di iOS, teks kontras tinggi di Android), `"reduce_motion": true` (iOS dan web: emulator Android sudah berjalan dengan animasi dimatikan), `"color_filter"` (`"protanopia"`, `"deuteranopia"`, atau `"tritanopia"`, diterapkan pada tangkapan layar di Android, iOS, dan web), dan `"network"` (`"slow"` atau `"flaky"`, hanya emulator Android).

## Apa yang bisa salah?

Kadang sebuah layar salah dibaca: 3 dari 20 agen LocalSend menandai keyboard bahasa Inggris Simulator sebagai bagian dari aplikasi. Beberapa menit per agen mencakup jalur-jalur utama, bukan setiap sudut aplikasi besar. Setiap temuan disertai tangkapan layar bernomor, jadi periksa dulu sebelum mengajukan apa pun.

## Batasan

- Runner GitHub gratis untuk repo publik: sekitar 20 job sekaligus, 5 di antaranya di macOS.
- Pada paket dengan batas penggunaan 5 jam, 20 agen bisa menghabiskannya dalam ~15 menit: jalankan dalam batch 6-10.
- Runner yang di-host ditujukan untuk proyek repo itu sendiri. Untuk aplikasi closed source, jalankan workflow di repo privat Anda atau di Mac Anda sendiri.

## Cara kerjanya

<p align="center"><img src="../../../assets/how-it-works.svg" alt="Cara kerjanya: satu workflow membangun aplikasi, lalu satu emulator atau simulator dengan satu agen per persona, laporan terenkripsi, ringkasan di komputer Anda" width="100%"></p>

- **Persona** menentukan perangkat: model, OS, ukuran font, mode gelap, bahasa, lokasi.
- **Tiga alat per agen**: melihat layar (dengan koordinat ketukan), gestur, mengetik.
- **Pemeriksaan aksesibilitas** pada setiap layar: kontrol tanpa nama dan target sentuh di bawah 48 dp (Android) atau 44 pt (iOS), untuk dikonfirmasi agen pada tangkapan layar.
- **Hasil terenkripsi**: log repo publik bersifat publik, jadi semuanya dienkripsi dengan key Anda.
- **Analitik diblokir** di dalam ponsel, sehingga tes tidak pernah menyentuh statistik asli Anda.
- **Satu ringkasan** di komputer Anda. Dengan `SUMMARY_GROUPING=1`, Claude mengelompokkan laporan yang menggambarkan bug yang sama (satu panggilan melalui login Claude Anda), sehingga Anda melihat berapa banyak persona yang mengalami setiap bug dan persona mana yang menemukan jenis masalah apa. Dengan `SUMMARY_WEBHOOK_URL` disetel, versi singkatnya juga dikirim ke webhook Slack atau Discord Anda, hanya dari komputer Anda.
- **Draf issue** di komputer Anda: `python3 scripts/draft_issues.py runs/<id>` menampilkan pratinjau satu GitHub issue per temuan dari `SUMMARY.md`, dan `--create --repo OWNER/REPO` membuka yang Anda konfirmasi lewat `gh`.
- **Tes** pada setiap push, offline dan tanpa ponsel: pemeriksaan aksesibilitas, matriks persona, ringkasan, hasil terenkripsi ([tests/](../../../tests/)).

## Mengapa bukan Maestro, Appium, atau agent-device?

Mereka menjalankan tes yang Anda tulis. Agen-agen ini mencari apa yang tidak terpikirkan untuk diuji siapa pun.

| | mobile-agent-testers | Maestro, Appium, Detox, e2e |
|---|---|---|
| Yang Anda tulis | Tidak ada: pilih persona dari daftar | Flow atau kode tes |
| Yang terdeteksi | Alur yang rusak, error senyap, terjemahan yang hilang, tata letak pada teks besar, mode gelap, teks yang membingungkan | Apa yang diperiksa setiap tes |
| Hasil sama setiap sesi | Tidak: setiap sesi menjelajah ulang, jadi periksa tangkapan layarnya | Ya |

[agent-device](https://github.com/callstackincubator/agent-device) memberi satu agen coding kendali atas satu simulator. Ini menjalankan sesi penuh: membangun aplikasi, memberi setiap persona perangkatnya sendiri, dan mengumpulkan laporan terenkripsi. Gunakan agen sebelum rilis, dan flow berskrip untuk regresi.

Perbandingan lengkap, dengan Firebase Test Lab Robo, mobile-mcp, phonedriver, dan penguji beta manusia: [docs/compare.md](../../../docs/compare.md).

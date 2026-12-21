<div align="center">

<img src="../../assets/logo.svg" alt="" width="96" height="96">

# mobile-agent-testers

**20 penguji AI pada 20 ponsel berbeda, secara paralel, di runner gratis GitHub.**

[![Tests](https://github.com/pierridotite/mobile-agent-testers/actions/workflows/tests.yml/badge.svg)](https://github.com/pierridotite/mobile-agent-testers/actions/workflows/tests.yml)
[![Stars](https://img.shields.io/github/stars/pierridotite/mobile-agent-testers?style=flat)](https://github.com/pierridotite/mobile-agent-testers/stargazers)
[![License: MIT](https://img.shields.io/badge/license-MIT-green)](../../LICENSE)
![iOS + Android](https://img.shields.io/badge/platforms-iOS%20%2B%20Android-blue)
![Claude Code plugin](https://img.shields.io/badge/Claude%20Code-plugin-orange)
[![Paper](https://img.shields.io/badge/paper-Explore--Compile--Replay-18181B)](https://doi.org/10.5281/zenodo.24565285)

**[Contoh](docs/examples.md)** · **[Demo dashboard](https://pierridotite.github.io/mobile-agent-testers/)** · **[Perbandingan](../../docs/compare.md)** · **[FAQ](docs/faq.md)** · **[Persona](../../personas.json)** · **[Berkontribusi](../../CONTRIBUTING.md)**

<sub>[English](../../README.md) · [简体中文](../zh-CN/README.md) · [日本語](../ja/README.md) · [Español](../es/README.md) · [Português](../pt-BR/README.md) · [Tiếng Việt](../vi/README.md) · [Türkçe](../tr/README.md) · [Deutsch](../de/README.md) · [हिन्दी](../hi/README.md) · [한국어](../ko/README.md) · [العربية](../ar/README.md) · [Русский](../ru/README.md) · Bahasa Indonesia · [Italiano](../it/README.md) · [Svenska](../sv/README.md) · [Polski](../pl/README.md) · [Shqip](../sq/README.md)</sub>

<sub>Bagian dari agent tester yang dibangun di atas ECR: **mobile-agent-testers** · [web-agent-testers](https://github.com/pierridotite/web-agent-testers) · [Explore-Compile-Replay](https://github.com/pierridotite/explore-compile-replay) · [beranda](https://pierridotite.github.io/explore-compile-replay/)</sub>

<a href="https://www.linkedin.com/in/pierre-raffalli/"><picture><source media="(prefers-color-scheme: dark)" srcset="../../assets/linkedin-follow-dark.svg"><img src="../../assets/linkedin-follow-light.svg" alt="Follow Pierre Raffalli on LinkedIn" width="250" height="40"></picture></a>
<a href="https://doi.org/10.5281/zenodo.24565285"><picture><source media="(prefers-color-scheme: dark)" srcset="../../assets/paper-button-dark.svg"><img src="../../assets/paper-button-light.svg" alt="Read the ECR paper on Zenodo" width="250" height="40"></picture></a><br>
<a href="https://trendshift.io/repositories/371956?utm_source=trendshift-badge&amp;utm_medium=badge&amp;utm_campaign=badge-trendshift-371956" target="_blank" rel="noopener noreferrer"><img src="https://trendshift.io/api/badge/trendshift/repositories/371956/daily?language=Python" alt="pierridotite%2Fmobile-agent-testers | Trendshift" width="250" height="55"/></a>
<a href="https://trendshift.io/repositories/371956?utm_source=trendshift-badge&amp;utm_medium=badge&amp;utm_campaign=badge-trendshift-371956" target="_blank" rel="noopener noreferrer"><img src="https://trendshift.io/api/badge/trendshift/repositories/371956/daily" alt="pierridotite%2Fmobile-agent-testers | Trendshift" width="250" height="55"/></a>

<sub>Halaman ini diterjemahkan dari bahasa Inggris dan mungkin sedikit tertinggal; sumber utamanya adalah [README.md](../../README.md).</sub>

</div>

<p align="center"><a href="../../assets/launch-video.mp4"><img src="../../assets/launch-video.gif" alt="Video peluncuran, 26 detik. Pertama, rekaman layar asli dari 20 penguji AI yang memakai LocalSend secara bersamaan: 10 emulator Android dan 10 simulator iOS dalam 14 bahasa, setiap ponsel menampilkan jumlah masalah yang dilaporkannya, total 103. Lalu peta aplikasi demo di dashboard: setiap layar, satu jalur berwarna per penguji, sebuah bug yang diubah menjadi tes, dan sebuah jalur yang diputar ulang tanpa model. Membuka video dengan suara." width="100%"></a><br>
<sub>Ponsel-ponsel ini adalah rekaman layar asli dari sesi LocalSend; petanya adalah dashboard pada <a href="../../demo-app/">aplikasi demo</a>. <a href="../../assets/launch-video.mp4">Video dengan suara (MP4)</a> · <a href="../../assets/localsend-20.mp4">Ke-20 ponsel, rekaman lengkap</a> · <a href="../../docs/runs/localsend-20.md">Sesinya, per perangkat</a></sub></p>

**Singkatnya.** Tidak perlu menulis skrip tes. Setiap penguji adalah agen Claude Code dengan Simulator
iOS atau emulator Android sendiri di GitHub Actions. Ia memainkan sebuah persona (iPhone
SE berbahasa Swedia dengan ukuran teks terbesar, Pixel 7 pada 200%, iPad berbahasa
Jerman, bahasa Arab dari kanan ke kiri...), memakai aplikasi Anda seperti pengguna baru
(atau menjalankan fitur yang Anda tunjuk) dan menulis laporan bug dengan tangkapan layar.
Flutter, React Native, Expo, Kotlin dan Swift native, Kotlin Multiplatform, Capacitor,
dan .NET MAUI.

**Apa yang bukan.** Bukan pengganti tes E2E untuk pembayaran, login, atau integritas data: run agen tidak deterministik dan sebuah temuan bisa salah, jadi jangan jadikan pemblokir. Tidak menjamin cakupan, bukan tes performa atau keamanan aplikasi Anda, dan tetap butuh perawatan: brief dan trace yang disimpan mengikuti aplikasi Anda. [docs/scope.md](../../docs/scope.md)

> [!TIP]
> **Menguji situs web?** [web-agent-testers](https://github.com/pierridotite/web-agent-testers) menjalankan penguji yang memainkan persona di browser desktop dan ponsel dari Claude Code, lalu mengubah setiap jalur menjadi tes Playwright.

## Mulai cepat

```bash
gh repo create my-testers --public --template pierridotite/mobile-agent-testers --clone
cd my-testers && ./setup.sh           # key pair + secrets + Claude token (Windows: .\setup.ps1)
gh workflow run agent-testers.yml     # demo: 2 Android + 2 iOS testers, ~20 min
bash scripts/collect.sh <run id>      # decrypts reports, writes runs/<id>/SUMMARY.md
```

Lalu untuk aplikasi Anda sendiri:

```bash
gh workflow run agent-testers.yml -f source_repo=you/app -f app_id=com.you.app \
  -f android_personas=anna,malik -f ios_personas=clara,jonas
```

Atau biarkan Claude yang mengaturnya untuk Anda: `/plugin marketplace add pierridotite/mobile-agent-testers`, lalu `/plugin install mobile-agent-testers@mobile-agent-testers`.

Semua input (build, brief, laporan bug, model yang lebih murah, argumen build, video) dan framework yang didukung: [docs/configuration.md](docs/configuration.md).

<details>
<summary>Apa yang ditemukan sesi demo</summary>

Aplikasi demo memiliki [11 bug yang sengaja ditanam](../../demo-app/BUGS.md). Dalam [satu sesi](../../docs/runs/), 4 penguji demo menemukan 9 di antaranya (2 hingga 7 menit per agen, sekitar 21 menit untuk keseluruhan sesi, termasuk build), ditambah masalah nyata yang tidak ditanam siapa pun (tombol di bawah bilah navigasi Android, data tidak tersimpan setelah relaunch). Penggunaan model: $0.87 untuk keempatnya.

</details>

## Biaya, waktu, dan batasan

Diukur pada 30 agen Sonnet dari dua run terbesar yang dipublikasikan ([LocalSend](../../docs/runs/localsend-20.md), [AnkiDroid](../../docs/runs/ankidroid-10.md)), semua agen dihitung:

- **Pemakaian model per ponsel:** median $0,27, persentil ke-90 $0,48, tertinggi $0,56. Sejak pemangkasan cache dan alat pada Desember, agen LocalSend yang sama berbiaya $0,14 masing-masing ([halaman biaya](../../docs/runs/cost-2026-12.md)). Dengan langganan Claude, ini dihitung ke pemakaian paket Anda.
- **Waktu agen per ponsel:** median 4 menit, persentil ke-90 8 menit, ditambah build dan booting tiap perangkat. Runner GitHub gratis untuk repo publik; di repo privat, menit macOS dihitung sepuluh kali.
- **Aturan berhenti:** paling banyak 400 giliran per agen, 120 menit per job, host di `block_hosts` diblokir di dalam ponsel.
- **Run berulang:** 10 persona yang sama dijalankan dua kali menghabiskan $2,19 dan $2,08; jalur yang disimpan, diputar ulang pada build yang tidak berubah, memberi hasil yang direkamnya 137 kali dari 140; laporan yang berasal dari penyiapan tes, bukan dari aplikasi: 4 dari 103 di LocalSend, 17 dari 83 di AnkiDroid. Apakah dua run menemukan bug yang sama belum diukur. Setiap angka beserta run-nya: [catatan keandalan](../../docs/reliability.md) (dalam bahasa Inggris).

Apa yang paling sering rusak, dan bagaimana setiap kasus muncul di halaman run alih-alih lolos diam-diam: [docs/failure-modes.md](../../docs/failure-modes.md). Memutar ulang jalur agen masih eksperimental: 4 dari 10 lolos pada percobaan pertama di LocalSend, 0 dari 10 di AnkiDroid, karena layar yang hanya muncul saat pertama kali dibuka menghentikannya.

## Keamanan dan data

Aplikasi yang diuji dianggap tidak tepercaya. Setiap agen hanya bisa memakai alat dari brief-nya (`adb` di emulatornya sendiri yang sekali pakai, skrip tangkapan layar, skrip mengetik) dan hanya menulis di bawah `results/`. Laporan, tangkapan layar, dan trace dienkripsi di runner dengan kunci publik Anda; log publik hanya menampilkan jumlah dan status. Tidak ada server dan tidak ada yang ditambahkan ke aplikasi Anda. Komponen dan batas kepercayaan: [docs/architecture.md](../../docs/architecture.md). Melaporkan kerentanan: [SECURITY.md](../../SECURITY.md).

Alat ini juga menguji dirinya sendiri: 421 tes offline di Python 3.9 dan 3.13 setiap push, sekitar 90 di antaranya pada batas-batas ini (symlink dan `..` di arsip, entitas XML, rahasia tidak pernah di baris perintah, alat yang diizinkan untuk agen). [docs/self-tests.md](../../docs/self-tests.md)

## Cara mengadopsi

1. **Bayangan:** jalankan manual atau terjadwal pada build rilis, di luar pipeline Anda. Baca laporannya dan putuskan apakah sepadan dengan biayanya.
2. **Triase:** pertahankan persona yang menemukan masalah nyata, tulis brief untuk fitur utama, dan ubah temuan yang terkonfirmasi menjadi issue ([scripts/draft_issues.py](../../scripts/draft_issues.py)).
3. **Kompilasi dan putar ulang** (Android, eksperimental): bug yang layak disimpan menjadi flow [Maestro](https://maestro.dev) yang diputar ulang tanpa model ([docs/replay.md](../../docs/replay.md)).

Versi yang didukung (Python, level API emulator, iOS, Xcode, Maestro, Playwright, Claude Code) dan cara memperbarui: [docs/support.md](../../docs/support.md). Untuk melepasnya, hapus repo dan rahasianya; laporan, temuan, dan flow yang dikompilasi tetap bisa dibaca tanpa alat ini ([biaya keluar](../../docs/support.md#exit-cost)).

## Apa yang dilakukannya

Setiap persona menjelajahi aplikasi Anda seperti pengguna baru dan melaporkan apa yang menghalangi, dengan tangkapan layar bernomor. Satu sesi juga dapat mengikuti satu fitur dari awal hingga akhir, mereproduksi laporan bug, menulis laporan perbaikan, membandingkan dua versi, atau menguji situs web di ponsel. Satu penggunaan per sesi, diatur dengan input di atas.

<details>
<summary>Keenam penggunaan, satu per satu</summary>

| Penggunaan | Yang Anda dapatkan |
|---|---|
| **Menjelajah seperti pengguna baru** (default) | Setiap persona mencoba mencapai tujuannya dan melaporkan apa yang menghalangi, dengan tangkapan layar bernomor. |
| **Menjalankan satu fitur dari awal hingga akhir** | Brief Anda mengirim setiap agen melalui satu mekanisme penuh: ketuk, geser, mengetik, relaunch, deep link. [Brief AnkiDroid](../../briefs/ankidroid.md) menemukan kolom Back dari kartu baru yang tersembunyi di balik keyboard. |
| **Mereproduksi laporan bug** | Setiap ponsel menjawab ya, tidak, atau tidak jelas, dengan tangkapan layar ([brief](../../briefs/reproduce.md)). |
| **Mendapatkan laporan perbaikan** | Di mana setiap persona ragu, apa yang diharapkannya, apa yang harus diubah lebih dulu ([brief](../../briefs/improve.md)). |
| **Membandingkan dua versi** | Persona yang sama pada dua branch atau build, lalu satu tabel tujuan, skor, dan masalah ([caranya](../../docs/compare-versions.md)). |
| **Menguji situs web di ponsel** | Persona yang sama di browser ponsel, pada situs atau aplikasi web apa pun. Berjalan di runner Linux gratis ([konfigurasi](docs/configuration.md)). |

</details>

Model apa pun yang kompatibel dengan Anthropic berfungsi, dari Claude Haiku hingga OpenRouter, DeepSeek, Kimi, GLM, MiniMax, atau Qwen; temuan hanya sebaik kemampuan model membaca tangkapan layar ([docs/cheaper-models.md](../../docs/cheaper-models.md)). Maestro atau Appium menjalankan tes yang Anda tulis; agen-agen ini mencari apa yang tidak terpikirkan untuk diuji siapa pun ([perbandingannya](../../docs/compare.md)).

## Lihat setiap layar dalam satu peta

<a href="https://pierridotite.github.io/mobile-agent-testers/"><img src="../../assets/dashboard.png" alt="Peta LocalSend: setiap layar sebagai kartu, dibaca dari kiri ke kanan sejak peluncuran, satu garis berwarna untuk setiap penguji, garis putus-putus di mana hanya robot yang pergi, ringkasan di sebelah kanan" width="100%"></a>

Setiap layar yang dijangkau penguji, dengan jalur masing-masing dalam warnanya sendiri dan peta panas dari titik ketukan mereka. Pilih perangkat di menu Device untuk melihat layar dalam bentuknya (ponsel atau tablet) dan peta panasnya sendiri. Beri komentar pada sebuah layar, atau ubah apa yang salah di dalamnya menjadi sebuah pemeriksaan.

<p align="center"><a href="https://pierridotite.github.io/mobile-agent-testers/"><picture><source media="(prefers-color-scheme: dark)" srcset="../../assets/demo-try-dark.svg"><img src="../../assets/demo-try-light.svg" alt="Try the live demo in your browser" width="190" height="54"></picture></a></p>

Pada sesi Anda sendiri: `python3 scripts/dashboard.py runs/<id>`. Berjalan di komputer Anda dan hasilnya tidak pernah meninggalkannya ([docs/dashboard.md](../../docs/dashboard.md)).

## Setiap bug menjadi sebuah tes

Penguji yang menemukan bug telah menempuh jalur yang tidak akan pernah ditulis oleh skrip mana pun. Setiap penguji Android menyimpan jalur itu sebagai trace, dengan setiap ketukan dinamai sesuai elemen di bawah jari. Dengan `-f replay_path=true`, jalur tersebut diputar ulang di ponsel yang sama tepat setelah agen, tanpa model. Sebuah pemeriksaan yang ditambahkan pada peta menjadikan bug tersebut bagian dari tes: replay mengatakan `bug` selama bug itu masih ada, dan `fixed` setelah hilang ([docs/replay.md](../../docs/replay.md)).

Trace-trace ini mengikuti Explore-Compile-Replay (ECR), format terbuka saya yang mengompilasi jalur seorang agen menjadi sebuah flow [Maestro](https://maestro.dev). Baru Android untuk saat ini. ECR punya repositori sendiri dan sebuah paper, yang diukur di LocalSend dengan trace yang direkam para tester ini: tidak ada regresi sisipan yang berakhir hijau, dan perbaikan satu langkah diterima untuk 25 dari 26 trace yang rusak karena teks yang diubah kata-katanya.

<p align="center">
<a href="https://doi.org/10.5281/zenodo.24565285"><picture><source media="(prefers-color-scheme: dark)" srcset="../../assets/paper-button-dark.svg"><img src="../../assets/paper-button-light.svg" alt="Read the ECR paper on Zenodo" width="250" height="40"></picture></a>
<a href="https://github.com/pierridotite/explore-compile-replay"><picture><source media="(prefers-color-scheme: dark)" srcset="../../assets/ecr-repo-button-dark.svg"><img src="../../assets/ecr-repo-button-light.svg" alt="Open the ECR repository on GitHub" width="250" height="40"></picture></a>
<br>
<sub><a href="https://github.com/pierridotite/explore-compile-replay#paper">Kutip (BibTeX)</a></sub>
</p>

## Sesi nyata

Aplikasi open source, tanpa yang ditanam. Pada [LocalSend](https://github.com/localsend/localsend) (Flutter, 100 ribu bintang), 20 ponsel dalam 14 bahasa menemukan 46 bug berbeda dalam 69 menit, dengan biaya model $4.62. Satu di antaranya penghambat: pada iPhone SE berbahasa Swedia dengan ukuran teks terbesar, Anda sama sekali tidak bisa mengirim pesan teks.

<details>
<summary>Tiga sesi: LocalSend, AnkiDroid, contoh animasi Flutter</summary>

| Aplikasi | Ponsel | Yang ditemukan agen | Waktu, penggunaan model |
|---|---|---|---|
| [LocalSend](https://github.com/localsend/localsend) (Flutter, 100 ribu bintang) | 20: 10 Android, 10 iOS, 14 bahasa | 46 bug berbeda, 1 penghambat: pada iPhone SE berbahasa Swedia dengan ukuran teks terbesar, Anda sama sekali tidak bisa mengirim pesan teks | 69 mnt, $4.62 |
| [AnkiDroid](https://github.com/ankidroid/Anki-Android) (Kotlin, 12 ribu bintang, APK rilis) | 10 Android | 43 masalah berbeda, di antaranya tombol jawaban yang terpotong setengah pada font 200% dan "Get started" yang masih berbahasa Inggris pada tiga bahasa | kurang dari 10 mnt, $4.69 |
| [Contoh animasi Flutter](https://github.com/flutter/packages/tree/main/packages/animations/example) | 1 Android, 1 iOS | Typo yang sama, dilaporkan oleh kedua agen secara independen, dan aplikasi yang mengabaikan mode gelap | 19 mnt, $0.47 |

</details>

34 dari 46 bug LocalSend tidak ada hubungannya dengan ukuran teks atau aksesibilitas: alur yang rusak, kegagalan senyap, terjemahan yang hilang, tata letak tablet. Tangkapan layar, setiap temuan, dan perintah untuk menjalankannya lagi: [docs/examples.md](docs/examples.md).

**Sudah menguji aplikasi Anda sendiri?** [Tambahkan ke daftar ini](https://github.com/pierridotite/mobile-agent-testers/issues/new?template=show-your-app.yml): aplikasinya, ponselnya, apa yang ditemukan agen, dan tautan publik (sesi Anda, atau issue yang Anda buka di repositori aplikasi). Aplikasi dengan bug yang sudah dilaporkan ke pengembangnya ditaruh paling atas. Setelah masuk daftar, pasang [badge-nya](../../docs/share.md#the-badge) di README Anda.

## Berkontribusi

[Issue siap dikerjakan](https://github.com/pierridotite/mobile-agent-testers/issues/9), beberapa di antaranya [good first issues](https://github.com/pierridotite/mobile-agent-testers/labels/good%20first%20issue): persona baru, CLI agen lain, GitLab CI, terjemahan. Beri komentar pada yang Anda ambil agar tidak ada dua orang yang membangun hal yang sama. [CONTRIBUTING.md](../../CONTRIBUTING.md) menjelaskan di mana setiap hal dimulai dan cara mengujinya secara offline. Sudah menggabungkan pull request, atau menjalankannya pada aplikasi Anda? [Tunjukkan hasil kerja Anda](../../docs/share.md).

## Versi hosting untuk tim (sedang dijajaki)

Workflow di sini tetap gratis, open source, dan lengkap. Saya sedang menjajaki versi hosting untuk tim dengan aplikasi privat: termasuk runner macOS (pada repo privat, GitHub menghitung setiap menit macOS sepuluh kali lipat) dan dashboard web untuk berbagi laporan dengan seluruh tim, termasuk manajer produk.

Apakah ini akan membantu tim Anda? [Jawab tiga pertanyaan](https://github.com/pierridotite/mobile-agent-testers/issues/new?template=teams.yml) atau [hubungi saya di LinkedIn](https://www.linkedin.com/in/pierre-raffalli/). Sudah menjalankannya pada aplikasi Anda? [Beri tahu saya apa yang ditemukannya dan apa yang menghalangi](https://github.com/pierridotite/mobile-agent-testers/issues/new?template=usage-feedback.yml).

## Riwayat bintang

<a href="https://star-history.com/#pierridotite/mobile-agent-testers&Date"><picture><source media="(prefers-color-scheme: dark)" srcset="https://api.star-history.com/svg?repos=pierridotite/mobile-agent-testers&type=Date&theme=dark"><img src="https://api.star-history.com/svg?repos=pierridotite/mobile-agent-testers&type=Date" alt="Star History Chart"></picture></a>

## Kredit

[Claude Code](https://docs.claude.com/en/docs/claude-code) ·
[AXe](https://github.com/cameroncooke/axe) ·
[android-emulator-runner](https://github.com/ReactiveCircus/android-emulator-runner)

## Kontributor

Terima kasih kepada semua yang telah berkontribusi. Ingin membantu? [Mulai di sini](../../CONTRIBUTING.md).

<a href="https://github.com/pierridotite/mobile-agent-testers/graphs/contributors"><img src="https://contrib.rocks/image?repo=pierridotite/mobile-agent-testers" alt="Contributors" /></a>

Dibuat oleh Pierre Raffalli · [LinkedIn](https://www.linkedin.com/in/pierre-raffalli/) · [GitHub](https://github.com/pierridotite) · Lisensi MIT

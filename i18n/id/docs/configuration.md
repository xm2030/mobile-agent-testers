# Menguji aplikasi Anda sendiri

[English](../../../docs/configuration.md) · [简体中文](../../zh-CN/docs/configuration.md) · [日本語](../../ja/docs/configuration.md) · [Español](../../es/docs/configuration.md) · [Português](../../pt-BR/docs/configuration.md) · [Tiếng Việt](../../vi/docs/configuration.md) · [Türkçe](../../tr/docs/configuration.md) · [Deutsch](../../de/docs/configuration.md) · [हिन्दी](../../hi/docs/configuration.md) · [한국어](../../ko/docs/configuration.md) · [العربية](../../ar/docs/configuration.md) · [Русский](../../ru/docs/configuration.md) · Bahasa Indonesia · [Italiano](../../it/docs/configuration.md) · [Svenska](../../sv/docs/configuration.md) · [Polski](../../pl/docs/configuration.md) · [Shqip](../../sq/docs/configuration.md)

```bash
gh workflow run agent-testers.yml -f source_repo=you/app -f app_id=com.you.app \
  -f android_personas=anna,malik -f ios_personas=clara,jonas
```

| Input | |
|---|---|
| `source_repo`, `ref` | Repo dan branch aplikasi (kosong = repo ini). Repo privat: tambahkan secret `SOURCE_REPO_TOKEN` yang hanya bisa dibaca |
| `app_dir`, `app_id` | Folder aplikasi, package Android / bundle id iOS (jika platform lain memakai id berbeda, id itu dibaca dari aplikasi yang sudah dibangunnya) |
| `android_personas`, `ios_personas` | Id dari [personas.json](../../../personas.json), satu ponsel untuk masing-masing, `all`, atau `none` untuk melewati satu platform. 20 sudah siap: 14 bahasa, kanan ke kiri, tablet, teks dari kecil hingga ukuran aksesibilitas terbesar, kontras ditingkatkan, gerakan dikurangi, filter buta warna, dan jaringan yang tidak stabil |
| `brief` | Instruksi agen: [AGENT_BRIEF.md](../../../AGENT_BRIEF.md) untuk menjelajah, [briefs/improve.md](../../../briefs/improve.md) untuk laporan perbaikan, [briefs/map.md](../../../briefs/map.md) untuk menemukan setiap layar bagi peta [dashboard](../../../docs/dashboard.md), atau brief Anda sendiri untuk satu fitur |
| `bug_report` | Bug untuk direproduksi, bukan dijelajahi: sebuah issue (`owner/repo#123` atau URL-nya) atau langkah-langkahnya sebagai teks. Setiap agen mengikutinya di perangkatnya sendiri ([briefs/reproduce.md](../../../briefs/reproduce.md)) |
| `web_personas`, `web_url` | Id persona web (`tom`, `amelie`, `lena`, `arjun`), `all`, atau `none` (default), dan alamat situs yang akan diuji. Platform lain tetap memakai nilai default masing-masing, jadi atur `android_personas=none` dan `ios_personas=none` untuk sesi khusus web. |
| `model`, `llm_base_url` | `sonnet` secara default, `haiku` untuk mengeluarkan lebih sedikit biaya, atau API apa pun yang kompatibel dengan Anthropic dengan key-nya di secret `LLM_API_KEY` ([docs/cheaper-models.md](../../../docs/cheaper-models.md)) |
| `framework` | `auto` (default) atau paksa salah satu framework di bawah |
| `android_build` + `apk_path`, `ios_build` + `ios_app_path` | Perintah build Anda sendiri, atau unduhan aplikasi yang sudah dibangun (path relatif terhadap `app_dir`) |
| `build_args` | Argumen tambahan untuk build otomatis kedua platform, seperti `--dart-define=API_URL=https://staging.example.com` untuk Flutter (argumen Gradle dan xcodebuild untuk yang lain). Key-nya masukkan ke secret `BUILD_ARGS`: input sesi bersifat publik pada repo publik. Kode build aplikasi itu sendiri juga bisa membaca secret itu, jadi gunakan key yang berumur pendek atau staging, jangan yang permanen |
| `block_hosts` | Host analitik yang diblokir selama pengujian |
| `record_video` | Rekaman layar setiap ponsel, dienkripsi bersama laporan |
| `replay_path` | Eksperimental, Android: setelah setiap agen, jalurnya diputar ulang di ponsel yang sama tanpa model ([docs/replay.md](../../../docs/replay.md)) |
| `replay_traces`, `replay_times` | Eksperimental, Android: tanpa agen. Trace yang disimpan di sebuah folder repo diputar ulang `replay_times` kali masing-masing (default 20) pada ponsel setiap persona, tanpa model ([docs/replay.md](../../../docs/replay.md#replay-kept-traces-many-times)) |
| `map` | Eksperimental, Android: memetakan setiap layar terlebih dahulu. `robot`: robot tanpa model, gratis. `robot+agent`: robot, lalu agen hanya untuk formulir yang tidak bisa dilaluinya. `robot+haiku`: sama, Haiku dulu, dan model Anda hanya jika Haiku tidak membuka apa pun yang baru. `changes`: tanpa model, apa yang berubah sejak peta yang disimpan, dan trace yang disimpan diputar ulang sekali. Gunakan satu persona ([docs/dashboard.md](../../../docs/dashboard.md)) |

**Didukung langsung** (terdeteksi otomatis):

| Framework | Android | Simulator iOS |
|---|---|---|
| Flutter | `flutter build apk --debug` | `flutter build ios --simulator` |
| React Native / Expo | Gradle release | Xcode, arm64 |
| Kotlin / Java native, Swift / Objective-C | Gradle debug | Xcode, arm64 |
| Kotlin Multiplatform | Gradle debug | Proyek Xcode dari aplikasi iOS |
| Capacitor / Ionic | Gradle debug setelah `cap sync` | Xcode setelah `cap sync` |
| NativeScript (beta) | `ns build android` (debug) | `ns build ios` (simulator) |
| .NET MAUI (beta) | `dotnet publish` | `dotnet build` untuk `iossimulator-arm64` |
| Lainnya | `android_build` + `apk_path` | `ios_build` + `ios_app_path` |

Agen membaca layar dari tangkapan layar dan accessibility tree, jadi toolkit UI
apa pun berfungsi. Widget yang diberi label (Flutter `Semantics`,
`contentDescription`, `accessibilityLabel`) memberi mereka target ketukan yang
lebih presisi.

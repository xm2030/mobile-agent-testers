# Testoni aplikacionin tuaj

[English](../../../docs/configuration.md) · [简体中文](../../zh-CN/docs/configuration.md) · [日本語](../../ja/docs/configuration.md) · [Español](../../es/docs/configuration.md) · [Português](../../pt-BR/docs/configuration.md) · [Tiếng Việt](../../vi/docs/configuration.md) · [Türkçe](../../tr/docs/configuration.md) · [Deutsch](../../de/docs/configuration.md) · [हिन्दी](../../hi/docs/configuration.md) · [한국어](../../ko/docs/configuration.md) · [العربية](../../ar/docs/configuration.md) · [Русский](../../ru/docs/configuration.md) · [Bahasa Indonesia](../../id/docs/configuration.md) · [Italiano](../../it/docs/configuration.md) · [Svenska](../../sv/docs/configuration.md) · [Polski](../../pl/docs/configuration.md) · Shqip

```bash
gh workflow run agent-testers.yml -f source_repo=you/app -f app_id=com.you.app \
  -f android_personas=anna,malik -f ios_personas=clara,jonas
```

| Parametri | |
|---|---|
| `source_repo`, `ref` | Depoja e aplikacionit dhe dega (bosh = kjo depo). Për një depo private, shtoni sekretin `SOURCE_REPO_TOKEN` me leje vetëm për lexim |
| `app_dir`, `app_id` | Dosja e aplikacionit, paketa Android / identifikuesi i paketës iOS (nëse platforma tjetër përdor një identifikues tjetër, ai lexohet nga aplikacioni i ndërtuar për atë platformë) |
| `android_personas`, `ios_personas` | Identifikuesit nga [personas.json](../../../personas.json), nga një telefon për çdo profil përdoruesi, `all` ose `none` për të anashkaluar një platformë. 20 profile të gatshme mbulojnë 14 gjuhë, shkrimin nga e djathta në të majtë, tabletat, tekstin nga madhësia e vogël deri te madhësia më e madhe për aksesueshmëri, kontrastin e rritur, lëvizjet e reduktuara, filtrin për daltonizëm dhe rrjetin e paqëndrueshëm |
| `brief` | Përdorni [AGENT_BRIEF.md](../../../AGENT_BRIEF.md) për ta udhëzuar agjentin të eksplorojë, [briefs/improve.md](../../../briefs/improve.md) për një raport përmirësimesh, [briefs/map.md](../../../briefs/map.md) për të gjetur çdo ekran për hartën në [panelin e kontrollit](../../../docs/dashboard.md), ose udhëzimet tuaja për një funksion të vetëm |
| `bug_report` | Përcaktoni një gabim për t’u riprodhuar në vend të eksplorimit, duke dhënë një çështje (`owner/repo#123` ose URL-ja e saj) ose hapat të shkruar si tekst. Çdo agjent i ndjek në pajisjen e vet ([briefs/reproduce.md](../../../briefs/reproduce.md)) |
| `web_personas`, `web_url` | Identifikuesit e profileve të përdoruesve për ueb (`tom`, `amelie`, `lena`, `arjun`), `all` ose `none` (parazgjedhja), dhe adresa e faqes që do të testohet. Platformat e tjera ruajnë vlerat e tyre të parazgjedhura, prandaj vendosni `android_personas=none` dhe `ios_personas=none` për një ekzekutim vetëm në ueb. |
| `model`, `llm_base_url` | Si parazgjedhje përdoret `sonnet`. Përdorni `haiku` për kosto më të ulët ose çdo API të përputhshme me Anthropic, me çelësin në sekretin `LLM_API_KEY`. Për Codex CLI në çdo platformë, përdorni `codex:<model>` me sekretin `OPENAI_API_KEY`. Për OpenCode në Android, përdorni `opencode:<provider>/<model>` me sekretin `LLM_API_KEY` ([docs/cheaper-models.md](../../../docs/cheaper-models.md)) |
| `framework` | `auto` (parazgjedhja), ose caktoni shprehimisht një nga kuadrot e zhvillimit më poshtë |
| `android_build` + `apk_path`, `ios_build` + `ios_app_path` | Komanda juaj e ndërtimit ose shkarkimi i një aplikacioni të ndërtuar paraprakisht (shtigjet llogariten në raport me `app_dir`) |
| `build_args` | Argumente shtesë për ndërtimin automatik në të dyja platformat, si `--dart-define=API_URL=https://staging.example.com` për Flutter (argumente për Gradle dhe xcodebuild për të tjerat). Vendosini çelësat në sekretin `BUILD_ARGS`. Parametrat e ekzekutimit janë publikë në një depo publike. Edhe kodi i ndërtimit të vetë aplikacionit mund ta lexojë atë sekret, prandaj përdorni një çelës me afat të shkurtër vlefshmërie ose për mjedisin paraprak të testimit, kurrë një çelës me afat të gjatë |
| `block_hosts` | Hostet e analitikës që bllokohen gjatë testeve |
| `record_video` | Regjistrime të ekranit të çdo telefoni, të shifruara bashkë me raportet |
| `replay_path` | Në Android, kjo veçori eksperimentale riekzekuton sekuencën e veprimeve të çdo agjenti në të njëjtin telefon pa model, pasi agjenti të ketë përfunduar ([docs/replay.md](../../../docs/replay.md)) |
| `replay_traces`, `replay_times` | Kjo veçori eksperimentale për Android punon pa agjent. Gjurmët e ruajtura në një dosje të depos riekzekutohen nga `replay_times` herë secila (20 si parazgjedhje) në telefonin e çdo profili përdoruesi, pa model ([docs/replay.md](../../../docs/replay.md#replay-kept-traces-many-times)) |
| `map` | Kjo veçori eksperimentale për Android krijon fillimisht hartën e çdo ekrani. Me `robot` përdoret një robot pa model dhe pa pagesë. Me `robot+agent` ekzekutohet roboti, pastaj një agjent vetëm për formularët që roboti nuk arriti t’i kalonte. Me `robot+haiku` ndiqet e njëjta rrjedhë, me Haiku fillimisht dhe me modelin tuaj vetëm nëse Haiku nuk hap asgjë të re. Me `changes` shfaqen pa model ndryshimet që nga harta e ruajtur dhe gjurmët e ruajtura riekzekutohen një herë. Përdorni një profil përdoruesi ([docs/dashboard.md](../../../docs/dashboard.md)) |

**Mbështeten menjëherë** (zbulohen automatikisht).

| Kuadri i zhvillimit | Android | Simulatori iOS |
|---|---|---|
| Flutter | `flutter build apk --debug` | `flutter build ios --simulator` |
| React Native / Expo | Gradle release | Xcode, arm64 |
| Zhvillim nativ me Kotlin / Java, Swift / Objective-C | Gradle debug | Xcode, arm64 |
| Kotlin Multiplatform | Gradle debug | Projekti Xcode i aplikacionit iOS |
| Capacitor / Ionic | Gradle debug pas `cap sync` | Xcode pas `cap sync` |
| NativeScript (beta) | `ns build android` (debug) | `ns build ios` (simulator) |
| .NET MAUI (beta) | `dotnet publish` | `dotnet build` për `iossimulator-arm64` |
| Çdo kuadër tjetër | `android_build` + `apk_path` | `ios_build` + `ios_app_path` |

Agjentët e lexojnë ekranin përmes pamjeve të ekranit dhe pemës së aksesueshmërisë,
prandaj funksionon çdo paketë mjetesh për ndërfaqen e përdoruesit. Elementet me etiketa
(Flutter `Semantics`, `contentDescription`, `accessibilityLabel`) i ndihmojnë të
identifikojnë më saktë elementet që duhet të prekin.

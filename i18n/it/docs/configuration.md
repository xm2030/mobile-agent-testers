# Testa la tua app

[English](../../../docs/configuration.md) · [简体中文](../../zh-CN/docs/configuration.md) · [日本語](../../ja/docs/configuration.md) · [Español](../../es/docs/configuration.md) · [Português](../../pt-BR/docs/configuration.md) · [Tiếng Việt](../../vi/docs/configuration.md) · [Türkçe](../../tr/docs/configuration.md) · [Deutsch](../../de/docs/configuration.md) · [हिन्दी](../../hi/docs/configuration.md) · [한국어](../../ko/docs/configuration.md) · [العربية](../../ar/docs/configuration.md) · [Русский](../../ru/docs/configuration.md) · [Bahasa Indonesia](../../id/docs/configuration.md) · Italiano · [Svenska](../../sv/docs/configuration.md) · [Polski](../../pl/docs/configuration.md) · [Shqip](../../sq/docs/configuration.md)

```bash
gh workflow run agent-testers.yml -f source_repo=you/app -f app_id=com.you.app \
  -f android_personas=anna,malik -f ios_personas=clara,jonas
```

| Input | |
|---|---|
| `source_repo`, `ref` | Repo e branch dell'app (vuoto = questo repo). Repo privato: aggiungi un secret `SOURCE_REPO_TOKEN` di sola lettura |
| `app_dir`, `app_id` | Cartella dell'app, package Android / bundle id iOS (se l'altra piattaforma usa un id diverso, viene letto dalla sua app già costruita) |
| `android_personas`, `ios_personas` | Id da [personas.json](../../../personas.json), un telefono ciascuna, `all`, o `none` per saltare una piattaforma. 20 pronte: 14 lingue, destra a sinistra, tablet, testo dal piccolo alla dimensione di accessibilità più grande, contrasto aumentato, movimento ridotto, un filtro per daltonismo e una rete instabile |
| `brief` | Istruzioni per l'agente: [AGENT_BRIEF.md](../../../AGENT_BRIEF.md) per esplorare, [briefs/improve.md](../../../briefs/improve.md) per un report di miglioramento, [briefs/map.md](../../../briefs/map.md) per trovare ogni schermata per la mappa del [dashboard](../../../docs/dashboard.md), o il tuo per una funzione |
| `bug_report` | Un bug da riprodurre invece che esplorare: un issue (`owner/repo#123` o la sua URL) o i passaggi come testo. Ogni agente lo segue sul proprio dispositivo ([briefs/reproduce.md](../../../briefs/reproduce.md)) |
| `web_personas`, `web_url` | Id delle persona web (`tom`, `amelie`, `lena`, `arjun`), `all`, o `none` (predefinito), e l'indirizzo del sito da testare. Le altre piattaforme mantengono i loro predefiniti, quindi imposta `android_personas=none` e `ios_personas=none` per una run solo web. |
| `model`, `llm_base_url` | `sonnet` di default, `haiku` per spendere meno, o qualsiasi API compatibile con Anthropic con la sua key in un secret `LLM_API_KEY` ([docs/cheaper-models.md](../../../docs/cheaper-models.md)) |
| `framework` | `auto` (predefinito) o forza uno dei framework qui sotto |
| `android_build` + `apk_path`, `ios_build` + `ios_app_path` | Il tuo comando di build, o il download di un'app già costruita (percorsi relativi a `app_dir`) |
| `build_args` | Argomenti extra per la build automatica di entrambe le piattaforme, come `--dart-define=API_URL=https://staging.example.com` per Flutter (argomenti Gradle e xcodebuild per gli altri). Le key vanno in un secret `BUILD_ARGS`: gli input della run sono pubblici su un repo pubblico. Anche il codice di build dell'app può leggere quel secret, quindi usa una key di breve durata o di staging, mai una permanente |
| `block_hosts` | Host di analytics bloccati durante i test |
| `record_video` | Registrazione schermo di ogni telefono, cifrata insieme ai report |
| `replay_path` | Sperimentale, Android: dopo ogni agente, il suo percorso viene riprodotto sullo stesso telefono senza modello ([docs/replay.md](../../../docs/replay.md)) |
| `replay_traces`, `replay_times` | Sperimentale, Android: nessun agente. Le trace conservate in una cartella del repo vengono riprodotte `replay_times` volte ciascuna (20 di default) sul telefono di ogni persona, senza modello ([docs/replay.md](../../../docs/replay.md#replay-kept-traces-many-times)) |
| `map` | Sperimentale, Android: mappa prima ogni schermata. `robot`: un robot senza modello, gratuito. `robot+agent`: il robot, poi un agente solo per i moduli che non è riuscito a superare. `robot+haiku`: lo stesso, prima Haiku e il tuo modello solo se Haiku non apre nulla di nuovo. `changes`: nessun modello, cosa è cambiato dalla mappa conservata, e le trace conservate riprodotte una volta. Usa una persona ([docs/dashboard.md](../../../docs/dashboard.md)) |

**Supportato di base** (rilevato automaticamente):

| Framework | Android | Simulatore iOS |
|---|---|---|
| Flutter | `flutter build apk --debug` | `flutter build ios --simulator` |
| React Native / Expo | Gradle release | Xcode, arm64 |
| Kotlin / Java nativo, Swift / Objective-C | Gradle debug | Xcode, arm64 |
| Kotlin Multiplatform | Gradle debug | Progetto Xcode dell'app iOS |
| Capacitor / Ionic | Gradle debug dopo `cap sync` | Xcode dopo `cap sync` |
| NativeScript (beta) | `ns build android` (debug) | `ns build ios` (simulator) |
| .NET MAUI (beta) | `dotnet publish` | `dotnet build` per `iossimulator-arm64` |
| Qualsiasi altro | `android_build` + `apk_path` | `ios_build` + `ios_app_path` |

Gli agenti leggono la schermata da screenshot e dall'albero di accessibilità, quindi
funziona qualsiasi toolkit UI. I widget etichettati (Flutter `Semantics`,
`contentDescription`, `accessibilityLabel`) danno loro punti di tocco più precisi.

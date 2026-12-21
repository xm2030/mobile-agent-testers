# Testa din egen app

[English](../../../docs/configuration.md) · [简体中文](../../zh-CN/docs/configuration.md) · [日本語](../../ja/docs/configuration.md) · [Español](../../es/docs/configuration.md) · [Português](../../pt-BR/docs/configuration.md) · [Tiếng Việt](../../vi/docs/configuration.md) · [Türkçe](../../tr/docs/configuration.md) · [Deutsch](../../de/docs/configuration.md) · [हिन्दी](../../hi/docs/configuration.md) · [한국어](../../ko/docs/configuration.md) · [العربية](../../ar/docs/configuration.md) · [Русский](../../ru/docs/configuration.md) · [Bahasa Indonesia](../../id/docs/configuration.md) · [Italiano](../../it/docs/configuration.md) · Svenska · [Polski](../../pl/docs/configuration.md) · [Shqip](../../sq/docs/configuration.md)

```bash
gh workflow run agent-testers.yml -f source_repo=you/app -f app_id=com.you.app \
  -f android_personas=anna,malik -f ios_personas=clara,jonas
```

| Input | |
|---|---|
| `source_repo`, `ref` | Appens repo och branch (tomt = det här repot). Privat repo: lägg till en läsbar secret `SOURCE_REPO_TOKEN` |
| `app_dir`, `app_id` | Appens mapp, Android-paket / iOS bundle-id (om den andra plattformen använder ett annat id läses det från dess byggda app) |
| `android_personas`, `ios_personas` | Id:n från [personas.json](../../../personas.json), en telefon var, `all`, eller `none` för att hoppa över en plattform. 20 färdiga: 14 språk, höger till vänster, surfplattor, text från liten till största tillgänglighetsstorlek, ökad kontrast, minskad rörelse, ett färgblindhetsfilter och ett instabilt nätverk |
| `brief` | Instruktioner till agenten: [AGENT_BRIEF.md](../../../AGENT_BRIEF.md) för att utforska, [briefs/improve.md](../../../briefs/improve.md) för en förbättringsrapport, [briefs/map.md](../../../briefs/map.md) för att hitta varje skärm till [dashboardens](../../../docs/dashboard.md) karta, eller din egen för en funktion |
| `bug_report` | En bugg att återskapa i stället för att utforska: ett issue (`owner/repo#123` eller dess URL) eller stegen som text. Varje agent följer den på sin egen enhet ([briefs/reproduce.md](../../../briefs/reproduce.md)) |
| `web_personas`, `web_url` | Id:n för webbpersonerna (`tom`, `amelie`, `lena`, `arjun`), `all`, eller `none` (standard), och adressen till sidan som ska testas. De andra plattformarna behåller sina standardvärden, så sätt `android_personas=none` och `ios_personas=none` för en körning med bara webb |
| `model`, `llm_base_url` | `sonnet` som standard, `haiku` för att spendera mindre, eller valfritt Anthropic-kompatibelt API med sin nyckel i en secret `LLM_API_KEY`, eller `codex:<model>` för Codex CLI på Android och webb med en secret `OPENAI_API_KEY`, eller `opencode:<provider>/<model>` för OpenCode på Android med en secret `LLM_API_KEY` ([docs/cheaper-models.md](../../../docs/cheaper-models.md)) |
| `framework` | `auto` (standard) eller tvinga ett av ramverken nedan |
| `android_build` + `apk_path`, `ios_build` + `ios_app_path` | Ditt eget byggkommando, eller en nedladdning av en redan byggd app (sökvägar relativa till `app_dir`) |
| `build_args` | Extra argument för den automatiska byggningen av båda plattformarna, som `--dart-define=API_URL=https://staging.example.com` för Flutter (Gradle- och xcodebuild-argument för de andra). Nycklar hör i en secret `BUILD_ARGS`: körningens inputs är offentliga i ett publikt repo. Appens egen byggkod kan också läsa den hemligheten, så använd en kortlivad eller staging-nyckel, aldrig en permanent |
| `block_hosts` | Analytics-värdar som blockeras under testet |
| `record_video` | Skärminspelning av varje telefon, krypterad tillsammans med rapporterna |
| `replay_path` | Experimentellt, Android: efter varje agent spelas dess väg upp på samma telefon utan modell ([docs/replay.md](../../../docs/replay.md)) |
| `replay_traces`, `replay_times` | Experimentellt, Android: ingen agent. Spåren som sparats i en mapp i repot spelas upp `replay_times` gånger var (20 som standard) på varje persons telefon, utan modell ([docs/replay.md](../../../docs/replay.md#replay-kept-traces-many-times)) |
| `map` | Experimentellt, Android: kartlägg varje skärm först. `robot`: en robot utan modell, gratis. `robot+agent`: roboten, sedan en agent bara för de formulär den inte klarade. `robot+haiku`: samma sak, Haiku först och din modell bara om Haiku inte öppnar något nytt. `changes`: ingen modell, vad som ändrats sedan den sparade kartan, och de sparade spåren uppspelade en gång. Använd en person ([docs/dashboard.md](../../../docs/dashboard.md)) |

**Stöds direkt** (upptäcks automatiskt):

| Ramverk | Android | iOS-simulator |
|---|---|---|
| Flutter | `flutter build apk --debug` | `flutter build ios --simulator` |
| React Native / Expo | Gradle release | Xcode, arm64 |
| Native Kotlin / Java, Swift / Objective-C | Gradle debug | Xcode, arm64 |
| Kotlin Multiplatform | Gradle debug | iOS-appens Xcode-projekt |
| Capacitor / Ionic | Gradle debug efter `cap sync` | Xcode efter `cap sync` |
| NativeScript (beta) | `ns build android` (debug) | `ns build ios` (simulator) |
| .NET MAUI (beta) | `dotnet publish` | `dotnet build` för `iossimulator-arm64` |
| Allt annat | `android_build` + `apk_path` | `ios_build` + `ios_app_path` |

Agenterna läser skärmen från skärmbilder och tillgänglighetsträdet, så vilket
UI-verktyg som helst fungerar. Märkta widgets (Flutter `Semantics`,
`contentDescription`, `accessibilityLabel`) ger dem mer precisa tryckpunkter.

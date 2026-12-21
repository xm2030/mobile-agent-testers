# Przetestuj własną aplikację

[English](../../../docs/configuration.md) · [简体中文](../../zh-CN/docs/configuration.md) · [日本語](../../ja/docs/configuration.md) · [Español](../../es/docs/configuration.md) · [Português](../../pt-BR/docs/configuration.md) · [Tiếng Việt](../../vi/docs/configuration.md) · [Türkçe](../../tr/docs/configuration.md) · [Deutsch](../../de/docs/configuration.md) · [हिन्दी](../../hi/docs/configuration.md) · [한국어](../../ko/docs/configuration.md) · [العربية](../../ar/docs/configuration.md) · [Русский](../../ru/docs/configuration.md) · [Bahasa Indonesia](../../id/docs/configuration.md) · [Italiano](../../it/docs/configuration.md) · [Svenska](../../sv/docs/configuration.md) · Polski · [Shqip](../../sq/docs/configuration.md)

```bash
gh workflow run agent-testers.yml -f source_repo=you/app -f app_id=com.you.app \
  -f android_personas=anna,malik -f ios_personas=clara,jonas
```

| Parametr | |
|---|---|
| `source_repo`, `ref` | Repozytorium aplikacji i gałąź (puste = to repozytorium). Repozytorium prywatne: dodaj sekret `SOURCE_REPO_TOKEN` tylko do odczytu |
| `app_dir`, `app_id` | Folder aplikacji, pakiet Androida / bundle id iOS (jeśli druga platforma używa innego id, jest odczytywane z jej zbudowanej aplikacji) |
| `android_personas`, `ios_personas` | Id z [personas.json](../../../personas.json), po jednym telefonie na osobę, `all` albo `none`, aby pominąć platformę. 20 gotowych: 14 języków, pismo od prawej do lewej, tablety, tekst od małego do największego rozmiaru dostępności, zwiększony kontrast, ograniczony ruch, filtr ślepoty barw i niestabilna sieć |
| `brief` | Instrukcje dla agenta: [AGENT_BRIEF.md](../../../AGENT_BRIEF.md), aby eksplorować, [briefs/improve.md](../../../briefs/improve.md) dla raportu usprawnień, [briefs/map.md](../../../briefs/map.md), aby znaleźć każdy ekran do mapy [dashboardu](../../../docs/dashboard.md), albo własny dla jednej funkcji |
| `bug_report` | Błąd do odtworzenia zamiast eksploracji: issue (`owner/repo#123` lub jego URL) albo kroki jako tekst. Każdy agent wykonuje je na własnym urządzeniu ([briefs/reproduce.md](../../../briefs/reproduce.md)) |
| `web_personas`, `web_url` | Id person webowych (`tom`, `amelie`, `lena`, `arjun`), `all` albo `none` (domyślnie) oraz adres testowanej strony. Pozostałe platformy zachowują swoje domyślne ustawienia, więc przy przebiegu wyłącznie webowym ustaw `android_personas=none` i `ios_personas=none`. |
| `model`, `llm_base_url` | domyślnie `sonnet`, `haiku`, aby wydać mniej, albo dowolne API zgodne z Anthropic z kluczem w sekrecie `LLM_API_KEY`, albo `codex:<model>` dla Codex CLI na każdej platformie z sekretem `OPENAI_API_KEY`, albo `opencode:<provider>/<model>` dla OpenCode na Androidzie z sekretem `LLM_API_KEY` ([docs/cheaper-models.md](../../../docs/cheaper-models.md)) |
| `framework` | `auto` (domyślnie) albo wymuś jeden z poniższych frameworków |
| `android_build` + `apk_path`, `ios_build` + `ios_app_path` | Własne polecenie builda albo pobranie gotowej aplikacji (ścieżki względem `app_dir`) |
| `build_args` | Dodatkowe argumenty automatycznego builda obu platform, np. `--dart-define=API_URL=https://staging.example.com` dla Fluttera (argumenty Gradle i xcodebuild dla pozostałych). Klucze trafiają do sekretu `BUILD_ARGS`: parametry przebiegu są publiczne w publicznym repozytorium. Kod builda samej aplikacji także może odczytać ten sekret, więc używaj krótkotrwałego lub stagingowego klucza, nigdy długotrwałego |
| `block_hosts` | Hosty analityczne blokowane podczas testów |
| `record_video` | Nagranie ekranu każdego telefonu, szyfrowane razem z raportami |
| `replay_path` | Eksperymentalne, Android: po każdym agencie jego ścieżka jest odtwarzana na tym samym telefonie bez modelu ([docs/replay.md](../../../docs/replay.md)) |
| `replay_traces`, `replay_times` | Eksperymentalne, Android: bez agenta. Ślady zachowane w folderze repozytorium są odtwarzane `replay_times` razy każdy (domyślnie 20) na telefonie każdej persony, bez modelu ([docs/replay.md](../../../docs/replay.md#replay-kept-traces-many-times)) |
| `map` | Eksperymentalne, Android: najpierw zmapuj każdy ekran. `robot`: robot bez modelu, za darmo. `robot+agent`: robot, potem agent tylko do formularzy, których robot nie przeszedł. `robot+haiku`: to samo, najpierw Haiku, a Twój model tylko jeśli Haiku nie otworzy niczego nowego. `changes`: bez modelu, co zmieniło się od zachowanej mapy, a zachowane ślady odtworzone raz. Użyj jednej persony ([docs/dashboard.md](../../../docs/dashboard.md)) |

**Obsługiwane od razu** (wykrywane automatycznie):

| Framework | Android | Symulator iOS |
|---|---|---|
| Flutter | `flutter build apk --debug` | `flutter build ios --simulator` |
| React Native / Expo | Gradle release | Xcode, arm64 |
| Natywny Kotlin / Java, Swift / Objective-C | Gradle debug | Xcode, arm64 |
| Kotlin Multiplatform | Gradle debug | Projekt Xcode aplikacji iOS |
| Capacitor / Ionic | Gradle debug po `cap sync` | Xcode po `cap sync` |
| NativeScript (beta) | `ns build android` (debug) | `ns build ios` (simulator) |
| .NET MAUI (beta) | `dotnet publish` | `dotnet build` dla `iossimulator-arm64` |
| Cokolwiek innego | `android_build` + `apk_path` | `ios_build` + `ios_app_path` |

Agenci odczytują ekran ze zrzutów ekranu i drzewa dostępności, więc działa każdy
toolkit UI. Opisane widżety (Flutter `Semantics`, `contentDescription`,
`accessibilityLabel`) dają im dokładniejsze cele dotknięć.

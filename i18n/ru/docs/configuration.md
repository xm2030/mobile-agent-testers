# Тестируйте своё приложение

[English](../../../docs/configuration.md) · [简体中文](../../zh-CN/docs/configuration.md) · [日本語](../../ja/docs/configuration.md) · [Español](../../es/docs/configuration.md) · [Português](../../pt-BR/docs/configuration.md) · [Tiếng Việt](../../vi/docs/configuration.md) · [Türkçe](../../tr/docs/configuration.md) · [Deutsch](../../de/docs/configuration.md) · [हिन्दी](../../hi/docs/configuration.md) · [한국어](../../ko/docs/configuration.md) · [العربية](../../ar/docs/configuration.md) · Русский · [Bahasa Indonesia](../../id/docs/configuration.md) · [Italiano](../../it/docs/configuration.md) · [Svenska](../../sv/docs/configuration.md) · [Polski](../../pl/docs/configuration.md) · [Shqip](../../sq/docs/configuration.md)

```bash
gh workflow run agent-testers.yml -f source_repo=you/app -f app_id=com.you.app \
  -f android_personas=anna,malik -f ios_personas=clara,jonas
```

| Параметр | |
|---|---|
| `source_repo`, `ref` | Репозиторий и ветка приложения (пусто = этот репозиторий). Приватный репозиторий: добавьте секрет `SOURCE_REPO_TOKEN` только для чтения |
| `app_dir`, `app_id` | Папка приложения, пакет Android / bundle id iOS (если другая платформа использует другой id, он читается из её собранного приложения) |
| `android_personas`, `ios_personas` | Id из [personas.json](../../../personas.json), по одному телефону на каждый, `all` или `none`, чтобы пропустить платформу. 20 готовых: 14 языков, справа налево, планшеты, текст от маленького до самого крупного размера доступности, повышенный контраст, сниженная анимация, фильтр дальтонизма и нестабильная сеть |
| `brief` | Инструкции для агента: [AGENT_BRIEF.md](../../../AGENT_BRIEF.md) для исследования, [briefs/improve.md](../../../briefs/improve.md) для отчёта об улучшениях, [briefs/map.md](../../../briefs/map.md), чтобы найти каждый экран для карты [дашборда](../../../docs/dashboard.md), или свой собственный для одной функции |
| `bug_report` | Баг для воспроизведения вместо исследования: issue (`owner/repo#123` или его URL) или шаги в виде текста. Каждый агент проходит их на своём устройстве ([briefs/reproduce.md](../../../briefs/reproduce.md)) |
| `web_personas`, `web_url` | Id веб-персон (`tom`, `amelie`, `lena`, `arjun`), `all` или `none` (по умолчанию), и адрес сайта для тестирования. Остальные платформы сохраняют свои значения по умолчанию, поэтому для прогона только по вебу установите `android_personas=none` и `ios_personas=none`. |
| `model`, `llm_base_url` | По умолчанию `sonnet`, `haiku` для экономии, или любой Anthropic-совместимый API с ключом в секрете `LLM_API_KEY` ([docs/cheaper-models.md](../../../docs/cheaper-models.md)) |
| `framework` | `auto` (по умолчанию) или принудительно один из фреймворков ниже |
| `android_build` + `apk_path`, `ios_build` + `ios_app_path` | Своя команда сборки или загрузка готового приложения (пути относительно `app_dir`) |
| `build_args` | Дополнительные аргументы для автоматической сборки обеих платформ, например `--dart-define=API_URL=https://staging.example.com` для Flutter (аргументы Gradle и xcodebuild для остальных). Ключи кладите в секрет `BUILD_ARGS`: входные параметры прогона публичны в публичном репозитории. Код сборки самого приложения тоже может прочитать этот секрет, поэтому используйте краткоживущий или staging-ключ, никогда не постоянный |
| `block_hosts` | Хосты аналитики, блокируемые во время тестов |
| `record_video` | Запись экрана каждого телефона, зашифрованная вместе с отчётами |
| `replay_path` | Экспериментально, Android: после каждого агента его путь воспроизводится на том же телефоне без модели ([docs/replay.md](../../../docs/replay.md)) |
| `replay_traces`, `replay_times` | Экспериментально, Android: без агента. Трассы, хранящиеся в папке репозитория, воспроизводятся `replay_times` раз каждая (по умолчанию 20) на телефоне каждой персоны, без модели ([docs/replay.md](../../../docs/replay.md#replay-kept-traces-many-times)) |
| `map` | Экспериментально, Android: сначала картировать каждый экран. `robot`: робот без модели, бесплатно. `robot+agent`: робот, затем агент только для форм, которые он не смог пройти. `robot+haiku`: то же самое, сначала Haiku, и ваша модель только если Haiku не открывает ничего нового. `changes`: без модели, что изменилось с сохранённой карты, и сохранённые трассы воспроизводятся один раз. Используйте одну персону ([docs/dashboard.md](../../../docs/dashboard.md)) |

**Поддерживается из коробки** (определяется автоматически):

| Фреймворк | Android | Симулятор iOS |
|---|---|---|
| Flutter | `flutter build apk --debug` | `flutter build ios --simulator` |
| React Native / Expo | Gradle release | Xcode, arm64 |
| Нативные Kotlin / Java, Swift / Objective-C | Gradle debug | Xcode, arm64 |
| Kotlin Multiplatform | Gradle debug | Xcode-проект iOS-приложения |
| Capacitor / Ionic | Gradle debug после `cap sync` | Xcode после `cap sync` |
| NativeScript (бета) | `ns build android` (debug) | `ns build ios` (simulator) |
| .NET MAUI (бета) | `dotnet publish` | `dotnet build` для `iossimulator-arm64` |
| Всё остальное | `android_build` + `apk_path` | `ios_build` + `ios_app_path` |

Агенты считывают экран по скриншотам и дереву доступности, так что подходит любой
UI-тулкит. Размеченные виджеты (Flutter `Semantics`, `contentDescription`,
`accessibilityLabel`) дают им более точные точки касания.

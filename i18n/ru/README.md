<div align="center">

<img src="../../assets/logo.svg" alt="" width="96" height="96">

# mobile-agent-testers

**20 ИИ-тестировщиков на 20 разных телефонах, параллельно, на бесплатных раннерах GitHub.**

[![Tests](https://github.com/pierridotite/mobile-agent-testers/actions/workflows/tests.yml/badge.svg)](https://github.com/pierridotite/mobile-agent-testers/actions/workflows/tests.yml)
[![Stars](https://img.shields.io/github/stars/pierridotite/mobile-agent-testers?style=flat)](https://github.com/pierridotite/mobile-agent-testers/stargazers)
[![License: MIT](https://img.shields.io/badge/license-MIT-green)](../../LICENSE)
![iOS + Android](https://img.shields.io/badge/platforms-iOS%20%2B%20Android-blue)
![Claude Code plugin](https://img.shields.io/badge/Claude%20Code-plugin-orange)
[![Paper](https://img.shields.io/badge/paper-Explore--Compile--Replay-18181B)](https://doi.org/10.5281/zenodo.24565285)

**[Примеры](docs/examples.md)** · **[Демо дашборда](https://pierridotite.github.io/mobile-agent-testers/)** · **[Сравнение](../../docs/compare.md)** · **[FAQ](docs/faq.md)** · **[Персоны](../../personas.json)** · **[Участие](../../CONTRIBUTING.md)**

<sub>[English](../../README.md) · [简体中文](../zh-CN/README.md) · [日本語](../ja/README.md) · [Español](../es/README.md) · [Português](../pt-BR/README.md) · [Tiếng Việt](../vi/README.md) · [Türkçe](../tr/README.md) · [Deutsch](../de/README.md) · [हिन्दी](../hi/README.md) · [한국어](../ko/README.md) · [العربية](../ar/README.md) · Русский · [Bahasa Indonesia](../id/README.md) · [Italiano](../it/README.md) · [Svenska](../sv/README.md) · [Polski](../pl/README.md) · [Shqip](../sq/README.md)</sub>

<sub>Часть семейства агентов-тестировщиков на основе ECR: **mobile-agent-testers** · [web-agent-testers](https://github.com/pierridotite/web-agent-testers) · [Explore-Compile-Replay](https://github.com/pierridotite/explore-compile-replay) · [главная страница](https://pierridotite.github.io/explore-compile-replay/)</sub>

<a href="https://www.linkedin.com/in/pierre-raffalli/"><picture><source media="(prefers-color-scheme: dark)" srcset="../../assets/linkedin-follow-dark.svg"><img src="../../assets/linkedin-follow-light.svg" alt="Follow Pierre Raffalli on LinkedIn" width="250" height="40"></picture></a>
<a href="https://doi.org/10.5281/zenodo.24565285"><picture><source media="(prefers-color-scheme: dark)" srcset="../../assets/paper-button-dark.svg"><img src="../../assets/paper-button-light.svg" alt="Read the ECR paper on Zenodo" width="250" height="40"></picture></a><br>
<a href="https://trendshift.io/repositories/371956?utm_source=trendshift-badge&amp;utm_medium=badge&amp;utm_campaign=badge-trendshift-371956" target="_blank" rel="noopener noreferrer"><img src="https://trendshift.io/api/badge/trendshift/repositories/371956/daily?language=Python" alt="pierridotite%2Fmobile-agent-testers | Trendshift" width="250" height="55"/></a>
<a href="https://trendshift.io/repositories/371956?utm_source=trendshift-badge&amp;utm_medium=badge&amp;utm_campaign=badge-trendshift-371956" target="_blank" rel="noopener noreferrer"><img src="https://trendshift.io/api/badge/trendshift/repositories/371956/daily" alt="pierridotite%2Fmobile-agent-testers | Trendshift" width="250" height="55"/></a>

<sub>Эта страница переведена с английского и может немного отставать; авторитетный источник — [README.md](../../README.md).</sub>

</div>

<p align="center"><a href="../../assets/launch-video.mp4"><img src="../../assets/launch-video.gif" alt="Видео запуска, 26 секунд. Сначала реальные записи экрана 20 ИИ-тестировщиков, одновременно использующих LocalSend: 10 эмуляторов Android и 10 симуляторов iOS на 14 языках, каждый телефон показывает число найденных проблем, всего 103. Затем карта демо-приложения в дашборде: каждый экран, цветная дорожка для каждого тестировщика, баг, превращённый в тест, и путь, воспроизведённый без модели. Открывает видео со звуком." width="100%"></a><br>
<sub>Телефоны — это реальные записи экрана прогона на LocalSend; карта — это дашборд на <a href="../../demo-app/">демо-приложении</a>. <a href="../../assets/launch-video.mp4">Видео со звуком (MP4)</a> · <a href="../../assets/localsend-20.mp4">Все 20 телефонов, полная запись</a> · <a href="../../docs/runs/localsend-20.md">Прогон, по каждому устройству</a></sub></p>

**Коротко.** Никаких тестовых скриптов писать не нужно. Каждый тестировщик — это агент Claude Code
со своим симулятором iOS или эмулятором Android в GitHub Actions. Он играет персону
(iPhone SE на шведском с самым крупным шрифтом, Pixel 7 при 200%, iPad на немецком,
арабский справа налево...), пользуется вашим приложением как новый пользователь (или
проходит указанную вами функцию) и пишет отчёт о багах со скриншотами. Flutter, React
Native, Expo, нативные Kotlin и Swift, Kotlin Multiplatform, Capacitor и .NET MAUI.

**Чем это не является.** Это не замена E2E-тестам платежей, входа или целостности данных: запуски агентов недетерминированы, и находка может оказаться ложной, поэтому не делайте их блокирующими. Это не гарантия покрытия, не тест производительности или безопасности вашего приложения и не инструмент без обслуживания: брифы и сохранённые трассы нужно обновлять вместе с приложением. [docs/scope.md](../../docs/scope.md)

> [!TIP]
> **Тестируете сайт?** [web-agent-testers](https://github.com/pierridotite/web-agent-testers) запускает из Claude Code тестировщиков, играющих персон, в браузерах компьютера и телефона и превращает каждый путь в тест Playwright.

## Быстрый старт

```bash
gh repo create my-testers --public --template pierridotite/mobile-agent-testers --clone
cd my-testers && ./setup.sh           # key pair + secrets + Claude token (Windows: .\setup.ps1)
gh workflow run agent-testers.yml     # demo: 2 Android + 2 iOS testers, ~20 min
bash scripts/collect.sh <run id>      # decrypts reports, writes runs/<id>/SUMMARY.md
```

Затем для вашего собственного приложения:

```bash
gh workflow run agent-testers.yml -f source_repo=you/app -f app_id=com.you.app \
  -f android_personas=anna,malik -f ios_personas=clara,jonas
```

Или пусть Claude всё настроит за вас: `/plugin marketplace add pierridotite/mobile-agent-testers`, затем `/plugin install mobile-agent-testers@mobile-agent-testers`.

Все входные параметры (сборки, брифы, отчёты о багах, более дешёвые модели, аргументы сборки, видео) и поддерживаемые фреймворки: [docs/configuration.md](docs/configuration.md).

<details>
<summary>Что находит демо-прогон</summary>

В демо-приложении [11 намеренных багов](../../demo-app/BUGS.md). В [одном прогоне](../../docs/runs/) 4 демо-тестировщика нашли 9 из них (от 2 до 7 минут на агента, около 21 минуты на весь прогон, включая сборки), плюс реальные проблемы, которые никто не закладывал (кнопка под навигационной панелью Android, данные не сохраняются после перезапуска). Расход модели: $0.87 за всех четверых.

</details>

## Стоимость, время и ограничения

Измерено на всех 30 агентах Sonnet двух крупнейших опубликованных запусков ([LocalSend](../../docs/runs/localsend-20.md), [AnkiDroid](../../docs/runs/ankidroid-10.md)):

- **Расход модели на телефон:** медиана 0,27 $, 90-й перцентиль 0,48 $, максимум 0,56 $. После декабрьского сокращения кэша и инструментов те же агенты LocalSend стоят 0,14 $ каждый ([страница о стоимости](../../docs/runs/cost-2026-12.md)). С подпиской Claude это идёт в счёт лимита вашего плана.
- **Время агента на телефон:** медиана 4 минуты, 90-й перцентиль 8 минут, плюс сборка и запуск каждого устройства. Раннеры GitHub бесплатны для публичных репозиториев; в приватном репозитории минута macOS считается за десять.
- **Правила остановки:** не больше 400 ходов на агента, 120 минут на job, хосты из `block_hosts` блокируются внутри телефона.
- **Повторные запуски:** те же 10 персон, запущенные дважды, стоили 2,19 $ и 2,08 $; сохранённые пути, воспроизведённые на неизменной сборке, дали записанный результат 137 раз из 140; отчёты, вызванные настройкой теста, а не приложением: 4 из 103 на LocalSend, 17 из 83 на AnkiDroid. Находят ли два запуска одни и те же баги, пока не измерено. Каждое число со своим запуском: [журнал надёжности](../../docs/reliability.md) (на английском).

Что ломается чаще всего и как каждый случай отображается на странице запуска, а не проходит молча: [docs/failure-modes.md](../../docs/failure-modes.md). Повтор пути агента экспериментален: на LocalSend с первого раза прошли 4 из 10, на AnkiDroid 0 из 10, там их останавливает экран, который появляется только при первом запуске.

## Безопасность и данные

Тестируемое приложение считается недоверенным. Каждый агент может использовать только инструменты своего брифа (`adb` на собственном одноразовом эмуляторе, скрипт снимков экрана, скрипт ввода текста) и писать только в `results/`. Отчёты, снимки экрана и трассы шифруются на раннере вашим открытым ключом; публичный лог показывает только количества и статусы. Сервера нет, и в ваше приложение ничего не добавляется. Компоненты и границы доверия: [docs/architecture.md](../../docs/architecture.md). Сообщить об уязвимости: [SECURITY.md](../../SECURITY.md).

Инструмент тестирует и себя: 421 офлайн-тест на Python 3.9 и 3.13 при каждом push, около 90 из них на эти границы (симлинки и `..` в архивах, XML-сущности, секреты никогда не попадают в командную строку, разрешённые агентам инструменты). [docs/self-tests.md](../../docs/self-tests.md)

## Как внедрить

1. **В тени:** запускайте вручную или по расписанию на релизной сборке, вне вашего пайплайна. Прочитайте отчёты и решите, стоят ли они своих денег.
2. **Разбор:** оставьте персонажей, нашедших настоящие проблемы, напишите бриф для ключевых функций и превратите подтверждённые находки в issue ([scripts/draft_issues.py](../../scripts/draft_issues.py)).
3. **Компиляция и повтор** (Android, экспериментально): баг, который стоит сохранить, становится потоком [Maestro](https://maestro.dev), который воспроизводится без модели ([docs/replay.md](../../docs/replay.md)).

Поддерживаемые версии (Python, уровни API эмулятора, iOS, Xcode, Maestro, Playwright, Claude Code) и обновление: [docs/support.md](../../docs/support.md). Чтобы убрать инструмент, удалите репозиторий и его секреты; отчёты, находки и скомпилированные потоки остаются читаемыми без него ([цена выхода](../../docs/support.md#exit-cost)).

## Что это делает

Каждая персона исследует ваше приложение как новый пользователь и сообщает, что мешает, с пронумерованными скриншотами. Прогон может также пройти одну функцию от начала до конца, воспроизвести отчёт о баге, написать отчёт об улучшениях, сравнить две версии или протестировать веб-сайт на телефонах. Один сценарий на прогон, задаётся входными параметрами выше.

<details>
<summary>Шесть сценариев по порядку</summary>

| Сценарий | Что вы получаете |
|---|---|
| **Исследование как новый пользователь** (по умолчанию) | Каждая персона пытается достичь своей цели и сообщает, что мешает, с пронумерованными скриншотами. |
| **Пройти одну функцию от начала до конца** | Ваш бриф проводит каждого агента через весь механизм: тапы, свайпы, ввод текста, перезапуски, диплинки. [Бриф AnkiDroid](../../briefs/ankidroid.md) нашёл поле "Назад" новой карточки, скрытое под клавиатурой. |
| **Воспроизвести отчёт о баге** | Каждый телефон отвечает да, нет или не понятно, со скриншотами ([бриф](../../briefs/reproduce.md)). |
| **Получить отчёт об улучшениях** | Где каждая персона колебалась, чего она ожидала, что изменить в первую очередь ([бриф](../../briefs/improve.md)). |
| **Сравнить две версии** | Те же персоны на двух ветках или сборках, затем одна таблица целей, оценок и проблем ([как](../../docs/compare-versions.md)). |
| **Протестировать веб-сайт на телефонах** | Те же персоны в браузере телефона, на любом сайте или веб-приложении. Работает на бесплатных Linux-раннерах ([конфигурация](docs/configuration.md)). |

</details>

Подходит любая Anthropic-совместимая модель, от Claude Haiku до OpenRouter, DeepSeek, Kimi, GLM, MiniMax или Qwen; находки хороши ровно настолько, насколько хорошо модель читает скриншоты ([docs/cheaper-models.md](../../docs/cheaper-models.md)). Maestro или Appium выполняют написанные вами тесты; эти агенты ищут то, что никто не додумался протестировать ([сравнение](../../docs/compare.md)).

## Все экраны на одной карте

<a href="https://pierridotite.github.io/mobile-agent-testers/"><img src="../../assets/dashboard.png" alt="Карта LocalSend: каждый экран как карточка, читается слева направо от запуска, цветная линия для каждого тестировщика, пунктирные линии там, где был только робот, обзор справа" width="100%"></a>

Каждый экран, которого достигли тестировщики, с путём каждого в своём цвете и тепловой картой нажатий. Выберите устройство в меню Device, чтобы увидеть экраны в его форме (телефон или планшет) и его собственную тепловую карту. Прокомментируйте экран или превратите то, что на нём не так, в проверку.

<p align="center"><a href="https://pierridotite.github.io/mobile-agent-testers/"><picture><source media="(prefers-color-scheme: dark)" srcset="../../assets/demo-try-dark.svg"><img src="../../assets/demo-try-light.svg" alt="Try the live demo in your browser" width="190" height="54"></picture></a></p>

На вашем собственном прогоне: `python3 scripts/dashboard.py runs/<id>`. Работает на вашей машине, и результаты никогда её не покидают ([docs/dashboard.md](../../docs/dashboard.md)).

## Каждый баг становится тестом

Тестировщик, нашедший баг, прошёл путь, который не написал бы ни один скрипт. Каждый Android-тестировщик сохраняет этот путь как трассу, где каждый тап назван по элементу под пальцем. С `-f replay_path=true` путь воспроизводится на том же телефоне сразу после агента, без модели. Проверка, добавленная на карту, делает баг частью теста: воспроизведение говорит `bug`, пока он есть, и `fixed`, когда он исчез ([docs/replay.md](../../docs/replay.md)).

Трассы следуют формату Explore-Compile-Replay (ECR), моему открытому формату, который компилирует путь агента в поток [Maestro](https://maestro.dev). Пока только Android. У ECR есть свой репозиторий и статья, где он измерен на LocalSend на трассах, записанных этими тестировщиками: ни одна внесённая регрессия не закончилась зелёным, а ремонт в один шаг был принят для 25 из 26 трасс, сломанных переформулированным текстом.

<p align="center">
<a href="https://doi.org/10.5281/zenodo.24565285"><picture><source media="(prefers-color-scheme: dark)" srcset="../../assets/paper-button-dark.svg"><img src="../../assets/paper-button-light.svg" alt="Read the ECR paper on Zenodo" width="250" height="40"></picture></a>
<a href="https://github.com/pierridotite/explore-compile-replay"><picture><source media="(prefers-color-scheme: dark)" srcset="../../assets/ecr-repo-button-dark.svg"><img src="../../assets/ecr-repo-button-light.svg" alt="Open the ECR repository on GitHub" width="250" height="40"></picture></a>
<br>
<sub><a href="https://github.com/pierridotite/explore-compile-replay#paper">Цитировать (BibTeX)</a></sub>
</p>

## Реальные прогоны

Приложения с открытым исходным кодом, без заложенных багов. На [LocalSend](https://github.com/localsend/localsend) (Flutter, 100k звёзд) 20 телефонов на 14 языках нашли 46 различных багов за 69 минут, потратив $4.62 на модель. Один из них блокирующий: на iPhone SE на шведском с самым крупным шрифтом вообще нельзя отправить текстовое сообщение.

<details>
<summary>Три прогона: LocalSend, AnkiDroid, пример анимаций Flutter</summary>

| Приложение | Телефоны | Что нашли агенты | Время, расход модели |
|---|---|---|---|
| [LocalSend](https://github.com/localsend/localsend) (Flutter, 100k звёзд) | 20: 10 Android, 10 iOS, 14 языков | 46 различных багов, 1 блокирующий: на iPhone SE на шведском с самым крупным шрифтом вообще нельзя отправить текстовое сообщение | 69 мин, $4.62 |
| [AnkiDroid](https://github.com/ankidroid/Anki-Android) (Kotlin, 12k звёзд, релизный APK) | 10 Android | 43 различные проблемы, среди них кнопки ответа, обрезанные пополам при 200% шрифта, и "Get started", оставшееся на английском в трёх языках | менее 10 мин, $4.69 |
| [Пример анимаций Flutter](https://github.com/flutter/packages/tree/main/packages/animations/example) | 1 Android, 1 iOS | Одна и та же опечатка, независимо найденная обоими агентами, и приложение, игнорирующее тёмную тему | 19 мин, $0.47 |

</details>

34 из 46 багов LocalSend не имели отношения к размеру текста или доступности: сломанные сценарии, молчаливые сбои, отсутствующие переводы, макеты для планшетов. Скриншоты, каждая находка и команды для их повторения: [docs/examples.md](docs/examples.md).

**Проверили своё приложение?** [Добавьте его в этот список](https://github.com/pierridotite/mobile-agent-testers/issues/new?template=show-your-app.yml): приложение, телефоны, что нашли агенты, и публичная ссылка (ваш прогон или issue, открытый в репозитории приложения). Приложения с багом, о котором сообщили авторам, идут первыми. Когда оно попадёт в список, поставьте [значок](../../docs/share.md#the-badge) в свой README.

## Участие

[Issues готовы к работе](https://github.com/pierridotite/mobile-agent-testers/issues/9), некоторые из них — [good first issues](https://github.com/pierridotite/mobile-agent-testers/labels/good%20first%20issue): новые персоны, другой агентский CLI, GitLab CI, переводы. Прокомментируйте тот, который берёте, чтобы двое не делали одно и то же. [CONTRIBUTING.md](../../CONTRIBUTING.md) говорит, с чего начать каждому и как тестировать офлайн. Смержили pull request или прогнали на своём приложении? [Покажите свою работу](../../docs/share.md).

## Хостинг для команд (в разработке)

Workflow здесь остаётся бесплатным, с открытым исходным кодом и полным. Я изучаю хостинговую версию для команд с приватными приложениями: включая раннеры macOS (в приватном репозитории GitHub считает каждую минуту macOS в десять раз дороже) и веб-дашборд, чтобы делиться отчётами со всей командой, включая продакт-менеджеров.

Поможет ли это вашей команде? [Ответьте на три вопроса](https://github.com/pierridotite/mobile-agent-testers/issues/new?template=teams.yml) или [напишите мне в LinkedIn](https://www.linkedin.com/in/pierre-raffalli/). Уже прогнали на своём приложении? [Расскажите, что нашлось и что мешало](https://github.com/pierridotite/mobile-agent-testers/issues/new?template=usage-feedback.yml).

## История звёзд

<a href="https://star-history.com/#pierridotite/mobile-agent-testers&Date"><picture><source media="(prefers-color-scheme: dark)" srcset="https://api.star-history.com/svg?repos=pierridotite/mobile-agent-testers&type=Date&theme=dark"><img src="https://api.star-history.com/svg?repos=pierridotite/mobile-agent-testers&type=Date" alt="Star History Chart"></picture></a>

## Благодарности

[Claude Code](https://docs.claude.com/en/docs/claude-code) ·
[AXe](https://github.com/cameroncooke/axe) ·
[android-emulator-runner](https://github.com/ReactiveCircus/android-emulator-runner)

## Контрибьюторы

Спасибо всем, кто внёс свой вклад. Хотите помочь? [Начните здесь](../../CONTRIBUTING.md).

<a href="https://github.com/pierridotite/mobile-agent-testers/graphs/contributors"><img src="https://contrib.rocks/image?repo=pierridotite/mobile-agent-testers" alt="Contributors" /></a>

Сделано Pierre Raffalli · [LinkedIn](https://www.linkedin.com/in/pierre-raffalli/) · [GitHub](https://github.com/pierridotite) · Лицензия MIT

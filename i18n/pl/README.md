<div align="center">

<img src="../../assets/logo.svg" alt="" width="96" height="96">

# mobile-agent-testers

**20 testerów AI na 20 różnych telefonach, równolegle, na darmowych runnerach GitHuba.**

[![Tests](https://github.com/pierridotite/mobile-agent-testers/actions/workflows/tests.yml/badge.svg)](https://github.com/pierridotite/mobile-agent-testers/actions/workflows/tests.yml)
[![Stars](https://img.shields.io/github/stars/pierridotite/mobile-agent-testers?style=flat)](https://github.com/pierridotite/mobile-agent-testers/stargazers)
[![License: MIT](https://img.shields.io/badge/license-MIT-green)](../../LICENSE)
![iOS + Android](https://img.shields.io/badge/platforms-iOS%20%2B%20Android-blue)
![Claude Code plugin](https://img.shields.io/badge/Claude%20Code-plugin-orange)
[![Paper](https://img.shields.io/badge/paper-Explore--Compile--Replay-18181B)](https://doi.org/10.5281/zenodo.24565285)

**[Przykłady](docs/examples.md)** · **[Demo dashboardu](https://pierridotite.github.io/mobile-agent-testers/)** · **[Porównanie](../../docs/compare.md)** · **[FAQ](docs/faq.md)** · **[Persony](../../personas.json)** · **[Współtworzenie](../../CONTRIBUTING.md)**

<sub>[English](../../README.md) · [简体中文](../zh-CN/README.md) · [日本語](../ja/README.md) · [Español](../es/README.md) · [Português](../pt-BR/README.md) · [Tiếng Việt](../vi/README.md) · [Türkçe](../tr/README.md) · [Deutsch](../de/README.md) · [हिन्दी](../hi/README.md) · [한국어](../ko/README.md) · [العربية](../ar/README.md) · [Русский](../ru/README.md) · [Bahasa Indonesia](../id/README.md) · [Italiano](../it/README.md) · [Svenska](../sv/README.md) · Polski · [Shqip](../sq/README.md)</sub>

<sub>Część agentów testujących zbudowanych na ECR: **mobile-agent-testers** · [web-agent-testers](https://github.com/pierridotite/web-agent-testers) · [Explore-Compile-Replay](https://github.com/pierridotite/explore-compile-replay) · [strona domowa](https://pierridotite.github.io/explore-compile-replay/)</sub>

<a href="https://www.linkedin.com/in/pierre-raffalli/"><picture><source media="(prefers-color-scheme: dark)" srcset="../../assets/linkedin-follow-dark.svg"><img src="../../assets/linkedin-follow-light.svg" alt="Follow Pierre Raffalli on LinkedIn" width="250" height="40"></picture></a>
<a href="https://doi.org/10.5281/zenodo.24565285"><picture><source media="(prefers-color-scheme: dark)" srcset="../../assets/paper-button-dark.svg"><img src="../../assets/paper-button-light.svg" alt="Read the ECR paper on Zenodo" width="250" height="40"></picture></a><br>
<a href="https://trendshift.io/repositories/371956?utm_source=trendshift-badge&amp;utm_medium=badge&amp;utm_campaign=badge-trendshift-371956" target="_blank" rel="noopener noreferrer"><img src="https://trendshift.io/api/badge/trendshift/repositories/371956/daily?language=Python" alt="pierridotite%2Fmobile-agent-testers | Trendshift" width="250" height="55"/></a>
<a href="https://trendshift.io/repositories/371956?utm_source=trendshift-badge&amp;utm_medium=badge&amp;utm_campaign=badge-trendshift-371956" target="_blank" rel="noopener noreferrer"><img src="https://trendshift.io/api/badge/trendshift/repositories/371956/daily" alt="pierridotite%2Fmobile-agent-testers | Trendshift" width="250" height="55"/></a>

</div>

<p align="center"><a href="../../assets/launch-video.mp4"><img src="../../assets/launch-video.gif" alt="Film premierowy, 26 sekund. Najpierw prawdziwe nagrania ekranu 20 testerów AI, którzy jednocześnie używają LocalSend: 10 emulatorów Androida i 10 symulatorów iOS w 14 językach, a każdy telefon pokazuje liczbę zgłoszonych problemów, łącznie 103. Potem mapa aplikacji demo w dashboardzie: każdy ekran, jeden kolorowy pas na testera, błąd zamieniony w test i ścieżka odtworzona bez modelu. Otwiera film z dźwiękiem." width="100%"></a><br>

**W skrócie.** Każdy tester to agent Claude Code z własnym emulatorem Androida lub symulatorem iOS na GitHub Actions. Wciela się w personę (iPhone SE po szwedzku z największym rozmiarem tekstu, Pixel 7 przy 200%, iPad po niemiecku, arabski od prawej do lewej...), używa Twojej aplikacji jak nowy użytkownik albo przechodzi funkcję, którą mu wskażesz, i pisze raport o błędach ze zrzutami ekranu. Znajduje to, o czym nikt nie pomyślał, żeby przetestować. Flutter, React Native, Expo, natywny Kotlin i Swift, Kotlin Multiplatform, Capacitor i .NET MAUI.

**Czym nie jest.** Nie zastępuje testów E2E płatności, logowania ani integralności danych: przebiegi agentów nie są deterministyczne, a znalezisko może być błędne, więc nie blokuj nimi wdrożeń. Nie gwarantuje pokrycia, nie jest testem wydajności ani bezpieczeństwa Twojej aplikacji i wymaga utrzymania: briefy i zachowane ślady podążają za Twoją aplikacją. [docs/scope.md](../../docs/scope.md)


> [!TIP]
> **Testujesz stronę internetową?** [web-agent-testers](https://github.com/pierridotite/web-agent-testers) uruchamia testerów-persony w przeglądarkach desktopowych i mobilnych z poziomu Claude Code i zamienia każdą ścieżkę w test Playwright.

## Szybki start

```bash
gh repo create my-testers --public --template pierridotite/mobile-agent-testers --clone
cd my-testers && ./setup.sh           # key pair + secrets + Claude token (Windows: .\setup.ps1)
gh workflow run agent-testers.yml     # demo: 2 Android + 2 iOS testers, ~20 min
bash scripts/collect.sh <run id>      # decrypts reports, writes runs/<id>/SUMMARY.md
```

Potem na własnej aplikacji:

```bash
gh workflow run agent-testers.yml -f source_repo=you/app -f app_id=com.you.app \
  -f android_personas=anna,malik -f ios_personas=clara,jonas
```

Albo pozwól Claude to skonfigurować: `/plugin marketplace add pierridotite/mobile-agent-testers`, a potem `/plugin install mobile-agent-testers@mobile-agent-testers`.

Każdy parametr (buildy, briefy, raporty błędów, tańsze modele, argumenty builda, wideo) i obsługiwane frameworki: [docs/configuration.md](docs/configuration.md).

<details>
<summary>Co znajduje przebieg demo</summary>

Aplikacja demo ma [11 celowych błędów](../../demo-app/BUGS.md). W [jednym przebiegu](../../docs/runs/) 4 testerów demo znalazło 9 z nich (od 2 do 7 minut na agenta, około 21 minut na cały przebieg, razem z buildami), a do tego prawdziwe problemy, których nikt nie podłożył (przycisk pod paskiem nawigacji Androida, brak zachowanych danych po ponownym uruchomieniu). Zużycie modelu: 0,87 USD za 4.

</details>

## Koszt, czas i limity

Zmierzone na 30 agentach Sonnet z dwóch największych opublikowanych przebiegów ([LocalSend](../../docs/runs/localsend-20.md), [AnkiDroid](../../docs/runs/ankidroid-10.md)), policzony każdy agent:

- **Zużycie modelu na telefon:** mediana 0,27 USD, 90. percentyl 0,48 USD, maksimum 0,56 USD. Od grudniowych cięć cache i narzędzi ci sami agenci LocalSend kosztują po 0,14 USD ([strona o kosztach](../../docs/runs/cost-2026-12.md)). W przypadku subskrypcji Claude liczy się to do limitu Twojego planu.
- **Czas agenta na telefon:** mediana 4 minuty, 90. percentyl 8 minut, plus build i uruchomienie każdego urządzenia. Runnery GitHuba są darmowe dla publicznych repozytoriów; w prywatnym repozytorium minuty macOS liczą się dziesięciokrotnie.
- **Reguły zatrzymania:** najwyżej 400 tur na agenta, 120 minut na zadanie, hosty wymienione w `block_hosts` są odcinane wewnątrz telefonu.
- **Powtarzane przebiegi:** te same 10 person uruchomione dwa razy kosztowały 2,19 USD i 2,08 USD; zachowane ścieżki odtworzone na niezmienionym buildzie dały to, co nagrały, 137 razy na 140; raporty pochodzące z konfiguracji testu, a nie z aplikacji: 4 ze 103 w LocalSend, 17 z 83 w AnkiDroid. Czy dwa przebiegi znajdują te same błędy, nie zostało jeszcze zmierzone. Każda liczba wraz z przebiegiem: [rejestr wiarygodności](../../docs/reliability.md).

Co psuje się najczęściej i jak każdy przypadek pojawia się na stronie przebiegu zamiast przechodzić po cichu: [docs/failure-modes.md](../../docs/failure-modes.md). Odtwarzanie ścieżki agenta jest eksperymentalne: 4 z 10 odtworzyło się za pierwszym razem w LocalSend, 0 z 10 w AnkiDroid, gdzie zatrzymuje je ekran pokazywany tylko przy pierwszym uruchomieniu.

## Bezpieczeństwo i dane

Testowana aplikacja jest traktowana jako niezaufana. Każdy agent może używać tylko narzędzi ze swojego briefu (`adb` na własnym jednorazowym emulatorze, skrypt zrzutów ekranu, skrypt pisania) i zapisywać w `results/`. Raporty, zrzuty ekranu i ślady są szyfrowane na runnerze Twoim kluczem publicznym; publiczny log pokazuje tylko liczby i statusy. Nie ma serwera i nic nie jest dodawane do Twojej aplikacji. Komponenty i granice zaufania: [docs/architecture.md](../../docs/architecture.md). Zgłaszanie podatności: [SECURITY.md](../../SECURITY.md).

Narzędzie testuje samo siebie: 421 testów offline na Pythonie 3.9 i 3.13 przy każdym pushu, około 90 z nich dotyczy tych granic (dowiązania symboliczne i `..` w archiwach, encje XML, sekrety trzymane z dala od linii poleceń, dozwolone narzędzia agentów). [docs/self-tests.md](../../docs/self-tests.md)

## Wdrożenie

1. **Shadow:** uruchom je ręcznie lub według harmonogramu na buildzie wydaniowym, poza swoim pipeline'em. Przeczytaj raporty i oceń, czy są warte kosztów.
2. **Triage:** zostaw persony, które znalazły prawdziwe problemy, napisz brief dla kluczowych funkcji i zamień potwierdzone znaleziska w issues ([scripts/draft_issues.py](../../scripts/draft_issues.py)).
3. **Kompilacja i odtwarzanie** (Android, eksperymentalne): błąd wart zachowania staje się przepływem [Maestro](https://maestro.dev), który odtwarza się bez modelu ([docs/replay.md](../../docs/replay.md)).

Obsługiwane wersje (Python, poziomy API emulatora, iOS, Xcode, Maestro, Playwright, Claude Code) i jak aktualizować: [docs/support.md](../../docs/support.md). Aby to usunąć, skasuj repozytorium i jego sekrety; raporty, znaleziska i skompilowane przepływy pozostają czytelne bez niego ([koszt wyjścia](../../docs/support.md#exit-cost)).

## Co robi

Każda persona eksploruje Twoją aplikację jak nowy użytkownik i zgłasza, co jej przeszkadza, z ponumerowanymi zrzutami ekranu. Przebieg może też przejść jedną funkcję od początku do końca, odtworzyć zgłoszenie błędu, napisać raport usprawnień, porównać dwie wersje albo przetestować stronę internetową na telefonach. Jedno zastosowanie na przebieg, ustawiane parametrami powyżej.

<details>
<summary>Sześć zastosowań po kolei</summary>

| Zastosowanie | Co dostajesz |
|---|---|
| **Eksploruj jak nowi użytkownicy** (domyślne) | Każda persona próbuje osiągnąć swój cel i zgłasza, co jej przeszkadza, z ponumerowanymi zrzutami ekranu. |
| **Przejdź jedną funkcję od początku do końca** | Twój brief prowadzi każdego agenta przez całą mechanikę: dotknięcia, przesunięcia, pisanie, ponowne uruchomienia, deep linki. [Brief AnkiDroid](../../briefs/ankidroid.md) znalazł pole Back nowej karty ukryte za klawiaturą. |
| **Odtwórz zgłoszenie błędu** | Każdy telefon odpowiada tak, nie albo niejasne, ze zrzutami ekranu ([brief](../../briefs/reproduce.md)). |
| **Dostań raport usprawnień** | Gdzie każda persona się wahała, czego oczekiwała, co zmienić w pierwszej kolejności ([brief](../../briefs/improve.md)). |
| **Porównaj dwie wersje** | Te same persony na dwóch gałęziach lub buildach, potem jedna tabela celów, ocen i problemów ([jak](../../docs/compare-versions.md)). |
| **Przetestuj stronę na telefonach** | Te same persony w przeglądarce telefonu, na dowolnej stronie lub aplikacji webowej. Działa na darmowych runnerach Linux ([konfiguracja](docs/configuration.md)). |

</details>

Działa każdy model zgodny z Anthropic, od Claude Haiku po OpenRouter, DeepSeek, Kimi, GLM, MiniMax czy Qwen; znaleziska są tak dobre, jak odczyt zrzutów ekranu przez model ([docs/cheaper-models.md](../../docs/cheaper-models.md)). Maestro czy Appium uruchamiają testy, które piszesz; ci agenci szukają tego, o czym nikt nie pomyślał, żeby przetestować ([jak wypada porównanie](../../docs/compare.md)).

## Zobacz każdy ekran na jednej mapie

<a href="https://pierridotite.github.io/mobile-agent-testers/"><img src="../../assets/dashboard.png" alt="Mapa LocalSend: każdy ekran jako karta, czytana od lewej do prawej od uruchomienia, kolorowa linia dla każdego testera, linie przerywane tam, gdzie przeszedł tylko robot, przegląd po prawej" width="100%"></a>

Każdy ekran, do którego dotarli testerzy, ze ścieżką każdego z nich w osobnym kolorze i mapą cieplną miejsc dotknięć. Wybierz urządzenie w menu Device, aby zobaczyć ekrany w jego kształcie (telefon lub tablet) i jego własną mapę cieplną. Skomentuj ekran albo zamień to, co jest na nim złe, w sprawdzenie.

<p align="center"><a href="https://pierridotite.github.io/mobile-agent-testers/"><picture><source media="(prefers-color-scheme: dark)" srcset="../../assets/demo-try-dark.svg"><img src="../../assets/demo-try-light.svg" alt="Wypróbuj demo na żywo w przeglądarce" width="190" height="54"></picture></a></p>

Na własnym przebiegu: `python3 scripts/dashboard.py runs/<id>`. Działa na Twoim komputerze, a wyniki nigdy go nie opuszczają ([docs/dashboard.md](../../docs/dashboard.md)).

## Każdy błąd staje się testem

Tester, który znajduje błąd, poszedł ścieżką, jakiej żaden skrypt by nie napisał. Każdy tester Androida zachowuje tę ścieżkę jako ślad, w którym każde dotknięcie nosi nazwę elementu pod palcem. Z `-f replay_path=true` ścieżka odtwarza się na tym samym telefonie zaraz po agencie, bez modelu. Sprawdzenie dodane na mapie czyni błąd częścią testu: odtworzenie mówi `bug`, dopóki błąd jest, i `fixed`, gdy zniknie ([docs/replay.md](../../docs/replay.md)).

Ślady podążają za Explore-Compile-Replay (ECR), moim otwartym formatem, który kompiluje ścieżkę agenta do przepływu [Maestro](https://maestro.dev). Na razie tylko Android. ECR ma własne repozytorium i artykuł, zmierzony na LocalSend na śladach nagranych przez tych testerów: żadna wstrzyknięta regresja nie zakończyła się na zielono, a naprawa jednym krokiem została zaakceptowana dla 25 z 26 śladów zepsutych przez zmianę brzmienia tekstu.

<p align="center">
<a href="https://doi.org/10.5281/zenodo.24565285"><picture><source media="(prefers-color-scheme: dark)" srcset="../../assets/paper-button-dark.svg"><img src="../../assets/paper-button-light.svg" alt="Przeczytaj artykuł o ECR na Zenodo" width="250" height="40"></picture></a>
<a href="https://github.com/pierridotite/explore-compile-replay"><picture><source media="(prefers-color-scheme: dark)" srcset="../../assets/ecr-repo-button-dark.svg"><img src="../../assets/ecr-repo-button-light.svg" alt="Otwórz repozytorium ECR na GitHubie" width="250" height="40"></picture></a>
</p>

<details>
<summary>Zacytuj artykuł (BibTeX)</summary>

```bibtex
@misc{raffalli2026ecr,
  title     = {Explore, Compile, Replay: Turning Persona-Driven Agent Explorations into Deterministic Tests},
  author    = {Raffalli, Pierre},
  year      = {2026},
  publisher = {Zenodo},
  doi       = {10.5281/zenodo.24565285},
  url       = {https://doi.org/10.5281/zenodo.24565285},
  note      = {Preprint}
}
```

</details>

## Prawdziwe przebiegi

Aplikacje open source, bez niczego podłożonego. W [LocalSend](https://github.com/localsend/localsend) (Flutter, 100 tys. gwiazdek) 20 telefonów w 14 językach znalazło 46 różnych błędów w 69 minut, za 4,62 USD zużycia modelu. Jeden jest blokerem: na iPhone SE po szwedzku z największym rozmiarem tekstu w ogóle nie da się wysłać wiadomości tekstowej.

<details>
<summary>Trzy przebiegi: LocalSend, AnkiDroid, przykład animacji Fluttera</summary>

| Aplikacja | Telefony | Co znaleźli agenci | Czas, zużycie modelu |
|---|---|---|---|
| [LocalSend](https://github.com/localsend/localsend) (Flutter, 100 tys. gwiazdek) | 20: 10 Android, 10 iOS, 14 języków | 46 różnych błędów, 1 bloker: na iPhone SE po szwedzku z największym rozmiarem tekstu w ogóle nie da się wysłać wiadomości tekstowej | 69 min, 4,62 USD |
| [AnkiDroid](https://github.com/ankidroid/Anki-Android) (Kotlin, 12 tys. gwiazdek, wydaniowy APK) | 10 Android | 43 różne problemy, wśród nich przyciski odpowiedzi przecięte na pół przy czcionce 200% i „Get started" po angielsku w trzech językach | poniżej 10 min, 4,69 USD |
| [Przykład animacji Fluttera](https://github.com/flutter/packages/tree/main/packages/animations/example) | 1 Android, 1 iOS | Ta sama literówka zgłoszona niezależnie przez obu agentów i aplikacja ignorująca tryb ciemny | 19 min, 0,47 USD |

</details>

34 z 46 błędów LocalSend nie miało nic wspólnego z rozmiarem tekstu ani dostępnością: zepsute przepływy, ciche awarie, brakujące tłumaczenia, układy na tabletach. Zrzuty ekranu, każde znalezisko i polecenia do ponownego uruchomienia: [docs/examples.md](docs/examples.md).

**Przetestowałeś własną aplikację?** [Dodaj ją do tej listy](https://github.com/pierridotite/mobile-agent-testers/issues/new?template=show-your-app.yml): aplikacja, telefony, co znaleźli agenci i publiczny link (Twój przebieg albo issue otwarte w repozytorium aplikacji). Aplikacje ze zgłoszonym u źródła błędem idą na początek. Gdy trafi na listę, umieść [odznakę](../../docs/share.md#the-badge) w swoim README.

## Współtworzenie

[Issues gotowe do podjęcia](https://github.com/pierridotite/mobile-agent-testers/issues/9), część z nich to [good first issues](https://github.com/pierridotite/mobile-agent-testers/labels/good%20first%20issue): nowe persony, inny agent CLI, GitLab CI, tłumaczenia. Skomentuj ten, który bierzesz, żeby dwie osoby nie budowały tego samego. [CONTRIBUTING.md](../../CONTRIBUTING.md) mówi, od czego zacząć każdy z nich i jak go przetestować offline. Zmergowałeś pull request albo uruchomiłeś to na swojej aplikacji? [Pokaż swoją pracę](../../docs/share.md).

## Wersja hostowana dla zespołów (w fazie badania)

Workflow tutaj pozostaje darmowy, open source i kompletny. Badam wersję hostowaną dla zespołów z prywatnymi aplikacjami: z runnerami macOS w cenie (w prywatnym repozytorium GitHub liczy każdą minutę macOS dziesięciokrotnie) i webowym dashboardem do dzielenia się raportami z całym zespołem, w tym z product managerami.

Czy to pomogłoby Twojemu zespołowi? [Odpowiedz na trzy pytania](https://github.com/pierridotite/mobile-agent-testers/issues/new?template=teams.yml) lub [napisz do mnie na LinkedIn](https://www.linkedin.com/in/pierre-raffalli/). Uruchomiłeś to już na swojej aplikacji? [Napisz, co znalazło i co przeszkadzało](https://github.com/pierridotite/mobile-agent-testers/issues/new?template=usage-feedback.yml).

## Historia gwiazdek

<a href="https://star-history.com/#pierridotite/mobile-agent-testers&Date"><picture><source media="(prefers-color-scheme: dark)" srcset="https://api.star-history.com/svg?repos=pierridotite/mobile-agent-testers&type=Date&theme=dark"><img src="https://api.star-history.com/svg?repos=pierridotite/mobile-agent-testers&type=Date" alt="Star History Chart"></picture></a>

## Podziękowania

[Claude Code](https://docs.claude.com/en/docs/claude-code) ·
[AXe](https://github.com/cameroncooke/axe) ·
[android-emulator-runner](https://github.com/ReactiveCircus/android-emulator-runner)

## Współtwórcy

Dziękujemy wszystkim, którzy się przyczynili. Chcesz pomóc? [Zacznij tutaj](../../CONTRIBUTING.md).

<a href="https://github.com/pierridotite/mobile-agent-testers/graphs/contributors"><img src="https://contrib.rocks/image?repo=pierridotite/mobile-agent-testers" alt="Contributors" /></a>

Autor: Pierre Raffalli · [LinkedIn](https://www.linkedin.com/in/pierre-raffalli/) · [GitHub](https://github.com/pierridotite) · licencja MIT

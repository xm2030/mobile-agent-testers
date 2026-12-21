# FAQ

[English](../../../docs/faq.md) · [简体中文](../../zh-CN/docs/faq.md) · [日本語](../../ja/docs/faq.md) · [Español](../../es/docs/faq.md) · [Português](../../pt-BR/docs/faq.md) · [Tiếng Việt](../../vi/docs/faq.md) · [Türkçe](../../tr/docs/faq.md) · [Deutsch](../../de/docs/faq.md) · [हिन्दी](../../hi/docs/faq.md) · [한국어](../../ko/docs/faq.md) · [العربية](../../ar/docs/faq.md) · [Русский](../../ru/docs/faq.md) · [Bahasa Indonesia](../../id/docs/faq.md) · [Italiano](../../it/docs/faq.md) · [Svenska](../../sv/docs/faq.md) · Polski · [Shqip](../../sq/docs/faq.md)

## Czy 20 agentów nie znajduje po prostu tego samego błędu 20 razy?

Nie. W LocalSend 103 raporty to 46 różnych błędów, a 29 z nich znalazł tylko jeden agent, w tym bloker ([wykres](examples.md#localsend-20-agentów-20-urządzeń-14-języków)). Błędy pisma od prawej do lewej pochodziły tylko od dwóch person arabskich, a błędy tabletów od czterech tabletów. Duplikaty to stany całej aplikacji, na które trafia każdy, jak pusta lista urządzeń.

## Ile to kosztuje?

Runnery GitHuba są darmowe dla publicznych repozytoriów, macOS też. Zużycie modelu wynosiło od 0,15 do 0,55 USD na agenta w [tych przebiegach](../../../docs/runs/), czyli około 5 USD za 20 telefonów. Z subskrypcją Claude przebiegi liczą się do limitu Twojego planu zamiast do rachunku. Aby wydać mniej, uruchom `model=haiku` albo model innego dostawcy: [docs/cheaper-models.md](../../../docs/cheaper-models.md).

## Ile trwa przebieg?

Każdy agent eksploruje od 1 do 18 minut. 10 agentów Androida w AnkiDroid zajęło poniżej 10 minut od startu do ostatniego raportu. 20 urządzeń w LocalSend zajęło 69 minut, razem z buildami, bo plan Free uruchamia naraz 5 zadań macOS.

## Czy potrzebuję Maca?

Nie. Wszystko działa na runnerach GitHuba: Linux dla Androida, macOS dla iOS. Potrzebujesz CLI `gh` oraz subskrypcji Claude lub klucza API, a resztę robi `./setup.sh` (`.\setup.ps1` w Windows).

## Czy dwa przebiegi dadzą ten sam wynik?

Nie. Każdy agent eksploruje, więc dwa przebiegi nigdy nie pójdą tą samą ścieżką: spodziewaj się tych samych rodzajów błędów, nie tej samej listy. Testy skryptowe (Maestro, Appium) zostaw na regresje, zobacz [jak wypada porównanie](../../../docs/compare.md).

## Czy moje raporty są publiczne?

Nie. Logi publicznego repozytorium są publiczne, więc raporty, zrzuty ekranu i wideo są szyfrowane Twoim kluczem, zanim opuszczą runner, i tylko Ty możesz je odszyfrować. Hosty analityczne są blokowane wewnątrz telefonów. Używaj kont testowych, nigdy prawdziwych. Więcej w [PRIVACY.md](../../../PRIVACY.md).

## Czy mogę testować aplikację o zamkniętym kodzie?

Tak. Uruchom workflow z prywatnego repozytorium, z tokenem `SOURCE_REPO_TOKEN` tylko do odczytu dla repozytorium Twojej aplikacji, albo wskaż w `android_build` i `ios_build` gotowy APK lub .app. Prywatne repozytoria zużywają Twoje minuty Actions, a minuty macOS liczą się dziesięciokrotnie.

## Czy mogę stworzyć własne persony?

Tak. Persona to kilka linii w [personas.json](../../../personas.json): urządzenie, wersja systemu, język, rozmiar tekstu, tryb ciemny, lokalizacja, kim jest i co próbuje zrobić. Opcjonalne ustawienia w `device`: `"increase_contrast": true` (Increase Contrast na iOS, tekst o wysokim kontraście na Androidzie), `"reduce_motion": true` (iOS i web: emulatory Androida już działają z wyłączonymi animacjami), `"color_filter"` (`"protanopia"`, `"deuteranopia"` lub `"tritanopia"`, nakładany na zrzuty ekranu na Androidzie, iOS i w webie) oraz `"network"` (`"slow"` lub `"flaky"`, tylko emulator Androida).

## Co robi źle?

Czasem błędnie odczytuje ekran: 3 z 20 agentów LocalSend uznało angielską klawiaturę symulatora za część aplikacji. Kilka minut na agenta pokrywa główne ścieżki, a nie każdy zakamarek dużej aplikacji. Każde znalezisko ma ponumerowane zrzuty ekranu, więc sprawdź je, zanim cokolwiek zgłosisz.

## Limity

- Runnery GitHuba są darmowe dla publicznych repozytoriów: około 20 zadań naraz, 5 na macOS.
- Na planach z 5-godzinnym limitem użycia 20 agentów może go wyczerpać w ~15 min: uruchamiaj partie po 6-10.
- Hostowane runnery są przeznaczone na własny projekt repozytorium. Dla aplikacji o zamkniętym kodzie uruchom workflow w swoim prywatnym repozytorium lub na własnym Macu.

## Jak to działa

<p align="center"><img src="../../../assets/how-it-works.svg" alt="Jak to działa: jeden workflow buduje aplikację, potem jeden emulator lub symulator z jednym agentem na personę, zaszyfrowane raporty, podsumowanie na Twoim komputerze" width="100%"></p>

- **Persony** ustawiają urządzenie: model, system, rozmiar czcionki, tryb ciemny, język, lokalizację.
- **Trzy narzędzia na agenta**: podgląd ekranu (ze współrzędnymi dotknięć), gesty, pisanie.
- **Kontrola dostępności** na każdym ekranie: kontrolki bez nazwy i cele dotknięć poniżej 48 dp (Android) lub 44 pt (iOS), do potwierdzenia przez agenta na zrzucie ekranu.
- **Zaszyfrowane wyniki**: logi publicznych repozytoriów są publiczne, więc wszystko jest szyfrowane Twoim kluczem.
- **Analityka zablokowana** wewnątrz telefonów, więc testy nigdy nie dotykają Twoich prawdziwych statystyk.
- **Jedno podsumowanie** na Twoim komputerze. Z `SUMMARY_GROUPING=1` Claude grupuje raporty opisujące ten sam błąd (jedno wywołanie na Twoim loginie Claude), więc widzisz, ile person trafiło na każdy i które persony znalazły który rodzaj problemu. Gdy ustawione jest `SUMMARY_WEBHOOK_URL`, krótsza wersja trafia też na Twój webhook Slacka lub Discorda, wyłącznie z Twojego komputera.
- **Szkice issues** na Twoim komputerze: `python3 scripts/draft_issues.py runs/<id>` pokazuje podgląd jednego issue GitHuba na znalezisko z `SUMMARY.md`, a `--create --repo OWNER/REPO` otwiera te, które potwierdzisz, przez `gh`.
- **Testy** przy każdym pushu, offline i bez telefonu: kontrola dostępności, macierz person, podsumowanie, zaszyfrowane wyniki ([tests/](../../../tests/)).

## Dlaczego nie Maestro, Appium czy agent-device?

Uruchamiają testy, które piszesz. Ci agenci szukają tego, o czym nikt nie pomyślał, żeby przetestować.

| | mobile-agent-testers | Maestro, Appium, Detox, e2e |
|---|---|---|
| Co piszesz | Nic: wybierasz persony z listy | Przepływy lub kod testów |
| Co wyłapuje | Zepsute przepływy, ciche błędy, brakujące tłumaczenia, układ przy dużym tekście, tryb ciemny, mylące teksty | To, co sprawdza każdy test |
| Ten sam wynik za każdym razem | Nie: każdy przebieg eksploruje, więc sprawdzaj zrzuty ekranu | Tak |

[agent-device](https://github.com/callstackincubator/agent-device) daje jednemu agentowi kodującemu ręce na jednym symulatorze. To uruchamia całą sesję: buduje aplikację, daje każdej personie własne urządzenie i zbiera zaszyfrowane raporty. Używaj agentów przed wydaniem, a przepływów skryptowych do regresji.

Pełne porównanie, z Firebase Test Lab Robo, mobile-mcp, phonedriver i ludzkimi beta testerami: [docs/compare.md](../../../docs/compare.md).

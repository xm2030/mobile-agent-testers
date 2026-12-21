# Przykłady zastosowań

[English](../../../docs/examples.md) · [简体中文](../../zh-CN/docs/examples.md) · [日本語](../../ja/docs/examples.md) · [Español](../../es/docs/examples.md) · [Português](../../pt-BR/docs/examples.md) · [Tiếng Việt](../../vi/docs/examples.md) · [Türkçe](../../tr/docs/examples.md) · [Deutsch](../../de/docs/examples.md) · [हिन्दी](../../hi/docs/examples.md) · [한국어](../../ko/docs/examples.md) · [العربية](../../ar/docs/examples.md) · [Русский](../../ru/docs/examples.md) · [Bahasa Indonesia](../../id/docs/examples.md) · [Italiano](../../it/docs/examples.md) · [Svenska](../../sv/docs/examples.md) · Polski · [Shqip](../../sq/docs/examples.md)

Prawdziwe przebiegi na aplikacjach open source, bez niczego podłożonego. Każda liczba pochodzi z [przebiegów](../../../docs/runs/), gdzie każdy raport jest wypisany urządzenie po urządzeniu.

## Nie tylko dostępność

Duży tekst daje najbardziej uderzające zrzuty ekranu, ale to niewielka część tego, co zgłaszają agenci. Każda persona ma cel („skończ jedno zadanie bez angielskiego", „wypełnij każde pole tekstowe tureckimi znakami, emoji i bardzo długim tekstem", „wyjdź z aplikacji w połowie, a potem wróć") i próbuje go osiągnąć jak nowy użytkownik, więc agenci zgłaszają wszystko, co stoi im na drodze:

- **Zepsute przepływy i ciche awarie**: lista urządzeń, która ładuje się w nieskończoność i nigdy nie mówi, że nic nie znaleziono (12 z 20 telefonów), nieudane wysłanie, które mówi tylko „Error", okno dialogowe, które czeka w nieskończoność, gdy adres nie odpowiada, okno tekstowe, które po jednym przypadkowym dotknięciu wyrzuca to, co wpisałeś.
- **Onboarding i uprawnienia**: AnkiDroid blokuje konfigurację, dopóki nie przyznasz dostępu do wszystkich plików na stronie systemowej, bez żadnego wyjaśnienia (8 z jego 10 agentów).
- **Tłumaczenia**: „Get started" po angielsku na telefonach portugalskich, hiszpańskich i japońskich, karta # nazwana „Jogo da velha" (kółko i krzyżyk) po portugalsku, rozmiary zapisane „B 14" po arabsku, daty ISO zamiast formatu telefonu, polityka prywatności tylko po angielsku.
- **Teksty**: literówka w oficjalnym przykładzie Fluttera, wiadomość tekstowa policzona jako „Files: 1", „#16 #15" na ekranie głównym bez wyjaśnienia.
- **Urządzenia**: tablety pokazujące układ telefonu w wąskiej kolumnie, klawiatura nad przyciskami Cancel i Confirm, pasek nawigacji Androida nad ostatnimi pozycjami listy, aplikacja ignorująca tryb ciemny.
- **Dane**: nic nie zachowane po ponownym uruchomieniu (w aplikacji demo).

W LocalSend 34 z 46 błędów nie miało nic wspólnego z rozmiarem tekstu ani dostępnością. Każdy raport kończy się też opinią persony i oceną w skali do 10 (czy zostawiłaby aplikację?), więc przebieg pokazuje, gdzie nowi użytkownicy się gubią, a nie tylko co jest zepsute.

## LocalSend: 20 agentów, 20 urządzeń, 14 języków

<p align="center"><img src="../../../assets/real-findings-localsend-20.png" alt="Cztery ekrany LocalSend z pasami przepełnienia Fluttera, każdy otoczony czerwoną ramką: Pixel 7 przy tekście 200%, gdzie wszystkie sześć przycisków Send się przepełnia, iPhone SE po szwedzku z największym rozmiarem tekstu, gdzie okno wiadomości przepełnia się o 149 pikseli i ukrywa pole tekstowe oraz Confirm, iPad Air po niemiecku, gdzie przycisk Add przepełnia swoją kartę o 114 pikseli, oraz iPhone SE po francusku z domyślnym rozmiarem tekstu, gdzie wiersz przepełnia się o 28 pikseli" width="100%"></p>

[LocalSend](https://github.com/localsend/localsend) to aplikacja Flutter ze 100 tys. gwiazdek. Co znaleźli agenci:

- iPhone SE po szwedzku z największym rozmiarem tekstu iOS: okno wiadomości przepełnia się o 149 px, więc pole tekstowe i Confirm są poza ekranem i w ogóle nie da się wysłać tekstu.
- Pixel 7 przy czcionce Androida 200%: wszystkie sześć przycisków Send się przepełnia i ucina etykiety na pół. To samo na iPhone 16 Plus po włosku przy pierwszym rozmiarze dostępności.
- iPad Air po niemiecku z dużym tekstem: „Hinzufügen" wystaje o 114 px poza swoją kartę, a wartości w Settings łamią się w środku słowa.
- iPhone SE po francusku z domyślnym rozmiarem tekstu: „Recevoir via un lien" przepełnia się o 28 px i ukrywa pole wyboru.
- Pixel Tablet po hiszpańsku: klawiatura zasłania Cancel i Confirm w oknie adresu.
- Nieudane ręczne wysłanie mówi tylko „Error", „Erreur", „Fehler", „エラー", „Hata" albo „Erro", bez żadnego powodu. Na iOS adres, który nie odpowiada, zostawia okno czekające bez pokazania postępu (trzech agentów).

Łącznie 103 raporty (1 bloker, 15 poważnych). Pogrupowane ręcznie, to 46 różnych błędów, a większość z nich widział tylko jeden telefon:

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="../../../assets/bugs-per-phone-dark.svg">
  <img src="../../../assets/bugs-per-phone-light.svg" alt="29 z 46 błędów LocalSend widział tylko jeden telefon, w tym jedyny bloker. 6 błędów widziały 2 telefony, 6 widziały 3, a po jednym widziały 4, 5, 6, 10 i 12 telefonów: przepełniające się przyciski Send przy dużym tekście, przyciski-ikony bez etykiety dostępności, nieudane wysłanie, które mówi tylko Error, wartości ustawień ucięte w środku słowa oraz lista urządzeń, która ładuje się w nieskończoność. Żadnego błędu nie widziało więcej niż 12 z 20." width="100%">
</picture>

69 minut od startu do ostatniego raportu (plan Free uruchamia naraz 5 zadań macOS), 4,62 USD zużycia modelu za 20. Każdy raport, urządzenie po urządzeniu: [docs/runs/localsend-20.md](../../../docs/runs/localsend-20.md). Uruchom to sam:

```bash
gh workflow run agent-testers.yml -f source_repo=localsend/localsend -f app_dir=app \
  -f app_id=org.localsend.localsend_app -f android_personas=all -f ios_personas=all -f record_video=true
```

## AnkiDroid: 10 agentów, prosto z wydaniowego APK

<p align="center"><img src="../../../assets/real-findings-ankidroid.png" alt="Cztery ekrany AnkiDroid, każdy problem otoczony czerwoną ramką: Pixel 7 przy tekście 200%, gdzie przyciski Again, Hard, Good i Easy są przecięte na pół (pokazane w powiększeniu), strona Statistics tego samego telefonu, gdzie linie wychodzą poza prawą krawędź, oraz ekran powitalny po portugalsku i po japońsku, gdzie przycisk Get started wciąż jest po angielsku" width="100%"></p>

[AnkiDroid](https://github.com/ankidroid/Anki-Android) to aplikacja Kotlin z 12 tys. gwiazdek. 10 agentów na 10 emulatorach Androida, z APK z ich wydania na GitHubie, bez budowania:

- Pixel 7 przy czcionce Androida 200%: przyciski Again / Hard / Good / Easy są przecięte na pół, a tekst Statistics wychodzi poza prawą krawędź. Drugi agent znalazł przyciski wciąż przecięte w ich wersji 2.26 alpha, w obu rzędach, gdy włączone jest „Show large answer buttons".
- Ekran powitalny mówi „Get started" po angielsku na urządzeniach ustawionych na portugalski, hiszpański i japoński, podczas gdy reszta ekranu jest przetłumaczona (trzech agentów, każdy niezależnie).

83 raporty, które grupują się w 43 różne problemy (dwa z nich pochodzą z przestarzałego systemowego WebView w obrazach emulatora Androida 10 i 11, a nie z aplikacji). Poniżej 10 minut od startu do ostatniego raportu, 4,69 USD zużycia modelu za 10. Każdy raport: [docs/runs/ankidroid-10.md](../../../docs/runs/ankidroid-10.md). Uruchom to sam:

```bash
gh workflow run agent-testers.yml -f app_dir=. -f app_id=com.ichi2.anki -f brief=briefs/ankidroid.md \
  -f android_build="curl -fsSL -o anki.apk https://github.com/ankidroid/Anki-Android/releases/download/v2.25.3/AnkiDroid-2.25.3-full-universal.apk" \
  -f apk_path=anki.apk -f android_personas=all -f ios_personas=none -f block_hosts="ankiweb.net www.google-analytics.com"
```

## Oficjalny przykład animacji Fluttera

<p align="center"><img src="../../../assets/real-finding-flutter.png" alt="Dwa telefony na tym samym ekranie przykładowej aplikacji animacji Fluttera, Pixel 7 i iPhone SE po francusku, z zakreślonym tytułem Streamling your courses: obaj agenci zgłosili tę literówkę niezależnie" width="100%"></p>

W [przykładowej aplikacji z flutter/packages](https://github.com/flutter/packages/tree/main/packages/animations/example) agent na Pixelu 7 i drugi na iPhone SE po francusku zgłosili niezależnie tę samą literówkę, „Streamling your courses" ([linia 110](https://github.com/flutter/packages/blob/main/packages/animations/example/lib/shared_axis_transition.dart#L110)), a ten z Androida zauważył, że aplikacja ignoruje tryb ciemny. 19 minut, 0,47 USD zużycia modelu.

Uruchomiłeś to na swojej aplikacji? [Podziel się tym, co znalazło](https://github.com/pierridotite/mobile-agent-testers/issues/new?title=Finding:%20), a trafi do [przebiegów](../../../docs/runs/). Jeśli utrzymujesz jedną z tych aplikacji i uważasz, że znalezisko jest błędne, otwórz issue, a zostanie poprawione i uruchomione ponownie.

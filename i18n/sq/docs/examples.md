# Shembuj praktikë

[English](../../../docs/examples.md) · [简体中文](../../zh-CN/docs/examples.md) · [日本語](../../ja/docs/examples.md) · [Español](../../es/docs/examples.md) · [Português](../../pt-BR/docs/examples.md) · [Tiếng Việt](../../vi/docs/examples.md) · [Türkçe](../../tr/docs/examples.md) · [Deutsch](../../de/docs/examples.md) · [हिन्दी](../../hi/docs/examples.md) · [한국어](../../ko/docs/examples.md) · [العربية](../../ar/docs/examples.md) · [Русский](../../ru/docs/examples.md) · [Bahasa Indonesia](../../id/docs/examples.md) · [Italiano](../../it/docs/examples.md) · [Svenska](../../sv/docs/examples.md) · [Polski](../../pl/docs/examples.md) · Shqip

Këto teste janë ekzekutuar në aplikacione reale me kod të hapur, pa futur qëllimisht asnjë gabim. Të gjitha shifrat vijnë nga [rezultatet e ekzekutimeve](../../../docs/runs/), ku raportet renditen sipas pajisjes.

## Përtej aksesueshmërisë

Pamjet e ekranit ku teksti është zmadhuar bien më shumë në sy, por ato përfaqësojnë vetëm një pjesë të vogël të problemeve që raportojnë agjentët. Çdo profil përdoruesi ka një synim, si për shembull «të përfundoj një detyrë pa përdorur anglishten», «të plotësoj çdo fushë teksti me shkronja turke, emoji dhe tekst shumë të gjatë» ose «të dal nga aplikacioni në mes të punës dhe pastaj të kthehem». Agjenti përpiqet ta arrijë synimin si një përdorues i ri dhe raporton çdo pengesë që has.

- **Procese që ndërpriten dhe dështime pa njoftim.** Lista e pajisjeve vazhdon të ngarkohet pa treguar se nuk u gjet asnjë pajisje (në 12 nga 20 telefonat). Kur dërgimi dështon, shfaqet vetëm «Error». Nëse një adresë nuk përgjigjet, dritarja e dialogut mbetet në pritje pa afat. Mjafton një prekje e pavullnetshme dhe teksti që keni shkruar në dritaren e mesazhit humbet.
- **Konfigurimi fillestar dhe lejet.** AnkiDroid e bllokon konfigurimin derisa t’i jepni qasje në të gjithë skedarët nga cilësimet e sistemit, pa shpjeguar arsyen (8 nga 10 agjentët).
- **Përkthimet.** «Get started» mbetet në anglisht në telefonat me gjuhën e caktuar në portugalisht, spanjisht dhe japonisht. Skeda # quhet «Jogo da velha» (loja X-O) në portugalisht. Në arabisht madhësitë shkruhen «B 14». Datat shfaqen në formatin ISO në vend të formatit të telefonit. Politika e privatësisë është vetëm në anglisht.
- **Tekstet e ndërfaqes.** Agjentët gjetën një gabim shtypi në shembullin zyrtar të Flutter, një mesazh me tekst të numëruar si «Files: 1» dhe shënimin «#16 #15» pa shpjegim në ekranin kryesor.
- **Pajisjet.** Disa tableta e shfaqin ndërfaqen e telefonit në një kolonë të ngushtë. Tastiera mbulon butonat Cancel dhe Confirm. Shiriti i navigimit të Android mbulon elementet e fundit të një liste. Një aplikacion e shpërfill modalitetin e errët.
- **Të dhënat.** Në aplikacionin demonstrues, asnjë e dhënë nuk ruhet pas rihapjes së aplikacionit.

Në LocalSend, 34 nga 46 gabimet nuk kishin lidhje me madhësinë e tekstit apo me aksesueshmërinë. Në fund të çdo raporti, agjenti jep mendimin e vet nga këndvështrimi i profilit të përdoruesit dhe një vlerësim deri në 10 pikë. A do ta mbante ky përdorues aplikacionin? Kështu, çdo ekzekutim tregon edhe ku hasin vështirësi përdoruesit e rinj, krahas gabimeve teknike.

## LocalSend me 20 agjentë, 20 pajisje dhe 14 gjuhë

<p align="center"><img src="../../../assets/real-findings-localsend-20.png" alt="Katër pamje ekrani nga LocalSend me shiritat që Flutter shfaq kur përmbajtja del jashtë kufijve. Çdo problem ka një kornizë të kuqe. Në Pixel 7 me tekstin në 200%, të gjashtë butonat Send dalin jashtë kufijve. Në iPhone SE në suedisht me tekstin në madhësinë maksimale, dritarja e mesazhit del 149 pikselë jashtë kufijve dhe fsheh fushën e tekstit dhe butonin Confirm. Në iPad Air në gjermanisht, butoni Add del 114 pikselë jashtë kartës. Në iPhone SE në frëngjisht me madhësinë e parazgjedhur të tekstit, një rresht del 28 pikselë jashtë kufijve." width="100%"></p>

[LocalSend](https://github.com/localsend/localsend) është një aplikacion i zhvilluar me Flutter që ka 100 mijë yje në GitHub. Agjentët gjetën këto probleme.

- Në iPhone SE në suedisht, me madhësinë më të madhe të tekstit që lejon iOS, dritarja e mesazhit del 149 px jashtë kufijve. Fusha e tekstit dhe butoni Confirm mbeten jashtë ekranit, ndaj nuk mund të dërgoni fare mesazhe me tekst.
- Në Pixel 7 me madhësinë e shkronjave në 200% në Android, të gjashtë butonat Send dalin jashtë kufijve dhe teksti i tyre pritet përgjysmë. E njëjta gjë ndodh në një iPhone 16 Plus në italisht me nivelin e parë të zmadhimit te cilësimet e aksesueshmërisë.
- Në iPad Air në gjermanisht me tekst të zmadhuar, «Hinzufügen» del 114 px jashtë kartës dhe fjalët te vlerat në Settings ndahen në mes.
- Në iPhone SE në frëngjisht me madhësinë e parazgjedhur të tekstit, «Recevoir via un lien» del 28 px jashtë kufijve dhe fsheh një kuti përzgjedhjeje.
- Në Pixel Tablet në spanjisht, tastiera mbulon butonat Cancel dhe Confirm në dritaren ku shkruhet adresa.
- Kur dërgimi manual dështon, shfaqet vetëm «Error», «Erreur», «Fehler», «エラー», «Hata» ose «Erro», pa shpjeguar arsyen. Në iOS, kur një adresë nuk përgjigjet, dritarja mbetet në pritje pa treguar ecurinë e veprimit (tre agjentë).

Gjithsej u hartuan 103 raporte (1 për një gabim bllokues dhe 15 për gabime të rënda). Pas grupimit me dorë, u identifikuan 46 gabime të veçanta. Shumica u shfaqën vetëm në një telefon.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="../../../assets/bugs-per-phone-dark.svg">
  <img src="../../../assets/bugs-per-phone-light.svg" alt="Nga 46 gabimet e LocalSend, 29 u shfaqën vetëm në një telefon, përfshirë të vetmin gabim bllokues. 6 gabime u shfaqën në 2 telefona dhe 6 të tjera në 3 telefona. Pesë gabimet e mbetura u shfaqën përkatësisht në 4, 5, 6, 10 dhe 12 telefona. Butonat Send dilnin jashtë kufijve kur zmadhohej teksti, butonat me ikona nuk kishin etiketa për aksesueshmërinë, dërgimi i dështuar shfaqte vetëm Error, vlerat e cilësimeve priteshin në mes të fjalës dhe lista e pajisjeve vazhdonte të ngarkohej pa fund. Asnjë gabim nuk u shfaq në më shumë se 12 nga 20 telefonat." width="100%">
</picture>

Nga fillimi deri te raporti i fundit kaluan 69 minuta (plani Free ekzekuton njëkohësisht 5 detyra në macOS). Përdorimi i modelit për të 20 pajisjet kushtoi 4,62 USD. Raportet për secilën pajisje gjenden te [docs/runs/localsend-20.md](../../../docs/runs/localsend-20.md). Për ta përsëritur testin, ekzekutoni komandën e mëposhtme.

```bash
gh workflow run agent-testers.yml -f source_repo=localsend/localsend -f app_dir=app \
  -f app_id=org.localsend.localsend_app -f android_personas=all -f ios_personas=all -f record_video=true
```

## AnkiDroid me 10 agjentë, drejtpërdrejt nga APK-ja e publikuar

<p align="center"><img src="../../../assets/real-findings-ankidroid.png" alt="Katër pamje ekrani nga AnkiDroid me një kornizë të kuqe rreth secilit problem. Në Pixel 7 me tekstin në 200%, butonat Again, Hard, Good dhe Easy priten përgjysmë (detaji shfaqet i zmadhuar). Në faqen Statistics të të njëjtit telefon, rreshtat dalin përtej skajit të djathtë. Në ekranet e mirëseardhjes në portugalisht dhe japonisht, butoni Get started është ende në anglisht." width="100%"></p>

[AnkiDroid](https://github.com/ankidroid/Anki-Android) është një aplikacion i zhvilluar në Kotlin që ka 12 mijë yje në GitHub. Në këtë ekzekutim, 10 agjentë në 10 emulatorë Android përdorën drejtpërdrejt APK-në e publikuar në GitHub, pa e përpiluar aplikacionin nga kodi burimor.

- Në Pixel 7 me madhësinë e shkronjave në 200% në Android, butonat Again / Hard / Good / Easy priten përgjysmë dhe teksti i faqes Statistics del përtej skajit të djathtë të ekranit. Një agjent i dytë vuri re se butonat priteshin ende në versionin 2.26 alpha, në të dy rreshtat kur aktivizohej opsioni «Show large answer buttons».
- Në pajisjet me gjuhën e caktuar në portugalisht, spanjisht dhe japonisht, në ekranin e mirëseardhjes shfaqet «Get started» në anglisht, ndërsa pjesa tjetër e ekranit është e përkthyer. Tre agjentë e raportuan këtë problem në mënyrë të pavarur.

Nga grupimi i 83 raporteve dolën 43 probleme të veçanta. Dy prej tyre vinin nga versioni i vjetruar i komponentit WebView të sistemit në imazhet e emulatorëve Android 10 dhe 11. Nga fillimi deri te raporti i fundit kaluan më pak se 10 minuta. Përdorimi i modelit për të 10 pajisjet kushtoi 4,69 USD. Të gjitha raportet gjenden te [docs/runs/ankidroid-10.md](../../../docs/runs/ankidroid-10.md). Për ta përsëritur testin, ekzekutoni komandën e mëposhtme.

```bash
gh workflow run agent-testers.yml -f app_dir=. -f app_id=com.ichi2.anki -f brief=briefs/ankidroid.md \
  -f android_build="curl -fsSL -o anki.apk https://github.com/ankidroid/Anki-Android/releases/download/v2.25.3/AnkiDroid-2.25.3-full-universal.apk" \
  -f apk_path=anki.apk -f android_personas=all -f ios_personas=none -f block_hosts="ankiweb.net www.google-analytics.com"
```

## Shembulli zyrtar i animacioneve në Flutter

<p align="center"><img src="../../../assets/real-finding-flutter.png" alt="Dy telefona shfaqin të njëjtën faqe të aplikacionit shembull për animacionet në Flutter. Në Pixel 7 dhe në iPhone SE në frëngjisht, titulli Streamling your courses është rrethuar. Të dy agjentët e raportuan këtë gabim shtypi në mënyrë të pavarur." width="100%"></p>

Në [aplikacionin shembull nga flutter/packages](https://github.com/flutter/packages/tree/main/packages/animations/example), një agjent në Pixel 7 dhe një tjetër në iPhone SE në frëngjisht raportuan në mënyrë të pavarur të njëjtin gabim shtypi, «Streamling your courses» ([rreshti 110](https://github.com/flutter/packages/blob/main/packages/animations/example/lib/shared_axis_transition.dart#L110)). Agjenti në Android vuri re gjithashtu se aplikacioni e shpërfillte modalitetin e errët. Ekzekutimi zgjati 19 minuta dhe përdorimi i modelit kushtoi 0,47 USD.

I keni ekzekutuar testet në aplikacionin tuaj? [Ndani gjetjet](https://github.com/pierridotite/mobile-agent-testers/issues/new?title=Finding:%20) që të përfshihen te [rezultatet e ekzekutimeve](../../../docs/runs/). Nëse mirëmbani njërin nga këto aplikacione dhe mendoni se një gjetje është e pasaktë, hapni një çështje në GitHub që ta korrigjojmë dhe ta përsërisim testin.

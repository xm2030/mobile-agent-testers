# Tillämpade exempel

[English](../../../docs/examples.md) · [简体中文](../../zh-CN/docs/examples.md) · [日本語](../../ja/docs/examples.md) · [Español](../../es/docs/examples.md) · [Português](../../pt-BR/docs/examples.md) · [Tiếng Việt](../../vi/docs/examples.md) · [Türkçe](../../tr/docs/examples.md) · [Deutsch](../../de/docs/examples.md) · [हिन्दी](../../hi/docs/examples.md) · [한국어](../../ko/docs/examples.md) · [العربية](../../ar/docs/examples.md) · [Русский](../../ru/docs/examples.md) · [Bahasa Indonesia](../../id/docs/examples.md) · [Italiano](../../it/docs/examples.md) · Svenska · [Polski](../../pl/docs/examples.md) · [Shqip](../../sq/docs/examples.md)

Riktiga körningar på appar med öppen källkod, utan något planterat. Varje siffra kommer från [körningarna](../../../docs/runs/), där varje rapport listas enhet för enhet.

## Inte bara tillgänglighet

Stor text ger de mest slående skärmbilderna, men det är bara en liten del av det agenterna rapporterar. Varje person har ett mål ("slutför en uppgift utan engelska", "fyll varje textfält med turkiska tecken, emoji och mycket lång text", "lämna appen mitt i, kom sedan tillbaka") och försöker nå det som en ny användare, så agenterna rapporterar allt som står i vägen:

- **Brutna flöden och tysta fel**: en enhetslista som laddar för alltid och aldrig säger att inget hittades (12 av 20 telefoner), en misslyckad sändning som bara säger "Error", en dialog som väntar för alltid när en adress inte svarar, en textdialog som kastar bort det du skrev efter en felaktig tryckning.
- **Onboarding och behörigheter**: AnkiDroid blockerar inställningen tills du ger åtkomst till alla filer på en systemsida, utan förklaring (8 av dess 10 agenter).
- **Översättningar**: "Get started" kvar på engelska på portugisiska, spanska och japanska telefoner, fliken # märkt "Jogo da velha" (kryss och ring) på portugisiska, storlekar skrivna "B 14" på arabiska, ISO-datum i stället för telefonens format, en integritetspolicy bara på engelska.
- **Texter**: ett stavfel i Flutters officiella exempel, ett textmeddelande räknat som "Files: 1", "#16 #15" på startskärmen utan förklaring.
- **Enheter**: surfplattor som visar telefonlayouten i en smal kolumn, tangentbordet över Cancel och Confirm, Android-navigationsfältet över de sista raderna i en lista, en app som ignorerar mörkt läge.
- **Data**: ingenting sparat efter omstart (i demoappen).

På LocalSend hade 34 av de 46 buggarna inget med textstorlek eller tillgänglighet att göra. Varje rapport slutar också med personens åsikt och en poäng av 10 (skulle de behålla appen?), så en körning visar var nya användare tappas bort, inte bara vad som är trasigt.

## LocalSend: 20 agenter, 20 enheter, 14 språk

<p align="center"><img src="../../../assets/real-findings-localsend-20.png" alt="Fyra LocalSend-skärmar med Flutters overflow-ränder, var och en inramad i rött: en Pixel 7 vid 200% text där alla sex Send-knappar går utanför, en iPhone SE på svenska vid största textstorlek där meddelandedialogen går utanför med 149 pixlar och döljer textfältet och Confirm, en iPad Air på tyska där Add-knappen går utanför sin kort med 114 pixlar, och en iPhone SE på franska vid standardtextstorlek där en rad går utanför med 28 pixlar" width="100%"></p>

[LocalSend](https://github.com/localsend/localsend) är en Flutter-app med 100 tusen stjärnor. Vad agenterna hittade:

- iPhone SE på svenska vid iOS största textstorlek: meddelandedialogen går utanför med 149 px, så textfältet och Confirm hamnar utanför skärmen och du kan inte skicka text alls.
- Pixel 7 vid Androids 200% typsnitt: alla sex Send-knappar går utanför och skär av sina etiketter på mitten. Samma sak på en iPhone 16 Plus på italienska vid första tillgänglighetsstorleken.
- iPad Air på tyska med stor text: "Hinzufügen" går 114 px utanför sitt kort, och inställningsvärden delas mitt i ord.
- iPhone SE på franska vid standardtextstorlek: "Recevoir via un lien" går utanför med 28 px och döljer en kryssruta.
- Pixel Tablet på spanska: tangentbordet täcker adressdialogens Cancel och Confirm.
- En misslyckad manuell sändning säger bara "Error", "Erreur", "Fehler", "エラー", "Hata" eller "Erro", utan orsak. På iOS lämnar en adress som inte svarar dialogen väntande utan att någon förlopp visas (tre agenter).

103 rapporter totalt (1 blockerande, 15 stora). Grupperade för hand är de 46 olika buggar, och de flesta sågs av bara en telefon:

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="../../../assets/bugs-per-phone-dark.svg">
  <img src="../../../assets/bugs-per-phone-light.svg" alt="29 av LocalSends 46 buggar sågs av bara en telefon, den enda blockerande inräknad. 6 buggar sågs av 2 telefoner, 6 av 3, och en var av 4, 5, 6, 10 och 12 telefoner: sändknapparna som går utanför vid stor text, ikonknappar utan tillgänglighetsetikett, en misslyckad sändning som bara säger Error, inställningsvärden avskurna mitt i ord, och en enhetslista som laddar för alltid. Ingen bugg sågs av mer än 12 av de 20." width="100%">
</picture>

69 minuter från start till sista rapporten (Free-planen kör 5 macOS-jobb åt gången), $4,62 i modellanvändning för de 20. Varje rapport, enhet för enhet: [docs/runs/localsend-20.md](../../../docs/runs/localsend-20.md). Kör den själv:

```bash
gh workflow run agent-testers.yml -f source_repo=localsend/localsend -f app_dir=app \
  -f app_id=org.localsend.localsend_app -f android_personas=all -f ios_personas=all -f record_video=true
```

## AnkiDroid: 10 agenter, direkt från release-APK:n

<p align="center"><img src="../../../assets/real-findings-ankidroid.png" alt="Fyra AnkiDroid-skärmar, varje problem inramat i rött: en Pixel 7 vid 200% text där knapparna Again, Hard, Good och Easy skärs av på mitten (visad förstorad), samma telefons Statistics-sida där raderna går utanför högerkanten, och välkomstskärmen på portugisiska och japanska där knappen Get started fortfarande är på engelska" width="100%"></p>

[AnkiDroid](https://github.com/ankidroid/Anki-Android) är en Kotlin-app med 12 tusen stjärnor. 10 agenter på 10 Android-emulatorer, direkt från APK:n i deras GitHub-release, utan byggning:

- Pixel 7 vid Androids 200% typsnitt: knapparna Again / Hard / Good / Easy skärs av på mitten, och Statistics-texten går utanför högerkanten. En andra agent hittade knapparna fortfarande avskurna på deras 2.26 alpha, i båda raderna när "Show large answer buttons" är på.
- Välkomstskärmen säger "Get started" på engelska på enheter inställda på portugisiska, spanska och japanska, medan resten av skärmen är översatt (tre agenter, var och en för sig).

83 rapporter, som grupperar sig i 43 olika problem (två av dem kommer från den föråldrade system-WebView:n i Android 10- och 11-emulatoravbildningarna, inte från appen). Under 10 minuter från start till sista rapporten, $4,69 i modellanvändning för de 10. Varje rapport: [docs/runs/ankidroid-10.md](../../../docs/runs/ankidroid-10.md). Kör den själv:

```bash
gh workflow run agent-testers.yml -f app_dir=. -f app_id=com.ichi2.anki -f brief=briefs/ankidroid.md \
  -f android_build="curl -fsSL -o anki.apk https://github.com/ankidroid/Anki-Android/releases/download/v2.25.3/AnkiDroid-2.25.3-full-universal.apk" \
  -f apk_path=anki.apk -f android_personas=all -f ios_personas=none -f block_hosts="ankiweb.net www.google-analytics.com"
```

## Flutters officiella animeringsexempel

<p align="center"><img src="../../../assets/real-finding-flutter.png" alt="Två telefoner på samma skärm i Flutters animeringsexempelapp, en Pixel 7 och en iPhone SE på franska, med titeln Streamling your courses inringad: båda agenterna rapporterade detta stavfel var och en för sig" width="100%"></p>

I [exempelappen i flutter/packages](https://github.com/flutter/packages/tree/main/packages/animations/example) rapporterade en agent på en Pixel 7 och en annan på en iPhone SE på franska var och en samma stavfel, "Streamling your courses" ([rad 110](https://github.com/flutter/packages/blob/main/packages/animations/example/lib/shared_axis_transition.dart#L110)), och Android-agenten märkte att appen ignorerar mörkt läge. 19 minuter, $0,47 i modellanvändning.

Körde du den på din app? [Dela vad den hittade](https://github.com/pierridotite/mobile-agent-testers/issues/new?title=Finding:%20) så hamnar det i [körningarna](../../../docs/runs/). Om du underhåller en av dessa appar och tycker att ett fynd är fel, öppna ett issue så rättas det och körs igen.

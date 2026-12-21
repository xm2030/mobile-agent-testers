# FAQ

[English](../../../docs/faq.md) · [简体中文](../../zh-CN/docs/faq.md) · [日本語](../../ja/docs/faq.md) · [Español](../../es/docs/faq.md) · [Português](../../pt-BR/docs/faq.md) · [Tiếng Việt](../../vi/docs/faq.md) · [Türkçe](../../tr/docs/faq.md) · [Deutsch](../../de/docs/faq.md) · [हिन्दी](../../hi/docs/faq.md) · [한국어](../../ko/docs/faq.md) · [العربية](../../ar/docs/faq.md) · [Русский](../../ru/docs/faq.md) · [Bahasa Indonesia](../../id/docs/faq.md) · [Italiano](../../it/docs/faq.md) · Svenska · [Polski](../../pl/docs/faq.md) · [Shqip](../../sq/docs/faq.md)

## Hittar 20 agenter bara samma bugg 20 gånger?

Nej. På LocalSend var de 103 rapporterna 46 olika buggar, och 29 av dem hittades av bara en agent, den blockerande inräknad ([diagram](examples.md#localsend-20-agenter-20-enheter-14-språk)). Buggar från höger till vänster kom bara från de två arabiska personerna, och surfplattebuggar bara från de fyra surfplattorna. Dubbletterna var lägen som gäller hela appen och som alla stöter på, som den tomma enhetslistan.

## Vad kostar det?

GitHubs runners är gratis för publika repon, macOS inkluderat. Modellanvändningen var $0,15 till $0,55 per agent i [de här körningarna](../../../docs/runs/), alltså cirka $5 för 20 telefoner. Med en Claude-prenumeration räknas körningarna mot din plans användning i stället för mot en faktura. För att spendera mindre, kör `model=haiku` eller en annan leverantörs modell: [docs/cheaper-models.md](../../../docs/cheaper-models.md).

## Hur lång tid tar en körning?

Varje agent utforskar i 1 till 18 minuter. AnkiDroids 10 Android-agenter tog under 10 minuter från start till sista rapporten. LocalSends 20 enheter tog 69 minuter, byggningar inräknade, eftersom Free-planen kör 5 macOS-jobb åt gången.

## Behöver jag en Mac?

Nej. Allt körs på GitHubs runners: Linux för Android, macOS för iOS. Du behöver `gh`-CLI:n och en Claude-prenumeration eller en API-nyckel, och `./setup.sh` (`.\setup.ps1` på Windows) gör resten.

## Ger två körningar samma resultat?

Nej. Varje agent utforskar, så två körningar tar aldrig samma väg: förvänta dig samma typer av buggar, inte samma lista. Behåll skriptade tester (Maestro, Appium) för regressioner, se [jämförelsen](../../../docs/compare.md).

## Är mina rapporter offentliga?

Nej. Loggarna för ett publikt repo är offentliga, så rapporter, skärmbilder och videor krypteras med din nyckel innan de lämnar runnern, och bara du kan dekryptera dem. Analytics-värdar blockeras inuti telefonerna. Använd testkonton, aldrig riktiga. Mer i [PRIVACY.md](../../../PRIVACY.md).

## Kan jag testa en app med stängd källkod?

Ja. Kör workflowet från ett privat repo, med en läsbar `SOURCE_REPO_TOKEN` för din apps repo, eller peka `android_build` och `ios_build` mot en redan byggd APK eller .app. Privata repon använder dina Actions-minuter, och macOS-minuter räknas tio gånger.

## Kan jag skapa egna personer?

Ja. En person är några rader i [personas.json](../../../personas.json): enhet, OS-version, språk, textstorlek, mörkt läge, plats, vem de är och vad de försöker göra. Valfria inställningar i `device`: `"increase_contrast": true` (Increase Contrast på iOS, högkontrasttext på Android), `"reduce_motion": true` (iOS och webb: Android-emulatorer kör redan med animeringar avstängda), `"color_filter"` (`"protanopia"`, `"deuteranopia"` eller `"tritanopia"`, tillämpat på skärmbilder på Android, iOS och webb) och `"network"` (`"slow"` eller `"flaky"`, bara Android-emulator).

## Vad gör den fel?

Ibland läser den av en skärm fel: 3 av LocalSends 20 agenter flaggade Simulatorns engelska tangentbord som en del av appen. Några minuter per agent täcker huvudvägarna, inte varje hörn av en stor app. Varje fynd kommer med numrerade skärmbilder, så kontrollera dem innan du rapporterar något.

## Gränser

- GitHubs runners är gratis för publika repon: cirka 20 jobb åt gången, 5 på macOS.
- På planer med en användningsgräns på 5 timmar kan 20 agenter förbruka den på ~15 min: kör i omgångar på 6-10.
- Hostade runners är avsedda för repots eget projekt. För en app med stängd källkod, kör workflowet i ditt privata repo eller på din egen Mac.

## Hur det fungerar

<p align="center"><img src="../../../assets/how-it-works.svg" alt="Hur det fungerar: ett workflow bygger appen, sedan en emulator eller simulator med en agent per person, krypterade rapporter, sammanfattning på din maskin" width="100%"></p>

- **Personerna** ställer in enheten: modell, OS, typsnittsstorlek, mörkt läge, språk, plats.
- **Tre verktyg per agent**: se skärmen (med tryckkoordinater), gester, skrivning.
- **Tillgänglighetskontroll** på varje skärm: kontroller utan namn och tryckmål under 48 dp (Android) eller 44 pt (iOS), som agenten bekräftar på skärmbilden.
- **Krypterade resultat**: loggarna för publika repon är offentliga, så allt krypteras med din nyckel.
- **Analytics blockerade** inuti telefonerna, så tester aldrig rör din riktiga statistik.
- **En sammanfattning** på din maskin. Med `SUMMARY_GROUPING=1` grupperar Claude rapporterna som beskriver samma bugg (ett anrop via din Claude-inloggning), så du ser hur många personer som stötte på var och en och vilka personer som hittade vilken typ av problem. Med `SUMMARY_WEBHOOK_URL` satt går en kortversion också till din Slack- eller Discord-webhook, bara från din maskin.
- **Utkast till issues** på din maskin: `python3 scripts/draft_issues.py runs/<id>` visar en förhandsvisning av ett GitHub-issue per fynd från `SUMMARY.md`, och `--create --repo OWNER/REPO` öppnar dem du bekräftar med `gh`.
- **Tester** vid varje push, offline och utan telefon: tillgänglighetskontroll, personmatris, sammanfattning, krypterade resultat ([tests/](../../../tests/)).

## Varför inte Maestro, Appium eller agent-device?

De kör testerna du skriver. De här agenterna letar efter det ingen tänkt på att testa.

| | mobile-agent-testers | Maestro, Appium, Detox, e2e |
|---|---|---|
| Du skriver | Inget: välj personerna från listan | Flöden eller testkod |
| Den fångar | Brutna flöden, tysta fel, saknade översättningar, layout vid stor text, mörkt läge, förvirrande texter | Det varje test kontrollerar |
| Samma resultat varje körning | Nej: varje körning utforskar, så kontrollera skärmbilderna | Ja |

[agent-device](https://github.com/callstackincubator/agent-device) ger en kodningsagent händer på en simulator. Här körs en hel session: den bygger appen, ger varje person sin egen enhet och samlar in krypterade rapporter. Använd agenter före en release, och skriptade flöden för regressioner.

Full jämförelse, med Firebase Test Lab Robo, mobile-mcp, phonedriver och mänskliga betatestare: [docs/compare.md](../../../docs/compare.md).

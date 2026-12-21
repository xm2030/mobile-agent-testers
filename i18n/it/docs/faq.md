# FAQ

[English](../../../docs/faq.md) · [简体中文](../../zh-CN/docs/faq.md) · [日本語](../../ja/docs/faq.md) · [Español](../../es/docs/faq.md) · [Português](../../pt-BR/docs/faq.md) · [Tiếng Việt](../../vi/docs/faq.md) · [Türkçe](../../tr/docs/faq.md) · [Deutsch](../../de/docs/faq.md) · [हिन्दी](../../hi/docs/faq.md) · [한국어](../../ko/docs/faq.md) · [العربية](../../ar/docs/faq.md) · [Русский](../../ru/docs/faq.md) · [Bahasa Indonesia](../../id/docs/faq.md) · Italiano · [Svenska](../../sv/docs/faq.md) · [Polski](../../pl/docs/faq.md) · [Shqip](../../sq/docs/faq.md)

## 20 agenti trovano solo lo stesso bug 20 volte?

No. Su LocalSend, i 103 report erano 46 bug distinti, e 29 di essi sono stati trovati da un solo agente, bloccante incluso ([grafico](examples.md#localsend-20-agenti-20-dispositivi-14-lingue)). I bug da destra a sinistra provenivano solo dalle due persona arabe, e i bug dei tablet solo dai quattro tablet. I duplicati erano stati app-wide che tutti incontrano, come l'elenco vuoto dei dispositivi.

## Quanto costa?

I runner di GitHub sono gratuiti per i repo pubblici, macOS incluso. L'uso del modello è stato tra 0,15 e 0,55 $ per agente in [queste run](../../../docs/runs/), quindi circa 5 $ per 20 telefoni. Con un abbonamento Claude, le run contano sull'utilizzo del tuo piano invece che su una fattura. Per spendere meno, esegui `model=haiku` o il modello di un altro provider: [docs/cheaper-models.md](../../../docs/cheaper-models.md).

## Quanto dura una run?

Ogni agente esplora da 1 a 18 minuti. I 10 agenti Android di AnkiDroid hanno impiegato meno di 10 minuti dall'inizio all'ultimo report. I 20 dispositivi di LocalSend hanno impiegato 69 minuti, build incluse, perché il piano Free esegue 5 job macOS alla volta.

## Mi serve un Mac?

No. Tutto gira sui runner di GitHub: Linux per Android, macOS per iOS. Ti servono la CLI `gh` e un abbonamento Claude o una API key, e `./setup.sh` (`.\setup.ps1` su Windows) fa il resto.

## Due run danno lo stesso risultato?

No. Ogni agente esplora, quindi due run non seguono mai lo stesso percorso: aspettati gli stessi tipi di bug, non la stessa lista. Tieni i test scriptati (Maestro, Appium) per le regressioni, vedi [il confronto](../../../docs/compare.md).

## I miei report sono pubblici?

No. I log di un repo pubblico sono pubblici, quindi report, screenshot e video sono cifrati con la tua key prima di lasciare il runner, e solo tu puoi decifrarli. Gli host di analytics sono bloccati dentro i telefoni. Usa account di prova, mai quelli reali. Altro in [PRIVACY.md](../../../PRIVACY.md).

## Posso testare un'app closed source?

Sì. Esegui il workflow da un repo privato, con un secret `SOURCE_REPO_TOKEN` di sola lettura per il repo della tua app, oppure punta `android_build` e `ios_build` a un APK o .app già costruiti. I repo privati usano i tuoi minuti Actions, e i minuti macOS contano dieci volte.

## Posso creare le mie persona?

Sì. Una persona sono poche righe in [personas.json](../../../personas.json): dispositivo, versione del sistema operativo, lingua, dimensione del testo, modalità scura, posizione, chi sono e cosa cercano di fare. Impostazioni opzionali in `device`: `"increase_contrast": true` (Increase Contrast su iOS, testo ad alto contrasto su Android), `"reduce_motion": true` (iOS e web: gli emulatori Android già girano con le animazioni disattivate), `"color_filter"` (`"protanopia"`, `"deuteranopia"` o `"tritanopia"`, applicato agli screenshot su Android, iOS e web) e `"network"` (`"slow"` o `"flaky"`, solo emulatore Android).

## Cosa sbaglia?

A volte legge male una schermata: 3 dei 20 agenti di LocalSend hanno segnalato la tastiera inglese del Simulator come parte dell'app. Pochi minuti per agente coprono i percorsi principali, non ogni angolo di un'app grande. Ogni scoperta arriva con screenshot numerati, quindi controllali prima di segnalare qualcosa.

## Limiti

- I runner di GitHub sono gratuiti per i repo pubblici: circa 20 job alla volta, 5 su macOS.
- Sui piani con un limite di utilizzo di 5 ore, 20 agenti possono esaurirlo in ~15 min: esegui in batch da 6-10.
- I runner ospitati sono pensati per il progetto del repo stesso. Per un'app closed source, esegui il workflow nel tuo repo privato o sul tuo Mac.

## Come funziona

<p align="center"><img src="../../../assets/how-it-works.svg" alt="Come funziona: un workflow costruisce l'app, poi un emulatore o simulatore con un agente per persona, report cifrati, riepilogo sul tuo computer" width="100%"></p>

- **Le persona** impostano il dispositivo: modello, sistema operativo, dimensione del font, modalità scura, lingua, posizione.
- **Tre strumenti per agente**: vedere la schermata (con coordinate di tocco), gesti, digitazione.
- **Controllo di accessibilità** su ogni schermata: controlli senza nome e touch target sotto 48 dp (Android) o 44 pt (iOS), che l'agente conferma sullo screenshot.
- **Risultati cifrati**: i log dei repo pubblici sono pubblici, quindi tutto è cifrato con la tua key.
- **Analytics bloccati** dentro i telefoni, così i test non toccano mai le tue statistiche reali.
- **Un riepilogo** sul tuo computer. Con `SUMMARY_GROUPING=1`, Claude raggruppa i report che descrivono lo stesso bug (una chiamata tramite il tuo login Claude), così vedi quante persona hanno incontrato ciascuno e quali persona hanno trovato quale tipo di problema. Con `SUMMARY_WEBHOOK_URL` impostato, una versione breve va anche al tuo webhook Slack o Discord, solo dal tuo computer.
- **Bozze di issue** sul tuo computer: `python3 scripts/draft_issues.py runs/<id>` mostra un'anteprima di un issue GitHub per ogni scoperta da `SUMMARY.md`, e `--create --repo OWNER/REPO` apre quelli che confermi con `gh`.
- **Test** a ogni push, offline e senza telefono: controllo di accessibilità, matrice delle persona, riepilogo, risultati cifrati ([tests/](../../../tests/)).

## Perché non Maestro, Appium o agent-device?

Eseguono i test che scrivi tu. Questi agenti cercano ciò a cui nessuno aveva pensato di testare.

| | mobile-agent-testers | Maestro, Appium, Detox, e2e |
|---|---|---|
| Tu scrivi | Niente: scegli le persona dalla lista | Flow o codice di test |
| Cattura | Flussi interrotti, errori silenziosi, traduzioni mancanti, layout con testo grande, modalità scura, testi confusi | Ciò che ogni test controlla |
| Stesso risultato a ogni run | No: ogni run esplora, quindi controlla gli screenshot | Sì |

[agent-device](https://github.com/callstackincubator/agent-device) dà a un agente di coding le mani su un simulatore. Qui gira un'intera sessione: costruisce l'app, dà a ogni persona il proprio dispositivo e raccoglie report cifrati. Usa gli agenti prima di una release, e i flow scriptati per le regressioni.

Confronto completo, con Firebase Test Lab Robo, mobile-mcp, phonedriver e beta tester umani: [docs/compare.md](../../../docs/compare.md).

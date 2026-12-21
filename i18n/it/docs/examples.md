# Esempi applicati

[English](../../../docs/examples.md) · [简体中文](../../zh-CN/docs/examples.md) · [日本語](../../ja/docs/examples.md) · [Español](../../es/docs/examples.md) · [Português](../../pt-BR/docs/examples.md) · [Tiếng Việt](../../vi/docs/examples.md) · [Türkçe](../../tr/docs/examples.md) · [Deutsch](../../de/docs/examples.md) · [हिन्दी](../../hi/docs/examples.md) · [한국어](../../ko/docs/examples.md) · [العربية](../../ar/docs/examples.md) · [Русский](../../ru/docs/examples.md) · [Bahasa Indonesia](../../id/docs/examples.md) · Italiano · [Svenska](../../sv/docs/examples.md) · [Polski](../../pl/docs/examples.md) · [Shqip](../../sq/docs/examples.md)

Run reali su app open source, senza nulla piantato. Ogni numero viene da [le run](../../../docs/runs/), dove ogni report è elencato dispositivo per dispositivo.

## Non solo accessibilità

Il testo grande produce gli screenshot più evidenti, ma è solo una piccola parte di ciò che segnalano gli agenti. Ogni persona ha un obiettivo ("finire un compito senza inglese", "riempire ogni campo di testo con caratteri turchi, emoji e testo molto lungo", "lasciare l'app a metà, poi tornare") e cerca di raggiungerlo come un nuovo utente, quindi gli agenti segnalano qualsiasi cosa si metta in mezzo:

- **Flussi interrotti ed errori silenziosi**: un elenco di dispositivi che si carica all'infinito e non dice mai che non è stato trovato nulla (12 dei 20 telefoni), un invio fallito che dice solo "Error", un dialogo che aspetta all'infinito quando un indirizzo non risponde, un dialogo di testo che butta via ciò che hai digitato dopo un tocco sbagliato.
- **Onboarding e permessi**: AnkiDroid blocca la configurazione finché non concedi l'accesso a tutti i file su una pagina di sistema, senza spiegazioni (8 dei suoi 10 agenti).
- **Traduzioni**: "Get started" rimasto in inglese su telefoni in portoghese, spagnolo e giapponese, la tab # etichettata "Jogo da velha" (tris) in portoghese, taglie scritte "B 14" in arabo, date in formato ISO invece del formato del telefono, un'informativa sulla privacy solo in inglese.
- **Testi**: un refuso nell'esempio ufficiale di Flutter, un messaggio di testo contato come "Files: 1", "#16 #15" nella schermata iniziale senza spiegazioni.
- **Dispositivi**: tablet che mostrano il layout del telefono in una colonna stretta, la tastiera sopra Cancel e Confirm, la barra di navigazione Android sopra gli ultimi elementi di una lista, un'app che ignora la modalità scura.
- **Dati**: nulla conservato dopo un riavvio (nell'app demo).

Su LocalSend, 34 dei 46 bug non avevano nulla a che fare con la dimensione del testo o l'accessibilità. Ogni report finisce anche con l'opinione della persona e un punteggio su 10 (terrebbe l'app?), quindi una run mostra dove si perdono i nuovi utenti, non solo cosa è rotto.

## LocalSend: 20 agenti, 20 dispositivi, 14 lingue

<p align="center"><img src="../../../assets/real-findings-localsend-20.png" alt="Quattro schermate di LocalSend con le strisce di overflow di Flutter, ciascuna riquadrata in rosso: un Pixel 7 al 200% del testo dove tutti e sei i pulsanti Send vanno in overflow, un iPhone SE in svedese alla dimensione del testo più grande dove il dialogo del messaggio va in overflow di 149 pixel e nasconde il campo di testo e Confirm, un iPad Air in tedesco dove il pulsante Add va in overflow della sua card di 114 pixel, e un iPhone SE in francese alla dimensione del testo predefinita dove una riga va in overflow di 28 pixel" width="100%"></p>

[LocalSend](https://github.com/localsend/localsend) è un'app Flutter da 100 mila stelle. Cosa hanno trovato gli agenti:

- iPhone SE in svedese alla dimensione del testo più grande di iOS: il dialogo del messaggio va in overflow di 149 px, quindi il campo di testo e Confirm sono fuori schermo e non puoi inviare testo per niente.
- Pixel 7 al 200% del font di Android: tutti e sei i pulsanti Send vanno in overflow e tagliano a metà le loro etichette. Lo stesso su un iPhone 16 Plus in italiano alla prima dimensione di accessibilità.
- iPad Air in tedesco con testo grande: "Hinzufügen" sfora la sua card di 114 px, e i valori di Settings si spezzano a metà parola.
- iPhone SE in francese alla dimensione del testo predefinita: "Recevoir via un lien" va in overflow di 28 px e nasconde una checkbox.
- Pixel Tablet in spagnolo: la tastiera copre Cancel e Confirm del dialogo dell'indirizzo.
- Un invio manuale fallito dice solo "Error", "Erreur", "Fehler", "エラー", "Hata" o "Erro", senza motivo. Su iOS, un indirizzo che non risponde lascia il dialogo in attesa senza alcun progresso mostrato (tre agenti).

103 report in totale (1 bloccante, 15 maggiori). Raggruppati a mano, sono 46 bug distinti, e la maggior parte di essi è stata vista da un solo telefono:

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="../../../assets/bugs-per-phone-dark.svg">
  <img src="../../../assets/bugs-per-phone-light.svg" alt="29 dei 46 bug di LocalSend sono stati visti da un solo telefono, bloccante incluso. 6 bug sono stati visti da 2 telefoni, 6 da 3, e uno ciascuno da 4, 5, 6, 10 e 12 telefoni: i pulsanti di invio in overflow con testo grande, pulsanti a icona senza etichetta di accessibilità, un invio fallito che dice solo Error, valori delle impostazioni tagliati a metà parola, e un elenco di dispositivi che si carica all'infinito. Nessun bug è stato visto da più di 12 dei 20 telefoni." width="100%">
</picture>

69 minuti dall'inizio all'ultimo report (il piano Free esegue 5 job macOS alla volta), 4,62 $ di uso del modello per i 20. Ogni report, dispositivo per dispositivo: [docs/runs/localsend-20.md](../../../docs/runs/localsend-20.md). Eseguilo tu stesso:

```bash
gh workflow run agent-testers.yml -f source_repo=localsend/localsend -f app_dir=app \
  -f app_id=org.localsend.localsend_app -f android_personas=all -f ios_personas=all -f record_video=true
```

## AnkiDroid: 10 agenti, direttamente dall'APK della release

<p align="center"><img src="../../../assets/real-findings-ankidroid.png" alt="Quattro schermate di AnkiDroid, ogni problema riquadrato in rosso: un Pixel 7 al 200% del testo dove i pulsanti Again, Hard, Good e Easy sono tagliati a metà (mostrato ingrandito), la pagina Statistiche dello stesso telefono dove le righe escono dal bordo destro, e la schermata di benvenuto in portoghese e in giapponese dove il pulsante Get started è ancora in inglese" width="100%"></p>

[AnkiDroid](https://github.com/ankidroid/Anki-Android) è un'app Kotlin da 12 mila stelle. 10 agenti su 10 emulatori Android, direttamente dall'APK della loro release GitHub, senza build:

- Pixel 7 al 200% del font di Android: i pulsanti Again / Hard / Good / Easy sono tagliati a metà, e il testo di Statistiche esce dal bordo destro. Un secondo agente ha trovato i pulsanti ancora tagliati sulla loro alpha 2.26, in entrambe le righe quando "Show large answer buttons" è attivo.
- La schermata di benvenuto dice "Get started" in inglese su dispositivi impostati in portoghese, spagnolo e giapponese, mentre il resto della schermata è tradotto (tre agenti, ciascuno per conto proprio).

83 report, che si raggruppano in 43 problemi distinti (due dei quali provengono dal WebView di sistema obsoleto delle immagini emulatore Android 10 e 11, non dall'app). Meno di 10 minuti dall'inizio all'ultimo report, 4,69 $ di uso del modello per i 10. Ogni report: [docs/runs/ankidroid-10.md](../../../docs/runs/ankidroid-10.md). Eseguilo tu stesso:

```bash
gh workflow run agent-testers.yml -f app_dir=. -f app_id=com.ichi2.anki -f brief=briefs/ankidroid.md \
  -f android_build="curl -fsSL -o anki.apk https://github.com/ankidroid/Anki-Android/releases/download/v2.25.3/AnkiDroid-2.25.3-full-universal.apk" \
  -f apk_path=anki.apk -f android_personas=all -f ios_personas=none -f block_hosts="ankiweb.net www.google-analytics.com"
```

## L'esempio ufficiale di animazioni di Flutter

<p align="center"><img src="../../../assets/real-finding-flutter.png" alt="Due telefoni sulla stessa schermata dell'app di esempio delle animazioni di Flutter, un Pixel 7 e un iPhone SE in francese, con il titolo Streamling your courses cerchiato: entrambi gli agenti hanno segnalato questo refuso per conto proprio" width="100%"></p>

Nell'[app di esempio di flutter/packages](https://github.com/flutter/packages/tree/main/packages/animations/example), un agente su un Pixel 7 e un altro su un iPhone SE in francese hanno segnalato ciascuno lo stesso refuso, "Streamling your courses" ([riga 110](https://github.com/flutter/packages/blob/main/packages/animations/example/lib/shared_axis_transition.dart#L110)), e quello Android ha notato che l'app ignora la modalità scura. 19 minuti, 0,47 $ di uso del modello.

L'hai eseguita sulla tua app? [Condividi cosa ha trovato](https://github.com/pierridotite/mobile-agent-testers/issues/new?title=Finding:%20) e finirà in [le run](../../../docs/runs/). Se mantieni una di queste app e pensi che una scoperta sia sbagliata, apri un issue e verrà corretta e rieseguita.

# Pyetje të shpeshta

[English](../../../docs/faq.md) · [简体中文](../../zh-CN/docs/faq.md) · [日本語](../../ja/docs/faq.md) · [Español](../../es/docs/faq.md) · [Português](../../pt-BR/docs/faq.md) · [Tiếng Việt](../../vi/docs/faq.md) · [Türkçe](../../tr/docs/faq.md) · [Deutsch](../../de/docs/faq.md) · [हिन्दी](../../hi/docs/faq.md) · [한국어](../../ko/docs/faq.md) · [العربية](../../ar/docs/faq.md) · [Русский](../../ru/docs/faq.md) · [Bahasa Indonesia](../../id/docs/faq.md) · [Italiano](../../it/docs/faq.md) · [Svenska](../../sv/docs/faq.md) · [Polski](../../pl/docs/faq.md) · Shqip

## A gjejnë 20 agjentë thjesht të njëjtin gabim 20 herë?

Jo. Në LocalSend, 103 raportet përshkruanin 46 gabime të ndryshme, dhe 29 prej tyre u gjetën vetëm nga një agjent, përfshirë gabimin bllokues ([grafiku](examples.md#localsend-me-20-agjentë-20-pajisje-dhe-14-gjuhë)). Gabimet që lidhen me shkrimin nga e djathta në të majtë u gjetën vetëm nga dy profilet e përdoruesve në arabisht, ndërsa gabimet në tabletë u gjetën nga katër tabletët. Raportet e përsëritura lidheshin me gjendje të aplikacionit që i hasin të gjithë, si lista e zbrazët e pajisjeve.

## Sa kushton?

Mjediset e ekzekutimit të GitHub-it janë falas për depot publike, përfshirë ato me macOS. Përdorimi i modelit kushtoi $0.15 deri në $0.55 për agjent në [këto ekzekutime](../../../docs/runs/), pra rreth $5 për 20 telefona. Me një abonim në Claude, ekzekutimet llogariten brenda kufirit të përdorimit të planit tuaj, pa u faturuar veçmas. Për të shpenzuar më pak, përdorni `model=haiku` ose modelin e një ofruesi tjetër. Udhëzimet gjenden në [docs/cheaper-models.md](../../../docs/cheaper-models.md).

## Sa zgjat një ekzekutim?

Çdo agjent eksploron për 1 deri në 18 minuta. 10 agjentëve Android të AnkiDroid-it iu deshën më pak se 10 minuta nga nisja deri te raporti i fundit. 20 pajisjeve të LocalSend-it iu deshën 69 minuta, përfshirë ndërtimin e aplikacionit, sepse plani Free ekzekuton 5 detyra me macOS njëkohësisht.

## A ju duhet një Mac?

Jo. Gjithçka ekzekutohet në mjediset e ekzekutimit të GitHub-it, me Linux për Android dhe macOS për iOS. Ju nevojiten ndërfaqja e komandave `gh` dhe një abonim në Claude ose një çelës API, ndërsa `./setup.sh` (`.\setup.ps1` në Windows) kryen pjesën tjetër.

## A japin dy ekzekutime të njëjtin rezultat?

Jo. Çdo agjent eksploron, prandaj dy ekzekutime nuk ndjekin kurrë të njëjtën rrugë. Pritni të njëjtat lloje gabimesh, por jo të njëjtën listë. Mbajini testet me skripte (Maestro, Appium) për kontrollet e regresionit. Shihni [krahasimin](../../../docs/compare.md).

## A janë raportet tuaja publike?

Jo. Regjistrat e një depoje publike janë publikë, prandaj raportet, pamjet e ekranit dhe videot shifrohen me çelësin tuaj përpara se të dalin nga mjedisi i ekzekutimit, dhe vetëm ju mund t’i deshifroni. Serverët e analitikës bllokohen brenda telefonave. Përdorni llogari testimi, asnjëherë llogari reale. Më shumë në [PRIVACY.md](../../../PRIVACY.md).

## A mund të testoni një aplikacion me kod të mbyllur?

Po. Ekzekutoni rrjedhën e punës nga një depo private, me një `SOURCE_REPO_TOKEN` që lejon vetëm leximin e depos së aplikacionit tuaj, ose drejtojini `android_build` dhe `ios_build` te një skedar APK ose .app i ndërtuar paraprakisht. Depot private përdorin minutat tuaja të Actions, ndërsa minutat e macOS-it llogariten dhjetëfish.

## A mund të krijoni profilet tuaja të përdoruesve?

Po. Një profil përdoruesi përbëhet nga disa rreshta në [personas.json](../../../personas.json). Aty përcaktohen pajisja, versioni i sistemit operativ, gjuha, madhësia e tekstit, modaliteti i errët, vendndodhja, kush është përdoruesi dhe çfarë përpiqet të bëjë. Cilësimet opsionale në `device` përfshijnë `"increase_contrast": true` (rritje e kontrastit në iOS, tekst me kontrast të lartë në Android), `"reduce_motion": true` (iOS dhe ueb, ndërsa emulatorët e Android-it ekzekutohen tashmë me animacione të çaktivizuara), `"color_filter"` (`"protanopia"`, `"deuteranopia"` ose `"tritanopia"`, i zbatuar në pamjet e ekranit në Android, iOS dhe ueb) dhe `"network"` (`"slow"` ose `"flaky"`, vetëm në emulatorin e Android-it).

## Ku gabon?

Ndonjëherë e lexon gabim ekranin. Për shembull, 3 nga 20 agjentët e LocalSend-it e raportuan tastierën në anglisht të simulatorit si pjesë të aplikacionit. Disa minuta për agjent mbulojnë rrugët kryesore të përdorimit, por jo çdo pjesë të një aplikacioni të madh. Çdo gjetje shoqërohet me pamje ekrani të numëruara, prandaj kontrollojini përpara se të paraqitni ndonjë raport.

## Kufizimet

- Mjediset e ekzekutimit të GitHub-it janë falas për depot publike dhe lejojnë rreth 20 detyra njëkohësisht, 5 prej tyre në macOS.
- Në planet me një kufi përdorimi prej 5 orësh, 20 agjentë mund ta shterojnë atë për ~15 min. Ekzekutojini në grupe nga 6-10.
- Mjediset e hostuara të ekzekutimit janë parashikuar për vetë projektin e depos. Për një aplikacion me kod të mbyllur, ekzekutoni rrjedhën e punës në depon tuaj private ose në Mac-un tuaj.

## Si funksionon

<p align="center"><img src="../../../assets/how-it-works.svg" alt="Një rrjedhë pune ndërton aplikacionin. Më pas, çdo profil përdoruesi merr një emulator ose simulator me një agjent. Raportet shifrohen dhe përmblidhen në kompjuterin tuaj" width="100%"></p>

- **Profilet e përdoruesve** përcaktojnë modelin e pajisjes, sistemin operativ, madhësinë e shkronjave, modalitetin e errët, gjuhën dhe vendndodhjen.
- **Tre mjete për agjent** mundësojnë shikimin e ekranit (me koordinatat e prekjeve), gjestet dhe shkrimin.
- **Kontrolli i aksesueshmërisë** kryhet në çdo ekran dhe identifikon elemente kontrolli pa emër dhe zona të prekjes më të vogla se 48 dp (Android) ose 44 pt (iOS), që agjenti t’i konfirmojë në pamjen e ekranit.
- **Rezultatet shifrohen** me çelësin tuaj, sepse regjistrat e depove publike janë publikë.
- **Analitika e bllokuar** brenda telefonave, kështu që testet nuk ndikojnë kurrë në statistikat tuaja reale.
- **Një përmbledhje** në kompjuterin tuaj. Me `SUMMARY_GROUPING=1`, Claude grupon raportet që përshkruajnë të njëjtin gabim (një thirrje nga llogaria juaj Claude), kështu që shihni sa profile përdoruesish hasën secilin gabim dhe cilat profile gjetën secilin lloj problemi. Nëse është caktuar `SUMMARY_WEBHOOK_URL`, një version i shkurtër dërgohet edhe te webhook-u juaj në Slack ose Discord, vetëm nga kompjuteri juaj.
- **Drafte raportimesh** përgatiten në kompjuterin tuaj. Komanda `python3 scripts/draft_issues.py runs/<id>` shfaq një parapamje të një raportimi në GitHub për çdo gjetje nga `SUMMARY.md`, ndërsa `--create --repo OWNER/REPO` hap ato që konfirmoni me `gh`.
- **Teste** kryhen në çdo dërgim të ndryshimeve në depo, pa lidhje interneti dhe pa telefon. Ato mbulojnë kontrollin e aksesueshmërisë, matricën e profileve të përdoruesve, përmbledhjen dhe rezultatet e shifruara ([tests/](../../../tests/)).

## Pse jo Maestro, Appium apo agent-device?

Ato ekzekutojnë testet që shkruani. Këta agjentë kërkojnë gjëra që askujt nuk i ka shkuar ndër mend t’i testojë.

| | mobile-agent-testers | Maestro, Appium, Detox, e2e |
|---|---|---|
| Çfarë shkruani | Asgjë. Zgjidhni profile përdoruesish nga lista | Rrjedha pune ose kod testesh |
| Çfarë zbulon | Rrjedha që nuk funksionojnë, gabime pa njoftim, përkthime që mungojnë, paraqitja me tekst të zmadhuar, modaliteti i errët, tekste të paqarta | Atë që kontrollon secili test |
| I njëjti rezultat në çdo ekzekutim | Jo. Çdo ekzekutim përfshin eksplorim, prandaj kontrolloni pamjet e ekranit | Po |

[agent-device](https://github.com/callstackincubator/agent-device) i mundëson një agjenti që shkruan kod të kontrollojë një simulator. Ky projekt kryen një seancë të plotë. Ai ndërton aplikacionin, i cakton çdo profili përdoruesi një pajisje të veçantë dhe mbledh raporte të shifruara. Përdorni agjentët përpara publikimit të një versioni dhe rrjedhat me skripte për kontrollet e regresionit.

Krahasimin e plotë, me Firebase Test Lab Robo, mobile-mcp, phonedriver dhe testues njerëzorë të versioneve beta, e gjeni në [docs/compare.md](../../../docs/compare.md).

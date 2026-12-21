<div align="center">

<img src="../../assets/logo.svg" alt="" width="96" height="96">

# mobile-agent-testers

**20 testues me inteligjencë artificiale punojnë paralelisht në 20 telefona të ndryshëm në mjediset falas të GitHub Actions.**

[![Testet](https://github.com/pierridotite/mobile-agent-testers/actions/workflows/tests.yml/badge.svg)](https://github.com/pierridotite/mobile-agent-testers/actions/workflows/tests.yml)
[![Yjet](https://img.shields.io/github/stars/pierridotite/mobile-agent-testers?style=flat)](https://github.com/pierridotite/mobile-agent-testers/stargazers)
[![Licenca MIT](https://img.shields.io/badge/license-MIT-green)](../../LICENSE)
![iOS + Android](https://img.shields.io/badge/platforms-iOS%20%2B%20Android-blue)
![Shtojca e Claude Code](https://img.shields.io/badge/Claude%20Code-plugin-orange)
[![Punimi](https://img.shields.io/badge/paper-Explore--Compile--Replay-18181B)](https://doi.org/10.5281/zenodo.24565285)

**[Shembuj](docs/examples.md)** · **[Demonstrimi i panelit](https://pierridotite.github.io/mobile-agent-testers/)** · **[Krahasim](../../docs/compare.md)** · **[Pyetje të shpeshta](docs/faq.md)** · **[Profilet e përdoruesve](../../personas.json)** · **[Si të kontribuoni](../../CONTRIBUTING.md)**

<sub>[English](../../README.md) · [简体中文](../zh-CN/README.md) · [日本語](../ja/README.md) · [Español](../es/README.md) · [Português](../pt-BR/README.md) · [Tiếng Việt](../vi/README.md) · [Türkçe](../tr/README.md) · [Deutsch](../de/README.md) · [हिन्दी](../hi/README.md) · [한국어](../ko/README.md) · [العربية](../ar/README.md) · [Русский](../ru/README.md) · [Bahasa Indonesia](../id/README.md) · [Italiano](../it/README.md) · [Svenska](../sv/README.md) · [Polski](../pl/README.md) · Shqip</sub>

<sub>Pjesë e familjes së agjentëve testues të bazuar në ECR · **mobile-agent-testers** · [web-agent-testers](https://github.com/pierridotite/web-agent-testers) · [Explore-Compile-Replay](https://github.com/pierridotite/explore-compile-replay) · [Faqja kryesore](https://pierridotite.github.io/explore-compile-replay/)</sub>

<a href="https://www.linkedin.com/in/pierre-raffalli/"><picture><source media="(prefers-color-scheme: dark)" srcset="../../assets/linkedin-follow-dark.svg"><img src="../../assets/linkedin-follow-light.svg" alt="Ndiqni Pierre Raffalli në LinkedIn" width="250" height="40"></picture></a>
<a href="https://doi.org/10.5281/zenodo.24565285"><picture><source media="(prefers-color-scheme: dark)" srcset="../../assets/paper-button-dark.svg"><img src="../../assets/paper-button-light.svg" alt="Lexoni punimin për ECR në Zenodo" width="250" height="40"></picture></a><br>
<a href="https://trendshift.io/repositories/371956?utm_source=trendshift-badge&amp;utm_medium=badge&amp;utm_campaign=badge-trendshift-371956" target="_blank" rel="noopener noreferrer"><img src="https://trendshift.io/api/badge/trendshift/repositories/371956/daily?language=Python" alt="pierridotite%2Fmobile-agent-testers | Trendshift" width="250" height="55"/></a>
<a href="https://trendshift.io/repositories/371956?utm_source=trendshift-badge&amp;utm_medium=badge&amp;utm_campaign=badge-trendshift-371956" target="_blank" rel="noopener noreferrer"><img src="https://trendshift.io/api/badge/trendshift/repositories/371956/daily" alt="pierridotite%2Fmobile-agent-testers | Trendshift" width="250" height="55"/></a>

</div>

<p align="center"><a href="../../assets/launch-video.mp4"><img src="../../assets/launch-video.gif" alt="Video prezantuese, 26 sekonda. Fillimisht shfaqen regjistrime reale të ekraneve të 20 testuesve me inteligjencë artificiale që përdorin njëkohësisht LocalSend në 10 emulatorë Android dhe 10 simulatorë iOS në 14 gjuhë. Çdo telefon tregon sa probleme ka raportuar, gjithsej 103. Pastaj shfaqet harta e aplikacionit demonstrues në panel, me çdo ekran, një vijë me ngjyrë për çdo testues, një gabim të kthyer në test dhe një rrugëtim të përsëritur pa model. Hap videon me zë." width="100%"></a><br>

**Shkurtimisht.** Çdo testues është një agjent i Claude Code që ka emulatorin e vet Android ose simulatorin e vet iOS në GitHub Actions. Ai merr rolin e një përdoruesi me një profil të caktuar (iPhone SE në suedisht me tekstin në madhësinë maksimale, Pixel 7 me tekst në 200%, iPad në gjermanisht, arabisht me shkrim nga e djathta në të majtë…). E përdor aplikacionin tuaj si një përdorues i ri ose provon funksionin që i caktoni dhe harton një raport gabimesh me pamje ekrani. Kështu zbulon probleme që askujt nuk i kishte shkuar ndër mend t’i testonte. Mbështeten Flutter, React Native, Expo, aplikacionet e shkruara drejtpërdrejt në Kotlin dhe Swift, Kotlin Multiplatform, Capacitor dhe .NET MAUI.

**Kufizimet.** Mbajini testet nga fillimi në fund (E2E) për pagesat, hyrjen në llogari dhe integritetin e të dhënave. Rezultatet e agjentëve mund të ndryshojnë nga një ekzekutim në tjetrin dhe raportet mund të përmbajnë gabime, ndaj mos e kushtëzoni publikimin me këto rezultate. Mjeti nuk garanton mbulimin e testeve dhe nuk mat performancën apo sigurinë e aplikacionit. Kur ndryshon aplikacioni, duhen përditësuar edhe udhëzimet e detyrave dhe gjurmët e ruajtura. [docs/scope.md](../../docs/scope.md)


> [!TIP]
> **Po testoni një faqe interneti?** [web-agent-testers](https://github.com/pierridotite/web-agent-testers) ju lejon të nisni nga Claude Code testues me profile të ndryshme në shfletues kompjuteri dhe telefoni. Çdo rrugëtim kthehet në një test Playwright.

## Nisja e shpejtë

```bash
gh repo create my-testers --public --template pierridotite/mobile-agent-testers --clone
cd my-testers && ./setup.sh           # çifti i çelësave, sekretet dhe tokeni i Claude (në Windows përdorni .\setup.ps1)
gh workflow run agent-testers.yml     # demonstrim me 2 testues Android dhe 2 iOS, ~20 min
bash scripts/collect.sh <run id>      # deshifron raportet dhe shkruan runs/<id>/SUMMARY.md
```

Pastaj provojeni me aplikacionin tuaj.

```bash
gh workflow run agent-testers.yml -f source_repo=you/app -f app_id=com.you.app \
  -f android_personas=anna,malik -f ios_personas=clara,jonas
```

Mund t’ia lini konfigurimin edhe Claude. Ekzekutoni `/plugin marketplace add pierridotite/mobile-agent-testers` dhe pastaj `/plugin install mobile-agent-testers@mobile-agent-testers`.

Te [docs/configuration.md](docs/configuration.md) gjeni të gjithë parametrat (ndërtimet, udhëzimet e detyrave, raportet e gabimeve, modelet më të lira, argumentet e ndërtimit dhe videot) dhe listën e teknologjive të mbështetura.

<details>
<summary>Çfarë zbulojnë testuesit gjatë demonstrimit</summary>

Aplikacioni demonstrues përmban [11 gabime të vendosura qëllimisht](../../demo-app/BUGS.md). Në [një ekzekutim](../../docs/runs/), 4 testuesit gjetën 9 prej tyre (2 deri në 7 minuta për agjent dhe rreth 21 minuta gjithsej, përfshirë ndërtimet). Gjetën edhe probleme të paqëllimshme, si një buton që fshihej pas shiritit të navigimit në Android dhe humbja e të dhënave kur aplikacioni hapej përsëri. Përdorimi i modelit kushtoi $0.87 për të 4 testuesit së bashku.

</details>

## Kostoja, koha dhe kufijtë

Matjet përfshijnë të 30 agjentët Sonnet nga dy ekzekutimet më të mëdha të publikuara, [LocalSend](../../docs/runs/localsend-20.md) dhe [AnkiDroid](../../docs/runs/ankidroid-10.md).

- **Kostoja e modelit për telefon.** Mediana ishte $0.27, percentili i 90-të $0.48 dhe maksimumi $0.56. Pas optimizimeve të dhjetorit në memorien e përkohshme dhe përdorimin e mjeteve, të njëjtët agjentë të LocalSend kushtojnë $0.14 secili ([hollësitë e kostos](../../docs/runs/cost-2026-12.md)). Nëse keni abonim në Claude, përdorimi llogaritet brenda planit tuaj.
- **Koha e agjentit për telefon.** Mediana ishte 4 minuta dhe percentili i 90-të 8 minuta. Shtoni edhe kohën e ndërtimit të aplikacionit dhe të nisjes së çdo pajisjeje. Mjediset e ekzekutimit të GitHub janë falas për depot publike. Për depot private çdo minutë në macOS llogaritet dhjetëfish.
- **Kufijtë e ekzekutimit.** Lejohen deri në 400 ndërveprime për agjent dhe 120 minuta për detyrë. Telefoni bllokon lidhjet me adresat që renditni te `block_hosts`.
- **Ekzekutimet e përsëritura.** Dy ekzekutime me të njëjtat 10 profile kushtuan $2.19 dhe $2.08. Kur rrugëtimet e ruajtura u përsëritën në të njëjtin ndërtim të aplikacionit, rezultati përputhej me regjistrimin në 137 raste nga 140. Konfigurimi i testit ishte shkaku i 4 prej 103 raporteve në LocalSend dhe i 17 prej 83 raporteve në AnkiDroid. Ende nuk është matur nëse dy ekzekutime zbulojnë të njëjtat gabime. [Regjistri i besueshmërisë](../../docs/reliability.md) lidh çdo shifër me ekzekutimin përkatës.

Te [docs/failure-modes.md](../../docs/failure-modes.md) shihni cilat probleme ndodhin më shpesh dhe si shfaqen në faqen e ekzekutimit, që të mos kalojnë pa u vënë re. Përsëritja e rrugëtimit të një agjenti është ende eksperimentale. Në LocalSend 4 nga 10 rrugëtime u përsëritën me sukses që në provën e parë. Në AnkiDroid rezultati ishte 0 nga 10, sepse një ekran që shfaqet vetëm në hapjen e parë i pengon të vazhdojnë.

## Siguria dhe të dhënat

Aplikacioni që testohet trajtohet si i pabesuar. Çdo agjent mund të përdorë vetëm mjetet e përcaktuara në udhëzimet e detyrës (`adb` në emulatorin e vet njëpërdorimësh, një skript për pamjet e ekranit dhe një për shkrimin e tekstit). Ai mund të shkruajë vetëm brenda dosjes `results/`. Raportet, pamjet e ekranit dhe gjurmët shifrohen në mjedisin e ekzekutimit me çelësin tuaj publik. Regjistri publik shfaq vetëm numrat dhe gjendjet. Nuk ka server dhe aplikacionit tuaj nuk i shtohet asgjë. Shihni [komponentët dhe kufijtë e besimit](../../docs/architecture.md) dhe [si të raportoni një dobësi të sigurisë](../../SECURITY.md).

Vetë mjeti testohet pas çdo dërgimi të ndryshimeve në GitHub. Në Python 3.9 dhe 3.13 kryhen 421 teste pa lidhje interneti, rreth 90 prej të cilave kontrollojnë këta kufij (lidhjet simbolike dhe `..` në arkiva, entitetet XML, mosshfaqjen e sekreteve në vijën e komandave dhe mjetet e lejuara për agjentët). [docs/self-tests.md](../../docs/self-tests.md)

## Si ta përdorni në projektin tuaj

1. **Provojeni veçmas.** Niseni vetë ose caktoni një orar për ta ekzekutuar mbi një version gati për publikim, jashtë procesit tuaj të integrimit. Lexoni raportet dhe vendosni nëse ia vlejnë koston.
2. **Vlerësoni gjetjet.** Mbani profilet që zbuluan probleme reale, përgatitni udhëzime për funksionet kryesore dhe hapni çështje në GitHub për gjetjet e konfirmuara ([scripts/draft_issues.py](../../scripts/draft_issues.py)).
3. **Përpiloni dhe përsëritni testin** (eksperimentale, vetëm në Android). Për një gabim që dëshironi ta mbani si test, rrugëtimi kthehet në një skenar [Maestro](https://maestro.dev) që përsëritet pa model ([docs/replay.md](../../docs/replay.md)).

Te [docs/support.md](../../docs/support.md) gjeni versionet e mbështetura (Python, nivelet e API-së së emulatorit, iOS, Xcode, Maestro, Playwright dhe Claude Code) dhe udhëzimet për përditësim. Për ta hequr mjetin, fshini depon dhe sekretet e saj. Raportet, gjetjet dhe skenarët e përpiluar mund t’i lexoni edhe më pas ([çfarë mbetet pas heqjes](../../docs/support.md#exit-cost)).

## Çfarë bën mjeti

Agjenti eksploron aplikacionin tuaj si një përdorues i ri sipas profilit që i është caktuar. Ai raporton pengesat që has dhe bashkëngjit pamje ekrani të numëruara. Mund edhe të provojë një funksion nga fillimi në fund, të riprodhojë një gabim të raportuar, të propozojë përmirësime, të krahasojë dy versione ose të testojë një faqe interneti në telefona. Për çdo ekzekutim zgjidhni një nga këto detyra me parametrat e përmendur më sipër.

<details>
<summary>Gjashtë mënyrat e përdorimit</summary>

| Përdorimi | Çfarë përfitoni |
|---|---|
| **Eksploroni si përdorues të rinj** (parazgjedhja) | Për çdo profil përdoruesi, agjenti përpiqet të arrijë synimin e vet dhe raporton pengesat me pamje ekrani të numëruara. |
| **Provoni një funksion nga fillimi në fund** | Sipas udhëzimeve tuaja, secili agjent provon të gjithë hapat, përfshirë prekjet, rrëshqitjet e gishtit, shkrimin, rihapjen dhe lidhjet që çojnë drejtpërdrejt brenda aplikacionit. Me [udhëzimet për AnkiDroid](../../briefs/ankidroid.md), agjentët zbuluan se tastiera mbulonte fushën «Back» të një karte të re. |
| **Riprodhoni një gabim të raportuar** | Për çdo telefon merrni përgjigjen «po», «jo» ose «e paqartë», bashkë me pamjet e ekranit ([udhëzimet](../../briefs/reproduce.md)). |
| **Merrni një raport përmirësimesh** | Shihni ku ngurroi përdoruesi i secilit profil, çfarë priste dhe çfarë të ndryshoni së pari ([udhëzimet](../../briefs/improve.md)). |
| **Krahasoni dy versione** | Të njëjtat profile provojnë dy degë ose dy ndërtime të aplikacionit. Synimet, pikët dhe problemet paraqiten në një tabelë të vetme ([si bëhet krahasimi](../../docs/compare-versions.md)). |
| **Testoni një faqe interneti në telefona** | Përdorni të njëjtat profile në shfletuesin e telefonit për çdo faqe ose aplikacion në ueb. Testimi kryhet në mjedise falas me Linux ([konfigurimi](docs/configuration.md)). |

</details>

Mund të përdorni çdo model që përputhet me ndërfaqen e Anthropic, përfshirë Claude Haiku, modelet në OpenRouter, DeepSeek, Kimi, GLM, MiniMax apo Qwen. Cilësia e gjetjeve varet nga aftësia e modelit për të lexuar pamjet e ekranit ([docs/cheaper-models.md](../../docs/cheaper-models.md)). Maestro dhe Appium ekzekutojnë testet që shkruani ju. Këta agjentë kërkojnë probleme që askujt nuk i ka shkuar ndër mend t’i testojë ([krahasimi](../../docs/compare.md)).

## Shihni të gjitha ekranet në një hartë

<a href="https://pierridotite.github.io/mobile-agent-testers/"><img src="../../assets/dashboard.png" alt="Harta e LocalSend me çdo ekran në një kartë, nga e majta në të djathtë duke filluar nga hapja e aplikacionit. Një vijë me ngjyrë për secilin testues, vija të ndërprera aty ku shkoi vetëm roboti dhe një pamje e përgjithshme në të djathtë." width="100%"></a>

Harta paraqet çdo ekran ku arritën testuesit. Secili rrugëtim ka ngjyrën e vet dhe harta termike tregon ku kanë prekur testuesit. Në menynë «Device» zgjidhni një pajisje për të parë ekranet në formatin e saj (telefon ose tablet) dhe hartën termike për atë pajisje. Mund të lini një koment për një ekran ose ta ktheni problemin e zbuluar aty në një kontroll.

<p align="center"><a href="https://pierridotite.github.io/mobile-agent-testers/"><picture><source media="(prefers-color-scheme: dark)" srcset="../../assets/demo-try-dark.svg"><img src="../../assets/demo-try-light.svg" alt="Provoni demonstrimin drejtpërdrejt në shfletuesin tuaj" width="190" height="54"></picture></a></p>

Për rezultatet tuaja, nisni panelin me `python3 scripts/dashboard.py runs/<id>`. Paneli ekzekutohet në kompjuterin tuaj dhe rezultatet mbeten aty ([docs/dashboard.md](../../docs/dashboard.md)).

## Çdo gabim kthehet në test

Kur një testues zbulon një gabim, shpesh ka ndjekur një rrugëtim që askush nuk do ta kishte shkruar në një skript. Në Android çdo testues e ruan këtë rrugëtim si gjurmë dhe secilës prekje i jep emrin e elementit të prekur. Me `-f replay_path=true`, rrugëtimi përsëritet pa model në të njëjtin telefon sapo agjenti të përfundojë. Duke shtuar një kontroll në hartë, e bëni gabimin pjesë të testit. Sa kohë që gabimi është i pranishëm, përsëritja jep rezultatin `bug`. Pasi të korrigjohet, jep `fixed` ([docs/replay.md](../../docs/replay.md)).

Gjurmët ndjekin Explore-Compile-Replay (ECR), formatin tim të hapur që përpilon rrugëtimin e një agjenti në një skenar [Maestro](https://maestro.dev). Tani për tani funksionon vetëm në Android. ECR ka depon e vet dhe një punim shkencor me matje në LocalSend, ku u përdorën gjurmët që regjistruan këta testues. Testet zbuluan çdo regresion të shkaktuar qëllimisht. Nga 26 gjurmë që nuk funksionuan më pas riformulimit të një teksti, për 25 u pranua një korrigjim me një hap.

<p align="center">
<a href="https://doi.org/10.5281/zenodo.24565285"><picture><source media="(prefers-color-scheme: dark)" srcset="../../assets/paper-button-dark.svg"><img src="../../assets/paper-button-light.svg" alt="Lexoni punimin për ECR në Zenodo" width="250" height="40"></picture></a>
<a href="https://github.com/pierridotite/explore-compile-replay"><picture><source media="(prefers-color-scheme: dark)" srcset="../../assets/ecr-repo-button-dark.svg"><img src="../../assets/ecr-repo-button-light.svg" alt="Hapni depon e ECR në GitHub" width="250" height="40"></picture></a>
</p>

<details>
<summary>Citoni punimin (BibTeX)</summary>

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

## Ekzekutime reale

Këto prova u kryen në aplikacione me kod të hapur, pa shtuar gabime qëllimisht. Në [LocalSend](https://github.com/localsend/localsend) (Flutter, 100 mijë yje), testuesit në 20 telefona me 14 gjuhë gjetën 46 gabime të ndryshme në 69 minuta. Përdorimi i modelit kushtoi $4.62. Një prej gabimeve e bllokon krejtësisht dërgimin e mesazheve me tekst në një iPhone SE në suedisht kur teksti është në madhësinë maksimale.

<details>
<summary>Tri ekzekutimet në LocalSend, AnkiDroid dhe shembullin e animacioneve të Flutter</summary>

| Aplikacioni | Telefonat | Çfarë gjetën agjentët | Koha dhe kostoja e modelit |
|---|---|---|---|
| [LocalSend](https://github.com/localsend/localsend) (Flutter, 100 mijë yje) | 20 telefona (10 Android, 10 iOS), 14 gjuhë | 46 gabime të ndryshme, 1 bllokues. Në një iPhone SE në suedisht me tekstin në madhësinë maksimale nuk mund të dërgoni asnjë mesazh me tekst | 69 min, $4.62 |
| [AnkiDroid](https://github.com/ankidroid/Anki-Android) (Kotlin, 12 mijë yje, APK e publikuar) | 10 Android | 43 probleme të ndryshme. Për shembull, kur madhësia e shkronjave ishte 200%, butonat e përgjigjeve dukeshin vetëm përgjysmë. Në tri gjuhë, «Get started» kishte mbetur në anglisht | nën 10 min, $4.69 |
| [Shembulli i animacioneve të Flutter](https://github.com/flutter/packages/tree/main/packages/animations/example) | 1 Android, 1 iOS | Të dy agjentët raportuan të njëjtin gabim shtypi në mënyrë të pavarur. Aplikacioni shpërfill edhe modalitetin e errët | 19 min, $0.47 |

</details>

Nga 46 gabimet në LocalSend, 34 s’kishin lidhje me madhësinë e tekstit apo aksesueshmërinë. Disa veprime nuk përfundonin, disa dështonin pa paralajmërim, mungonin përkthime dhe kishte probleme me paraqitjen në tabletë. Te [docs/examples.md](docs/examples.md) gjeni pamjet e ekranit, të gjitha gjetjet dhe komandat për t’i përsëritur testet.

**E testuat aplikacionin tuaj?** [Shtojeni në këtë listë](https://github.com/pierridotite/mobile-agent-testers/issues/new?template=show-your-app.yml). Përmendni aplikacionin, telefonat dhe gjetjet e agjentëve. Përfshini një lidhje publike për ekzekutimin ose për çështjen që hapët në depon e aplikacionit. Përparësi kanë aplikacionet për të cilat i është raportuar një gabim projektit origjinal. Pasi aplikacioni të hyjë në listë, vendosni [stemën](../../docs/share.md#the-badge) në README-në tuaj.

## Si të kontribuoni

[Ka detyra të lira](https://github.com/pierridotite/mobile-agent-testers/issues/9), përfshirë disa [të përshtatshme për fillestarë](https://github.com/pierridotite/mobile-agent-testers/labels/good%20first%20issue). Mund të shtoni profile përdoruesish, të integroni një ndërfaqe tjetër të vijës së komandave për agjentët, të punoni me GitLab CI ose të përktheni dokumentacionin. Lini një koment te detyra që merrni përsipër që të mos bëhet dy herë e njëjta punë. Te [CONTRIBUTING.md](../../CONTRIBUTING.md) gjeni nga t’ia filloni dhe si ta testoni punën tuaj pa lidhje interneti. U pranuan ndryshimet tuaja apo e provuat mjetin në aplikacionin tuaj? [Tregoni çfarë bëtë](../../docs/share.md).

## Version i hostuar për ekipe (në shqyrtim)

Procesi i punës i përshkruar këtu do të mbetet falas, me kod të hapur dhe me të gjitha funksionet. Po shqyrtoj një version të hostuar për ekipe me aplikacione private. Ai do të përfshinte mjedise ekzekutimi me macOS (në një depo private GitHub e llogarit çdo minutë në macOS dhjetëfish) dhe një panel në ueb për të ndarë raportet me gjithë ekipin, përfshirë menaxherët e produktit.

A do t’i shërbente kjo ekipit tuaj? [Jepni përgjigje për tri pyetje](https://github.com/pierridotite/mobile-agent-testers/issues/new?template=teams.yml) ose [më shkruani në LinkedIn](https://www.linkedin.com/in/pierre-raffalli/). E keni provuar tashmë në aplikacionin tuaj? [Më tregoni çfarë zbuloi dhe çfarë vështirësish hasët](https://github.com/pierridotite/mobile-agent-testers/issues/new?template=usage-feedback.yml).

## Ecuria e numrit të yjeve

<a href="https://star-history.com/#pierridotite/mobile-agent-testers&Date"><picture><source media="(prefers-color-scheme: dark)" srcset="https://api.star-history.com/svg?repos=pierridotite/mobile-agent-testers&type=Date&theme=dark"><img src="https://api.star-history.com/svg?repos=pierridotite/mobile-agent-testers&type=Date" alt="Grafiku i ecurisë së numrit të yjeve"></picture></a>

## Mirënjohje

[Claude Code](https://docs.claude.com/en/docs/claude-code) ·
[AXe](https://github.com/cameroncooke/axe) ·
[android-emulator-runner](https://github.com/ReactiveCircus/android-emulator-runner)

## Kontribuesit

Faleminderit të gjithë atyre që kanë kontribuar. Dëshironi të ndihmoni? [Filloni këtu](../../CONTRIBUTING.md).

<a href="https://github.com/pierridotite/mobile-agent-testers/graphs/contributors"><img src="https://contrib.rocks/image?repo=pierridotite/mobile-agent-testers" alt="Kontribuesit" /></a>

Krijuar nga Pierre Raffalli · [LinkedIn](https://www.linkedin.com/in/pierre-raffalli/) · [GitHub](https://github.com/pierridotite) · Licenca MIT

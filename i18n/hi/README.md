<div align="center">

<img src="../../assets/logo.svg" alt="" width="96" height="96">

# mobile-agent-testers

**GitHub के मुफ़्त runners पर 20 अलग-अलग फ़ोन पर 20 AI टेस्टर, समानांतर में।**

[![Tests](https://github.com/pierridotite/mobile-agent-testers/actions/workflows/tests.yml/badge.svg)](https://github.com/pierridotite/mobile-agent-testers/actions/workflows/tests.yml)
[![Stars](https://img.shields.io/github/stars/pierridotite/mobile-agent-testers?style=flat)](https://github.com/pierridotite/mobile-agent-testers/stargazers)
[![License: MIT](https://img.shields.io/badge/license-MIT-green)](../../LICENSE)
![iOS + Android](https://img.shields.io/badge/platforms-iOS%20%2B%20Android-blue)
![Claude Code plugin](https://img.shields.io/badge/Claude%20Code-plugin-orange)
[![Paper](https://img.shields.io/badge/paper-Explore--Compile--Replay-18181B)](https://doi.org/10.5281/zenodo.24565285)

**[उदाहरण](../../docs/examples.md)** · **[डैशबोर्ड डेमो](https://pierridotite.github.io/mobile-agent-testers/)** · **[तुलना](../../docs/compare.md)** · **[अक्सर पूछे जाने वाले सवाल](../../docs/faq.md)** · **[personas](../../personas.json)** · **[योगदान](../../CONTRIBUTING.md)**

<sub>[English](../../README.md) · [简体中文](../zh-CN/README.md) · [日本語](../ja/README.md) · [Español](../es/README.md) · [Português](../pt-BR/README.md) · [Tiếng Việt](../vi/README.md) · [Türkçe](../tr/README.md) · [Deutsch](../de/README.md) · हिन्दी · [한국어](../ko/README.md) · [العربية](../ar/README.md) · [Русский](../ru/README.md) · [Bahasa Indonesia](../id/README.md) · [Italiano](../it/README.md) · [Svenska](../sv/README.md) · [Polski](../pl/README.md) · [Shqip](../sq/README.md)</sub>

<sub>ECR पर आधारित एजेंट टेस्टर्स का हिस्सा: **mobile-agent-testers** · [web-agent-testers](https://github.com/pierridotite/web-agent-testers) · [Explore-Compile-Replay](https://github.com/pierridotite/explore-compile-replay) · [होम पेज](https://pierridotite.github.io/explore-compile-replay/)</sub>

<a href="https://www.linkedin.com/in/pierre-raffalli/"><picture><source media="(prefers-color-scheme: dark)" srcset="../../assets/linkedin-follow-dark.svg"><img src="../../assets/linkedin-follow-light.svg" alt="LinkedIn पर Pierre Raffalli को फ़ॉलो करें" width="250" height="40"></picture></a>
<a href="https://doi.org/10.5281/zenodo.24565285"><picture><source media="(prefers-color-scheme: dark)" srcset="../../assets/paper-button-dark.svg"><img src="../../assets/paper-button-light.svg" alt="Read the ECR paper on Zenodo" width="250" height="40"></picture></a><br>
<a href="https://trendshift.io/repositories/371956?utm_source=trendshift-badge&amp;utm_medium=badge&amp;utm_campaign=badge-trendshift-371956" target="_blank" rel="noopener noreferrer"><img src="https://trendshift.io/api/badge/trendshift/repositories/371956/daily?language=Python" alt="pierridotite%2Fmobile-agent-testers | Trendshift" width="250" height="55"/></a>
<a href="https://trendshift.io/repositories/371956?utm_source=trendshift-badge&amp;utm_medium=badge&amp;utm_campaign=badge-trendshift-371956" target="_blank" rel="noopener noreferrer"><img src="https://trendshift.io/api/badge/trendshift/repositories/371956/daily" alt="pierridotite%2Fmobile-agent-testers | Trendshift" width="250" height="55"/></a>

<sub>यह पृष्ठ अंग्रेज़ी संस्करण का अनुवाद है, कुछ पीछे हो सकता है; [README.md](../../README.md) को मानक मानें।</sub>

</div>

<p align="center"><a href="../../assets/launch-video.mp4"><img src="../../assets/launch-video.gif" alt="लॉन्च वीडियो, 26 सेकंड। पहले 20 AI टेस्टर के एक साथ LocalSend इस्तेमाल करते हुए असली स्क्रीन रिकॉर्डिंग: 14 भाषाओं में 10 Android एमुलेटर और 10 iOS सिम्युलेटर, हर फ़ोन पर उसके रिपोर्ट किए सुधारों की संख्या, कुल 103। फिर डैशबोर्ड का डेमो ऐप का नक्शा: हर स्क्रीन, हर टेस्टर की एक रंगीन लेन, एक बग जो टेस्ट बन गया, और बिना मॉडल के दोबारा चलाया गया एक रास्ता। आवाज़ के साथ वीडियो खुलता है।" width="100%"></a><br>
<sub>फ़ोन की तस्वीरें LocalSend रन की असली स्क्रीन रिकॉर्डिंग हैं; नक्शा <a href="../../demo-app/">डेमो ऐप</a> पर डैशबोर्ड का है। <a href="../../assets/launch-video.mp4">आवाज़ के साथ वीडियो (MP4)</a> · <a href="../../assets/localsend-20.mp4">20 फ़ोन, पूरी रिकॉर्डिंग</a> · <a href="../../docs/runs/localsend-20.md">वही रन, डिवाइस दर डिवाइस</a></sub></p>

**संक्षेप में।** कोई टेस्ट स्क्रिप्ट लिखनी नहीं पड़ती। हर टेस्टर GitHub Actions पर अपना iOS
सिम्युलेटर या Android एमुलेटर रखने वाला एक Claude Code एजेंट है। वह एक persona निभाता
है (सबसे बड़े टेक्स्ट साइज़ पर स्वीडिश भाषा वाला iPhone SE, 200% पर Pixel 7, जर्मन
iPad, दाएँ से बाएँ अरबी...), आपके ऐप को एक नए उपयोगकर्ता की तरह चलाता है (या आपके
बताए फ़ीचर से गुज़रता है) और स्क्रीनशॉट के साथ बग रिपोर्ट लिखता है। Flutter, React Native, Expo, नेटिव Kotlin और Swift, Kotlin
Multiplatform, Capacitor और .NET MAUI।

**यह क्या नहीं है।** यह भुगतान, लॉगिन या डेटा की अखंडता के E2E टेस्ट की जगह नहीं लेता: एजेंट के रन नियतात्मक नहीं होते और कोई खोज गलत हो सकती है, इसलिए इन्हें पाइपलाइन रोकने वाला न बनाएँ। यह कवरेज की गारंटी नहीं देता, आपके ऐप की परफ़ॉर्मेंस या सुरक्षा का टेस्ट नहीं है, और रखरखाव के बिना नहीं चलता: ब्रीफ़ और सहेजे गए ट्रेस आपके ऐप के साथ बदलते हैं। [docs/scope.md](../../docs/scope.md)

> [!TIP]
> **वेबसाइट टेस्ट करनी है?** [web-agent-testers](https://github.com/pierridotite/web-agent-testers) Claude Code से persona निभाने वाले टेस्टर को डेस्कटॉप और फ़ोन ब्राउज़र में चलाता है, और हर रास्ते को एक Playwright टेस्ट में बदल देता है।

## तेज़ शुरुआत

```bash
gh repo create my-testers --public --template pierridotite/mobile-agent-testers --clone
cd my-testers && ./setup.sh           # key pair + secrets + Claude token (Windows: .\setup.ps1)
gh workflow run agent-testers.yml     # डेमो: 2 Android + 2 iOS टेस्टर, लगभग 20 मिनट
bash scripts/collect.sh <run id>      # रिपोर्ट decrypt करता है, runs/<id>/SUMMARY.md लिखता है
```

फिर अपने ऐप पर:

```bash
gh workflow run agent-testers.yml -f source_repo=you/app -f app_id=com.you.app \
  -f android_personas=anna,malik -f ios_personas=clara,jonas
```

या Claude से खुद सेटअप करवाएँ: `/plugin marketplace add pierridotite/mobile-agent-testers`, फिर `/plugin install mobile-agent-testers@mobile-agent-testers`।

हर इनपुट (बिल्ड, briefs, बग रिपोर्ट, सस्ते मॉडल, build arguments, वीडियो) और समर्थित frameworks: [docs/configuration.md](../../docs/configuration.md)।

<details>
<summary>डेमो रन क्या पाता है</summary>

डेमो ऐप में [11 जानबूझकर रखे बग](../../demo-app/BUGS.md) हैं। [एक रन](../../docs/runs/) में 4 डेमो टेस्टरों ने उनमें से 9 पाए (हर एजेंट को 2 से 7 मिनट, पूरे रन को बिल्ड समेत लगभग 21 मिनट), साथ में ऐसे असली सुधार भी जो किसी ने नहीं रखे थे (Android की nav bar के नीचे दबा एक बटन, ऐप दोबारा खोलने पर कुछ भी सुरक्षित न रहना)। मॉडल खर्चा: 4 के लिए $0.87।

</details>

## लागत, समय और सीमाएँ

दो सबसे बड़े प्रकाशित रन ([LocalSend](../../docs/runs/localsend-20.md), [AnkiDroid](../../docs/runs/ankidroid-10.md)) के सभी 30 Sonnet एजेंट पर मापा गया:

- **प्रति फ़ोन मॉडल उपयोग:** माध्यिका $0.27, 90वाँ पर्सेंटाइल $0.48, अधिकतम $0.56। दिसंबर में कैश और टूल घटाने के बाद वही LocalSend एजेंट $0.14 प्रति एजेंट पड़ते हैं ([लागत पेज](../../docs/runs/cost-2026-12.md))। Claude सब्सक्रिप्शन पर यह आपके प्लान के उपयोग में गिना जाता है।
- **प्रति फ़ोन एजेंट का समय:** माध्यिका 4 मिनट, 90वाँ पर्सेंटाइल 8 मिनट, साथ में बिल्ड और हर डिवाइस का बूट। सार्वजनिक रिपॉज़िटरी के लिए GitHub के रनर मुफ़्त हैं; निजी रिपॉज़िटरी में macOS का हर मिनट दस गुना गिना जाता है।
- **रुकने के नियम:** प्रति एजेंट अधिकतम 400 टर्न, प्रति जॉब 120 मिनट, `block_hosts` के होस्ट फ़ोन के अंदर ब्लॉक।
- **दोहराए गए रन:** वही 10 persona दो बार चलाने पर $2.19 और $2.08 लगे; बिना बदले बिल्ड पर दोबारा चलाए गए सहेजे हुए पाथ ने 140 में से 137 बार वही दिया जो रिकॉर्ड हुआ था; ऐसी रिपोर्टें जो ऐप से नहीं, टेस्ट सेटअप से आईं: LocalSend पर 103 में से 4, AnkiDroid पर 83 में से 17। दो रन एक जैसे बग पाते हैं या नहीं, यह अभी मापा नहीं गया। हर संख्या अपने run के साथ: [reliability ledger](../../docs/reliability.md) (अंग्रेज़ी में)।

सबसे अधिक क्या टूटता है, और हर मामला चुपचाप पास होने के बजाय रन पेज पर कैसे दिखता है: [docs/failure-modes.md](../../docs/failure-modes.md)। एजेंट के रास्ते का रीप्ले प्रयोगात्मक है: LocalSend पर 10 में से 4 पहली बार में चले, AnkiDroid पर 10 में से 0, जहाँ केवल पहली बार खोलने पर दिखने वाली एक स्क्रीन उन्हें रोक देती है।

## सुरक्षा और डेटा

टेस्ट हो रहे ऐप को अविश्वसनीय माना जाता है। हर एजेंट केवल अपने ब्रीफ़ के टूल इस्तेमाल कर सकता है (अपने एक बार के एमुलेटर पर `adb`, एक स्क्रीनशॉट स्क्रिप्ट, एक टाइपिंग स्क्रिप्ट) और केवल `results/` में लिख सकता है। रिपोर्ट, स्क्रीनशॉट और ट्रेस रनर पर आपकी सार्वजनिक कुंजी से एन्क्रिप्ट होते हैं; सार्वजनिक लॉग में केवल गिनती और स्थिति दिखती है। कोई सर्वर नहीं है और आपके ऐप में कुछ नहीं जोड़ा जाता। घटक और भरोसे की सीमाएँ: [docs/architecture.md](../../docs/architecture.md)। कमज़ोरी की रिपोर्ट: [SECURITY.md](../../SECURITY.md)।

यह टूल खुद को भी टेस्ट करता है: हर push पर Python 3.9 और 3.13 पर 421 ऑफ़लाइन टेस्ट, जिनमें से लगभग 90 इन्हीं सीमाओं पर हैं (आर्काइव में सिमलिंक और `..`, XML एंटिटी, सीक्रेट कभी कमांड लाइन पर नहीं, एजेंट के अनुमत टूल)। [docs/self-tests.md](../../docs/self-tests.md)

## अपनाने के तीन कदम

1. **छाया में:** रिलीज़ बिल्ड पर हाथ से या शेड्यूल पर चलाएँ, अपनी पाइपलाइन से बाहर। रिपोर्ट पढ़ें और तय करें कि वे लागत के लायक हैं या नहीं।
2. **छँटाई:** असली समस्याएँ पाने वाले पर्सोना रखें, अपने मुख्य फ़ीचर के लिए ब्रीफ़ लिखें, और पुष्ट खोजों को issue बनाएँ ([scripts/draft_issues.py](../../scripts/draft_issues.py))।
3. **कंपाइल और रीप्ले** (Android, प्रयोगात्मक): रखने लायक बग एक [Maestro](https://maestro.dev) फ़्लो बन जाता है जो बिना मॉडल के चलता है ([docs/replay.md](../../docs/replay.md))।

समर्थित संस्करण (Python, एमुलेटर API लेवल, iOS, Xcode, Maestro, Playwright, Claude Code) और अपडेट का तरीका: [docs/support.md](../../docs/support.md)। हटाने के लिए रिपॉज़िटरी और उसके सीक्रेट हटा दें; रिपोर्ट, खोजें और कंपाइल किए गए फ़्लो इसके बिना भी पढ़े जा सकते हैं ([छोड़ने की लागत](../../docs/support.md#exit-cost))।

## यह क्या करता है

हर persona आपके ऐप को एक नए उपयोगकर्ता की तरह घुमाता है और रिपोर्ट करता है कि क्या रास्ते में आया, क्रमांकित स्क्रीनशॉट के साथ। एक रन किसी एक फ़ीचर को शुरू से आख़िर तक चला सकता है, बग रिपोर्ट दोहरा सकता है, सुधार रिपोर्ट लिख सकता है, दो वर्ज़न तुलना सकता है या फ़ोन पर वेबसाइट चला सकता है। हर रन में एक ही काम, ऊपर के इनपुट से तय।

<details>
<summary>छह काम, एक एक करके</summary>

| काम | क्या मिलता है |
|---|---|
| **नए उपयोगकर्ता की तरह घूमना** (डिफ़ॉल्ट) | हर persona अपना लक्ष्य पाने की कोशिश करता है और रास्ते की रुकावटें क्रमांकित स्क्रीनशॉट के साथ रिपोर्ट करता है। |
| **एक फ़ीचर शुरू से आख़िर तक** | आपका brief हर एजेंट को पूरे मैकेनिक से गुज़ारता है: टैप, स्वाइप, टाइपिंग, ऐप दोबारा खोलना, deep links। [AnkiDroid का](../../briefs/ankidroid.md) रिपोर्ट: नए कार्ड का Back फ़ील्ड कीबोर्ड के पीछे छिपा था। |
| **बग रिपोर्ट दोहराना** | हर फ़ोन हाँ, ना या अस्पष्ट कहता है, स्क्रीनशॉट के साथ ([brief](../../briefs/reproduce.md))। |
| **सुधार रिपोर्ट** | हर persona कहाँ अटका, क्या उम्मीद थी, सबसे पहले क्या बदलना चाहिए ([brief](../../briefs/improve.md))। |
| **दो वर्ज़न की तुलना** | वही personas दो branches या builds पर, फिर लक्ष्य, स्कोर और सुधारों की एक तालिका ([कैसे](../../docs/compare-versions.md))। |
| **फ़ोन पर वेबसाइट टेस्ट** | वही personas फ़ोन के ब्राउज़र में, किसी भी साइट या वेब ऐप पर। मुफ़्त Linux runners पर चलता है ([configuration](../../docs/configuration.md))। |

</details>

कोई भी Anthropic-compatible मॉडल चलता है, Claude Haiku से OpenRouter, DeepSeek, Kimi, GLM, MiniMax या Qwen तक; नतीजे उतने ही अच्छे हैं जितना मॉडल स्क्रीनशॉट पढ़ पाता है ([docs/cheaper-models.md](../../docs/cheaper-models.md))। Maestro या Appium आपकी लिखी टेस्ट चलाते हैं; ये एजेंट वह ढूँढते हैं जिसे किसी ने टेस्ट करने की सोची ही नहीं ([तुलना](../../docs/compare.md))।

## हर स्क्रीन एक नक्शे पर

<a href="https://pierridotite.github.io/mobile-agent-testers/"><img src="../../assets/dashboard.png" alt="LocalSend का नक्शा: हर स्क्रीन एक कार्ड, लॉन्च से बाएँ से दाएँ पढ़ा जाता है, हर टेस्टर की अपनी रंगीन लाइन, डैश वाली लाइन जहाँ सिर्फ़ रोबोट गया, दाईं ओर एक overview" width="100%"></a>

टेस्टरों ने जो-जो स्क्रीन छुई, सब एक जगह, हर एक का रास्ता अपने रंग में और जहाँ-जहाँ टैप हुआ उसका heat map। Device मेनू से कोई डिवाइस चुनें तो स्क्रीन उसी आकार (फ़ोन या टैबलेट) में और उसी का heat map दिखता है। किसी स्क्रीन पर टिप्पणी करें, या उस पर गलत दिखने वाली चीज़ को एक check बना दें।

<p align="center"><a href="https://pierridotite.github.io/mobile-agent-testers/"><picture><source media="(prefers-color-scheme: dark)" srcset="../../assets/demo-try-dark.svg"><img src="../../assets/demo-try-light.svg" alt="ब्राउज़र में लाइव डेमो आज़माएँ" width="190" height="54"></picture></a></p>

अपने रन पर: `python3 scripts/dashboard.py runs/<id>`। यह आपकी मशीन पर चलता है और नतीजे वहाँ से बाहर नहीं जाते ([docs/dashboard.md](../../docs/dashboard.md))।

## हर बग एक टेस्ट बन जाता है

बग पाने वाला टेस्टर ऐसा रास्ता ले गया जो कोई स्क्रिप्ट नहीं लिखती। हर Android टेस्टर वह रास्ता trace के रूप में सँभालता है, हर टैप का नाम उस एलिमेंट पर रखा जो उँगली के नीचे था। `-f replay_path=true` देने पर वही रास्ता एजेंट के तुरंत बाद उसी फ़ोन पर बिना मॉडल दोहराया जाता है। नक्शे पर जोड़ा गया check उस बग को टेस्ट का हिस्सा बना देता है: replay जब तक बग है तब तक `bug` कहता है और ठीक होने पर `fixed` ([docs/replay.md](../../docs/replay.md))।

traces Explore-Compile-Replay (ECR) का पालन करते हैं, मेरा खुला फ़ॉर्मैट जो एजेंट के रास्ते को [Maestro](https://maestro.dev) flow में बदलता है। अभी सिर्फ़ Android। ECR की अपनी repository और एक paper है, जिसे इन्हीं testers के LocalSend पर रिकॉर्ड किए traces पर मापा गया: डाली गई कोई भी regression हरे पर ख़त्म नहीं हुई, और बदले हुए टेक्स्ट से टूटे 26 में से 25 traces के लिए एक-कदम की repair स्वीकार हुई।

<p align="center">
<a href="https://doi.org/10.5281/zenodo.24565285"><picture><source media="(prefers-color-scheme: dark)" srcset="../../assets/paper-button-dark.svg"><img src="../../assets/paper-button-light.svg" alt="Read the ECR paper on Zenodo" width="250" height="40"></picture></a>
<a href="https://github.com/pierridotite/explore-compile-replay"><picture><source media="(prefers-color-scheme: dark)" srcset="../../assets/ecr-repo-button-dark.svg"><img src="../../assets/ecr-repo-button-light.svg" alt="Open the ECR repository on GitHub" width="250" height="40"></picture></a>
<br>
<sub><a href="https://github.com/pierridotite/explore-compile-replay#paper">cite करें (BibTeX)</a></sub>
</p>

## असली रन

खुले स्रोत के ऐप, कुछ भी जानबूझकर नहीं रखा गया। [LocalSend](https://github.com/localsend/localsend) (Flutter, 100k stars) पर 14 भाषाओं के 20 फ़ोनों ने 69 मिनट में 46 अलग-अलग बग पाए, $4.62 के मॉडल खर्चे में। उनमें एक blocker है: सबसे बड़े टेक्स्ट साइज़ पर स्वीडिश भाषा वाले iPhone SE पर कोई संदेश भेज ही नहीं पाता।

<details>
<summary>तीन रन: LocalSend, AnkiDroid, Flutter के animations का नमूना</summary>

| ऐप | फ़ोन | एजेंटों ने क्या पाया | समय, मॉडल खर्चा |
|---|---|---|---|
| [LocalSend](https://github.com/localsend/localsend) (Flutter, 100k stars) | 20: 10 Android, 10 iOS, 14 भाषाएँ | 46 अलग बग, 1 blocker: सबसे बड़े टेक्स्ट साइज़ पर स्वीडिश iPhone SE पर संदेश भेजना असंभव | 69 मिनट, $4.62 |
| [AnkiDroid](https://github.com/ankidroid/Anki-Android) (Kotlin, 12k stars, release APK) | 10 Android | 43 अलग सुधार, जिनमें 200% फ़ॉन्ट पर आधे कटे answer buttons और तीन भाषाओं में "Get started" अंग्रेज़ी में ही छूटा | 10 मिनट से कम, $4.69 |
| [Flutter के animations का नमूना](https://github.com/flutter/packages/tree/main/packages/animations/example) | 1 Android, 1 iOS | वही टाइपो, दोनों एजेंटों ने अपने-अपने सिर से पाया, और dark mode को अनदेखा करने वाला ऐप | 19 मिनट, $0.47 |

</details>

LocalSend के 46 में से 34 बगों का टेक्स्ट साइज़ या accessibility से कोई लेना-देना नहीं था: टूटे flows, चुपचाप नाकाम होने वाले काम, गायब अनुवाद, टैबलेट layouts। स्क्रीनशॉट, हर नतीजा और उन्हें दोबारा चलाने के कमांड: [docs/examples.md](../../docs/examples.md)।

**अपना ऐप जाँचा?** [उसे इस सूची में जोड़ें](https://github.com/pierridotite/mobile-agent-testers/issues/new?template=show-your-app.yml): ऐप, फ़ोन, agents को क्या मिला, और एक सार्वजनिक लिंक (आपका रन, या ऐप की repository में आपका खोला issue)। जिन ऐप्स का bug उनके डेवलपर्स को रिपोर्ट हुआ है, वे पहले आते हैं। सूची में आने के बाद अपने README में [बैज](../../docs/share.md#the-badge) लगाएँ।

## योगदान

[Issues लेने को तैयार हैं](https://github.com/pierridotite/mobile-agent-testers/issues/9), कुछ [good first issues](https://github.com/pierridotite/mobile-agent-testers/labels/good%20first%20issue) भी: नए personas, दूसरा agent CLI, GitLab CI, अनुवाद। जो लें उस पर टिप्पणी कर दें ताकि दो लोग एक ही चीज़ न बनाएँ। [CONTRIBUTING.md](../../CONTRIBUTING.md) बताता है कि कहाँ से शुरू करें और बिना नेटवर्क कैसे जाँचें। Pull request merge हुआ, या अपने ऐप पर चलाया? [अपना काम दिखाएँ](../../docs/share.md)।

## टीमों के लिए hosted संस्करण (सोच के दौर में)

यहाँ का workflow मुफ़्त, खुला और पूरा रहेगा। मैं टीमों के लिए एक hosted संस्करण पर विचार कर रहा हूँ, निजी ऐपों के साथ: macOS runners शामिल (निजी रिपो पर GitHub हर macOS मिनट को दस गिनता है) और एक web डैशबोर्ड जिससे रिपोर्ट पूरी टीम, प्रोडक्ट मैनेजर समेत, देख सके।

क्या यह आपकी टीम के काम आएगा? [तीन सवालों के जवाब दें](https://github.com/pierridotite/mobile-agent-testers/issues/new?template=teams.yml) या [LinkedIn पर लिखें](https://www.linkedin.com/in/pierre-raffalli/)। अपने ऐप पर चला चुके हैं? [बताएँ क्या मिला और क्या रुकावट बना](https://github.com/pierridotite/mobile-agent-testers/issues/new?template=usage-feedback.yml)।

## Star history

<a href="https://star-history.com/#pierridotite/mobile-agent-testers&Date"><picture><source media="(prefers-color-scheme: dark)" srcset="https://api.star-history.com/svg?repos=pierridotite/mobile-agent-testers&type=Date&theme=dark"><img src="https://api.star-history.com/svg?repos=pierridotite/mobile-agent-testers&type=Date" alt="Star History Chart"></picture></a>

## आभार

[Claude Code](https://docs.claude.com/en/docs/claude-code) ·
[AXe](https://github.com/cameroncooke/axe) ·
[android-emulator-runner](https://github.com/ReactiveCircus/android-emulator-runner)

## योगदानकर्ता

जिन सबने योगदान दिया, उन सबका धन्यवाद। मदद करनी है? [यहाँ से शुरू करें](../../CONTRIBUTING.md)।

<a href="https://github.com/pierridotite/mobile-agent-testers/graphs/contributors"><img src="https://contrib.rocks/image?repo=pierridotite/mobile-agent-testers" alt="Contributors" /></a>

Pierre Raffalli ने बनाया · [LinkedIn](https://www.linkedin.com/in/pierre-raffalli/) · [GitHub](https://github.com/pierridotite) · MIT license

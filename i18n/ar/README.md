<div align="center">

<img src="../../assets/logo.svg" alt="" width="96" height="96">

# mobile-agent-testers

**20 مختبِرًا بالذكاء الاصطناعي على 20 هاتفًا مختلفًا، بالتوازي، على خوادم GitHub المجانية.**

[![Tests](https://github.com/pierridotite/mobile-agent-testers/actions/workflows/tests.yml/badge.svg)](https://github.com/pierridotite/mobile-agent-testers/actions/workflows/tests.yml)
[![Stars](https://img.shields.io/github/stars/pierridotite/mobile-agent-testers?style=flat)](https://github.com/pierridotite/mobile-agent-testers/stargazers)
[![License: MIT](https://img.shields.io/badge/license-MIT-green)](../../LICENSE)
![iOS + Android](https://img.shields.io/badge/platforms-iOS%20%2B%20Android-blue)
![Claude Code plugin](https://img.shields.io/badge/Claude%20Code-plugin-orange)
[![Paper](https://img.shields.io/badge/paper-Explore--Compile--Replay-18181B)](https://doi.org/10.5281/zenodo.24565285)

**[أمثلة](docs/examples.md)** · **[عرض تجريبي للوحة التحكم](https://pierridotite.github.io/mobile-agent-testers/)** · **[مقارنة](../../docs/compare.md)** · **[الأسئلة الشائعة](docs/faq.md)** · **[الشخصيات](../../personas.json)** · **[المساهمة](../../CONTRIBUTING.md)**

<sub>[English](../../README.md) · [简体中文](../zh-CN/README.md) · [日本語](../ja/README.md) · [Español](../es/README.md) · [Português](../pt-BR/README.md) · [Tiếng Việt](../vi/README.md) · [Türkçe](../tr/README.md) · [Deutsch](../de/README.md) · [हिन्दी](../hi/README.md) · [한국어](../ko/README.md) · العربية · [Русский](../ru/README.md) · [Bahasa Indonesia](../id/README.md) · [Italiano](../it/README.md) · [Svenska](../sv/README.md) · [Polski](../pl/README.md) · [Shqip](../sq/README.md)</sub>

<sub>جزء من أدوات اختبار الوكلاء المبنية على ECR: **mobile-agent-testers** · [web-agent-testers](https://github.com/pierridotite/web-agent-testers) · [Explore-Compile-Replay](https://github.com/pierridotite/explore-compile-replay) · [الصفحة الرئيسية](https://pierridotite.github.io/explore-compile-replay/)</sub>

<a href="https://www.linkedin.com/in/pierre-raffalli/"><picture><source media="(prefers-color-scheme: dark)" srcset="../../assets/linkedin-follow-dark.svg"><img src="../../assets/linkedin-follow-light.svg" alt="Follow Pierre Raffalli on LinkedIn" width="250" height="40"></picture></a>
<a href="https://doi.org/10.5281/zenodo.24565285"><picture><source media="(prefers-color-scheme: dark)" srcset="../../assets/paper-button-dark.svg"><img src="../../assets/paper-button-light.svg" alt="Read the ECR paper on Zenodo" width="250" height="40"></picture></a><br>
<a href="https://trendshift.io/repositories/371956?utm_source=trendshift-badge&amp;utm_medium=badge&amp;utm_campaign=badge-trendshift-371956" target="_blank" rel="noopener noreferrer"><img src="https://trendshift.io/api/badge/trendshift/repositories/371956/daily?language=Python" alt="pierridotite%2Fmobile-agent-testers | Trendshift" width="250" height="55"/></a>
<a href="https://trendshift.io/repositories/371956?utm_source=trendshift-badge&amp;utm_medium=badge&amp;utm_campaign=badge-trendshift-371956" target="_blank" rel="noopener noreferrer"><img src="https://trendshift.io/api/badge/trendshift/repositories/371956/daily" alt="pierridotite%2Fmobile-agent-testers | Trendshift" width="250" height="55"/></a>

<sub>هذه الصفحة ترجمة للنسخة الإنجليزية وقد تتأخر عنها؛ المرجع هو [README.md](../../README.md).</sub>

</div>

<p align="center"><a href="../../assets/launch-video.mp4"><img src="../../assets/launch-video.gif" alt="فيديو الإطلاق، 26 ثانية. أولًا، تسجيلات شاشة حقيقية لعشرين مختبِرًا بالذكاء الاصطناعي يستخدمون LocalSend في الوقت نفسه: 10 محاكيات Android و10 محاكيات iOS بأربع عشرة لغة، ويعرض كل هاتف عدد المشكلات التي أبلغ عنها، 103 في المجموع. ثم خريطة لوحة التحكم للتطبيق التجريبي: كل الشاشات، ومسار ملوّن لكل مختبِر، وخطأ يتحول إلى اختبار، ومسار يُعاد تشغيله بلا نموذج. يفتح الفيديو مع الصوت." width="100%"></a><br>
<sub>الهواتف تسجيلات شاشة حقيقية لتشغيل LocalSend؛ والخريطة هي لوحة التحكم على <a href="../../demo-app/">التطبيق التجريبي</a>. <a href="../../assets/launch-video.mp4">الفيديو مع الصوت (MP4)</a> · <a href="../../assets/localsend-20.mp4">الهواتف العشرون، التسجيل الكامل</a> · <a href="../../docs/runs/localsend-20.md">التشغيل، جهازًا جهازًا</a></sub></p>

**باختصار.** لا حاجة إلى كتابة سكربتات اختبار. كل مختبِر هو وكيل Claude Code له محاكي iOS
أو محاكي Android خاص به على GitHub Actions. يتقمّص شخصية (iPhone SE
بالسويدية بأكبر حجم للنص، Pixel 7 بخط 200%، iPad بالألمانية، العربية
من اليمين إلى اليسار...)، ويستخدم تطبيقك كمستخدم جديد (أو يمرّ بالميزة التي
توجّهه إليها) ثم يكتب تقرير أخطاء مع لقطات شاشة. يدعم Flutter وReact Native وExpo وKotlin وSwift الأصليين وKotlin
Multiplatform وCapacitor و.NET MAUI.

**ما ليس عليه.** لا يحل محل اختبارات E2E للدفع أو تسجيل الدخول أو سلامة البيانات: تشغيلات الوكلاء ليست حتمية وقد تكون النتيجة خاطئة، لذا اجعلها غير مانعة في خط CI. لا يضمن التغطية، وليس اختبارًا لأداء تطبيقك أو أمانه، ولا يعمل دون صيانة: الموجزات والمسارات المحفوظة تتبع تطبيقك. [docs/scope.md](../../docs/scope.md)

> [!TIP]
> **هل تختبر موقعًا إلكترونيًا؟** [web-agent-testers](https://github.com/pierridotite/web-agent-testers) يشغّل من Claude Code مختبِرين يتقمّصون شخصيات في متصفحات الحاسوب والهاتف، ويحوّل كل مسار إلى اختبار Playwright.

## البدء السريع

```bash
gh repo create my-testers --public --template pierridotite/mobile-agent-testers --clone
cd my-testers && ./setup.sh           # key pair + secrets + Claude token (Windows: .\setup.ps1)
gh workflow run agent-testers.yml     # demo: 2 Android + 2 iOS testers, ~20 min
bash scripts/collect.sh <run id>      # decrypts reports, writes runs/<id>/SUMMARY.md
```

ثم على تطبيقك أنت:

```bash
gh workflow run agent-testers.yml -f source_repo=you/app -f app_id=com.you.app \
  -f android_personas=anna,malik -f ios_personas=clara,jonas
```

أو دع Claude يجهّزه لك: ‎`/plugin marketplace add pierridotite/mobile-agent-testers`‎، ثم ‎`/plugin install mobile-agent-testers@mobile-agent-testers`‎.

كل المدخلات (البُنى، والتعليمات، وتقارير الأخطاء، والنماذج الأرخص، ووسائط البناء، والفيديو) والأطر المدعومة: [docs/configuration.md](docs/configuration.md).

<details>
<summary>ما يجده التشغيل التجريبي</summary>

في التطبيق التجريبي [11 خطأً مزروعًا عمدًا](../../demo-app/BUGS.md). في [تشغيل واحد](../../docs/runs/)، وجد المختبِرون الأربعة 9 منها (من دقيقتين إلى 7 دقائق لكل وكيل، ونحو 21 دقيقة للتشغيل كله مع البناء)، إضافة إلى مشكلات حقيقية لم يزرعها أحد (زر تحت شريط التنقل في Android، وعدم الاحتفاظ بأي بيانات بعد إعادة التشغيل). استهلاك النموذج: 0.87 دولار للأربعة.

</details>

## التكلفة والوقت والحدود

قيست على وكلاء Sonnet الثلاثين في أكبر تشغيلين منشورين ([LocalSend](../../docs/runs/localsend-20.md)، [AnkiDroid](../../docs/runs/ankidroid-10.md))، مع احتساب كل وكيل:

- **استخدام النموذج لكل هاتف:** الوسيط 0.27 دولار، والمئين التسعون 0.48 دولار، والأعلى 0.56 دولار. منذ تقليص الذاكرة المؤقتة والأدوات في ديسمبر، يكلف وكلاء LocalSend أنفسهم 0.14 دولار لكل وكيل ([صفحة التكلفة](../../docs/runs/cost-2026-12.md)). مع اشتراك Claude يُحتسب ذلك من استخدام خطتك.
- **وقت الوكيل لكل هاتف:** الوسيط 4 دقائق، والمئين التسعون 8 دقائق، إضافة إلى البناء وإقلاع كل جهاز. مشغلات GitHub مجانية للمستودعات العامة؛ في المستودع الخاص تُحتسب دقيقة macOS عشر دقائق.
- **قواعد التوقف:** 400 دور كحد أقصى لكل وكيل، و120 دقيقة لكل مهمة، والمضيفات المذكورة في `block_hosts` محجوبة داخل الهاتف.
- **التشغيلات المكررة:** كلّف تشغيل الشخصيات العشر نفسها مرتين 2.19 $ و2.08 $؛ وأعطت المسارات المحفوظة، عند إعادة تشغيلها على نسخة لم تتغير، ما سجّلته 137 مرة من 140؛ والتقارير التي جاءت من إعداد الاختبار لا من التطبيق: 4 من 103 على LocalSend و17 من 83 على AnkiDroid. أما هل يجد تشغيلان الأخطاء نفسها فلم يُقَس بعد. كل رقم مع تشغيله: [سجل الموثوقية](../../docs/reliability.md) (بالإنجليزية).

ما الذي يتعطل في الغالب، وكيف تظهر كل حالة في صفحة التشغيل بدل أن تمر بصمت: [docs/failure-modes.md](../../docs/failure-modes.md). إعادة تشغيل مسار الوكيل تجريبية: نجح 4 من 10 من المرة الأولى على LocalSend، و0 من 10 على AnkiDroid، حيث توقفها شاشة لا تظهر إلا عند أول تشغيل.

## الأمان والبيانات

يُعامل التطبيق قيد الاختبار على أنه غير موثوق. لا يستطيع كل وكيل إلا استخدام أدوات موجزه (`adb` على محاكيه الخاص الذي يُرمى بعد الاستخدام، وبرنامج لقطات الشاشة، وبرنامج الكتابة) والكتابة تحت `results/` فقط. تُشفَّر التقارير ولقطات الشاشة والمسارات على المشغل بمفتاحك العام؛ ولا يعرض السجل العام إلا الأعداد والحالات. لا يوجد خادم ولا يُضاف شيء إلى تطبيقك. المكونات وحدود الثقة: [docs/architecture.md](../../docs/architecture.md). للإبلاغ عن ثغرة: [SECURITY.md](../../SECURITY.md).

الأداة تختبر نفسها أيضًا: 421 اختبارًا دون اتصال على Python 3.9 و3.13 عند كل push، منها نحو 90 على هذه الحدود (الروابط الرمزية و`..` في الأرشيفات، وكيانات XML، والأسرار التي لا تظهر أبدًا في سطر الأوامر، والأدوات المسموح بها للوكلاء). [docs/self-tests.md](../../docs/self-tests.md)

## اعتماده

1. **في الظل:** شغّله يدويًا أو وفق جدول على بناء إصدار، خارج خط CI لديك. اقرأ التقارير وقرر هل تستحق التكلفة.
2. **الفرز:** احتفظ بالشخصيات التي وجدت مشكلات حقيقية، واكتب موجزًا لميزاتك الأساسية، وحوّل النتائج المؤكدة إلى issues ([scripts/draft_issues.py](../../scripts/draft_issues.py)).
3. **الترجمة وإعادة التشغيل** (Android، تجريبي): الخلل الذي يستحق الحفظ يصبح تدفق [Maestro](https://maestro.dev) يُعاد تشغيله دون نموذج ([docs/replay.md](../../docs/replay.md)).

الإصدارات المدعومة (Python، ومستويات API للمحاكي، وiOS، وXcode، وMaestro، وPlaywright، وClaude Code) وطريقة التحديث: [docs/support.md](../../docs/support.md). لإزالته، احذف المستودع وأسراره؛ تبقى التقارير والنتائج والتدفقات المترجمة قابلة للقراءة دونه ([تكلفة الخروج](../../docs/support.md#exit-cost)).

## ماذا يفعل

تستكشف كل شخصية تطبيقك كمستخدم جديد وتبلّغ عمّا يعترض طريقها، مع لقطات شاشة مرقّمة. ويمكن للتشغيل أيضًا أن يتتبّع ميزة واحدة من أولها إلى آخرها، أو يعيد إنتاج تقرير خطأ، أو يكتب تقرير تحسينات، أو يقارن نسختين، أو يختبر موقعًا على الهواتف. استخدام واحد لكل تشغيل، يُحدَّد بالمدخلات أعلاه.

<details>
<summary>الاستخدامات الستة، واحدًا واحدًا</summary>

| الاستخدام | ما تحصل عليه |
|---|---|
| **الاستكشاف كمستخدمين جدد** (افتراضي) | تحاول كل شخصية بلوغ هدفها وتبلّغ عمّا يعترض طريقها، مع لقطات شاشة مرقّمة. |
| **تشغيل ميزة واحدة من أولها إلى آخرها** | توجّه تعليماتُك كلَّ وكيل عبر آلية كاملة: نقرات، وسحب، وكتابة، وإعادة تشغيل، وروابط عميقة. وجدت [تعليمات AnkiDroid](../../briefs/ankidroid.md) أن حقل الوجه الخلفي لبطاقة جديدة مخفي خلف لوحة المفاتيح. |
| **إعادة إنتاج تقرير خطأ** | يجيب كل هاتف بنعم أو لا أو غير واضح، مع لقطات شاشة ([التعليمات](../../briefs/reproduce.md)). |
| **الحصول على تقرير تحسينات** | أين تردّدت كل شخصية، وماذا توقّعت، وما الذي يجب تغييره أولًا ([التعليمات](../../briefs/improve.md)). |
| **مقارنة نسختين** | الشخصيات نفسها على فرعين أو بنيتين، ثم جدول واحد للأهداف والدرجات والمشكلات ([الطريقة](../../docs/compare-versions.md)). |
| **اختبار موقع على الهواتف** | الشخصيات نفسها في متصفح الهاتف، على أي موقع أو تطبيق ويب. يعمل على خوادم Linux المجانية ([الإعداد](docs/configuration.md)). |

</details>

يعمل أي نموذج متوافق مع Anthropic، من Claude Haiku إلى OpenRouter وDeepSeek وKimi وGLM وMiniMax وQwen؛ وجودة النتائج رهن بقدرة النموذج على قراءة لقطات الشاشة ([docs/cheaper-models.md](../../docs/cheaper-models.md)). أدوات مثل Maestro وAppium تشغّل الاختبارات التي تكتبها أنت؛ أما هؤلاء الوكلاء فيبحثون عمّا لم يفكّر أحد في اختباره ([كيف يُقارَن](../../docs/compare.md)).

## كل الشاشات على خريطة واحدة

<a href="https://pierridotite.github.io/mobile-agent-testers/"><img src="../../assets/dashboard.png" alt="خريطة LocalSend: كل شاشة على هيئة بطاقة، تُقرأ من اليسار إلى اليمين بدءًا من التشغيل، وخط ملوّن لكل مختبِر، وخطوط متقطعة حيث مرّ الروبوت وحده، ونظرة عامة على اليمين" width="100%"></a>

كل شاشة بلغها المختبِرون، مع مسار كل واحد منهم بلونه الخاص وخريطة حرارية لأماكن النقر. اختر جهازًا من قائمة Device لترى الشاشات بشكله (هاتف أو جهاز لوحي) وخريطته الحرارية الخاصة. علّق على شاشة، أو حوّل ما فيها من خلل إلى فحص.

<p align="center"><a href="https://pierridotite.github.io/mobile-agent-testers/"><picture><source media="(prefers-color-scheme: dark)" srcset="../../assets/demo-try-dark.svg"><img src="../../assets/demo-try-light.svg" alt="جرّب العرض التجريبي المباشر في متصفحك" width="190" height="54"></picture></a></p>

على تشغيلك أنت: ‎`python3 scripts/dashboard.py runs/<id>`‎. يعمل على جهازك ولا تغادره النتائج أبدًا ([docs/dashboard.md](../../docs/dashboard.md)).

## كل خطأ يصبح اختبارًا

المختبِر الذي يجد خطأً سلك مسارًا ما كان لأي سكربت أن يكتبه. يحتفظ كل مختبِر على Android بهذا المسار في أثر (trace)، وتُسمّى كل نقرة باسم العنصر الذي تحت الإصبع. ومع ‎`-f replay_path=true`‎ يُعاد تشغيل المسار على الهاتف نفسه بعد الوكيل مباشرة، بلا نموذج. والفحص المضاف على الخريطة يجعل الخطأ جزءًا من الاختبار: تقول الإعادة ‎`bug`‎ ما دام موجودًا و‎`fixed`‎ حين يزول ([docs/replay.md](../../docs/replay.md)).

تتبع الآثار صيغة Explore-Compile-Replay (ECR)، وهي صيغتي المفتوحة التي تحوّل مسار الوكيل إلى تدفّق [Maestro](https://maestro.dev). على Android فقط حاليًا. لـECR مستودعه الخاص وورقة بحثية قاست أداءه على LocalSend بآثار سجّلها هؤلاء المختبرون: لم ينتهِ أي تراجع مُدخَل باللون الأخضر، وقُبل إصلاح من خطوة واحدة لـ25 من أصل 26 أثرًا تعطّلت بسبب نص أُعيدت صياغته.

<p align="center">
<a href="https://doi.org/10.5281/zenodo.24565285"><picture><source media="(prefers-color-scheme: dark)" srcset="../../assets/paper-button-dark.svg"><img src="../../assets/paper-button-light.svg" alt="Read the ECR paper on Zenodo" width="250" height="40"></picture></a>
<a href="https://github.com/pierridotite/explore-compile-replay"><picture><source media="(prefers-color-scheme: dark)" srcset="../../assets/ecr-repo-button-dark.svg"><img src="../../assets/ecr-repo-button-light.svg" alt="Open the ECR repository on GitHub" width="250" height="40"></picture></a>
<br>
<sub><a href="https://github.com/pierridotite/explore-compile-replay#paper">استشهد بها (BibTeX)</a></sub>
</p>

## تشغيلات حقيقية

تطبيقات مفتوحة المصدر، دون زرع أي شيء. على [LocalSend](https://github.com/localsend/localsend) (Flutter، 100 ألف نجمة)، وجدت 20 هاتفًا بأربع عشرة لغة 46 خطأً مختلفًا في 69 دقيقة، مقابل 4.62 دولار من استهلاك النموذج. أحدها خطأ معطِّل: على iPhone SE بالسويدية بأكبر حجم للنص، لا يمكنك إرسال رسالة نصية إطلاقًا.

<details>
<summary>التشغيلات الثلاثة: LocalSend وAnkiDroid ومثال الحركات في Flutter</summary>

| التطبيق | الهواتف | ما وجده الوكلاء | الوقت، استهلاك النموذج |
|---|---|---|---|
| [LocalSend](https://github.com/localsend/localsend) (Flutter، 100 ألف نجمة) | 20: 10 Android و10 iOS، 14 لغة | 46 خطأً مختلفًا، منها خطأ معطِّل واحد: على iPhone SE بالسويدية بأكبر حجم للنص، لا يمكنك إرسال رسالة نصية إطلاقًا | 69 دقيقة، 4.62 دولار |
| [AnkiDroid](https://github.com/ankidroid/Anki-Android) (Kotlin، 12 ألف نجمة، ملف APK للإصدار) | 10 Android | 43 مشكلة مختلفة، منها أزرار إجابة مقطوعة إلى النصف بخط 200% و"Get started" باقية بالإنجليزية في ثلاث لغات | أقل من 10 دقائق، 4.69 دولار |
| [مثال الحركات في Flutter](https://github.com/flutter/packages/tree/main/packages/animations/example) | 1 Android و1 iOS | الخطأ الإملائي نفسه، أبلغ عنه الوكيلان كلٌّ على حدة، وتطبيق يتجاهل الوضع الداكن | 19 دقيقة، 0.47 دولار |

</details>

من أخطاء LocalSend الستة والأربعين، 34 خطأً لا علاقة لها بحجم النص أو بإمكانية الوصول: تدفّقات معطّلة، وإخفاقات صامتة، وترجمات ناقصة، وتخطيطات الأجهزة اللوحية. لقطات الشاشة، وكل النتائج، والأوامر لإعادة تشغيلها: [docs/examples.md](docs/examples.md).

**اختبرت تطبيقك؟** [أضفه إلى هذه القائمة](https://github.com/pierridotite/mobile-agent-testers/issues/new?template=show-your-app.yml): التطبيق، والهواتف، وما وجده الوكلاء، ورابط عام (تشغيلك، أو المشكلة التي فتحتها في مستودع التطبيق). التطبيقات التي أُبلغ عن خطأ فيها لمطوّريها تأتي أولًا. بعد إدراجه، ضع [الشارة](../../docs/share.md#the-badge) في ملف README الخاص بك.

## المساهمة

[مهام جاهزة لمن يأخذها](https://github.com/pierridotite/mobile-agent-testers/issues/9)، وبعضها [مناسب للمبتدئين](https://github.com/pierridotite/mobile-agent-testers/labels/good%20first%20issue): شخصيات جديدة، وواجهة سطر أوامر أخرى للوكيل، وGitLab CI، وترجمات. علّق على المهمة التي تأخذها كي لا يبني شخصان الشيء نفسه. يوضّح [CONTRIBUTING.md](../../CONTRIBUTING.md) من أين تبدأ كل مهمة وكيف تختبرها دون اتصال. دُمج لك طلب سحب، أو شغّلته على تطبيقك؟ [اعرض عملك](../../docs/share.md).

## نسخة مستضافة للفرق (قيد الاستكشاف)

يبقى سير العمل هنا مجانيًا ومفتوح المصدر وكاملًا. أنا أستكشف نسخة مستضافة للفرق ذات التطبيقات الخاصة: تشمل خوادم macOS (في المستودع الخاص، يحسب GitHub كل دقيقة macOS بعشر دقائق) ولوحة تحكم على الويب لمشاركة التقارير مع الفريق كله، بمن فيهم مديرو المنتجات.

هل يفيد ذلك فريقك؟ [أجب عن ثلاثة أسئلة](https://github.com/pierridotite/mobile-agent-testers/issues/new?template=teams.yml) أو [راسلني على LinkedIn](https://www.linkedin.com/in/pierre-raffalli/). شغّلته من قبل على تطبيقك؟ [أخبرني بما وجده وما الذي اعترض طريقك](https://github.com/pierridotite/mobile-agent-testers/issues/new?template=usage-feedback.yml).

## تاريخ النجوم

<a href="https://star-history.com/#pierridotite/mobile-agent-testers&Date"><picture><source media="(prefers-color-scheme: dark)" srcset="https://api.star-history.com/svg?repos=pierridotite/mobile-agent-testers&type=Date&theme=dark"><img src="https://api.star-history.com/svg?repos=pierridotite/mobile-agent-testers&type=Date" alt="Star History Chart"></picture></a>

## شكر وتقدير

[Claude Code](https://docs.claude.com/en/docs/claude-code) ·
[AXe](https://github.com/cameroncooke/axe) ·
[android-emulator-runner](https://github.com/ReactiveCircus/android-emulator-runner)

## المساهمون

شكرًا لكل من ساهم. تريد المساعدة؟ [ابدأ من هنا](../../CONTRIBUTING.md).

<a href="https://github.com/pierridotite/mobile-agent-testers/graphs/contributors"><img src="https://contrib.rocks/image?repo=pierridotite/mobile-agent-testers" alt="Contributors" /></a>

صنعه Pierre Raffalli · [LinkedIn](https://www.linkedin.com/in/pierre-raffalli/) · [GitHub](https://github.com/pierridotite) · رخصة MIT

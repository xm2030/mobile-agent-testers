# أمثلة تطبيقية

[English](../../../docs/examples.md) · [简体中文](../../zh-CN/docs/examples.md) · [日本語](../../ja/docs/examples.md) · [Español](../../es/docs/examples.md) · [Português](../../pt-BR/docs/examples.md) · [Tiếng Việt](../../vi/docs/examples.md) · [Türkçe](../../tr/docs/examples.md) · [Deutsch](../../de/docs/examples.md) · [हिन्दी](../../hi/docs/examples.md) · [한국어](../../ko/docs/examples.md) · العربية · [Русский](../../ru/docs/examples.md) · [Bahasa Indonesia](../../id/docs/examples.md) · [Italiano](../../it/docs/examples.md) · [Svenska](../../sv/docs/examples.md) · [Polski](../../pl/docs/examples.md) · [Shqip](../../sq/docs/examples.md)

تشغيلات حقيقية على تطبيقات مفتوحة المصدر، دون زرع أي شيء. كل رقم مأخوذ من [التشغيلات](../../../docs/runs/)، حيث يُسرد كل تقرير جهازًا جهازًا.

## ليست إمكانية الوصول وحدها

يعطي النص الكبير أكثر لقطات الشاشة لفتًا للنظر، لكنه جزء صغير مما يبلّغ عنه الوكلاء. لكل شخصية هدف ("إنهاء مهمة واحدة دون الإنجليزية"، "ملء كل حقل نصي بأحرف تركية ورموز تعبيرية ونص طويل جدًا"، "مغادرة التطبيق في منتصف العمل ثم العودة") وتحاول بلوغه كمستخدم جديد، فيبلّغ الوكلاء عن كل ما يعترض الطريق:

- **تدفّقات معطّلة وإخفاقات صامتة**: قائمة أجهزة تظل تُحمَّل إلى الأبد ولا تقول أبدًا إنه لم يُعثر على شيء (12 هاتفًا من 20)، وإرسال فاشل لا يقول إلا "Error"، ونافذة حوار تنتظر إلى الأبد حين لا يستجيب عنوان، ونافذة نص تتخلّص مما كتبته بعد نقرة طائشة واحدة.
- **الإعداد الأولي والأذونات**: يمنع AnkiDroid إكمال الإعداد حتى تمنحه صلاحية الوصول إلى كل الملفات من صفحة في النظام، دون أي شرح (8 من وكلائه العشرة).
- **الترجمات**: "Get started" باقية بالإنجليزية على هواتف بالبرتغالية والإسبانية واليابانية، وتبويب # يحمل اسم "Jogo da velha" (لعبة إكس أو) بالبرتغالية، وأحجام مكتوبة "B 14" بالعربية، وتواريخ بصيغة ISO بدل صيغة الهاتف، وسياسة خصوصية بالإنجليزية فقط.
- **النصوص**: خطأ إملائي في المثال الرسمي لـ Flutter، ورسالة نصية تُحسب "Files: 1"، و"#16 #15" على الشاشة الرئيسية دون أي شرح.
- **الأجهزة**: أجهزة لوحية تعرض تخطيط الهاتف في عمود ضيّق، ولوحة المفاتيح فوق Cancel وConfirm، وشريط التنقل في Android فوق آخر عناصر القائمة، وتطبيق يتجاهل الوضع الداكن.
- **البيانات**: لا شيء يُحفظ بعد إعادة التشغيل (في التطبيق التجريبي).

في LocalSend، 34 من الأخطاء الستة والأربعين لا علاقة لها بحجم النص أو بإمكانية الوصول. وينتهي كل تقرير أيضًا برأي الشخصية ودرجة من 10 (هل ستحتفظ بالتطبيق؟)، فيُظهر التشغيل أين يضيع المستخدمون الجدد، لا ما هو معطّل فحسب.

## تطبيق LocalSend: 20 وكيلًا، 20 جهازًا، 14 لغة

<p align="center"><img src="../../../assets/real-findings-localsend-20.png" alt="أربع شاشات من LocalSend تظهر فيها خطوط التجاوز في Flutter، كل منها مؤطّر بالأحمر: Pixel 7 بنص 200% حيث تتجاوز أزرار Send الستة كلها حدودها، وiPhone SE بالسويدية بأكبر حجم للنص حيث تتجاوز نافذة الرسالة حدودها بـ 149 بكسل فتخفي حقل النص وزر Confirm، وiPad Air بالألمانية حيث يتجاوز زر الإضافة بطاقته بـ 114 بكسل، وiPhone SE بالفرنسية بحجم النص الافتراضي حيث يتجاوز صف حدوده بـ 28 بكسل" width="100%"></p>

تطبيق [LocalSend](https://github.com/localsend/localsend) مكتوب بـ Flutter وله 100 ألف نجمة. ما وجده الوكلاء:

- على iPhone SE بالسويدية بأكبر حجم للنص في iOS: تتجاوز نافذة الرسالة حدودها بـ 149 بكسل، فيخرج حقل النص وزر Confirm من الشاشة ولا يمكنك إرسال نص إطلاقًا.
- على Pixel 7 بخط 200% في Android: تتجاوز أزرار Send الستة كلها حدودها وتقطع تسمياتها إلى النصف. والأمر نفسه على iPhone 16 Plus بالإيطالية عند أول حجم لإمكانية الوصول.
- على iPad Air بالألمانية مع نص كبير: تمتد "Hinzufügen" بـ 114 بكسل خارج بطاقتها، وتنكسر قيم الإعدادات في منتصف الكلمة.
- على iPhone SE بالفرنسية بحجم النص الافتراضي: تتجاوز "Recevoir via un lien" حدودها بـ 28 بكسل وتخفي مربع اختيار.
- على Pixel Tablet بالإسبانية: تغطي لوحة المفاتيح زرَّي Cancel وConfirm في نافذة العنوان.
- عند فشل الإرسال اليدوي لا تظهر إلا كلمة "Error" أو "Erreur" أو "Fehler" أو "エラー" أو "Hata" أو "Erro"، دون أي سبب. وعلى iOS، يترك العنوان الذي لا يستجيب نافذة الحوار منتظرة دون إظهار أي تقدّم (ثلاثة وكلاء).

103 تقارير في المجموع (1 معطِّل، و15 كبيرة). بعد تجميعها يدويًا، صارت 46 خطأً مختلفًا، رأى معظمها هاتف واحد فقط:

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="../../../assets/bugs-per-phone-dark.svg">
  <img src="../../../assets/bugs-per-phone-light.svg" alt="29 من أخطاء LocalSend الستة والأربعين رآها هاتف واحد فقط، ومنها الخطأ المعطِّل الوحيد. ورأى هاتفان 6 أخطاء، و3 هواتف 6 أخطاء، وخطأ واحد لكل من 4 و5 و6 و10 و12 هاتفًا: أزرار الإرسال المتجاوزة لحدودها مع النص الكبير، وأزرار أيقونات بلا تسمية لإمكانية الوصول، وإرسال فاشل لا يقول إلا Error، وقيم إعدادات مقطوعة في منتصف الكلمة، وقائمة أجهزة تظل تُحمَّل إلى الأبد. لم يرَ أيَّ خطأ أكثر من 12 هاتفًا من العشرين." width="100%">
</picture>

69 دقيقة من البداية حتى آخر تقرير (تشغّل الخطة المجانية 5 مهام macOS في وقت واحد)، و4.62 دولار من استهلاك النموذج للعشرين. كل تقرير، جهازًا جهازًا: [docs/runs/localsend-20.md](../../../docs/runs/localsend-20.md). شغّله بنفسك:

```bash
gh workflow run agent-testers.yml -f source_repo=localsend/localsend -f app_dir=app \
  -f app_id=org.localsend.localsend_app -f android_personas=all -f ios_personas=all -f record_video=true
```

## تطبيق AnkiDroid: عشرة وكلاء، مباشرة من ملف APK للإصدار

<p align="center"><img src="../../../assets/real-findings-ankidroid.png" alt="أربع شاشات من AnkiDroid، كل مشكلة مؤطّرة بالأحمر: Pixel 7 بنص 200% حيث أزرار Again وHard وGood وEasy مقطوعة إلى النصف (معروضة مكبّرة)، وصفحة الإحصاءات على الهاتف نفسه حيث تخرج الأسطر عن الحافة اليمنى، وشاشة الترحيب بالبرتغالية واليابانية حيث ما زال زر Get started بالإنجليزية" width="100%"></p>

تطبيق [AnkiDroid](https://github.com/ankidroid/Anki-Android) مكتوب بـ Kotlin وله 12 ألف نجمة. عشرة وكلاء على عشرة محاكيات Android، من ملف APK لإصداره على GitHub، دون بناء:

- على Pixel 7 بخط 200% في Android: أزرار Again / Hard / Good / Easy مقطوعة إلى النصف، ونص الإحصاءات يخرج عن الحافة اليمنى. ووجد وكيل ثانٍ الأزرار ما زالت مقطوعة في إصدار 2.26 alpha، في الصفّين كليهما حين يكون خيار "Show large answer buttons" مفعّلًا.
- تقول شاشة الترحيب "Get started" بالإنجليزية على أجهزة مضبوطة على البرتغالية والإسبانية واليابانية، بينما بقية الشاشة مترجمة (ثلاثة وكلاء، كلٌّ على حدة).

83 تقريرًا، تتجمّع في 43 مشكلة مختلفة (اثنتان منها مصدرهما WebView النظام القديم في صور محاكي Android 10 و11، لا التطبيق). أقل من 10 دقائق من البداية حتى آخر تقرير، و4.69 دولار من استهلاك النموذج للعشرة. كل تقرير: [docs/runs/ankidroid-10.md](../../../docs/runs/ankidroid-10.md). شغّله بنفسك:

```bash
gh workflow run agent-testers.yml -f app_dir=. -f app_id=com.ichi2.anki -f brief=briefs/ankidroid.md \
  -f android_build="curl -fsSL -o anki.apk https://github.com/ankidroid/Anki-Android/releases/download/v2.25.3/AnkiDroid-2.25.3-full-universal.apk" \
  -f apk_path=anki.apk -f android_personas=all -f ios_personas=none -f block_hosts="ankiweb.net www.google-analytics.com"
```

## المثال الرسمي للحركات في Flutter

<p align="center"><img src="../../../assets/real-finding-flutter.png" alt="هاتفان على الشاشة نفسها من تطبيق أمثلة الحركات في Flutter، Pixel 7 وiPhone SE بالفرنسية، مع إحاطة العنوان Streamling your courses بدائرة: أبلغ الوكيلان كلاهما عن هذا الخطأ الإملائي كلٌّ على حدة" width="100%"></p>

في [التطبيق المثال في flutter/packages](https://github.com/flutter/packages/tree/main/packages/animations/example)، أبلغ وكيل على Pixel 7 وآخر على iPhone SE بالفرنسية، كلٌّ على حدة، عن الخطأ الإملائي نفسه، "Streamling your courses" ([السطر 110](https://github.com/flutter/packages/blob/main/packages/animations/example/lib/shared_axis_transition.dart#L110))، ولاحظ وكيل Android أن التطبيق يتجاهل الوضع الداكن. 19 دقيقة، و0.47 دولار من استهلاك النموذج.

شغّلته على تطبيقك؟ [شارك ما وجده](https://github.com/pierridotite/mobile-agent-testers/issues/new?title=Finding:%20) فيُضاف إلى [التشغيلات](../../../docs/runs/). وإن كنت تشرف على أحد هذه التطبيقات وترى أن إحدى النتائج خاطئة، فافتح مشكلة لتُصحَّح ويُعاد التشغيل.

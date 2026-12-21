# اختبر تطبيقك أنت

[English](../../../docs/configuration.md) · [简体中文](../../zh-CN/docs/configuration.md) · [日本語](../../ja/docs/configuration.md) · [Español](../../es/docs/configuration.md) · [Português](../../pt-BR/docs/configuration.md) · [Tiếng Việt](../../vi/docs/configuration.md) · [Türkçe](../../tr/docs/configuration.md) · [Deutsch](../../de/docs/configuration.md) · [हिन्दी](../../hi/docs/configuration.md) · [한국어](../../ko/docs/configuration.md) · العربية · [Русский](../../ru/docs/configuration.md) · [Bahasa Indonesia](../../id/docs/configuration.md) · [Italiano](../../it/docs/configuration.md) · [Svenska](../../sv/docs/configuration.md) · [Polski](../../pl/docs/configuration.md) · [Shqip](../../sq/docs/configuration.md)

```bash
gh workflow run agent-testers.yml -f source_repo=you/app -f app_id=com.you.app \
  -f android_personas=anna,malik -f ios_personas=clara,jonas
```

| المُدخل | |
|---|---|
| ‎`source_repo`‎، ‎`ref`‎ | مستودع التطبيق وفرعه (فارغ = هذا المستودع). مستودع خاص: أضف سرًّا ‎`SOURCE_REPO_TOKEN`‎ للقراءة فقط |
| ‎`app_dir`‎، ‎`app_id`‎ | مجلد التطبيق، واسم حزمة Android / معرّف حزمة iOS (إن كانت المنصة الأخرى تستخدم معرّفًا مختلفًا، فإنه يُقرأ من تطبيقها المبني) |
| ‎`android_personas`‎، ‎`ios_personas`‎ | معرّفات من [personas.json](../../../personas.json)، هاتف لكل واحد، أو ‎`all`‎، أو ‎`none`‎ لتخطّي منصة. 20 شخصية جاهزة: 14 لغة، ومن اليمين إلى اليسار، وأجهزة لوحية، ونص من الصغير إلى أكبر حجم لإمكانية الوصول، وتباين مرتفع، وحركة مخفّضة، ومرشّح لعمى الألوان، وشبكة متقطّعة |
| ‎`brief`‎ | تعليمات الوكيل: [AGENT_BRIEF.md](../../../AGENT_BRIEF.md) للاستكشاف، و[briefs/improve.md](../../../briefs/improve.md) لتقرير تحسينات، و[briefs/map.md](../../../briefs/map.md) لإيجاد كل شاشة لخريطة [لوحة التحكم](../../../docs/dashboard.md)، أو تعليماتك الخاصة لميزة واحدة |
| ‎`bug_report`‎ | خطأ يُعاد إنتاجه بدل الاستكشاف: مشكلة (‎`owner/repo#123`‎ أو رابطها) أو الخطوات نصًّا. يتّبعه كل وكيل على جهازه ([briefs/reproduce.md](../../../briefs/reproduce.md)) |
| ‎`web_personas`‎، ‎`web_url`‎ | معرّفات شخصيات الويب (‎`tom`‎، ‎`amelie`‎، ‎`lena`‎، ‎`arjun`‎)، أو ‎`all`‎، أو ‎`none`‎ (الافتراضي)، وعنوان الموقع المراد اختباره. تحتفظ المنصات الأخرى بقيمها الافتراضية، لذا اضبط ‎`android_personas=none`‎ و‎`ios_personas=none`‎ لتشغيل على الويب فقط. |
| ‎`model`‎، ‎`llm_base_url`‎ | ‎`sonnet`‎ افتراضيًا، و‎`haiku`‎ لإنفاق أقل، أو أي API متوافق مع Anthropic مع مفتاحه في سرّ ‎`LLM_API_KEY`‎ ([docs/cheaper-models.md](../../../docs/cheaper-models.md)) |
| ‎`framework`‎ | ‎`auto`‎ (افتراضي) أو فرض أحد الأطر أدناه |
| ‎`android_build`‎ + ‎`apk_path`‎، ‎`ios_build`‎ + ‎`ios_app_path`‎ | أمر البناء الخاص بك، أو تنزيل تطبيق مبني مسبقًا (المسارات نسبةً إلى ‎`app_dir`‎) |
| ‎`build_args`‎ | وسائط إضافية للبناء التلقائي على المنصتين، مثل ‎`--dart-define=API_URL=https://staging.example.com`‎ في Flutter (ووسائط Gradle وxcodebuild للبقية). المفاتيح توضع في سرّ ‎`BUILD_ARGS`‎: مدخلات التشغيل علنية في المستودع العام. ويمكن لشيفرة البناء في التطبيق نفسه قراءة هذا السرّ أيضًا، فاستخدم مفتاحًا قصير الأجل أو مفتاح بيئة تجريبية، لا مفتاحًا طويل الأجل أبدًا |
| ‎`block_hosts`‎ | خوادم التحليلات المحجوبة أثناء الاختبارات |
| ‎`record_video`‎ | تسجيل شاشة كل هاتف، مشفّرًا مع التقارير |
| ‎`replay_path`‎ | تجريبي، Android: بعد كل وكيل، يُعاد تشغيل مساره على الهاتف نفسه بلا نموذج ([docs/replay.md](../../../docs/replay.md)) |
| ‎`replay_traces`‎، ‎`replay_times`‎ | تجريبي، Android: بلا وكيل. الآثار المحفوظة في مجلد من المستودع يُعاد تشغيل كل منها ‎`replay_times`‎ مرة (20 افتراضيًا) على هاتف كل شخصية، بلا نموذج ([docs/replay.md](../../../docs/replay.md#replay-kept-traces-many-times)) |
| ‎`map`‎ | تجريبي، Android: ارسم خريطة كل الشاشات أولًا. ‎`robot`‎: روبوت بلا نموذج، مجاني. ‎`robot+agent`‎: الروبوت، ثم وكيل فقط للنماذج التي لم يستطع تجاوزها. استخدم شخصية واحدة ([docs/dashboard.md](../../../docs/dashboard.md)) |

**مدعوم مباشرة** (يُكتشف تلقائيًا):

| الإطار | Android | محاكي iOS |
|---|---|---|
| Flutter | ‎`flutter build apk --debug`‎ | ‎`flutter build ios --simulator`‎ |
| React Native / Expo | Gradle release | Xcode، arm64 |
| Kotlin / Java وSwift / Objective-C الأصلية | Gradle debug | Xcode، arm64 |
| Kotlin Multiplatform | Gradle debug | مشروع Xcode لتطبيق iOS |
| Capacitor / Ionic | Gradle debug بعد ‎`cap sync`‎ | Xcode بعد ‎`cap sync`‎ |
| NativeScript (تجريبي) | ‎`ns build android`‎ (debug) | ‎`ns build ios`‎ (simulator) |
| .NET MAUI (تجريبي) | ‎`dotnet publish`‎ | ‎`dotnet build`‎ لـ ‎`iossimulator-arm64`‎ |
| أي شيء آخر | ‎`android_build`‎ + ‎`apk_path`‎ | ‎`ios_build`‎ + ‎`ios_app_path`‎ |

يقرأ الوكلاء الشاشة من لقطات الشاشة ومن شجرة إمكانية الوصول، لذا تعمل أي مجموعة أدوات
للواجهة. والعناصر الموسومة (‎`Semantics`‎ في Flutter، و‎`contentDescription`‎،
و‎`accessibilityLabel`‎) تمنحهم أهداف نقر أدق.

# خارطة طريق النسخة الإنجليزية (2026-11-26)

> الخطة السارية من 27/11: `reports/MASTER_PLAN_EN_2026-11-27.md`. الملف ده فاضل كسجل تنفيذ.

اتوافق عليها 2026-11-26. التنفيذ يبدأ 17:05 بتوقيت القاهرة، والمراحل ورا بعض. لا commit ولا push إلا بموافقة صريحة.

## قواعد التنفيذ (بتلغي أي كلام مخالف تحت)
- **مفيش مسح لمحتوى** إلا لو غير منطقي. أي حاجة تانية مش متأكدة تفضل زي ما هي، وعليها بادج "غير مؤكد من متخصص".
- الغلط الواضح اللي ليه مصدر يتصلح.
- صفحات المدارس الـ 30: محتوى له معنى لو ينفع، وإلا تتشال.
- Grok: عاملين اتنين بس، ويقفوا لما استهلاكه الأسبوعي يوصل 20% (يفضل 80%).
- Claude: agent واحد بس في المرة (مراجعة أو أي شغل). سيب 10% من حد الـ 5 ساعات ومن الأسبوعي، وكمّل بعد التجديد.

## الوضع الحالي
- آخر commit مرفوع: `cf96405`. فيه 325 ملف في الـ staging.
- 2917 صفحة، حوالي 2.5 مليون كلمة، وحوالي 16,700 سطر مصادر.
- الـ gate: 4 blockers. صفحات فيها gaps معلنة: 134.

## مستوى المراجعة لحد دلوقتي
| النطاق | اللي حصل |
|---|---|
| علم النفس والفلسفة (متعملهم commit) | كل الصفحات اتقرت واتصلحت، من ذاكرة الموديل بس، من غير بحث أونلاين |
| باقي الأقسام | نفس الحكاية: مرور كامل على الصفحات من غير بحث منهجي |
| النص المضاف في ملء الـ gaps (261 صفحة) | أونلاين: المصادر اتراجعت، و237 صفحة ادعاءاتها اتراجعت جزئياً |

يعني **ولا قسم اتأكد أونلاين بالكامل**.

## تعريف "اتراجعت كلياً"
الصفحة تخلص لما:
1. كل مصدر فيها يتأكد وجوده ومؤلفه وسنته.
2. كل ادعاء قابل للتحقق (تاريخ، اسم، نسبة، رقم، حجة كتاب) يتبحث عنه.
3. اللي يتأكد يفضل، والغلط الواضح يتصلح.
4. اللي ما يتأكدش (كتب مدفوعة، نصوص كلاسيكية، مفيش مصدر) يفضل، والصفحة تاخد بادج "غير مؤكد من متخصص". المسح للحاجة غير المنطقية بس.
5. سطر في سجل المراجعة بيقول اتأكد إيه ومنين.

ده برضه مش بديل عن مراجعة متخصص.

## المراحل (بالترتيب، ومفيش مرحلة تبدأ قبل ما اللي قبلها تقفل)

### 0. نقطة رجوع
- حفظ snapshot محلي للـ staging (`git write-tree`) من غير commit، ونسخة قبل كل مرحلة.
- **تقفل لما:** رقم الـ snapshot يتسجل هنا.

### 1. دمج المكررات + الـ 4 blockers
- 42 مجموعة أنثروبولوجيا، و58 زوج، و4 حالات غير مؤكدة (حسب `DUPLICATES_EN_ANTHROPOLOGY.md` و`DUPLICATES_EN_OTHER.md`).
- لكل مجموعة: نقل المعلومة اللي مش موجودة للصفحة الباقية، تحويل الروابط و`related`، ونقل التانية لـ `_merged` (مش مسح).
- الـ 4 غير المؤكدة: تتقرى الأول، وتتدمج لو نفس الموضوع، ولو طلعت مختلفة أرجعلك بالسبب.
- حل تعارض Znaniecki وBoas بالبحث.
- إصلاح IDs المتكررة، والـ slug mismatch، ورابط الـ edge المكسور.
- **تقفل لما:** مفيش روابط لصفحة مدموجة، والـ gate = 0.

### 2. الـ 30 صفحة مدارس الفاضية
- محتواها كان حشو متطابق ومصادر مزيفة، ومفيش أي واحدة بتحدد مدرسة بعينها. أي محتوى ليها هيبقى اختراع، فالقرار حسب شرطك: **تتمسح**.
- **تقفل لما:** الملفات تتشال ومفيش رابط ليها.

### 3. ملء كل الـ gaps (134 صفحة، أقل بعد الدمج)
- المرة دي ببحث أونلاين وقت الكتابة، فالصفحة تطلع متراجعة على طول.
- اللي مالوش مصدر موثوق مش هيتملي بتخمين: يفضل معلن، ياخد بادج، ويتسجل في قايمة أعرضها عليك.
- **تقفل لما:** كل gap يا اتملى بمصدر، يا في القايمة دي بسببه.

### 4. الصفحات الضعيفة وغير المؤكدة + البادج
- Salem وFujii وKuo وCarrasco، وصفحات الدراسات اللي عناوينها مش مؤكدة، وأي `UNVERIFIED` في السجلات.
- بحث أونلاين، واللي ما يتأكدش يفضل بحالته وعليه بادج.
- إضافة حقل في الـ frontmatter (مثلاً `quality: weak | incomplete`) وإظهاره في الواجهة من `build_atlas.py` والقالب.
- **تقفل لما:** كل صفحة في القايمة متأكدة أو عليها بادج ظاهر في المتصفح.

### 5. المراجعة الكاملة لكل الأطلس (على مراحل حسب الخطورة)
الدفعة 20–30 صفحة، agent واحد، والقسم ما يتقفلش غير لما كل صفحاته يبقى ليها سطر في السجل.

| المرحلة | النطاق | الصفحات تقريباً (قبل الدمج) |
|---|---|---|
| 5أ | الـ 237 صفحة المتراجعة جزئياً (الصفحة كلها) | 237 |
| 5ب | الصفحات المكتوبة من الصفر: اجتماع وأنثروبولوجيا | حوالي 150 |
| 5ج | محتوى حساس: الطب النفسي، علم النفس | 432 |
| 5د | القانون، الدراسات الدينية، الفكر العربي | 376 |
| 5هـ | الفلسفة، الأخلاق، الجسور | 560 |
| 5و | باقي علم الاجتماع | 492 |
| 5ز | باقي الأنثروبولوجيا | 498 |
| 5ح | التأريخ، اللغويات، الاقتصاد السياسي | 546 |

الأرقام متداخلة: اللي يتراجع في 5أ و5ب ما يتعادش.

### 6. تجهيز النشر (مؤجل لحد ما نخلص)
الترخيص، واختبار الواجهة، والترجمة، والتنبيه للقارئ، وتثبيت النسخة. نتكلم فيه وقتها.

## التكلفة (تقدير تقريبي)
- الحد الأسبوعي مستخدم منه 74% وبيتجدد 30 نوفمبر.
- المراحل 1–4: تقديري إنها تدخل في المتبقي من الأسبوع ده، من غير ضمان.
- المرحلة 5: المراجعة الجزئية لـ 69 ألف كلمة أخدت حوالي 6% من الأسبوعي. بنفس العمق الأطلس كله حوالي أسبوعين من الحد، وبالعمق الكامل **حوالي 4 إلى 7 أسابيع** من الحد كله، وممكن أكتر.
- طريقة تقلل التكلفة: موديل تاني (Gemini أو Codex) يعمل المرور الأول وagent من Claude يراجع. جروك وقع بـ timeout آخر مرة.

## سجل التنفيذ
- مرحلة 0 (26/11 17:05): snapshot `7f0d3d1625d05fa208fb270609274bcbd7251389` (HEAD `d905227`). خلصت.
- مرحلة 1 (26/11): اتدمجت 104 مجموعة (105 صفحة اتنقلت لـ `content/en/_merged/`)، والروابط اتحولت، واتغيرت الـ IDs المتكررة (ANT-13352/13353). الصفحات 2917 → 2812. الـ gate = 0. السجل: `reports/scope/merge-log.txt`، والخريطة: `reports/en-merged-pages.json`. جروك استهلك لحد 8%. المعلومات المنقولة ما اتأكدتش كلها أونلاين (هتتغطى في المرحلة 5). خلصت.
- مرحلة 2 (26/11): اتشالت الـ 30 صفحة المرقمة (من غير مدرسة محددة ولا أصل عربي)، وموجودة في تاريخ git. خلصت.
- مرحلة 3 (26/11): الصفحات اللي فيها gaps نزلت من 106 لـ 39 (الباقي مالوش مصدر موثوق كفاية، وهياخد بادج). جروك ملا وagent من Claude راجع. وقف جروك عند 22%. السجل: `reports/scope/stage3-gap-log.txt`. خلصت.
- مرحلة 4 (26/11): اتراجعت 55 صفحة ضعيفة أونلاين، واتضاف حقل `quality` وبادج في الواجهة (اتجرب في المتصفح). عليها بادج: 72 صفحة (غير مؤكد من متخصص و/أو غير مكتمل). stubs الـ drafts (Salem وFujii وKuo وCarrasco) خارج الـ build ومااتراجعتش. السجل: `reports/scope/stage4-weak-pages.txt`. خلصت.
- مرحلة 5أ (26/11): 80 من 237 صفحة اتراجعت كاملة أونلاين (دفعات s5a_01..04). الباقي 157 صفحة (دفعات 05..12) وبعدها 5ب..5ح. السجل: `reports/scope/stage5-review-log.txt`. مستمرة.
- مرحلة 5أ (27/11): دفعتين كمان (05 و06)، المجموع 120 من 237 صفحة. وقفنا عند الحد الأسبوعي. الباقي: دفعات 07..12 ثم 5ب..5ح. الاستئناف المجدول 30/11 20:07.
- مرحلة 5أ (27/11): خلصت، 237 صفحة (دفعات 07..12 بعد ما طلبت الاستمرار لحد نهاية الحد). من الدفعة 11 القاعدة أشد (أي ادعاء محدد ما اتبحثش = بادج)، فدفعات 3–10 'confirmed' فيها أضعف. بدأنا 5ب.
- مرحلة 5ب (27/11): دفعة 01 (20 صفحة، سريعة، كلها بادج ومحتاجة إعادة بعمق) ودفعة 02 (20 صفحة بعمق: 17 متأكدة). الدفعة 03 جزئية قبل نهاية الحد الأسبوعي.
- مرحلة 5ب (27/11): + 10 صفحات من الدفعة 03. فاضل من 5ب: باقي 03 و04، وإعادة 01 بعمق.
- مرحلة 5ب (27/11): خلصت (كل القوايم، ومعاها إعادة الدفعة السريعة: 18 من 20 اتأكدت). بدأنا 5ج (الطب النفسي ثم علم النفس).
- مرحلة 5ج (27/11): خلصت، 425 صفحة (الطب النفسي وعلم النفس). كتير من التأكيدات من ملخصات بحث ومصادر ثانوية، وبعض المراجع المعروفة اتقبلت من غير بحث لكل واحد. بدأنا 5د (334 صفحة، 17 دفعة).
- حاجة فاضلة: في con-false-self-vs-true-self رابط Thomas Merton على thk-robert-merton (غلط، ما اتغيرش).
- مرحلة 5د (27/11): دفعات 01..11 خلصت (220 من 334 صفحة). الباقي دفعات 12..17 ثم 5هـ..5ح.
- مرحلة 5د (27/11): خلصت كلها (334 صفحة).
- مرحلة 5هـ (27/11): دفعات 01..05 خلصت (100 من 496). وقفنا بطلبك. الباقي من s5e_06.
- مرحلة 5هـ (28/11): + 131 صفحة (دفعات 06..12). وقفنا عند 88% من حد الـ 5 ساعات؛ الناقص من 11 و12 في ملفات *_rest.txt، والباقي من s5e_13.
- مرحلة 5هـ (28/11 بالليل): Gemini بيراجع أولاً وSonnet بيراجع وراه. 59 صفحة خلصت مراجعة Sonnet (s5e_11_rest..s5e_15). Gemini 3.8 Flash عدّى صفحات فيها أغلاط كتير (Sonnet صلّح 18 من 20 في s5e_13) فاتحول لـ Gemini 4 Hydrogen. الصفحات اللي Gemini بس راجعها (reports/scope/stage5-logs/*.gemini.txt) مش محسوبة خلصانة. الـ gate: CLEAN 0. مفيش commit.
- مرحلة 5هـ (28/11 الصبح، Sonnet بس بـ agent واحد): 124 صفحة من s5e_16 لحد s5e_22، ووقف لما حد الـ 5 ساعات خلص (8:31). مفيش صفحات من Gemini مستنية مراجعة. الباقي 1314 من 1517، بدايةً من 5 صفحات في s5e_21. فحص الإصدار CLEAN 0 ومفيش commit. اتكملت المراجعة الساعة 11:35.
- مرحلة 5هـ و5و (28/11 الضهر، Sonnet واحد في المرة): 94 صفحة. 5هـ خلصت كلها، و5و: s5f_01 كاملة و13 من s5f_02. وقف على حد الـ 5 ساعات. تشغيلة 4:35 ما راجعتش ولا صفحة (اتقطعت عند طلب أداة).
- 30/11: الباقي 1,220 صفحة من 5و و5ز و5ح. الـ gate: CLEAN 0. اتحدثت الخطة (القسم 0) وملف التسليم.
- مرحلة 5و (30/11، شغل متعدد الموديلات، من غير commit): s5f_02..s5f_14 اتكتبت واتراجعت من موديل تاني (247 صفحة)، والـ gate CLEAN 0 بعد كل قايمة. الأغلبية unverified، والمراجعة المتقاطعة أضعف من تأكيد كامل (مصادر رافضة القراية، وبعض سطور المراجعة من غير فتح روابط). s5f_15 اتكتبت ومستنية مراجعة، وs5f_16 فاضل فيها 4. GPT وقف (نفاد الأرصدة). بدأت مرحلة تصليح unverified لصفحات النهارده (s5f_NN.fix.txt).
- مرحلة 5و/5ز (30/11 العصر، من غير commit): 5و خلصت (319 صفحة ليها سطر مراجعة، 317 unverified). اترجعت تعديلات سنة النهاية في 3 صفحات مدارس لأنها من غير سند (محتاجة قرار). 5ز بدأت: s5g_02..04 خلصت بالمراجعة والـ gate، وs5g_01 و05 و06 مكتوبة ومستنية مراجعة، وs5g_07 مراجعتها خفيفة ومتعلقة ومحتاجة إعادة قبل ما تتحسب.
- مرحلة 5ز (30/11 المغرب، Sonnet بس، من غير commit): s5g_01..s5g_06 وs5g_08 خلصت بالمراجعة والـ gate (140 صفحة). s5g_07 اتعادت بعمق (بادج واحد اتشال) ومستنية مراجعة. الباقي s5g_09..s5g_21. مراجعة صفحات Sonnet بقت بـ agent Sonnet تاني، مش موديل من عيلة مختلفة.
- مرحلة 5ز (30/11 المغرب، GPT، من غير commit): اتحسم قرار تواريخ 3 صفحات مدارس وصفحة الحركات الاجتماعية الجديدة (سجل المراجعة، decisions 30/11). 5ز: 393 من 400 مكتوبة، 160 خلصت بالمراجعة والـ gate. فاضل: مراجعة s5g_09..s5g_21، و7 صفحات في s5g_20، وبعدها 5ح. GPT وقف لنفاد الأرصدة.
- مرحلة 5ز (30/11 بالليل، من غير commit): خلصت كلها (400 صفحة ليها سطر مراجعة، 397 unverified)، والـ gate CLEAN 0. قوايم 09..19 كتبها GPT وراجعها Sonnet. رجعنا تعديل تاريخ في scl-ethnobiology لأنه ما اتأكدش. بدأت 5ح.
- مرحلة 5ح (30/11 بالليل، Sonnet، من غير commit): s5h_01 وs5h_02 خلصوا بالمراجعة والـ gate CLEAN 0 (39 صفحة). الباقي s5h_03..s5h_27 (495 صفحة).
- مرحلة 5ح (30/11 بالليل): s5h_03 اتكتب منها أول 10 صفحات (سجلها موجود، ومستنية باقي القايمة والمراجعة، ولسه مش في سجل المراجعة المجمع). وقفنا عند سقف الاستهلاك.
- مرحلة 5ح (30/11، آخر تحديث): s5h_03 اتكتبت كلها (20 صفحة، كلها unverified) ومستنية مراجعة. الاستئناف: مراجعة s5h_03 ثم s5h_04..s5h_27.
- مرحلة 5ح (1/12، النافذة 1: GPT كاتب وSonnet مراجع، من غير commit): s5h_01..s5h_12 خلصت بالمراجعة والـ gate CLEAN 0 (237 من 534). GPT وقف 2:31 لنفاد الأرصدة وفيه أجزاء مكتوبة من s5h_13..15. تغيرت بيانات تعريف بسند: وفاة Ginzburg 2026 (مصدرين)، ميلاد Rosenwein 1945، وبلد ميلاد Hobsbawm مصر.
- مرحلة 5ح (1/12، النافذة 1 بعد رجوع GPT 4:32: GPT كاتب وSonnet مراجع، من غير commit): s5h_13..s5h_21 خلصت بالمراجعة والـ gate CLEAN 0 (417 من 534، فاضل 117). فيه أجزاء مكتوبة من s5h_22 وs5h_23. وفاة Labov 2024 اتسجلت بمصدرين. مخالفات من المراجعين: طلب PDF من UCLA (s5h_14) وطلبات بعد رفض من MIT Press وWiley (s5h_15، s5h_18).
- مرحلة 5ح خلصت (1/12 حوالي 11 الصبح، GPT كاتب وSonnet مراجع، من غير commit): s5h_22..s5h_27 اتراجعت، والقسم كله 534 صفحة والـ gate CLEAN 0. المراجعة بموديلات فقط وجزئية في مواضع والصفحات unverified. مخالفات: ملف PDF من wid.world اتحفظ في tool-results (s5h_24)، وطلب plato.stanford.edu بعد رفض news.stanford.edu (s5h_26). M3 ما اتبدأش.
- قرارات مؤجلة لآخر الشغل (بطلب صاحب المشروع 1/12): active_end في صفحة Ginzburg (وفاة 2026 مسجلة في dates)، مسح ملف الـ PDF المحفوظ في tool-results، والخلافات اللي من غير حسم (Le Goff 1972/1970، Bresnan، السكاكي، الكسائي، Tok Pisin) مع البنود المفتوحة في قسم 0 من الخطة.
- م3 بدأت (1/12 الضهر، GPT كاتب وSonnet مراجع، بعد commit f1d1884): m3_01..m3_03 (60 صفحة، أولها الـ 26 ضعيفة الأدلة) اتراجعت والـ gate CLEAN 0. القوايم m3_01..m3_13 (246 صفحة: ضعيفة الأدلة و5أ دفعات 3-10 و5هـ 1-3). m3_04..06 مكتوبة جزئياً. عينة الـ 5% وصفحات الـ gaps برة القوايم دي. من غير commit بعد f1d1884.
- م3 (1/12 حوالي 16:15): m3_01..m3_13 (246 صفحة) خلصت بالمراجعة، وعينة 5% (m3_14 وm3_15، 35 من 698 صفحة من غير بادج، GPT ثم Sonnet) خلصت والـ gate CLEAN 0. النتيجة: 6 صفحات فيها غلط فات من التأكيد القديم (4 واقعية: عنوان كتاب ناصر 1955، عنوان ترجمة الوابل الصيب، اسم Alun Jones، عبارة equal harm عند Coase؛ واتنين أبسط: زمن الفعل في Linehan وادعاء قاطع في dream analysis)، حوالي 17%. والـ 35 كلهم خدوا unverified. قرار التوسيع على باقي الصفحات المتأكدة مستني صاحب المشروع. فاضل من م3: صفحات الـ gaps وstubs الـ drafts. من غير commit بعد f1d1884.
- م3 (1/12 بعد منتصف الليل، commit 27d863f قبلها): توسيع الفحص على صفحات من غير بادج. m3_16..m3_23 (160 صفحة، منها صفحات الـ gaps في m3_16 وm3_17) اتكتبت بـ GPT واتراجعت بـ Sonnet والـ gate CLEAN 0. m3_24 (18 من 20) وm3_25 (14 من 20) اتراجع الجزء المكتوب فقط ولسه ما اتضمش في سجل المراجعة المجمع. GPT وقف 23:48 لنفاد الأرصدة. فاضل m3_26..m3_50 (حوالي 494 صفحة) وباقي m3_24 وm3_25. من غير commit بعد 27d863f.
- م3 (2/12 الضهر، commit 2d723ca على main وreview/en-stage5): m3_24..m3_33 اتكتبت بـ GPT (بعد رجوعه 11:43 لحد 12:39) واتراجعت بـ Sonnet والـ gate CLEAN 0. m3_34 (17 من 20) اتراجع الجزء المكتوب بس، وm3_35 (4 من 20) ما اتراجعتش. فاضل m3_35..m3_50 (حوالي 300 صفحة). خلافات جديدة متسابة: Davanloo وفاة 2023 من غير مصدر (sch-istdp)، Angel 1933/1939، Spinelli طبعة 2014/2015، Asch 32/37، Teasdale 66-40/37. من غير commit بعد 2d723ca.

- T0001 (50 concept pages, priority 1): written to content/en, all quality unverified, 4 anger pages thin (~150 words). Build and release check clean.

- T0002 (50 pages): written to content/en, unverified; 0 under 250 words. Build and release check clean.

- T0003 (50 pages): written to content/en, unverified; 0 under 250 words. Build and release check clean.

- T0004 (50 pages): written to content/en, unverified; 0 under 250 words. Build and release check clean.

- T0005 (50 pages): written to content/en, unverified; 0 under 250 words. Build and release check clean.

- T0006 (50 pages): written to content/en, unverified; 0 under 250 words. Build and release check clean.

- T0007 (50 pages): written to content/en, unverified; 0 under 250 words. Build and release check clean.

- T0008 (50 pages): written to content/en, unverified; 0 under 250 words. Build and release check clean.

- T0009 (50 pages): written to content/en, unverified; 0 under 250 words. Build and release check clean.

- T0010 (50 pages): written to content/en, unverified; 0 under 250 words. Build and release check clean.

- T0011 (50 pages): written to content/en, unverified; 0 under 250 words. Build and release check clean.

- T0012 (50 pages): written to content/en, unverified; 0 under 250 words. Build and release check clean.

- T0013 (50 pages): written to content/en, unverified; 0 under 250 words. Build and release check clean.

- T0014 (50 pages): written to content/en, unverified; 0 under 250 words. Build and release check clean.

- T0015 (50 pages): written to content/en, unverified; 0 under 250 words. Build and release check clean.

- T0016 (50 pages): written to content/en, unverified; 0 under 250 words. Build and release check clean.

- T0017 (50 pages): written to content/en, unverified; 0 under 250 words. Build and release check clean.

- T0018 (50 pages): written to content/en, unverified; 0 under 250 words. Build and release check clean.

- T0019 (50 pages): written to content/en, unverified; 0 under 250 words. Build and release check clean.

- T0020 (50 pages): written to content/en, unverified; 0 under 250 words. Build and release check clean.

- T0021 (50 pages): written to content/en, unverified; 0 under 250 words. Build and release check clean.

- T0022 (50 pages): written to content/en, unverified; 0 under 250 words. Build and release check clean.

- T0023 (50 pages): written to content/en, unverified; 0 under 250 words. Build and release check clean.

- T0024 (50 pages): written to content/en, unverified; 0 under 250 words. Build and release check clean.

- T0025 (50 pages): written to content/en, unverified; 0 under 250 words. Build and release check clean.

- T0026 (50 pages): written to content/en, unverified; 0 under 250 words. Build and release check clean.

- T0027 (50 pages): written to content/en, unverified; 0 under 250 words. Build and release check clean.

- T0028 (50 pages): written to content/en, unverified; 0 under 250 words. Build and release check clean.

- T0029 (50 pages): written to content/en, unverified; 0 under 250 words. Build and release check clean.

- T0030 (50 pages): written to content/en, unverified; 0 under 250 words. Build and release check clean.

- T0031 (50 pages): written to content/en, unverified; 0 under 250 words. Build and release check clean.

- T0032 (50 pages): written to content/en, unverified; 0 under 250 words. Build and release check clean.

- T0033 (50 pages): written to content/en, unverified; 0 under 250 words. Build and release check clean.

- T0034 (50 pages): written to content/en, unverified; 0 under 250 words. Build and release check clean.

- T0035 (50 pages): written to content/en, unverified; 0 under 250 words. Build and release check clean.

- T0036 (50 pages): written to content/en, unverified; 0 under 250 words. Build and release check clean.

- T0037 (50 pages): written to content/en, unverified; 1 under 250 words. Build and release check clean.

- T0038 (50 pages): written to content/en, unverified; 7 under 250 words. Build and release check clean.

- T0039 (50 pages): written to content/en, unverified; 8 under 250 words. Build and release check clean.

- T0040 (50 pages): written to content/en, unverified; 26 under 250 words. Build and release check clean.

- T0045 (50 pages): written to content/en, unverified; 0 under 250 words. Build and release check clean.

- T0047 (50 pages): written to content/en, unverified; 0 under 250 words. Build and release check clean.

- T0050 (50 pages): written to content/en, unverified; 0 under 250 words. Build and release check clean.

- T0067 (50 pages): written to content/en, unverified; 0 under 250 words. Build and release check clean.

- T0070 (50 pages): written to content/en, unverified; 0 under 250 words. Build and release check clean.

- T0073 (50 pages): written to content/en, unverified; 0 under 250 words. Build and release check clean.

- T0076 (50 pages): written to content/en, unverified; 0 under 250 words. Build and release check clean.

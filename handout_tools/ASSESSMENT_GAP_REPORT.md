# Assessment Gap Report — اللي في الاختبارات ومش في الـ Simple markdown

تاريخ التحليل: 2026-10-25 · المحلل: Claude (reverse engineering من الكود الفعلي، مش من الوصف)

## 1. المصادر اللي اتحللت (وبالظبط كل واحد إيه)

| # | المصدر | اللي طلع فعلًا | الحجم |
|---|---|---|---|
| 1 | Google Doc `1DsNoXJM…` | **خريطة التوافق القيمي** — هاندأوت **complex-tier** (Chart.js مدمج، tanks، radar، result codes، email/PDF). مش Simple. | 1.4 MB (منهم ~200KB مكتبة Chart.js) |
| 2 | Google Doc `1pJvJJCs…` | **STAXI-2 — النسخة 57 عبارة / 6 أقسام** (`#staxiApp`). نسخة Simple اتطورت لدرجة إنها بقت tier تاني. | 98 KB |
| 3 | `gethlp.me/…staxi-2/` (الصفحة المنشورة) | **نسخة أحدث من #2**: 90 عبارة / 9 أقسام (`#angerApp`) = STAXI-2 (57) + "Anger Styles" (33 yes/no). | widget ≈ 90 KB |
| 4 | Drive `1WAXoyib…` | الـ markdown القديمة: **Workshop Simple Handout Tool Maker** (1555 سطر). | 87 KB |

**تنبيه مهم على المقارنة:** الـ markdown اللي عندي هي الـ **Simple** بس. ملف رقم 1 (complex) ليه markdown تانية (`workshop-complex-handout-tool-maker.md`) **مش معايا**، فمقدرش أقول عن ميزة في ملف 1 إنها "جديدة عن الـ complex md". اللي قدرت أقوله عنه: إيه اللي مش في الـ Simple md، وإيه اللي يبان من كود الملف إنه إضافة حديثة (adaptive quiz، locale switcher). **لو بعتلي الـ complex md أقفل المقارنة دي بشكل نهائي.**

الملفات المصدر المحفوظة محليًا (للمراجعة): `/private/tmp/claude-501/-Users-mina--claude-spares-spare-ertKHu/b1b15665-1966-4610-af16-34ed0a965f91/scratchpad/src/` (`simple_old.md`, `doc1.txt`, `doc2.txt`, `staxi.html`).

## 2. الخلاصة التنفيذية

الـ Simple md بتوصف **كويز بسيط بيحسب "نمط غالب"** (4 مفاتيح، mc/yesno/scale، نتيجة bars، مفيش حفظ، مفيش بيانات شخصية). الـ STAXI عبارة عن **أداة قياس (psychometric instrument)** — بتحسب درجات خام لأقسام، بتصنفها بحدود cutoff، وبتطلع **تقرير مكتوب لجمهورين** مع بيانات هوية وموافقة. ده اختلاف في **النوع**، مش في الدرجة. عشان كده التوصية: **ملف جديد `workshop-assessment-handout-tool-maker.md`** مش ترقيع الـ Simple (اتكتب فعلًا — شوف القسم 6).

## 3. اللي موجود في الاختبارات ومش في الـ Simple md (الفجوات)

### A. معمارية وتضمين
| الفجوة | في الاختبار | في الـ Simple md |
|---|---|---|
| Scoping متعدد الجذور | `:is(#app, #printRoot, #pdfRoot)` قبل كل selector — الـ CSS شغال على الـ widget وعلى نسخة الطباعة | `#handoutApp` واحد + سكربت بايثون `wordpress_scoping.py` |
| غلاف JS آمن | IIFE + `document.currentScript.previousElementSibling` + `root.dataset.initialized` (لو الـ widget اتحط مرتين ميتشغلش مرتين) | سكربتات global عادية |
| Event delegation | `data-role` / `data-action` + listener واحد على الـ root، ومفيش ids في العناصر المتكررة | ids + listeners لكل زرار |
| Dark mode على الـ root | `#app.dark-theme` (كلاس على الـ widget) | `body.dark-theme` (بيمس الصفحة كلها) |
| لا سكربت نشر | الـ CSS مكتوب مُسكَّب من الأساس ومتجهز للصق في Elementor | محتاج `wordpress_scoping.py` بعد البناء |

### B. نموذج الصفحات والتنقل
- **Pagination bar ثابتة تحت** (أول / السابق / "صفحة X من N" / التالي / آخر) — الـ Simple فيها step-wizard بزراري prev/next داخل الكارت.
- **صفحة لكل قسم** مولّدة من JS من data array (`sections`)، مش HTML مكتوب بالإيد.
- **صفحة intro** بتجمع: هوية + اختيار نوع التقرير + موافقة. **صفحة تقرير** منفصلة.
- `--pagination-bar-height` (متغير CSS بيتقاس بـ ResizeObserver) والـ FAB بيتزحزح فوقه.
- `.in-view`: الـ FAB والـ pagination bar **بيختفوا لما الـ widget مش على الشاشة** (حرج في ووردبريس لأنهم `position:fixed`).
- لما الإجابات ناقصة: `.missing` outline برتقالي + قفز لأول سؤال ناقص + focus عليه.
- شريط التقدم: "تمت الإجابة عن X من N" (عدد إجابات، مش رقم الخطوة) + عدّاد `aria-valuenow`.
- شريط التقدم العايم: بيستخدم spacer كمرساة ومعاه تعويض `#wpadminbar` وبيحط `left/width` من مستطيل الكونتينر. (بيحل نفس مشكلة الـ flicker بطريقة تانية غير `cachedNaturalTop` في الـ Simple.)

### C. نموذج بيانات الأسئلة والإجابات
- **Item bank** = array: `[sectionKey, titleAr, [[english, arabic], …]]`، والصفحات والـ keys (`s-q`) بتتولد منه.
- **مقياس إجابة 4 نقاط (تكرار)**: نادرًا جدًا / أحيانًا / غالبًا / دائمًا بقيم 1–4، وكل خيار معاه إنجليزي تحته.
- **نعم/لا بقيمة 1/0** (في نسخة 90 عبارة) — يعني الأداة الواحدة ممكن تجمع scale-types مختلفة.
- أسئلة بـ `<fieldset><legend>` و`<input type=radio>` حقيقي (مش `<li>` بـ click handler زي الـ Simple).
- **ثنائي اللغة دايمًا ظاهر** (`.english` تحت كل عبارة، `lang="en"`, `dir=ltr`) — الـ Simple فيها قاعدة صريحة "No `.en-text` bilingual span / English toggle". الاتنين مختلفين: ده مش toggle.
- (complex، ملف 1) **Locale switcher كامل ar/en**: `?lang=`، قاموس ترجمة للنص كله، حفظ حالة الصفحة في sessionStorage قبل `location.replace` واستعادتها بعد.

### D. التصحيح والتصنيف (غير موجود خالص في الـ Simple)
- **درجات خام لكل قسم** + مجموع عام.
- **Cutoff bands** ثابتة: قسم 10–20 منخفض / 21–30 متوسط / 31–40 مرتفع؛ مجموع 60–100 / 101–140 / 141–200؛ وأي حاجة برا = `outside` ("خارج نطاق التفسير").
- **Dominant style**: نسب (درجة/أقصى)، أعلى نسبة، وحالة التعادل = "نمط مركب/مختلط"؛ + subscales (3 بنود لكل واحد).
- **سلامة النتيجة**: الدرجات deterministic، والـ rephrase بيغير الشرح بس.
- (complex) quiz adaptive: 28 سؤال أساسي + أسئلة احتياطية، وأسباب تخطي (`skip:choices|context|unsure`)، و**autosave key فيه رقم الـ scheme** (`valuesQuizAutosave_<SCHEME>_<id>`) عشان تقدم قديم "ميتطبقش عليه نظام تصحيح جديد بصمت".

### E. التقرير
- Header + meta (اسم/بريد/هاتف/وقت القاهرة) + "كيف تقرأ تقريرك" callout.
- Bar chart بـ CSS (صف = label + track + قيمة `dir=ltr`) — مش الـ `result-bar` بتاعة الـ Simple: ده نسبة من أقصى درجة القسم، **مش نسبة من المجموع**، وفي `source-note` بتقول إنها بصرية مش مئينية.
- **ثلاث عائلات لون دلالية**: state / trait / control (`--state-color` …) بـ variants للدارك، وكلاسات `*-tone` للكروت والـ badges.
- Stat cards + compare cards + level pill + report footer بمراجع.
- **Descriptors: 3 صياغات مكافئة لكل (قسم × مستوى)** + زرار "تغيير صياغة الشرح" بيختار صياغة مختلفة عن اللي قبلها (`chooseVariant(prev)`) بدون ما يغير درجة.
- **جمهورين**: `client` (ضمير المخاطب + خطوات عملية + callout "لست وحدك" + مصدر Gallup) و`clinician` (ضمير الغائب + panel إكلينيكي + تنبيه بنود الضرب/الدفع `2-3`/`2-4` ≥ 3 + حدود القياس).
- **سلامة الحالة المحفوظة**: `version`، `fingerprint(answers)`، وإعادة حساب الدرجات والمستويات قبل ما تستعيد تقرير محفوظ.
- زر "عرض التقرير المحفوظ".

### F. هوية وخصوصية
- 4 حقول (اسم أول/عائلة/إيميل/موبايل) بـ validation حقيقي (regex إيميل، تليفون يقبل أرقام عربية/فارسية)، `autocomplete`, `inputmode`, `dir=ltr`, `aria`, ورسالة خطأ + focus.
- Checkbox موافقة على الشروط (رابط `terms-of-service`).
- **PII في `sessionStorage` فقط، والإجابات في `localStorage`**؛ وبيمسح حقل شخص قديم (`remove(KEY+'-person')`). الـ Simple بتقول localStorage = dark mode بس.
- جملة صريحة للمستخدم: "هذه النسخة لا ترسل البيانات تلقائيًا".
- زرار "بدء جديد" بـ `confirm()` ومسح كل حاجة.

### G. طباعة / PDF
- بدل `window.print()` المباشر: **`#printRoot` بيتبني وقت الطباعة** من clone للتقرير (`cleanClone` بيشيل الـ ids)، و`body:has(> #printRoot)>:not(#printRoot){display:none}` بيخفي كل شروط ووردبريس، و`@page{size:A4;margin:14mm}`، `break-inside:avoid`، وألوان فاتحة إجبارية. `beforeprint/afterprint` + timeout 2s.
- بيطبع "أكمل الإجابات" لو مفيش تقرير.

### H. Accessibility (الـ Simple بتقول ولا كلمة)
`role=dialog aria-modal` + focus trap على الـ disclaimer · `inert` على FAB tray وهو مطوي · `role=progressbar` + `aria-valuenow` · `aria-live` للـ status · `:focus-visible` outline · `prefers-reduced-motion` · `aria-pressed` على الـ theme · `<label for>` · `<fieldset>/<legend>` · `lang="en"` على النص الإنجليزي.

### I. Mobile / layout
- 600/400 breakpoints زي الـ Simple (متطابق)، **زائد**: `100dvh`، `env(safe-area-inset-bottom)`، `.options` grid من 4 أعمدة لعمودين، labels الـ bar بتنزل سطر لوحدها، وأزرار الـ pagination بتخفي النص وتخلي الأيقونة.
- Padding rescue مكتوب جوه الـ CSS مباشرة (`.content`, `.card`, `.callout`, `.band`…) بدل ما يطلع من السكربت.

### J. Header/identity بصريًا
`.band` (لون `--primary-surface` فاتح) بدل `.repo-header` (accent كامل): logo-tile + eyebrow chip + title + English sub. في الدارك الـ band بيبقى canvas عادي.

### K. Disclaimer fail-safe (الصفحة المنشورة)
`dismissDisclaimer()` global + `onclick` inline + listener تاني، و`display:none !important` + `modal.remove()` — طبقات متعددة لأن الـ overlay ممكن يعلّق لو سكربت Elementor فشل. (متناقض مع doc2 اللي فيها focus trap وبدون inline handlers — القرار في القسم 5.)

## 4. تناقضات صريحة مع قواعد الـ Simple md (لازم تتحسم)

| قاعدة Simple | اللي بيحصل في الاختبارات |
|---|---|
| "No autosave of in-progress answers" | الإجابات بتتحفظ تلقائيًا في `localStorage` |
| "ONLY localStorage key = dark-mode" | 3–4 مفاتيح (`-theme`, answers, `-report-v3`) + sessionStorage للهوية |
| "No `.en-text` bilingual / English toggle" | إنجليزي ظاهر تحت كل عبارة + (complex) locale switcher كامل |
| "No saved-result banner / named results" | زرار "عرض التقرير المحفوظ" |
| "Print = `window.print()` مباشرة" | print root clone منفصل |
| "Toast بدل alert()" | `.status` aria-live inline + `confirm()` للـ reset، ومفيش toast |
| `loadScriptOnce` kept | اتشال |
| "Results: winner + bars, no charts, % of total" | bars = % من أقصى درجة القسم، ومفيش "winner" إلا في الـ Styles |
| 3 question types mc/yesno/scale | radio-4 (frequency) + radio yes/no |
| Wizard = 3 steps (mc/yesno/scale) | N صفحات حسب الأقسام |
| `body.dark-theme` | root-scoped `.dark-theme` |
| FAB: 4 buttons (top/theme/print/bottom) | نفس الأربعة — لكن doc2 فيه زرار طباعة **مكرر** (bug، شوف القسم 5) |
| Brand: "Get Help"/gethlp.me | الصفحة المنشورة بتكتب "get HLP" والـ doc2 بيكتب "get HLP" برضه — **مفيش اتفاق على الاسم**، والـ md تقول Get Help |

## 5. عيوب لقيتها في الاختبارات نفسها (مش في الـ md)

**الصفحة المنشورة (`#angerApp`) — الأخطر:**
1. **`[cite: 1, 2]` / `[cite: 2]` متسربة للمستخدم** — في 40 سطر من الـ JS (descriptors، action tips، description، eyebrow-label) و2 في الـ HTML. ده artifact من أداة توليد، ظاهر في الصفحة اللايف. لازم يتشال قبل أي حاجة تانية.
2. **ادعاء "المقياس الإكلينيكي المعتمد (STAXI-2)"** في الـ disclaimer — بينما نسخة doc2 نفسها بتقول صراحة إن البنود/الترجمة/المفتاح **ما اتحققش من مطابقتهم للنسخة الرسمية**، وإن القسم 6 فيه **7 بنود** (المدى 7–28) بينما الـ cutoff 10–40، يعني درجات 7–9 هتتصنف `outside` دايمًا. النسخة اللايف شالت الإفصاح ده وأبقت نفس الخلل (وبتعرض `/28` في سطر وحيد وباقي الأقسام `/40`).
3. **راجعت regression**: اللايف مفيهاش `inert`، ولا `fingerprint/version` لصحة التقرير المحفوظ، ولا `prefers-reduced-motion`، ولا الـ `<details>` بملاحظات حدود التفسير — كلها موجودة في doc2.
4. `classifyStyle`: عتبات 33%/66% من أقصى درجة بدون أي مصدر مذكور (بنود Styles نعم/لا = 1/0)؛ لازم تتوثق كقاعدة داخلية مش كحدود معيارية.
5. الـ clinician block بيكتب "التشخيص الفارق للنمط السلوكي" — عنوان ممكن يتفهم كتشخيص، رغم إن النص التحتي بينفي ده.

**doc2 (Google Doc):**
6. زرار طباعة **مكرر** في الـ FAB tray (اتنين بـ `data-action="print"`: "حفظ / طباعة" و"طباعة").
7. نص الـ disclaimer بيقول "النسخة الواردة في **الصور** والحدود **المرسلة**" — ده كلام مرحلة التأليف، مش للمستخدم النهائي. نفس الكلام في الـ footer ("بنود الصور… المرسلة").
8. ~12+ كلاس CSS ميت (مورّث من tier تاني): `pull-quote`, `share-quote-btn`, `donut-*`, `symptom-*`, `pill-list`, `cta-box`, `fade-in`, `c-purple/orange/pink`, `filter-card`, `quiz-box`, `stat-table`… مش مستخدمين في الـ HTML ولا الـ JS.
9. `.disclaimer-confirm-btn` متعرّف في قاعدة الدارك لكن الزرار الفعلي `.btn-accent.confirm`.
10. `reset()` بـ `confirm()` (مقبول لكن بيخالف قاعدة "مفيش alert" لو اتطبقت حرفيًا).

**ملف 1 (complex):** مفيش عيوب واضحة اتفحصت بعمق؛ اتفحص المعمارية العامة بس.

## 6. المخرجات

- ✅ **`handout_tools/workshop-assessment-handout-tool-maker.md`** — الـ Assessment markdown الجديدة (نفس أسلوب الـ Simple: قواعد + traps + checklists + كود مرجعي من الاختبارات).
- ✅ **`handout_tools/assessment-template.html`** — قالب شغّال بمحتوى تجريبي (3 أقسام / 11 عبارة)، كل حاجة بتتولد من كائن `CONFIG` واحد.

## 7. قرارات محتاجة منك (مش هقررها بدالك)

1. **اسم البراند:** "Get Help" (حسب الـ md) ولا "get HLP" (حسب الصفحات)؟ الـ md الجديدة كاتباه "get HLP / gethlp.me" لأن ده اللي منشور.
2. **الـ disclaimer للـ STAXI:** تحب أحط في الـ md إن الادعاءات ("معتمد"، "رسمي") ممنوعة إلا بعد تحقق موثق؟ أنا كتبتها كقاعدة.
3. **Fail-safe disclaimer:** أي نسخة تبقى المعيار — inline `onclick` + global (اللايف)، ولا focus-trap + delegation (doc2)؟ كتبت doc2 كمعيار والـ fail-safe كخيار يتضاف فقط لو في مشكلة فعلية.
4. هل الـ complex md موجودة عشان أقفل مقارنة ملف 1؟

---

# الجزء 2 — خريطة التوافق القيمي (الدوك الأول) مقابل الـ Complex markdown
(أضيف 2026-10-26 بعد وصول `workshop-complex-handout-tool-maker.md`)

**طريقة المقارنة:** استخرجت الـ `template.html` المدمج جوه الـ complex md (11,800 سطر تقريبًا) وقارنته هيكليًا بالدوك الأول (بعد شيل Chart.js من الاتنين): ids، functions، classes، CSS، مفاتيح storage، aria، media queries.

## النتيجة الأساسية
الـ complex md **قديمة نسبيًا بالنسبة للاختبار**، في اتجاهين:
1. الـ template المدمج في الـ md فيه **طبقة V28 كاملة** (≈63 id و≈45 كلاس بـ `v28-`): تسجيل صوتي (`v28Voice*`)، مسح QR، وضع الأزواج (`v28CouplePanel`)، سيناريوهات، مقارنة متعددة الأكواد، تبويبات ملف، ring توافق، confetti، custom cursor، ripple/tilt، `v28-none-option`، `v28-resume-banner`… **الاختبار الحالي شالها كلها.** والـ prose بتاعة الـ md بتذكرها 6 مرات بس، يعني الـ template فيه حاجات مش موثقة.
2. الاختبار فيه **حاجات جديدة مش في الـ template ولا في الـ prose**.

## اللي جديد في الاختبار (مش في الـ complex md)
| # | الإضافة | التفاصيل |
|---|---|---|
| 1 | **Adaptive quiz** (`ADAPTIVE_SCHEME='values28-r1'`) | 28 سؤال أساسي (21 من الـ template + 7 جدد، واحد لكل قيمة)، لكل قيمة **أسئلة احتياطية** (`data-reserve`, `data-parent`)، وزرار "لا أجد إجابة مناسبة" بـ 3 أسباب (`skip:choices/context/unsure`) فيستبعد السؤال ويظهر بديل لنفس القيمة. أنواع الأسئلة بقت `mc/yesno/scale/rating`. |
| 2 | **قاعدة الميزانية المشتركة** | "سؤال واحد = نقطة واحدة كحد أقصى في المجموع" (joint budget)، والمستبعد **مش بيدخل الحساب**. |
| 3 | **نتيجة جزئية** (`renderAdaptivePartialReport`) | لو بدائل قيمة خلصت: النسبة بتبقى `null` (`~` في الكود)، التقرير بيعرض الدرجات المكتملة بس، **ومفيش "قيمة أساسية" ولا توصيات** تتستنتج. |
| 4 | **Result code v4** | `btoa(['v4', percentages(~ للناقص), winningKey, name, status, subStatus, scheme, Date.now(), metadata].join('|'))`، حد أقصى 4096 حرف، `decode` بيتحقق من: 9 أجزاء، scheme مطابق، 7 خلايا، كل خلية `~` أو 0–100، قيم status مسموحة، `metadata.coverage` وأعداد المستبعد/البدائل 0–100. أكواد قديمة بتتفتح عبر `decodeLegacyResultCode` وبتتعلّم "غير مكافئة للإصدار الجديد". |
| 5 | **Scheme-versioned autosave** | `valuesQuizAutosave_<SCHEME>_<containerId>` — التقدم القديم "ميتطبقش عليه نظام تصحيح جديد بصمت". (الـ md: `AUTOSAVE_KEY` بدون scheme.) |
| 6 | **Handout متعدد الصفحات** | `setupPage → questionsPage → reportPage` + `introPage` (محتوى تعليمي، زرار `educationBtn` والرجوع للصفحة اللي جيت منها) + `showHandoutPage()` + `report-navigation` (رجوع للأسئلة / البداية). |
| 7 | **فتح نتيجة بالكود من صفحة الإعداد** | `openResultForm` (كودي) + `openPartnerCode` + `openCompareBtn`، مع `aria-invalid` ورسالة `role=alert`، و`viewingImportedResult/importedSetup` عشان تقدر ترجع لإعدادك بعد عرض نتيجة مستوردة. |
| 8 | **Locale كامل ar/en** | `?lang=` → `valuesHandoutLocale` → `quizShowEnglish`؛ `L(ar,en,…vals)`؛ قاموس ترجمة + TreeWalker؛ زرار تبديل `handout-language-switch` (`aria-pressed`)؛ حفظ حالة الصفحة كاملة في `sessionStorage['valuesHandoutLocaleView:'+path]` قبل `location.replace`. بيحل محل `fabToggleEnglish`/`.en-text`. |
| 9 | **`englishPartnerVoice`** | تحويل صياغة الإنجليزي من "you" إلى "they" لوضع "جاوب عن شخص تاني". |
| 10 | **شرح السؤال** | زرار `؟` (`question-help-toggle`) + panel (`aria-expanded/controls`) + إغلاق. |
| 11 | **Progress للـ adaptive** | `assessmentProgress` (role=status aria-live) بدل شريط التقدم لكل quiz، وزراري "أول صفحة / آخر صفحة" (`step-last-btn`) بدل "السابق/التالي المشجع". |
| 12 | **تحسينات a11y** | `inert` (FAB مطوي)، `aria-pressed/checked/controls/describedby/invalid/live`، `role="radio"/"group"/"alert"`، `field-error`. الـ md فيها 15 aria وصفر `inert`. |
| 13 | **Media queries** | `@media(max-width:768px)` جديد، وحدّ 420، و`prefers-reduced-motion` بصيغة compact. |
| 14 | **`escapeHandoutHtml`** | تهريب HTML صريح للنصوص المدخلة. |

## اللي في الـ complex md/template وانشال من الاختبار
كل طبقة V28 (فوق)، `fabToPdf`/`generatePdf` محتفظ بيهم، لكن اختفى: `shareComparisonBtn` + `compareResultShareCard` + `comparisonRadarSection/Canvas` + `retryRadarBtn` (مقارنة radar للزوجين اتشالت من الـ DOM الثابت)، `named-result-*` الكلاسات المنفصلة، `qp-encourage`/`qp-current`، `.en-text`، `AUTOSAVE_KEY` الثابت. **محتاج تأكيد منك:** دول اتشالوا عن قصد ولا اتكسروا؟ (مثلًا `renderComparisonRadarChart` لسه موجودة كدالة في الاختبار لكن عناصر الـ DOM الخاصة بيها مش موجودة بالـ ids القديمة.)

## توصية للـ complex md
- ترقيتها لتغطي: adaptive + partial + scheme-versioning + result code v4 + locale + multi-page nav + a11y (القسم 14 في الـ Assessment md اتحدّث بالتفاصيل دي).
- **شيل أو علّم** طبقة V28 من الـ template المدمج لو مش مطلوبة، لأنها بتضخّم الملف (≈ 1.4 MB) ومش موثقة.
- الـ prose بتقول إن `#handoutApp` بتتولد بالسكربت — الاختبار الحالي بيستخدم نفس `#handoutApp` فعلًا، فالمعمارية دي لسه صحيحة للـ complex، بعكس الـ Assessment tier اللي عدّى على `:is()` متعدد الجذور.

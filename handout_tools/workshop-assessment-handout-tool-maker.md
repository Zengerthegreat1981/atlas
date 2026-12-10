# Workshop Assessment Handout Tool Maker — Full Build Reference

This document is a self-contained instruction set for building a **scored assessment handout** (Arabic RTL, optionally bilingual): a single-file HTML widget that collects respondent details and consent, presents a validated-style item bank page by page, computes raw section scores and band classifications client-side, and issues a **written report for two audiences** (client / clinician) that can be printed to PDF. It was reverse-engineered from the working STAXI-2 handouts (57-item and 90-item versions) and sits **between** the Simple tier and the Complex tier of the same V30 design system.

Read the whole document before building. Everything here comes from code that is live or tested; where a rule is a *recommendation* rather than something the tested files do, it is marked **(Rule)**.

## Which tier do I need?

| Need | Simple | **Assessment (this doc)** | Complex |
|---|---|---|---|
| Result = "dominant type" among a few keys | ✅ | | |
| Raw scores per section + cutoff bands + total | | ✅ | |
| Respondent identity + consent + printable report | | ✅ | |
| Two report audiences (client / clinician) | | ✅ | |
| Result codes, partner comparison, email, radar/tanks, Chart.js | | | ✅ |
| Full ar/en locale switch | | (optional, see §14) | ✅ |

Use the Simple tier if you only need a "which type are you" quiz. Use the Complex tier if you need sharing/comparison/email. Use this one when the product is a **scale with scores and a report**.

## Standing rules inherited from the Simple tier (still apply)

- V30 palette is the default (`--color-accent-fg: #077988`, `--gh-purple #04404C`, `--gh-orange #F0A944`, `--gh-pink #F4D5AE`, `--brand-grey #9A9F9E`). Change only what the user asks.
- Font: Cairo. Page is RTL. Icons: Font Awesome 6.5.1 from cdnjs. **No other third-party scripts.**
- Every `localStorage`/`sessionStorage` call is wrapped in try/catch (see §6 helpers). Never call storage unguarded.
- CSS variables over hard-coded colors. No backend, no build step.
- Brand: the tested pages write **"get HLP" / gethlp.me**; the Simple md writes "Get Help". **(Rule)** Use one spelling per project and ask the owner; never invent a third.

## What is different from Simple (summary)

Scoped via `:is()` to several roots · IIFE with init guard · `data-role`/`data-action` event delegation · pages generated from a data array · fixed pagination bar · identity/consent/audience on page 0 · radio-input items · autosave of answers · cutoff scoring · tone families · descriptor variants · audience-specific reports · saved-report integrity checks · print root clone · accessibility layer. Each is specified below.

---

# 1. Architecture and scoping

## 1.1 Roots and scoping

The widget has up to three roots: the live app, a print root, and (reserved) a PDF root. All CSS is written once, scoped to all of them:

```css
:is(#myApp, #myPrintRoot, #myPdfRoot) .card { padding: 20px 22px; }
:is(#myApp, #myPrintRoot, #myPdfRoot), :is(#myApp, #myPrintRoot, #myPdfRoot) * {
  font-family: 'Cairo', sans-serif !important; box-sizing: border-box;
}
```

Use a **short project prefix** for the ids (`staxiApp`, `angerApp`). Never `#handoutApp` (collides when two handouts are on one page). Because every rule is already scoped, **no `wordpress_scoping.py` step is needed**: paste the file into one Elementor HTML widget.

Keep the "armor" block at the top (font with `!important`, icon font exception for `i[class*="fa-"]`, heading/paragraph/list resets, button font) exactly as in the Simple tier but with the `:is()` selector.

## 1.2 JavaScript wrapper

```js
(function () {
'use strict';
const script = document.currentScript;
const sibling = script && script.previousElementSibling;
const root = sibling && sibling.id === 'myApp' ? sibling : document.getElementById('myApp');
if (!root || root.id !== 'myApp' || root.dataset.initialized) return;
root.dataset.initialized = 'true';
const $  = selector => root.querySelector(selector);
const $$ = selector => [...root.querySelectorAll(selector)];
const role   = name => `[data-role="${name}"]`;
const action = name => `[data-action="${name}"]`;
/* …everything else lives inside this closure… */
})();
```

The init guard makes a double-pasted widget harmless. All DOM queries go through `root`, never `document`, except for the three intentional exceptions: `#wpadminbar` (floating bar offset), `document.body` (print root), and `window` listeners.

## 1.3 Markup conventions

- **No `id` on anything repeated or cloned** (the print clone strips ids anyway). Use `data-role="…"` for lookup and `data-action="…"` for buttons.
- One delegated click listener on `root`: `event.target.closest('[data-action]')` then `switch(button.dataset.action)`.
- Item inputs are real `<input type="radio">` inside `<label class="option-item">` inside `<fieldset class="question-card"><legend>…</legend>`. The `.selected` class on the label is cosmetic; the input's `checked` is the truth.

## 1.4 Theming on the root, not on `<body>`

Dark mode is `#myApp.dark-theme` (class on the widget root). Reason: the widget lives inside someone else's theme; toggling `body` repaints the whole site. Variables are redefined on `:is(roots).dark-theme`. Persist with `localStorage` key `<KEY>-theme` = `'dark'|'light'`, read inside try/catch.

---

# 2. Design tokens

Keep the Simple palette block, then add:

```css
:is(roots){
  --primary-surface:#abd3e6;   /* header band + report header */
  --on-band:#102a33;           /* text on the band */
  --on-accent:#fff;
  --page-bg:#fff;
  --surface-2:rgba(0,0,0,.04); /* track/background tints */
  --shadow:0 10px 30px rgba(4,64,76,.10);
  --t-info:rgba(7,121,136,.10);        /* info tint */
  --t-info-bd:rgba(7,121,136,.30);
  --color-fg-muted:#455a64;            /* darker than Simple's #5A6461 for contrast on tints */
  --pagination-bar-height:0px;         /* set from JS, see §3.3 */
}
```

Dark overrides (tested values): `--color-canvas-default:#22222D; --page-bg:#0F0F13; --color-fg-default:#EAE6DF; --color-fg-muted:#c1bdb8; --on-band:#EAE6DF; --surface-2:rgba(255,255,255,.04); --color-canvas-subtle:#18181f;` and **`--color-accent-fg:#59c5d3`** (the light-mode teal `#077988` is too dark on `#22222D`; the tested file lightens it, and also lightens `--t-info`/`--t-info-bd`). In dark mode `.band` becomes `var(--color-canvas-default)` with a bottom border.

## Tone families (one color per *meaning*, not per section)

```css
:is(roots){ --state-color:#087b88; --trait-color:#80519b; --control-color:#c06b18; }
:is(roots).dark-theme{ --state-color:#64d2d9; --trait-color:#c7a0ec; --control-color:#f2ad61; }
.state-tone{--tone:var(--state-color)} .trait-tone{--tone:var(--trait-color)} .control-tone{--tone:var(--control-color)}
.stat-card.state-tone, .stat-card.trait-tone, .stat-card.control-tone { border-top:4px solid var(--tone); }
.bar-fill.state{background:var(--state-color)} .bar-fill.trait{…} .bar-fill.control{…}
```

**(Rule)** Group sections into 2–4 meaning-families (e.g. *current state / habitual trait+expression / control*) and use the same color for the page badge, the stat card border, the bar and the legend swatch. The report must also print a **chart key** explaining the colors. Define a family where *a higher score means something different* (e.g. "control": higher = more regulation, not more anger) and say so in the card text.

---

# 3. Page model

## 3.1 Pages

```
page 0           intro: explanation + identity + audience + consent + start/reset/saved-report
pages 1…N        one page per scored section (generated from the data array)
page N+1         report (empty-state with "إصدار التقرير" until complete)
```

All pages are `<section class="page-section" data-page="k">`; only `.active` is `display:block`. `renderPage(k)` clamps `k`, toggles `.active`, updates the indicator ("صفحة X من M"), disables first/prev on 0 and next/last on the last page, relabels *next* as «التقرير» on the last question page, and scrolls to the top of the widget.

Gate navigation: leaving page 0 requires `validIdentity()` (§7). Reaching the report requires `requireComplete()` (§3.4).

## 3.2 Header band

```html
<header class="band">
  <div class="band-top"><div class="logo-tile"><i class="fa-solid fa-brain"></i></div><span class="eyebrow-chip">…</span></div>
  <h1 class="repo-title">…</h1>
  <p class="band-sub english" lang="en">English official title</p>
  <p class="band-sub">N أقسام · M عبارة · تقرير عربي …</p>
</header>
```

The band uses `--primary-surface` with dark text (`--on-band`), not the full-accent header of the Simple tier. The counts line **must be computed or checked against the data array** (§5.1) — a stale "57 عبارة" next to a 90-item bank is a bug.

## 3.3 Fixed pagination bar and the things it moves

```css
.pagination-bar{ position:fixed; bottom:0; left:0; right:0; z-index:400;
  padding-bottom:max(10px, env(safe-area-inset-bottom)); display:flex; justify-content:center; gap:10px; }
.fab-cluster{ bottom:calc(var(--pagination-bar-height,64px) + 16px); }
```

```js
function sizePagination(){ root.style.setProperty('--pagination-bar-height', role('pagination')… .offsetHeight + 'px'); updateFloating(); }
window.addEventListener('resize', sizePagination);
if (typeof ResizeObserver !== 'undefined') new ResizeObserver(sizePagination).observe($(role('pagination')));
```

**`.in-view` gating (important in WordPress):** both `position:fixed` pieces must disappear when the widget is scrolled out of view, otherwise they float over the rest of the site.

```css
#myApp:not(.in-view) :is(.fab-cluster, .pagination-bar){ display:none }
```
```js
root.classList.toggle('in-view', appRect.bottom > 0 && appRect.top < window.innerHeight);   // inside updateFloating()
```

Mobile: the *button labels* (`.btn-label`) are hidden under 600px; icons stay; min-height 44px (40px under 400px).

## 3.4 Progress and missing answers

Progress is **answers given / total items**, not the step index: `تمت الإجابة عن X من N` + percent + `role="progressbar"` with `aria-valuemin/max/now`. Update it on every change.

`requireComplete()`: find unanswered `.question-card`s → add `.missing` (orange outline) → jump to the page of the first one → `scrollIntoView({block:'center'})` → focus its first input → status message "باقي X سؤالًا…". Clear `.missing` when that card is answered.

## 3.5 Floating progress bar (WordPress-safe)

The Simple tier's `cachedNaturalTop` approach is replaced by a **spacer anchor**: while floated, measure the spacer's top; when not floated, measure the bar's own top. Add the `#wpadminbar` height as `topOffset`, don't float when the container is nearly off-screen (`container.bottom > bar.offsetHeight + topOffset + 80`), and while floating copy the container's `left`/`width` onto the bar so it aligns with the card. Throttle with one `requestAnimationFrame` per scroll burst. Reset inline `left/width/top/paddingInline` when un-floating.

## 3.6 FAB cluster

Same collapsible pill as Simple: **top, theme, print, bottom** — one button each. The tray is `inert` while collapsed (and `visibility:hidden`) so keyboard focus cannot reach hidden buttons; toggle sets `aria-expanded` and the label. Tray `max-height: min(600px, calc(100dvh - var(--pagination-bar-height,64px) - 80px))` with `overflow-y:auto`. **Do not ship two print buttons** (a duplicate exists in the tested doc).

---

# 4. Item bank and answer scales

## 4.1 Data array

```js
const sections = [
  ["State Anger", "الغضب الحالي (الغضب كحالة)", [
     ["I feel angry right now.", "أشعر بالغضب في هذه اللحظة"],
     /* … [english, arabic] pairs … */ ]],
  /* … */
];
```

Pages, keys, max scores, progress totals and the header counts are all derived from it. Keys are `sectionIndex-itemIndex` (e.g. `2-3`). If the instrument has a second part with another scale, keep it in a **second array** (`styleSections`) with its own key prefix (`style-0-4`) and, if it needs subscales, `subscales:[{id,nameAr,items:[0,1,2]}]` indexing into the section's items.

## 4.2 Scales

| Scale | Values | Markup |
|---|---|---|
| 4-point frequency | `1 نادرًا جدًا/Almost Never · 2 أحيانًا/Sometimes · 3 غالبًا/Often · 4 دائمًا/Almost Always` | 4 `<label class="option-item">`, each with Arabic + `<span class="english" lang="en">` |
| Yes/No | `نعم=1`, `لا=0` | 2 options, `.options.opt-2` |

Options grid: 4 columns on desktop, **2 columns ≤600px**, min-height 76px, native radio (`appearance:auto`, `accent-color: var(--color-accent-fg)`).

## 4.3 Bilingual rule

If the instrument has an official English text, show it **under** the Arabic (`.english{display:block;direction:ltr;text-align:left;font-size:13px;color:var(--color-fg-muted)}`) with `lang="en"`. It is always visible — not a toggle. (A full ar/en switch is a Complex-tier feature; see §14.)

## 4.4 Autosave and restore

Answers are an object `{ "2-3": "3", … }`, saved to `localStorage` under `KEY` on every change; on load, restore only values that are valid for the item's scale (integer 1–4, or `'0'/'1'`) and re-apply `.selected`. Show "لديك X إجابة محفوظة في هذا المتصفح." on page 0. Use a **versioned KEY** (`'staxi-provided-v1'`) and bump it if the item bank or scoring changes, so old answers are never silently re-scored.

---

# 5. Scoring and classification

## 5.1 Build-time validation (Rule)

Before writing the cutoffs into code, compute, for every section: `items × min`, `items × max`, and check that **every cutoff range lies inside it and that the ranges are contiguous**. The tested instrument fails this check for section 6 (7 items → range 7–28, while the supplied bands assume 10–40) and for the total (possible 57–228, bands 60–200). When a mismatch exists **do not rescale**; keep the supplied bands, let out-of-range scores classify as `outside` ("خارج نطاق التفسير"), and **disclose it on page 0 and in the report footer** (§6.5).

## 5.2 Classification

```js
function classifySection(score){ return score>=10&&score<=20?'low':score>=21&&score<=30?'medium':score>=31&&score<=40?'high':'outside' }
function classifyGlobal(score){ return score>=60&&score<=100?'low':score>=101&&score<=140?'medium':score>=141&&score<=200?'high':'outside' }
const labels = { low:'منخفض', medium:'متوسط', high:'مرتفع', outside:'خارج نطاق التفسير' };
```

Raw sums are deterministic and independent of wording:

```js
function calculateScores(answers){
  return sections.map((s,i)=> s[2].reduce((sum,_,q)=> sum + Number(answers[`${i}-${q}`]||0), 0));
}
```

For a part with a different scale and no published cutoffs the live page uses ratio bands: `ratio=score/max; ≤0.33 low, ≤0.66 medium, else high`. **(Rule)** Label such bands as *internal display bands* in the report footer, never as norms.

## 5.3 Dominant type (when the instrument has "styles")

`ratios = scores/maxScore`; take the max; if more than one index ties, the headline is **«نمط مركب / مختلط»**, otherwise that style's name. Report subscale scores as a table (`name, score, max`). State in the clinician text that the style is an exploration aid, not a differential diagnosis.

## 5.4 What a total means

A total is shown **only if the owner asked for it**, labelled **"supplied sum"** (`المجموع العام للأقسام الستة`), with a `source-note`: `ratio = total ÷ max, arithmetic only, not a percentile, not the official index`. Never call a sum by an official index name (e.g. the Anger Expression Index) unless it is computed by the official formula.

## 5.5 Percent displays

`scorePercent(score,max)` = `round(score/max*1000)/10`, integer shown without decimals. A bar's length is **score ÷ section maximum** (not ÷ total) and the caption says it is visual only.

---

# 6. Storage, helpers, and report state

```js
function getStored(k){try{return localStorage.getItem(k)}catch{return null}}
function save(k,v){try{localStorage.setItem(k,v)}catch{}}
function remove(k){try{localStorage.removeItem(k)}catch{}}
function sessionGet(k){try{return sessionStorage.getItem(k)}catch{return null}}
function sessionSave(k,v){try{sessionStorage.setItem(k,v)}catch{}}
function sessionRemove(k){try{sessionStorage.removeItem(k)}catch{}}
function parse(raw,fallback){try{return JSON.parse(raw)||fallback}catch{return fallback}}
function escapeText(v){return String(v).replace(/[&<>"']/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]))}
```

| Where | Key | Holds |
|---|---|---|
| `localStorage` | `KEY` | answers |
| `localStorage` | `KEY-report-v3` | the issued report state |
| `localStorage` | `KEY-theme` | `'dark'`/`'light'` |
| `sessionStorage` | `KEY-first/-last/-email/-phone/-audience` | **identity (PII) — session only** |

**(Rule)** PII never goes to `localStorage`. If a previous version stored it, delete the old key on load (`remove(KEY+'-person')`). All text coming from the user and inserted into report HTML goes through `escapeText`.

## 6.1 Report state and integrity

```js
{ version:3, audience, fingerprint, scores, total, levels, variants, createdAt }
```

`fingerprint(answers)` joins every answer in order. A saved report is restored **only if all of these hold**: `version===3`, consent is ticked, `audience` matches the current choice, all N items answered, the fingerprint matches, `variants` is an array of valid 0–2 integers of the right length, and **recomputed** `scores/total/levels` equal the stored ones, and `createdAt` parses. Anything else → discard.

Any change to an answer, the audience, or the consent checkbox calls `invalidateReport()` (clears state and storage, shows the empty-state, hides actions). Editing identity text re-draws the report in place.

## 6.2 Descriptors and rephrase

```js
const descriptors = [ /* per section + one for the total */ { low:[v0,v1,v2], medium:[…], high:[…], outside:[…] } ];
function chooseVariant(previous){ const c=[0,1,2].filter(i=>i!==previous); return c[Math.floor(Math.random()*c.length)]; }
```

For every (section × level) write **three equivalent Arabic wordings** that say the same thing. `createReport` picks a variant per section, **avoiding the previous variant if the level did not change**; the «تغيير صياغة الشرح» button recreates the report from the previous one (scores and levels never change — say so in the `title`/status). The button is **hidden for the clinician audience**.

If the report has two audiences, descriptors exist per audience: **client = second person ("غضبك الحالي…")**, **clinician = third person ("أظهر المفحوص…")**. Write both; never post-process one into the other.

## 6.3 Report layout (in order)

1. `.report-header` — audience chip + title + English title + meta row (name, email, phone, date/time in `Africa/Cairo` via `Intl.DateTimeFormat('ar-EG')`, "N إجابة مكتملة من N").
2. Callout «كيف تقرأ تقريرك؟» — defines every family and warns that high *control* ≠ high *anger*.
3. «لمحة عن درجات الأقسام» — chart key + bar chart + the visual-only caption.
4. «ماذا تعني نتيجة كل قسم؟» — stat-card grid (2 columns, 1 on mobile): title (+English), score line `X من max`, level pill, descriptor, one-line direction note.
5. Total card (if requested) with §5.4 caption.
6. Compare cards for the confusable pairs (e.g. state vs trait; suppression vs internal control).
7. Audience panel (§6.4).
8. `.report-footer` — limitations + sources (§6.5).

Bar row: `label | track(fill width=%) | value` with the value `direction:ltr; white-space:nowrap`; under 600px the label takes its own line.

## 6.4 Audience panels

**Client:** one card «الصورة العامة لدرجاتك» (a generated sentence naming each level + "المجموع لا يحوّلها إلى درجة واحدة") + referral line + a callout «أنت لست وحدك» with a **cited statistic and a working source link** (the tested one cites Gallup 2024, 22%). **(Rule)** Any statistic must have a link and an honest caveat sentence ("لا يقارن درجتك بدرجات الآخرين").

**Clinician:** card with a clinical-panel border in the trait color: descriptive wording; state-vs-trait gap; expression vs control; **flagged items** — if either physical-aggression item (`2-3`, `2-4`) is answered ≥3 («غالبًا»/«دائمًا») show an explicit prompt to clarify meaning, frequency, context and current risk, and if not flagged say that *absence of a flag does not exclude risk*; a «حدود القياس» paragraph. Render flagged text in `#b3261e`.

## 6.5 Disclosures (Rule)

Every assessment must carry, on page 0 (collapsed `<details>` is fine) and again in the report footer:

- whether the item text, translation and key were **verified against the official version** (the tested doc says they were **not**);
- any range/cutoff mismatch found in §5.1;
- that the descriptions are illustrative, not diagnostic, not normative, not percentiles;
- the reference link for the dimension definitions (the tested ones cite the publisher page);
- that this version **does not transmit data** (until a receiver is wired) — and, if it does, what is sent, to whom, and where the consent text is.

**Do not** write "معتمد/رسمي/validated" in the intro or disclaimer unless that verification is documented. The published STAXI page says «المقياس الإكلينيكي المعتمد» while the underlying build says the opposite — resolve that before shipping.

---

# 7. Identity, audience, consent

Page 0 fields (all required, `maxlength`, `autocomplete`, `inputmode`, `dir="ltr"` for email/phone):

| Field | Check |
|---|---|
| first | length ≥ 2 |
| last | length ≥ 2 |
| email | `/^[^\s@]+@[^\s@]+\.[^\s@]+$/` |
| phone | `/^\+?[0-9٠-٩۰-۹\s()\-]{7,24}$/` **and** ≥ 7 digits after stripping non-digits (accepts Arabic-Indic and Persian digits) |
| audience | one of `client` / `clinician` (radio fieldset, `legend` with required mark) |
| consent | checkbox with the terms link (`target=_blank rel="noopener noreferrer"`) |

`validIdentity()` clears old `.identity-error`, tests in order, on the first failure: adds `.identity-error`, **returns to page 0**, writes the message in the status line, focuses the field. Triggered by: start button, *next* from page 0, *last*, the saved-report button, and report issue.

Copy rule: say that contact data **appears in the report** (it is printed) and where it is kept (session only). Reset (`بدء جديد`) asks `confirm()`, then clears answers, previous report, identity fields, audience, consent, session keys, `.missing`, and returns to page 0.

---

# 8. Print / PDF

Don't print the live widget. Build a **print root** at print time:

```js
let printRoot=null;
function cleanClone(node){ node.removeAttribute('hidden'); node.removeAttribute('tabindex'); node.querySelectorAll('[id]').forEach(el=>el.removeAttribute('id')); return node }
function preparePrint(){
  if(printRoot) printRoot.remove();
  printRoot=document.createElement('div'); printRoot.id='myPrintRoot'; printRoot.dir='rtl'; printRoot.lang='ar';
  if(reportState) printRoot.append(cleanClone($(role('report')).cloneNode(true)));
  else { const p=document.createElement('p'); p.textContent='أكمل جميع الإجابات وأصدر التقرير قبل الطباعة. لا يوجد تقرير مكتمل للطباعة.'; printRoot.append(p) }
  document.body.append(printRoot);
}
function cleanupPrint(){ if(printRoot){ printRoot.remove(); printRoot=null } }
window.addEventListener('beforeprint', preparePrint); window.addEventListener('afterprint', cleanupPrint);
function printReport(){ if(!ensureReport()) return; preparePrint(); window.print(); setTimeout(cleanupPrint,2000) }
```

```css
#myPrintRoot{ display:none }
@media print{
  @page{ size:A4; margin:14mm }
  body:has(> #myPrintRoot) > :not(#myPrintRoot){ display:none !important }   /* hides all WordPress chrome */
  #myPrintRoot{ display:block !important; direction:rtl; padding:0 !important; background:#fff !important; color:#181818 !important;
    font:13px/1.8 Cairo,Tahoma,sans-serif; print-color-adjust:exact; -webkit-print-color-adjust:exact;
    --color-canvas-default:#fff; --color-fg-default:#181818; --color-fg-muted:#455a64; --color-accent-fg:#077988;
    --color-border-default:#d0d7de; --surface-2:#f6f8fa; --t-info:#edf6f7; --t-info-bd:#b8d7db }
  #myPrintRoot .stat-card-grid{ grid-template-columns:1fr 1fr; gap:12px }
  #myPrintRoot :is(.stat-card,.card,.report-header,.callout,.disclaimer,.compare-card,.report-footer){ break-inside:avoid; page-break-inside:avoid }
  #myPrintRoot .report h3{ break-after:avoid }
}
```

Both print buttons (FAB + report actions) call `printReport()`, which first requires a complete, valid report. The print root is always **light** (dark mode must not leak into the printout). No html2canvas/html2pdf, no sticky/fixed neutralization.

---

# 9. Accessibility checklist (required)

- Disclaimer: `role="dialog" aria-modal="true" aria-labelledby`, `tabindex="-1"` box focused on load; **Tab is trapped** to the single button; on dismiss, un-`inert` the FAB and focus the start button.
- FAB tray: `inert` + `visibility:hidden` when collapsed; `aria-expanded`, updating `aria-label`.
- Progress: `role="progressbar"` with min/max/now; status line `role="status" aria-live="polite"`; page indicator `aria-live="polite"`.
- Theme button: `aria-pressed`.
- All inputs have `<label for>` or are inside a `<label>`; groups use `<fieldset><legend>`.
- `:focus-visible { outline:3px solid var(--gh-orange); outline-offset:4px }`.
- English text carries `lang="en"`.
- `@media (prefers-reduced-motion:reduce){ *,*::before,*::after{animation:none!important;transition:none!important;scroll-behavior:auto!important} }`.
- Touch targets ≥ 44px (40px at ≤400px).
- Icons: `aria-hidden="true"`.

---

# 10. Disclaimer popup

Default (tested, doc version): `<div class="disclaimer-overlay" data-role="disclaimer">` with the box above, dismissed by `data-action="dismiss"` through the delegated listener (`overlay.hidden = true`). Text must state: what this is, that results are illustrative/not diagnostic, what the limitations are, and point to real help. Keep `[hidden]{display:none!important}` in the CSS — without it, a `display:flex` overlay ignores the `hidden` attribute.

**Optional fail-safe (live page):** `window.dismissDisclaimer()` + inline `onclick` + a second listener + `display:none !important` + `remove()`. It protects against the widget script failing to start (Elementor, optimizers). It costs a global and an inline handler. **(Rule)** Add it only if a real failure was observed; if added, still keep the focus trap and `aria-modal`.

---

# 11. Mobile

Same two breakpoints as Simple: **600px** and **400px**. Beyond Simple:

- Widget padding `16px 8px 100px` at ≤600 (bottom padding clears the pagination bar).
- Options grid → 2 columns; legend font 17 → 16px; option min-height 78px.
- Identity grid → 1 column; inline-action buttons `flex:1 1 auto`.
- Bar rows wrap: label full width on its own line; value `min-width:0`.
- Report stat-card grid → 1 column; report header 18px/16px padding, `h2` 21px.
- FAB `left:10px`, bottom = pagination height + 12px.
- Use `dvh` (not `vh`) for the FAB tray and disclaimer box; `env(safe-area-inset-bottom)` on the bar; `overflow-wrap:anywhere` on report meta (long emails).
- General: `max-width:100%; overflow-x:hidden; overflow-wrap:break-word` on the widget, `img/svg/canvas/table/iframe{max-width:100%}`, and `.pagination-bar, .progress-bar-wrap.is-floating{max-width:100vw}`.

The WordPress padding rescue is **inlined in the CSS** (e.g. `.content{padding:8px 32px 12px}`, `.card{padding:20px 22px}`, `.callout`, `.disclaimer`, `.compare-card`, `.stat-card`, `.band`) without `!important`; mobile blocks win by source order. Keep the one `[style*="padding:24px"]{padding:16px!important}` safety rule.

---

# 12. Content and claims rules (Rule — all learned from defects)

1. **No generation artifacts in shipped text.** Search the final HTML for `[cite`, `cite:`, `TODO`, `lorem`, `(INSERT`. The live STAXI page has `[cite: …]` strings on 42 source lines (40 in the JS, 2 in the HTML), visible to users.
2. **No authoring-process language in the UI** ("النسخة الواردة في الصور", "الحدود المرسلة", "كما طلبت"). Describe the instrument, not how the file was made.
3. **No unverified authority claims** ("معتمد", "رسمي", "validated", norm/percentile language). State what was and wasn't verified (§6.5).
4. **Header counts, progress totals and report footers are derived from the data**, never typed twice.
5. **Every statistic has a link** and a one-sentence "what this number does not mean".
6. **Clinician copy never uses diagnostic headings** ("التشخيص الفارق…"); use "ملاحظات"/"استكشاف".
7. A high score on a *protective* dimension (control, coping) must not read like a high score on a *problem* dimension; write the direction note per card.
8. One brand spelling per project (§ top).

---

# 13. Known traps

- **`hidden` attribute ignored** on `display:flex/grid` elements → add `[hidden]{display:none!important}` to the scoped CSS.
- **Duplicated FAB print button** — easy to paste twice.
- **Dead CSS** carried over from the article tier (`pull-quote`, `share-quote-btn`, `donut-*`, `symptom-*`, `pill-list`, `cta-box`, `fade-in`, `c-purple/orange/pink`, `filter-card`, `quiz-box`, `stat-table`, `sign-*`) — delete what the HTML/JS doesn't use; it bloats the paste and the Elementor widget.
- **Dark-mode button class mismatch** — a dark rule targeting `.disclaimer-confirm-btn` while the real button is `.btn-accent.confirm`.
- **Items ≠ cutoffs** (§5.1) → silent `outside`.
- **Stale restored report** after an edit → always `invalidateReport()` on any answer/audience/consent change.
- **PII in `localStorage`** → keep identity in `sessionStorage`.
- **Fixed UI floating over the site** → `.in-view` gating.
- **Print leaking dark mode / site chrome** → print root only.
- **Re-pasting the widget twice** → init guard.
- **`!important` on padding rescue** breaks mobile → none on the base rules.
- **`* {margin:0;padding:0}` unscoped** → never.

---

# 14. Optional upgrades (from the Complex tier — only if needed)

- **Full ar/en locale**: `?lang=ar|en` → `localStorage.valuesHandoutLocale` → fallback; `L(arabic, english, …values)` helper; a translation dictionary applied via a `TreeWalker` over text nodes (skipping `script,style,[data-handout-locale]`); switching saves page/inputs to `sessionStorage` then `location.replace(url?lang=…)`; restore on load. Set `dir` from the locale.
- **Adaptive item bank** (from the values-map handout, scheme `values28-r1`): core items plus **reserve items per domain** (`data-reserve`, `data-parent`); a "I cannot find a suitable answer" control with three reasons (`skip:choices`, `skip:context`, `skip:unsure`) that excludes the item and reveals a replacement for the same domain; excluded items **do not enter the score**; one item contributes at most one point in total (joint budget). If a domain runs out of replacements its percentage is `null` and the report becomes a **partial result** that shows only complete scores and infers no overall dominant value or full-profile advice. Autosave key must carry the scheme (`…Autosave_<SCHEME>_<id>`); legacy results stay viewable but are labelled "not directly equivalent". Result code v4 = `btoa(['v4', percentages(~ = null), winningKey, name, status, subStatus, scheme, timestamp, metadata].join('|'))`, ≤4096 chars, decoded only if all 9 parts, scheme, 7 cells (`~` or 0–100) and metadata bounds validate.
- **Multi-page handout** (`setup → questions → report` plus an `intro`/education page that returns to the page you came from) and a code-lookup form on the setup page (`aria-invalid` + `role=alert` on bad codes).
- Result codes, partner comparison, email, radar/tanks, Chart.js: use the Complex document, not this one.

---

# 15. Build procedure

**Starting file:** `assessment-template.html` (same folder). It is a working, Elementor-paste widget with a placeholder instrument; everything instrument-specific lives in the `CONFIG` object at the top of its script. It validates bands against possible score ranges at load and lists mismatches on page 0 and in the report footer, and shows a developer warning while any "نص تجريبي" placeholder remains. Rename the `asm` prefix (ids, `#asmApp`, `#asmPrintRoot`, CSS) per project.

1. Decide the tier (table at the top).
2. Fill a **spec** before coding: sections (key, Arabic/English title, tone family), item arrays, scale per part, cutoffs, total (yes/no), audiences, descriptor sets, disclosures, sources, brand spelling.
3. Run the §5.1 range check and write down every mismatch.
4. Build: shell + tokens → data array → page generator → identity/consent → scoring → report → print root → a11y → mobile.
5. Write descriptors (3 variants × level × section × audience) and the audience panels.
6. Paste into one Elementor HTML widget (no iframe). The file starts with the font/icon `<link>`s, then `<style>`, markup, `<script>`.
7. Run the checklist.

# 16. Test checklist before "done"

- [ ] All answers saved: reload → answers, progress and (if valid) report restore; change one answer → report disappears.
- [ ] Complete the quiz with **all-min** and **all-max** answers; confirm classifications at the cutoff edges (10, 20, 21, 30, 31, 40; 60, 100, 101, 140, 141, 200) and that out-of-range scores show «خارج نطاق التفسير».
- [ ] Skip one item → `.missing` outline, jump, focus, correct count in the message.
- [ ] Each identity field's error path; Arabic-Indic digits in the phone; no PII in `localStorage` (DevTools).
- [ ] Both audiences produce different reports; clinician flag appears when `2-3`/`2-4` ≥ 3; rephrase changes wording but not numbers, and is absent for the clinician.
- [ ] Dark mode: every card, bar, pill, input and the report; toggle persists; print is still light.
- [ ] Print preview: only the report, A4, no WordPress header/footer, no split cards; "complete first" message if no report.
- [ ] Keyboard only: disclaimer trap, collapsed FAB unreachable, focus visible, radios operable.
- [ ] Phone at 375px and 360px: options 2-up, pagination bar doesn't hide content, FAB above the bar, no horizontal scroll, long email doesn't overflow.
- [ ] Scroll the host page past the widget: FAB and pagination bar disappear.
- [ ] Paste the widget twice on one page: second instance does nothing, no console errors.
- [ ] Search the final HTML for `[cite`, "الصور", "المرسلة", and any "معتمد/رسمي".
- [ ] Header counts equal the data array counts.

# 17. Design principles worth carrying forward

- **The data array is the single source of truth** for pages, keys, totals, counts and progress.
- **Say what you didn't verify.** A scale handout with honest limits is more credible than one claiming more than it knows.
- **One color = one meaning.** Families, not sections.
- **Scores are deterministic; wording is allowed to vary.** Never let a UI convenience (rephrase) touch the numbers.
- **PII has the shortest possible life** — session only, in the print only.
- **When the instrument and the cutoffs disagree, disclose; don't fix silently.**

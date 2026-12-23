/* ===== تحميلُ الأجزاء عند الحاجة — لنسخة الموقع المقسومة وحدها (build_atlas.py --split) =====
   الصفحةُ تبدأ بالعناوين والروابط. نصُّ العنصر يُجلب حين يُفتح، والمقدّماتُ مع أوّل بحث، وعدُّ الفجوات مع صفحة «ما ينقص».
   الدوالُّ الأصليةُ لا تتغيّر: كلٌّ منها يُستدعى بعد وصول ما يحتاجه، ومباشرةً إن كان قد وصل. */
(function () {
  const PER = __PER__, TEXT = 'text.json', GAPS = 'gaps.json', L = (a, e) => IS_EN ? e : a;
  const keys = Object.keys(DATA.nodes), place = new Map(keys.map((k, i) => [k, Math.floor(i / PER)]));
  const got = new Set(), asked = new Map(), srcState = new Map();
  let tick = 0, pvTick = 0, drawing = false;

  /* يعيد null إن كان الجزءُ حاضراً، وإلا وعداً. ما فشل يُنسى ليُعاد طلبُه */
  function part(name, use) {
    if (got.has(name)) return null;
    if (!asked.has(name)) asked.set(name, fetch(__BASE + name).then(r => { if (!r.ok) throw new Error(name + ': ' + r.status); return r.json(); })
      .then(d => { use(d); got.add(name); asked.delete(name); }, e => { asked.delete(name); throw e; }));
    return asked.get(name);
  }
  const entry = k => place.has(k) ? part('c/' + place.get(k) + '.json', d => {
    Object.entries(d.e).forEach(([id, n]) => Object.assign(DATA.nodes[id], n));
    Object.entries(d.l).forEach(([id, t]) => { if (DATA.nodes[id].lede === undefined) DATA.nodes[id].lede = t; });
  }) : null;
  const text = () => part(TEXT, d => {
    keys.forEach((k, i) => { if (d.lede[i] !== null) DATA.nodes[k].lede = d.lede[i]; });
    Object.entries(d.dates).forEach(([i, v]) => { DATA.nodes[keys[i]].dates = v; });
    IDX_READY = false; WORDIDX = null; /* الفهرسُ المبنيُّ من العناوين وحدها يُعاد بناؤه */
  });
  const gaps = () => part(GAPS, d => keys.forEach((k, i) => {
    if (got.has('c/' + place.get(k) + '.json')) return;
    const n = DATA.nodes[k], [count, ok, first] = d[i]; n.gaps = new Array(count); if (count) n.gaps[0] = first;
    srcState.set(n, ok ? 'ok' : 'none');
  }));
  const _sourceState = sourceState;
  sourceState = function (n) { return srcState.has(n) && !n.sections.length ? srcState.get(n) : _sourceState(n); };

  const WAIT = L('يُحمَّل…', 'Loading…'), FAIL = L('تعذّر تحميلُ هذا الجزء. تأكّد من الاتصال ثم أعد المحاولة.', 'This part could not be loaded. Check the connection and try again.'), AGAIN = L('أعد المحاولة', 'Try again');
  function gate(draw, needs) {
    return function (...a) {
      const t = ++tick, wait = needs(...a).filter(Boolean);
      if (!wait.length) { drawing = false; app.removeAttribute('aria-busy'); return draw.apply(this, a); }
      const h = location.hash, mine = () => t === tick && location.hash === h;
      drawing = true; app.setAttribute('aria-busy', 'true');
      const slow = setTimeout(() => { if (mine()) app.innerHTML = '<div class="node"><p class="lede" role="status">' + WAIT + '</p></div>'; }, 200);
      const end = f => () => { clearTimeout(slow); if (t !== tick) return; drawing = false; app.removeAttribute('aria-busy'); if (mine()) f(); };
      Promise.all(wait).then(end(() => draw.apply(this, a)), end(() => {
        app.innerHTML = '<div class="node"><p class="lede" role="alert">' + FAIL + '</p><p><button class="tbtn" type="button" id="partAgain">' + AGAIN + '</button></p></div>';
        document.getElementById('partAgain').onclick = () => route();
      }));
    };
  }
  renderNode = gate(renderNode, k => [entry(k)]);
  renderCompareEntries = gate(renderCompareEntries, (a, b) => [entry(a), entry(b)]);
  renderSchool = gate(renderSchool, () => [text()]);
  renderNotFound = gate(renderNotFound, () => [text()]);
  renderSearchResults = gate(renderSearchResults, () => [text()]);
  renderGapsIndex = gate(renderGapsIndex, () => [gaps()]);

  /* المعاينة في الدرج الجانبي */
  const _preview = preview;
  preview = function (k) {
    const t = ++pvTick, wait = entry(k); if (!wait) return _preview(k);
    const h = location.hash, n = DATA.nodes[k], pv = document.getElementById('pv'); let shown = false;
    const mine = () => t === pvTick && location.hash === h && (!shown || pv.classList.contains('on'));
    const slow = setTimeout(() => { if (mine()) { shown = true; drawerOpen('<p class="pvlede" role="status">' + WAIT + '</p>', '', n.title, n.en, k); } }, 200);
    wait.then(() => { clearTimeout(slow); if (mine()) _preview(k); }, () => { clearTimeout(slow); if (!mine()) return;
      drawerOpen('<p class="pvlede" role="alert">' + FAIL + '</p>', '<button class="tbtn pri" type="button" id="pvAgain">' + AGAIN + '</button>', n.title, n.en, k);
      document.getElementById('pvAgain').onclick = () => preview(k); });
  };

  /* البحث: نتائجُ العناوين فوراً، وتكتمل حين تصل المقدّمات */
  let textFailed = false;
  const refresh = () => { const q = document.getElementById('q'), c = document.getElementById('cmpQ');
    if (q === document.activeElement && q.value.trim()) q.dispatchEvent(new Event('input')); if (c && c.value.trim()) c.dispatchEvent(new Event('input')); };
  const askText = () => { const asking = asked.has(TEXT), w = text(); if (!w || asking) return; textFailed = false; w.then(refresh, () => {
    textFailed = true;
    const q=document.getElementById('q');
    if(q.value.trim()&&document.getElementById('qres').classList.contains('on')){
      const hits=_searchIdx(q.value.trim());
      if(hits.length&&!hits.fuzzy)_qRender(hits,q.value.trim());
      else{
        const error=L('تعذّر تحميل الفهرس الكامل. أعد الكتابة للمحاولة مجدداً.','Full index unavailable. Type again to retry.');
        document.getElementById('qres').innerHTML='<div class="qempty" role="alert">'+error+'</div>';
        QCUR=-1;QLIST=[];qSay(error);
      }
    }
  }); };
  document.getElementById('q').addEventListener('focus', askText);
  const _searchIdx = searchIdx; searchIdx = function (qs,limit) { askText(); return _searchIdx(qs,limit); };
  const _qRender = qRender;
  qRender = function (items, qs) {
    if (got.has(TEXT) || textFailed || (items.length && !items.fuzzy)) return _qRender(items, qs);
    const box = document.getElementById('qres'), say = L('يُحمَّل فهرسُ البحث…', 'Loading the search index…');
    box.innerHTML = '<div class="qempty">' + say + '</div>'; box.classList.add('on'); QLIST = []; QCUR = -1; qSay(say);
  };

  /* طبقاتُ المدرسة تُفتح بعد رسم صفحتها */
  const _openLayer = openLayer, _goTimeline = goTimeline;
  openLayer = function (k) { const w = IS_EN ? null : text(); if (!w) return _openLayer(k); w.then(() => setTimeout(() => _openLayer(k), 0), () => {}); };
  goTimeline = function () { const w = IS_EN ? null : text(); if (!w) return _goTimeline(); go(HOME); w.then(() => { if (location.hash === '#' + HOME) _goTimeline(); }, () => {}); };

  window.__parts = { entry, busy: () => drawing || asked.size > 0, textReady: () => got.has(TEXT),
    all: async () => { await text(); for (let i = 0; i < keys.length; i += PER * 24) await Promise.all(Array.from({ length: 24 }, (_, j) => entry(keys[i + j * PER]))); } };
})();

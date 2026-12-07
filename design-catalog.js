(() => {
  const TRACK_LABELS = [
    { key: 'all', label: '전체 자산', cls: '' },
    { key: 'benchmark', label: '업종 벤치마크 전체', cls: 'is-bench' },
    { key: 'kr_brand', label: '국내 브랜드·앱', cls: 'is-kr' },
    { key: 'global_brand', label: '해외 브랜드·앱', cls: 'is-global' },
    { key: 'startup_landing', label: '스타트업 랜딩', cls: '' },
    { key: 'commerce_detail', label: '쇼핑몰 상세 PDP', cls: '' },
    { key: 'archetype', label: '기초·어워드 테마', cls: '' }
  ];

  const INDUSTRY_LABELS = [
    { key: 'all', label: '전체 업종' },
    { key: 'fintech', label: '금융·핀테크' },
    { key: 'commerce', label: '커머스·리테일' },
    { key: 'ai_saas', label: 'AI·SaaS·테크' },
    { key: 'mobility_travel', label: '모빌리티·여행' },
    { key: 'healthcare_lifestyle', label: '헬스케어·라이프·BX' },
    { key: 'startup_landing', label: '스타트업 랜딩' },
    { key: 'commerce_detail', label: '쇼핑몰 상세 PDP' },
    { key: 'game', label: '게임·엔터·리서치' }
  ];

  const PREVIEW_LABELS = [
    { key: 'main', label: '메인 ↗', primary: true },
    { key: 'category', label: '카테고리' },
    { key: 'detail', label: '상세' },
    { key: 'company', label: '회사소개' },
    { key: 'culture', label: '컬처' },
    { key: 'editorial', label: '에디토리얼' },
    { key: 'compare', label: '비교' },
    { key: 'brand', label: '브랜드' },
    { key: 'checkout', label: '결제' }
  ];

  let catalogData = null;
  let activeOrigin = 'all'; // all | theme | archive | deliverable
  let activeTrack = 'all'; // all | benchmark | kr_brand | global_brand | startup_landing | commerce_detail | archetype
  let activeDomain = 'all';
  let activeMode = 'all';
  let sortBy = 'default';
  let cardPaletteMode = 'light'; // light | dark
  let searchQuery = '';

  let modalItem = null;
  let modalTokenFmt = 'css';
  let modalSyncEnabled = true;
  let modalScrollLock = null;
  let modalScrollUnlockTimer = null;
  let modalModeSyncLock = false;
  const modalFrameObservers = new WeakMap();
  let liveStageIo = null;

  function readFrameDocMode(doc) {
    if (!doc) return '';
    const m = (
      doc.documentElement?.getAttribute('data-mode') ||
      doc.documentElement?.getAttribute('data-theme') ||
      doc.body?.getAttribute('data-mode') ||
      doc.body?.getAttribute('data-theme') ||
      ''
    ).toLowerCase();
    return m === 'dark' ? 'dark' : (m === 'light' ? 'light' : '');
  }

  function applyFrameDocMode(doc, targetMode) {
    if (!doc) return;
    if (readFrameDocMode(doc) === targetMode) return;
    const btn = doc.querySelector('#modeToggleBtn, #themeToggle, #modeBtn');
    if (btn) {
      btn.click();
      return;
    }
    if (doc.documentElement) {
      const attr = doc.documentElement.hasAttribute('data-theme') ? 'data-theme' : 'data-mode';
      doc.documentElement.setAttribute(attr, targetMode);
    }
  }

  function updateModalModeIcon(mode) {
    const btn = document.getElementById('btnDcModalThemeMode');
    if (!btn) return;
    const isDark = mode === 'dark';
    btn.innerHTML = isDark
      ? '<svg viewBox="0 0 24 24"><circle cx="12" cy="12" r="4"/><path d="M12 2v2"/><path d="M12 20v2"/><path d="m4.93 4.93 1.41 1.41"/><path d="m17.66 17.66 1.41 1.41"/><path d="M2 12h2"/><path d="M20 12h2"/><path d="m6.34 17.66-1.41 1.41"/><path d="m19.07 4.93-1.41 1.41"/></svg>'
      : '<svg viewBox="0 0 24 24"><path d="M12 3a6 6 0 0 0 9 9 9 9 0 1 1-9-9Z"/></svg>';
    btn.title = isDark ? '라이트 모드로 동시 전환' : '다크 모드로 동시 전환';
  }

  function mirrorModalScroll(srcFrame, dstFrame, targetEl) {
    if (!modalSyncEnabled) return;
    if (modalScrollLock && modalScrollLock !== srcFrame) return;
    let srcDoc, dstDoc;
    try {
      srcDoc = srcFrame.contentDocument;
      dstDoc = dstFrame.contentDocument;
    } catch (_) { return; }
    if (!srcDoc || !dstDoc) return;

    const srcRoot = srcDoc.scrollingElement || srcDoc.documentElement || srcDoc.body;
    const dstRoot = dstDoc.scrollingElement || dstDoc.documentElement || dstDoc.body;
    const isDocScroll = !targetEl || targetEl === srcDoc || targetEl === srcDoc.documentElement || targetEl === srcDoc.body;

    let ratio = 0;
    let dstEl = dstRoot;
    if (isDocScroll) {
      const srcMax = Math.max(0, srcRoot.scrollHeight - srcRoot.clientHeight);
      if (srcMax <= 0) return;
      ratio = (srcRoot.scrollTop || srcFrame.contentWindow?.scrollY || 0) / srcMax;
    } else {
      const elMax = Math.max(0, targetEl.scrollHeight - targetEl.clientHeight);
      if (elMax <= 0) return;
      ratio = targetEl.scrollTop / elMax;
      if (targetEl.id && dstDoc.getElementById(targetEl.id)) {
        dstEl = dstDoc.getElementById(targetEl.id);
      } else {
        const dstMaxRoot = Math.max(0, dstRoot.scrollHeight - dstRoot.clientHeight);
        if (dstMaxRoot > 10) dstEl = dstRoot;
      }
    }

    const dstMax = Math.max(0, dstEl.scrollHeight - dstEl.clientHeight);
    if (dstMax <= 0) return;
    modalScrollLock = srcFrame;
    clearTimeout(modalScrollUnlockTimer);
    dstEl.scrollTop = Math.round(ratio * dstMax);
    modalScrollUnlockTimer = setTimeout(() => { modalScrollLock = null; }, 70);
  }

  function setupModalIframeSyncPair() {
    const dFrame = document.getElementById('dcVpDesktopFrame');
    const mFrame = document.getElementById('dcVpMobileFrame');
    if (!dFrame || !mFrame || dFrame.dataset.syncWired === '1') return;
    dFrame.dataset.syncWired = '1';

    const wireOne = (src, peer) => {
      src.addEventListener('load', () => {
        if (!src.src || src.src === 'about:blank') return;
        let doc;
        try { doc = src.contentDocument; } catch (_) { return; }
        if (!doc || !doc.documentElement) return;

        src.contentWindow?.addEventListener('scroll', () => mirrorModalScroll(src, peer, doc), { passive: true });
        doc.addEventListener('scroll', (ev) => mirrorModalScroll(src, peer, ev.target), { capture: true, passive: true });

        const oldObs = modalFrameObservers.get(src);
        if (oldObs) oldObs.disconnect();
        const obs = new MutationObserver(() => {
          const m = readFrameDocMode(doc);
          if (m) updateModalModeIcon(m);
          if (!modalSyncEnabled || modalModeSyncLock || !m) return;
          modalModeSyncLock = true;
          try {
            if (peer?.contentDocument) applyFrameDocMode(peer.contentDocument, m);
          } catch (_) { }
          setTimeout(() => { modalModeSyncLock = false; }, 50);
        });
        obs.observe(doc.documentElement, { attributes: true, attributeFilter: ['data-mode', 'data-theme'] });
        modalFrameObservers.set(src, obs);

        const hasThemeToggle = Boolean(readFrameDocMode(doc) || doc.querySelector('#modeToggleBtn, #themeToggle, #modeBtn'));
        const modeBtnEl = document.getElementById('btnDcModalThemeMode');
        if (modeBtnEl && src === dFrame) {
          modeBtnEl.style.display = hasThemeToggle ? 'inline-flex' : 'none';
        }
        const initM = readFrameDocMode(doc);
        if (initM) updateModalModeIcon(initM);
      });
    };

    wireOne(dFrame, mFrame);
    wireOne(mFrame, dFrame);
  }

  const esc = (s) => String(s ?? '').replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;').replace(/"/g, '&quot;');

  function withEmbedParam(url, viewOverride) {
    if (!url) return '';
    try {
      const u = new URL(url, window.location.origin);
      u.searchParams.set('embed', '1');
      if (viewOverride) u.searchParams.set('view', viewOverride);
      return u.pathname + u.search + u.hash;
    } catch (_) {
      const sep = url.includes('?') ? '&' : '?';
      return `${url}${sep}embed=1${viewOverride ? `&view=${encodeURIComponent(viewOverride)}` : ''}`;
    }
  }

  function withViewSplit(url) {
    if (!url) return '';
    try {
      const u = new URL(url, window.location.origin);
      u.searchParams.delete('embed');
      u.searchParams.set('view', 'split');
      return u.pathname + u.search + u.hash;
    } catch (_) {
      return url.includes('?') ? `${url}&view=split` : `${url}?view=split`;
    }
  }

  function getItemMainPreviewUrl(item) {
    const prevs = item?.previews || {};
    return prevs.main || item?.preview_url || item?.entry_url || '';
  }

  function getUnifiedItems() {
    if (!catalogData) return [];
    if (Array.isArray(catalogData.catalog_items) && catalogData.catalog_items.length) {
      return catalogData.catalog_items;
    }
    const themes = (catalogData.themes || []).map(t => ({ ...t, entry_kind: t.entry_kind || 'theme' }));
    const portfolios = (catalogData.portfolio_projects || catalogData.portfolios || []).map(p => ({ ...p, entry_kind: p.entry_kind || p.source_type || 'deliverable' }));
    return [...themes, ...portfolios];
  }

  function updateHeaderAndKpis() {
    if (!catalogData) return;
    const items = getUnifiedItems();
    const counts = catalogData.counts || {
      total: items.length,
      themes: items.filter(x => x.entry_kind === 'theme').length,
      archives: items.filter(x => x.entry_kind === 'archive').length,
      deliverables: items.filter(x => x.entry_kind === 'deliverable').length
    };
    const cfg = catalogData.config || {};
    const selId = catalogData.active_theme_id || cfg.selected_theme_id;
    const selItem = catalogData.selected_theme || items.find(t => t.id === selId) || items[0];
    const selName = selItem ? (selItem.name || selItem.title || selItem.id) : '미지정';
    const selLabel = selItem ? `${selName} (${selItem.id})` : '미지정';

    const wcagPass = items.filter(x => {
      const m = x.default_mode === 'dark' ? 'dark' : 'light';
      const grade = x.wcag_audit?.[m]?.grade || x.wcag_audit?.light?.grade || '';
      return grade === 'AAA' || grade === 'AA';
    }).length;
    const avgScore = items.length
      ? Math.round(items.reduce((acc, x) => acc + Number(x.agency_score?.total || 0), 0) / items.length)
      : 0;

    const kTotal = document.getElementById('dcKpiTotal');
    const kBreak = document.getElementById('dcKpiTotalBreak');
    const kPrev = document.getElementById('dcKpiPreviews');
    const kWcag = document.getElementById('dcKpiWcagPass');
    const kWcagSub = document.getElementById('dcKpiWcagSub');
    const kActive = document.getElementById('dcKpiActiveTheme');
    const pillTxt = document.getElementById('dcActiveThemePillText');
    const sideTheme = document.getElementById('sidebarActiveThemeName');
    const navBadge = document.getElementById('navCatalogBadge');
    const heroEyebrow = document.getElementById('dcHeroEyebrow');
    const heroSub = document.getElementById('dcHeroSub');

    if (heroEyebrow && counts.benchmarks) {
      heroEyebrow.textContent = `AGENCY DESIGN SYSTEM & ${counts.benchmarks} BENCHMARK STUDIO`;
    }
    if (heroSub && counts.benchmarks) {
      heroSub.textContent = `5대 핵심 업종(금융·커머스·AI/SaaS·모빌리티/여행·헬스케어/BX) 국내 단일 브랜드 ${counts.kr_brand_apps || 0}종 + 해외 단일 브랜드 ${counts.global_brand_apps || 0}종 + 스타트업 랜딩 ${counts.startup_landings || 0}종 + 쇼핑몰 상세(PDP) ${counts.commerce_details || 0}종 총 ${counts.benchmarks}종 1:1 실측 벤치마크와 기초 테마·포트폴리오를 단일 스튜디오에서 비교·감사합니다.`;
    }

    if (kTotal) kTotal.textContent = `${counts.total}종`;
    if (kBreak) {
      kBreak.textContent = counts.benchmarks
        ? `벤치마크 ${counts.benchmarks} · 기초테마 ${counts.archetypes || 0} · 아카이브 ${counts.archives} · 산출물 ${counts.deliverables}`
        : `공식 테마 ${counts.themes} · 아카이브 ${counts.archives} · 웹 산출물 ${counts.deliverables}`;
    }
    if (kPrev) kPrev.textContent = `${catalogData.preview_total || 0}페이지 + 라이브 ${counts.archives + counts.deliverables}건`;
    if (kWcag) kWcag.textContent = `${wcagPass}/${items.length} 통과`;
    if (kWcagSub) kWcagSub.textContent = `평균 에이전시 점수 ${avgScore}/100`;
    if (kActive) kActive.textContent = selName;
    if (pillTxt) pillTxt.textContent = `디자인팀 기준: ${selLabel}`;
    if (sideTheme) sideTheme.textContent = selName;
    if (navBadge) navBadge.textContent = String(counts.total);

    const chkD = document.getElementById('dcAutoDesignChk');
    const chkC = document.getElementById('dcAutoCoreChk');
    if (chkD) chkD.checked = Boolean(cfg.auto_inject_design_team ?? true);
    if (chkC) chkC.checked = Boolean(cfg.auto_inject_core_team ?? true);

    const syncMsg = document.getElementById('dcSyncStatusMsg');
    if (syncMsg && cfg.last_synced_at) {
      syncMsg.textContent = `최근 동기화: ${cfg.last_synced_at}`;
    }
  }

  function getItemIndustryGroup(item) {
    if (item?.industry_group) return item.industry_group;
    const dg = item?.domainGroup || '';
    if (dg === 'finance') return 'fintech';
    if (dg === 'retail') return 'commerce';
    if (dg === 'hospitality' || dg === 'mobility') return 'mobility_travel';
    if (dg === 'medical' || dg === 'editorial') return 'healthcare_lifestyle';
    if (dg === 'game') return 'game';
    return 'ai_saas';
  }

  function matchesTrack(item, trackKey) {
    if (trackKey === 'all') return true;
    const track = item.catalog_track || 'archetype';
    const reg = item.region || 'global';
    const pt = item.page_type || 'system-theme';
    if (trackKey === 'benchmark') return track === 'benchmark';
    if (trackKey === 'kr_brand') return track === 'benchmark' && reg === 'kr' && pt === 'brand-app';
    if (trackKey === 'global_brand') return track === 'benchmark' && reg === 'global' && pt === 'brand-app';
    if (trackKey === 'startup_landing') return pt === 'startup-landing';
    if (trackKey === 'commerce_detail') return pt === 'commerce-detail';
    if (trackKey === 'archetype') return item.entry_kind === 'theme' && track !== 'benchmark';
    return true;
  }

  function renderOriginTabs() {
    const wrap = document.getElementById('dcOriginTabs');
    if (!wrap || !catalogData) return;
    const items = getUnifiedItems();
    const counts = {
      all: items.length,
      theme: items.filter(x => x.entry_kind === 'theme').length,
      archive: items.filter(x => x.entry_kind === 'archive').length,
      deliverable: items.filter(x => x.entry_kind === 'deliverable').length
    };
    const pills = [
      { key: 'all', label: '전체 통합 카탈로그' },
      { key: 'theme', label: '공식 6축 테마' },
      { key: 'archive', label: '아카이브 포트폴리오' },
      { key: 'deliverable', label: 'AI 팀 웹 산출물' }
    ];
    wrap.innerHTML = pills.map(p => `
      <button type="button" class="dc-origin-pill${activeOrigin === p.key ? ' active' : ''}" data-dc-origin="${esc(p.key)}">
        <span>${esc(p.label)}</span>
        <span class="dc-origin-count">${counts[p.key] || 0}</span>
      </button>
    `).join('');
    wrap.querySelectorAll('[data-dc-origin]').forEach(btn => {
      btn.addEventListener('click', () => {
        activeOrigin = btn.dataset.dcOrigin || 'all';
        renderOriginTabs();
        renderTrackTabs();
        renderDomainTabs();
        renderCatalogGrid();
      });
    });
  }

  function renderTrackTabs() {
    const wrap = document.getElementById('dcTrackTabs');
    if (!wrap || !catalogData) return;
    const baseItems = getUnifiedItems().filter(x => activeOrigin === 'all' || x.entry_kind === activeOrigin);
    wrap.innerHTML = TRACK_LABELS.map(tr => {
      const cnt = baseItems.filter(item => matchesTrack(item, tr.key)).length;
      const isAct = activeTrack === tr.key;
      return `
        <button type="button" class="dc-track-pill ${esc(tr.cls)}${isAct ? ' active' : ''}" data-dc-track="${esc(tr.key)}">
          <span>${esc(tr.label)}</span>
          <span class="dc-track-count">${cnt}</span>
        </button>
      `;
    }).join('');
    wrap.querySelectorAll('[data-dc-track]').forEach(btn => {
      btn.addEventListener('click', () => {
        activeTrack = btn.dataset.dcTrack || 'all';
        renderTrackTabs();
        renderDomainTabs();
        renderCatalogGrid();
      });
    });
  }

  function renderDomainTabs() {
    const wrap = document.getElementById('dcDomainTabs');
    if (!wrap || !catalogData) return;
    const baseItems = getUnifiedItems().filter(x => (activeOrigin === 'all' || x.entry_kind === activeOrigin) && matchesTrack(x, activeTrack));
    const counts = { all: baseItems.length };
    baseItems.forEach(x => {
      const ig = getItemIndustryGroup(x);
      counts[ig] = (counts[ig] || 0) + 1;
    });
    wrap.innerHTML = INDUSTRY_LABELS.map(d => {
      const cnt = counts[d.key] || 0;
      const isAct = d.key === activeDomain;
      return `<button type="button" class="dc-tab${isAct ? ' active' : ''}" data-dc-domain="${esc(d.key)}">${esc(d.label)} (${cnt})</button>`;
    }).join('');
    wrap.querySelectorAll('[data-dc-domain]').forEach(btn => {
      btn.addEventListener('click', () => {
        activeDomain = btn.dataset.dcDomain || 'all';
        renderDomainTabs();
        renderCatalogGrid();
      });
    });
  }

  function renderGuideDocsBar() {
    const wrap = document.getElementById('dcGuideDocsBar');
    if (!wrap || !catalogData) return;
    const docs = catalogData.guide_docs || [];
    wrap.innerHTML = docs.filter(d => d.exists).map(d =>
      `<button type="button" class="dc-doc-btn" data-dc-doc="${esc(d.key)}">${esc(d.icon || 'DOC')} <span>${esc(d.label)}</span></button>`
    ).join('');
    wrap.querySelectorAll('[data-dc-doc]').forEach(btn => {
      btn.addEventListener('click', () => openGuideDocModal(btn.dataset.dcDoc));
    });
  }

  function getItemContrastSummary(item) {
    const m = cardPaletteMode === 'dark' ? 'dark' : 'light';
    const audit = item.wcag_audit?.[m] || item.wcag_audit?.light || {};
    const textBg = audit.text_on_bg || {};
    const ratio = Number(textBg.ratio || 0).toFixed(1);
    const grade = audit.grade || 'AA';
    const cls = grade === 'AAA' ? 'aaa' : (grade === 'AA' ? 'aa' : 'review');
    return { ratio, grade, cls };
  }

  function renderVisualStageHtml(item, idx = 99) {
    const kind = item.entry_kind || 'theme';
    const kindLabel = kind === 'archive' ? '아카이브 시안' : (kind === 'deliverable' ? 'AI 웹 산출물' : (item.catalog_track === 'benchmark' ? '벤치마크' : '공식 테마'));
    const kindClass = `kind-${kind}`;
    const thumbUrl = item.thumb_url || item.thumb || '';
    const prevUrl = getItemMainPreviewUrl(item);
    const isSel = item.id === (catalogData.active_theme_id || catalogData.config?.selected_theme_id);
    const isDarkItem = item.default_mode === 'dark';
    const score = Number(item.agency_score?.total || 0);
    const wcag = getItemContrastSummary(item);
    const scoreBadgeClass = wcag.grade === 'AAA' ? 'score-aaa' : (wcag.grade === 'AA' ? 'score-aa' : 'score-review');
    const patCode = item.signature_pattern?.code || 'P1';
    const loadMode = idx < 6 ? 'eager' : 'lazy';

    let regionBadgeHtml = '';
    if (item.catalog_track === 'benchmark') {
      if (item.page_type === 'startup-landing') {
        regionBadgeHtml = `<span class="dc-badge is-landing">${item.region === 'kr' ? 'KR · ' : ''}스타트업 랜딩</span>`;
      } else if (item.page_type === 'commerce-detail') {
        regionBadgeHtml = `<span class="dc-badge is-pdp">${item.region === 'kr' ? 'KR · ' : ''}쇼핑몰 상세 PDP</span>`;
      } else if (item.region === 'kr') {
        regionBadgeHtml = '<span class="dc-badge is-kr">KR 국내</span>';
      } else if (item.region === 'global') {
        regionBadgeHtml = '<span class="dc-badge is-global">GLOBAL</span>';
      }
    }

    let mediaHtml = '';
    if (thumbUrl) {
      mediaHtml = `<img src="${esc(thumbUrl)}" alt="${esc(item.name || item.title)} 미리보기" loading="${loadMode}" decoding="${idx < 6 ? 'sync' : 'async'}">`;
    } else if (prevUrl) {
      const lp = cardPaletteMode === 'dark' ? (item.dark_palette || item.light_palette || {}) : (item.light_palette || {});
      const bg = lp.bg_base || '#0f172a';
      const fg = lp.text_main || '#f8fafc';
      const pr = lp.primary || '#2563eb';
      const embedUrl = withEmbedParam(prevUrl);
      const eagerAttr = idx < 6 ? ` src="${esc(embedUrl)}"` : '';
      mediaHtml = `
        <div class="dc-live-stage" style="background:${esc(bg)}">
          <div class="dc-live-fallback" style="color:${esc(fg)}">
            <span style="display:inline-block;width:36px;height:4px;border-radius:2px;background:${esc(pr)}"></span>
            <strong style="font-size:13px;word-break:keep-all">${esc(item.name || item.title)}</strong>
            <span style="font-size:11px;opacity:.82">${esc(item.benchmark_brand || item.domains || '')}</span>
          </div>
          <iframe class="dc-live-frame"${eagerAttr} data-live-src="${esc(embedUrl)}" title="${esc(item.name || item.title)} 라이브 프리뷰" loading="lazy" tabindex="-1" style="opacity:0;transition:opacity .22s ease" onload="this.style.opacity='1'"></iframe>
        </div>
      `;
    } else {
      const lp = item.light_palette || {};
      mediaHtml = `
        <div class="dc-live-fallback" style="background:${esc(lp.bg_base || '#0f172a')};color:${esc(lp.text_main || '#f8fafc')}">
          <strong>${esc(item.name || item.title)}</strong>
        </div>
      `;
    }

    return `
      <div class="dc-thumb-wrap${isDarkItem ? ' is-dark-backdrop' : ''}" title="${prevUrl ? '클릭 시 새 창 분할 보기로 열립니다' : ''}">
        <div class="dc-thumb-badges">
          <div class="dc-badge-group">
            ${regionBadgeHtml}
            <span class="dc-badge ${esc(kindClass)}">${esc(kindLabel)} · ${esc(patCode)}</span>
            ${isSel ? '<span class="dc-badge active">★ 기준</span>' : ''}
          </div>
          <span class="dc-badge ${scoreBadgeClass}">${score}점 · ${esc(wcag.grade)}</span>
        </div>
        <div class="dc-thumb-inner">
          ${mediaHtml}
        </div>
      </div>
    `;
  }

  function renderCatalogGrid() {
    const grid = document.getElementById('dcThemesGrid');
    const cntEl = document.getElementById('dcVisibleCount');
    if (!grid || !catalogData) return;

    const selectedId = catalogData.active_theme_id || catalogData.config?.selected_theme_id || 'soft-app';
    const q = searchQuery.trim().toLowerCase();

    let filtered = getUnifiedItems().filter(t => {
      if (activeOrigin !== 'all' && t.entry_kind !== activeOrigin) return false;
      if (!matchesTrack(t, activeTrack)) return false;
      if (activeDomain !== 'all' && getItemIndustryGroup(t) !== activeDomain) return false;
      if (activeMode === 'light' && t.default_mode !== 'light') return false;
      if (activeMode === 'dark' && t.default_mode !== 'dark') return false;
      if (activeMode === 'wcag_aaa') {
        const g = t.wcag_audit?.[t.default_mode === 'dark' ? 'dark' : 'light']?.grade;
        if (g !== 'AAA') return false;
      }
      if (q) {
        const tagsStr = Array.isArray(t.tags) ? t.tags.join(' ') : String(t.tags || '');
        const pat = `${t.signature_pattern?.code || ''} ${t.signature_pattern?.name || ''}`;
        const hay = `${t.id} ${t.name || ''} ${t.title || ''} ${t.tagline || ''} ${t.domains || ''} ${t.benchmark_brand || ''} ${t.benchmark_platform || ''} ${t.industry_group || ''} ${t.region || ''} ${t.page_type || ''} ${tagsStr} ${pat}`.toLowerCase();
        if (!hay.includes(q)) return false;
      }
      return true;
    });

    if (sortBy === 'score_desc') {
      filtered = [...filtered].sort((a, b) => Number(b.agency_score?.total || 0) - Number(a.agency_score?.total || 0));
    } else if (sortBy === 'portfolio_first') {
      const rank = { archive: 0, deliverable: 1, theme: 2 };
      filtered = [...filtered].sort((a, b) => (rank[a.entry_kind] ?? 9) - (rank[b.entry_kind] ?? 9));
    } else if (sortBy === 'contrast_desc') {
      filtered = [...filtered].sort((a, b) => Number(b.wcag_audit?.light?.text_on_bg?.ratio || 0) - Number(a.wcag_audit?.light?.text_on_bg?.ratio || 0));
    }

    if (cntEl) cntEl.textContent = String(filtered.length);

    if (!filtered.length) {
      grid.innerHTML = `<div class="empty-state" style="grid-column:1/-1;background:#fff;border:1px dashed #cbd5e1;border-radius:12px">검색 또는 필터 조건에 맞는 카탈로그 항목이 없습니다.</div>`;
      return;
    }

    grid.innerHTML = filtered.map((t, idx) => {
      const isSel = t.id === selectedId;
      const palette = cardPaletteMode === 'dark' ? (t.dark_palette || t.light_palette || {}) : (t.light_palette || {});
      const swatches = [palette.bg_base, palette.bg_surface || palette.bg_subtle, palette.primary, palette.accent, palette.text_main, palette.border].filter(Boolean);
      const swatchHtml = swatches.map(hex => `<span class="dc-swatch" style="background:${esc(hex)}" title="${esc(hex)}"></span>`).join('');
      const wcag = getItemContrastSummary(t);

      const prevs = t.previews || {};
      let previewLinksHtml = PREVIEW_LABELS.filter(p => prevs[p.key]).map(p =>
        `<a class="dc-preview-link${p.primary ? ' primary' : ''}" href="${esc(withViewSplit(prevs[p.key]))}" target="_blank" rel="noopener">${esc(p.label)}</a>`
      ).join('');

      if (!previewLinksHtml && (t.preview_url || t.entry_url)) {
        const mainUrl = withViewSplit(t.preview_url || t.entry_url);
        previewLinksHtml = `<a class="dc-preview-link primary" href="${esc(mainUrl)}" target="_blank" rel="noopener">분할 열기 ↗</a>`;
        if (t.brief_url) previewLinksHtml += `<a class="dc-preview-link" href="${esc(t.brief_url)}" target="_blank" rel="noopener">브리프</a>`;
        if (t.review_url) previewLinksHtml += `<a class="dc-preview-link" href="${esc(t.review_url)}" target="_blank" rel="noopener">검수표</a>`;
      }

      const displayName = t.name || t.title || t.id;
      const fontShort = String(t.font_display || 'Pretendard').split(',')[0].replace(/["']/g, '').trim();
      const cardSplitUrl = withViewSplit(getItemMainPreviewUrl(t));
      const benchChip = t.benchmark_brand
        ? `<div class="dc-bench-chip"><span>벤치마크: ${esc(t.benchmark_brand)}</span></div>`
        : '';

      return `
        <article class="dc-card${isSel ? ' is-selected' : ''}${cardSplitUrl ? ' dc-clickable' : ''}" data-theme-id="${esc(t.id)}"${cardSplitUrl ? ` data-split-url="${esc(cardSplitUrl)}"` : ''}>
          ${renderVisualStageHtml(t, idx)}
          <div class="dc-card-body">
            <div class="dc-card-head">
              <h3 class="dc-card-title">${esc(displayName)}</h3>
              <code class="dc-card-code" title="${esc(t.id)}">${esc(t.id)}</code>
            </div>
            ${benchChip}
            <div class="dc-card-tag">${esc(t.tagline || t.brief_excerpt || '')}</div>

            <div class="dc-specimen-strip" style="background:${esc(palette.bg_surface || palette.bg_base || '#f8fafc')};color:${esc(palette.text_main || '#0f172a')}">
              <div class="dc-swatches">${swatchHtml}</div>
              <span class="dc-wcag-pill ${wcag.cls}">본문 ${esc(wcag.ratio)}:1 · ${esc(wcag.grade)}</span>
            </div>

            <div class="dc-meta-row">
              <span class="dc-meta-chip">${esc(t.modeLabel || (t.default_mode === 'dark' ? '다크 기본' : '라이트 기본'))}</span>
              <span class="dc-meta-chip">${esc(fontShort)}</span>
              <span class="dc-meta-chip">R ${esc(t.radius_card || '12px')}</span>
              ${t.file_size_kb ? `<span class="dc-meta-chip">${esc(t.file_size_kb)} KB</span>` : ''}
            </div>

            ${previewLinksHtml ? `<div class="dc-preview-links">${previewLinksHtml}</div>` : ''}

            <div class="dc-card-actions">
              <button type="button" class="btn small" data-dc-detail="${esc(t.id)}">에이전시 검수 · 토큰</button>
              <button type="button" class="btn small${isSel ? '' : ' primary'}" data-dc-select="${esc(t.id)}" ${isSel ? 'disabled' : ''}>${isSel ? '✓ 기준 지정됨' : '★ 기준 지정'}</button>
              <button type="button" class="btn small" style="background:#eff6ff;border-color:#bfdbfe;color:#1d4ed8" data-dc-dispatch="${esc(t.id)}" data-dc-name="${esc(displayName)}">팀 지시</button>
            </div>
          </div>
        </article>
      `;
    }).join('');

    grid.querySelectorAll('[data-dc-detail]').forEach(btn => {
      btn.addEventListener('click', () => openItemInspectorModal(btn.dataset.dcDetail));
    });
    grid.querySelectorAll('[data-dc-select]').forEach(btn => {
      btn.addEventListener('click', () => setActiveTheme(btn.dataset.dcSelect));
    });
    grid.querySelectorAll('[data-dc-dispatch]').forEach(btn => {
      btn.addEventListener('click', () => dispatchWithTheme(btn.dataset.dcDispatch, btn.dataset.dcName));
    });
    grid.querySelectorAll('.dc-card[data-split-url]').forEach(card => {
      card.addEventListener('click', (ev) => {
        if (ev.target.closest('button, a, input, select, code, .dc-preview-links, .dc-card-actions')) return;
        const targetUrl = card.dataset.splitUrl;
        if (targetUrl) {
          window.open(targetUrl, '_blank', 'noopener');
        }
      });
    });

    bindLiveStageAutoScaling(grid);
  }

  let liveStageResizeObs = null;
  let modalWrapResizeObs = null;

  function applyStageFrameScale(stage) {
    const frame = stage?.querySelector('.dc-live-frame');
    if (!frame) return;
    const w = stage.clientWidth;
    const h = stage.clientHeight;
    if (!w || !h) return;
    const scale = Math.max(0.1, w / 1280);
    frame.style.width = '1280px';
    frame.style.height = `${Math.max(400, Math.round(h / scale))}px`;
    frame.style.transformOrigin = 'top left';
    frame.style.transform = `scale(${scale.toFixed(5)})`;
  }

  function bindLiveStageAutoScaling(rootGrid) {
    const stages = Array.from((rootGrid || document).querySelectorAll('.dc-live-stage'));
    stages.forEach(applyStageFrameScale);
    if (typeof ResizeObserver === 'function') {
      if (liveStageResizeObs) liveStageResizeObs.disconnect();
      liveStageResizeObs = new ResizeObserver((entries) => {
        for (const entry of entries) {
          applyStageFrameScale(entry.target);
        }
      });
      stages.forEach((s) => liveStageResizeObs.observe(s));
    }

    if (liveStageIo) liveStageIo.disconnect();
    const lazyFrames = Array.from((rootGrid || document).querySelectorAll('.dc-live-frame[data-live-src]:not([src])'));
    if (typeof IntersectionObserver === 'function' && lazyFrames.length) {
      liveStageIo = new IntersectionObserver((entries) => {
        for (const entry of entries) {
          if (!entry.isIntersecting) continue;
          const fr = entry.target;
          const src = fr.getAttribute('data-live-src');
          if (src && !fr.getAttribute('src')) {
            fr.setAttribute('src', src);
          }
          liveStageIo.unobserve(fr);
        }
      }, { rootMargin: '280px 0px' });
      lazyFrames.forEach((fr) => liveStageIo.observe(fr));
    } else {
      lazyFrames.slice(0, 12).forEach((fr) => {
        const src = fr.getAttribute('data-live-src');
        if (src) fr.setAttribute('src', src);
      });
    }
  }

  function applyModalViewportScales() {
    const dFrame = document.getElementById('dcVpDesktopFrame');
    const dWrap = dFrame?.parentElement;
    if (dWrap && dFrame && dWrap.clientWidth > 20 && dWrap.clientHeight > 20) {
      const dw = dWrap.clientWidth;
      const dh = dWrap.clientHeight;
      const ds = Math.max(0.15, dw / 1440);
      dFrame.style.width = '1440px';
      dFrame.style.height = `${Math.max(500, Math.round(dh / ds))}px`;
      dFrame.style.transformOrigin = 'top left';
      dFrame.style.transform = `scale(${ds.toFixed(5)})`;
    }

    const mFrame = document.getElementById('dcVpMobileFrame');
    const mWrap = mFrame?.parentElement;
    if (mWrap && mFrame && mWrap.clientWidth > 20 && mWrap.clientHeight > 20) {
      const mw = mWrap.clientWidth;
      const mh = mWrap.clientHeight;
      const ms = Math.min(1, Math.max(0.2, mw / 390));
      mFrame.style.width = '390px';
      mFrame.style.height = `${Math.max(500, Math.round(mh / ms))}px`;
      mFrame.style.position = 'absolute';
      mFrame.style.left = '50%';
      mFrame.style.top = '0';
      mFrame.style.margin = '0';
      mFrame.style.transformOrigin = 'top center';
      mFrame.style.transform = `translateX(-50%) scale(${ms.toFixed(5)})`;
    }
  }

  function ensureModalViewportAutoScaling() {
    if (typeof ResizeObserver !== 'function') return;
    if (modalWrapResizeObs) return;
    modalWrapResizeObs = new ResizeObserver(() => applyModalViewportScales());
    const dWrap = document.getElementById('dcVpDesktopFrame')?.parentElement;
    const mWrap = document.getElementById('dcVpMobileFrame')?.parentElement;
    if (dWrap) modalWrapResizeObs.observe(dWrap);
    if (mWrap) modalWrapResizeObs.observe(mWrap);
  }

  async function saveCatalogConfig(patch) {
    const res = await fetch('/ops/design-catalog/config', {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify(patch || {})
    });
    const d = await res.json().catch(() => null);
    if (res.ok && d && d.ok) {
      catalogData = d;
      updateHeaderAndKpis();
      renderOriginTabs();
      renderTrackTabs();
      renderDomainTabs();
      renderCatalogGrid();
      const msgEl = document.getElementById('dcSyncStatusMsg');
      if (msgEl && d.message) msgEl.textContent = d.message;
    }
    return d;
  }

  async function setActiveTheme(tid) {
    if (!tid) return;
    await saveCatalogConfig({ selected_theme_id: tid });
  }

  async function dispatchWithTheme(tid, tname) {
    const defaultGoal = `[디자인 카탈로그 기준 레퍼런스: ${tname} (${tid})] WCAG AA/AAA 기준 · 시그니처 패턴 · tokens.css 및 고도화 HTML/CSS 프로토타입 제작`;
    const goal = prompt(`[디자인팀 — ${tname} (${tid}) 기준] 실행할 프로젝트 목표를 입력하세요:`, defaultGoal);
    if (goal === null || !goal.trim()) return;
    await setActiveTheme(tid);
    try {
      const res = await fetch('/chat', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({
          message: goal.trim(),
          profile: 'standard',
          team_id: 'team-design',
          folder_mode: 'new',
          continue_dir: ''
        })
      });
      const d = await res.json().catch(() => ({}));
      const msgEl = document.getElementById('dcSyncStatusMsg');
      if (res.ok && d.mission_id) {
        if (msgEl) msgEl.textContent = `디자인팀 미션 시작됨 (${d.mission_id}) — 기준: ${tname}`;
        alert(`디자인팀(${tname} 기준) 미션이 시작되었습니다!\n미션 ID: ${d.mission_id}\n현황판에서 실시간 진행 상황을 확인할 수 있습니다.`);
      } else {
        alert(`미션 시작 실패: ${d.error || '오류 발생'}`);
      }
    } catch (err) {
      alert(`서버 통신 오류: ${err}`);
    }
  }

  function switchModalTab(tabKey) {
    document.querySelectorAll('[data-dc-mtab]').forEach(b => b.classList.toggle('active', b.dataset.dcMtab === tabKey));
    document.querySelectorAll('[data-dc-mpanel]').forEach(p => p.classList.toggle('active', p.dataset.dcMpanel === tabKey));
    if (tabKey === 'preview') requestAnimationFrame(applyModalViewportScales);
  }

  function renderWcagTableHtml(title, auditBlock) {
    if (!auditBlock) return '';
    const rows = [
      { key: 'text_on_bg', label: '본문 / 배경' },
      { key: 'muted_on_bg', label: '보조글자 / 배경' },
      { key: 'text_on_surface', label: '본문 / 카드표면' },
      { key: 'primary_on_bg', label: '포인트 / 배경' },
      { key: 'on_primary', label: '버튼글자 / 포인트' }
    ].map(r => {
      const c = auditBlock[r.key] || {};
      const st = c.status || '-';
      const pCls = st === 'AAA' ? 'aaa' : (st === 'AA' ? 'aa' : 'review');
      return `
        <tr>
          <td><strong>${esc(r.label)}</strong></td>
          <td>
            <span class="dc-wcag-pair">
              <span class="dc-mini-dot" style="background:${esc(c.fg || '#000')}"></span>${esc(c.fg || '-')}
              <span>/</span>
              <span class="dc-mini-dot" style="background:${esc(c.bg || '#fff')}"></span>${esc(c.bg || '-')}
            </span>
          </td>
          <td style="font-family:var(--font-mono);font-weight:800">${esc(c.ratio ?? '-')}:1</td>
          <td><span class="dc-wcag-pill ${pCls}">${esc(st)}</span></td>
        </tr>
      `;
    }).join('');
    const grade = auditBlock.grade || 'AA';
    const gCls = grade === 'AAA' ? 'aaa' : (grade === 'AA' ? 'aa' : 'review');
    return `
      <div class="dc-wcag-box">
        <h4><span>${esc(title)}</span><span class="dc-wcag-pill ${gCls}">${esc(grade)} · 평균 ${esc(auditBlock.average_ratio ?? '-')}:1</span></h4>
        <table class="dc-wcag-table">
          <thead><tr><th>검사 쌍</th><th>전경 / 배경</th><th>명암비</th><th>등급</th></tr></thead>
          <tbody>${rows}</tbody>
        </table>
      </div>
    `;
  }

  function renderModalAuditTab(item) {
    const score = item.agency_score || {};
    const scoreCards = document.getElementById('dcAuditScoreCards');
    if (scoreCards) {
      scoreCards.innerHTML = `
        <div class="dc-audit-kpi"><small>총합 에이전시 등급</small><strong>${esc(score.total ?? '-')} / 100</strong><div style="font-size:10px;font-weight:800;color:#0f6848;margin-top:2px">${esc(score.grade_label || 'SYSTEM')}</div></div>
        <div class="dc-audit-kpi"><small>WCAG 대비 점수</small><strong>${esc(score.contrast ?? '-')} / 25</strong><div style="font-size:10px;color:#64748b;margin-top:2px">sRGB 상대휘도 실측</div></div>
        <div class="dc-audit-kpi"><small>타이포 · 위계 · 그리드</small><strong>${esc(score.hierarchy ?? '-')} / 25</strong><div style="font-size:10px;color:#64748b;margin-top:2px">clamp() · 4px 리듬</div></div>
        <div class="dc-audit-kpi"><small>완성도 · 반응형</small><strong>${esc(Number(score.craft || 0) + Number(score.responsive || 0))} / 50</strong><div style="font-size:10px;color:#64748b;margin-top:2px">1440px / 390px 검증</div></div>
      `;
    }

    const warnings = [
      ...(item.wcag_audit?.light?.warnings || []).map(w => `[라이트] ${w}`),
      ...(item.wcag_audit?.dark?.warnings || []).map(w => `[다크] ${w}`)
    ];
    const warnEl = document.getElementById('dcAuditWarnBanner');
    if (warnEl) {
      if (warnings.length) {
        warnEl.style.display = 'block';
        warnEl.textContent = `대비 보완 권장 항목: ${warnings.join(' · ')}`;
      } else {
        warnEl.style.display = 'none';
      }
    }

    const wcagWrap = document.getElementById('dcWcagTablesWrap');
    if (wcagWrap) {
      wcagWrap.innerHTML =
        renderWcagTableHtml('라이트 모드 WCAG 2.1 실측', item.wcag_audit?.light) +
        renderWcagTableHtml('다크 모드 WCAG 2.1 실측', item.wcag_audit?.dark);
    }

    const pat = item.signature_pattern || {};
    const mot = item.motion_spec || {};
    const patBox = document.getElementById('dcPatternBox');
    if (patBox) {
      patBox.innerHTML = `
        <h4><span>시그니처 레이아웃 문법 &amp; 모션 스펙</span><span class="dc-wcag-pill aa">${esc(pat.code || 'P1')}</span></h4>
        <div style="font-size:12px;line-height:1.6;color:#1e293b">
          <div><strong>패턴명:</strong> ${esc(pat.name || '-')} — ${esc(pat.playbook_title || '')}</div>
          <div><strong>그리드 문법:</strong> ${esc(pat.layout_grammar || '-')}</div>
          <div><strong>권장 도메인:</strong> ${esc(pat.recommended_for || item.domains || '-')}</div>
          <div style="margin-top:6px;padding-top:6px;border-top:1px dashed #e2e8f0;font-family:var(--font-mono);font-size:11px">
            Easing: ${esc(mot.easing || 'cubic-bezier(0.22, 1, 0.36, 1)')} · Duration: ${esc(mot.duration_ms || '150~280ms')} · Max Concurrent: ${esc(mot.max_animations || 5)} · Reduced-Motion: 필수
          </div>
        </div>
      `;
    }

    const ts = item.type_scale || {};
    const sp = item.spacing_matrix || {};
    const tsBox = document.getElementById('dcTypeSpacingBox');
    if (tsBox) {
      const rampHtml = ['display', 'h1', 'h2', 'h3', 'body', 'caption', 'mono'].filter(k => ts[k]).map(k =>
        `<span class="dc-meta-chip"><strong>${esc(k)}</strong>: ${esc(ts[k].size || ts[k])} (${esc(ts[k].weight || '400')} / lh ${esc(ts[k].line_height || '1.5')})</span>`
      ).join('');
      const scaleChips = (sp.scale || [4, 8, 12, 16, 24, 32, 48, 64]).map(n =>
        `<span class="dc-meta-chip">${n}px</span>`
      ).join('');
      tsBox.innerHTML = `
        <h4><span>모듈러 타이포그래피 &amp; 4px 스페이싱 매트릭스</span><span style="font-family:var(--font-mono);font-size:11px">Container ${esc(sp.container_max || '1280px')} · Touch >= ${esc(sp.touch_target_min || '44px')}</span></h4>
        <div style="display:flex;flex-wrap:wrap;gap:6px;margin-bottom:8px">${rampHtml}</div>
        <div style="display:flex;flex-wrap:wrap;gap:6px">${scaleChips}</div>
      `;
    }

    const doList = (item.do_rules || []).map(r => `<li>${esc(r)}</li>`).join('') || '<li>WCAG 대비와 4px 여백 리듬을 준수합니다.</li>';
    const dontList = (item.dont_rules || []).map(r => `<li>${esc(r)}</li>`).join('') || '<li>보라-파랑 AI 클리셰 그라디언트와 과도한 네온 글로우를 피합니다.</li>';
    const ddWrap = document.getElementById('dcDoDontWrap');
    if (ddWrap) {
      ddWrap.innerHTML = `
        <div class="dc-rule-box do"><h4 style="color:#065f46">DO · 권장 실행 지침</h4><ul>${doList}</ul></div>
        <div class="dc-rule-box dont"><h4 style="color:#b91c1c">DON'T · AI-Slop 금지 지침</h4><ul>${dontList}</ul></div>
      `;
    }
  }

  function renderModalTokenFormat(fmt) {
    modalTokenFmt = fmt || 'css';
    document.querySelectorAll('[data-dc-fmt]').forEach(b => b.classList.toggle('active', b.dataset.dcFmt === modalTokenFmt));
    const pre = document.getElementById('dcModalTokensPre');
    if (!pre || !modalItem) return;
    const exportsMap = modalItem.token_exports || {};
    pre.textContent = exportsMap[modalTokenFmt] || modalItem.css_tokens || '// 토큰 데이터 없음';
  }

  function setViewportUrls(url) {
    const dFrame = document.getElementById('dcVpDesktopFrame');
    const mFrame = document.getElementById('dcVpMobileFrame');
    const ext = document.getElementById('dcViewportExternalLink');
    const empty = document.getElementById('dcViewportEmptyMsg');
    const stage = document.getElementById('dcViewportStage');
    const floatDock = document.getElementById('dcViewportLayoutSwitch');
    if (!url) {
      if (dFrame) dFrame.src = 'about:blank';
      if (mFrame) mFrame.src = 'about:blank';
      if (stage) stage.style.display = 'none';
      if (floatDock) floatDock.style.display = 'none';
      if (empty) empty.style.display = 'block';
      if (ext) ext.style.display = 'none';
      return;
    }
    if (stage) stage.style.display = 'grid';
    if (floatDock) floatDock.style.display = 'inline-flex';
    if (empty) empty.style.display = 'none';
    if (ext) {
      ext.style.display = 'inline-flex';
      ext.href = withViewSplit(url);
    }
    setupModalIframeSyncPair();
    if (dFrame) dFrame.src = withEmbedParam(url, 'web');
    if (mFrame) mFrame.src = withEmbedParam(url, 'mobile');
  }

  function renderModalPreviewTab(item) {
    const pillsWrap = document.getElementById('dcViewportPagePills');
    const prevs = item.previews || {};
    const entries = PREVIEW_LABELS.filter(p => prevs[p.key]).map(p => ({ label: p.label.replace(' ↗', ''), url: prevs[p.key] }));
    if (!entries.length && (item.preview_url || item.entry_url)) {
      entries.push({ label: '메인 라이브', url: item.preview_url || item.entry_url });
    }
    if (pillsWrap) {
      pillsWrap.innerHTML = entries.map((e, idx) =>
        `<button type="button" class="dc-tab${idx === 0 ? ' active' : ''}" data-dc-vp-url="${esc(e.url)}">${esc(e.label)}</button>`
      ).join('');
      pillsWrap.querySelectorAll('[data-dc-vp-url]').forEach(btn => {
        btn.addEventListener('click', () => {
          pillsWrap.querySelectorAll('[data-dc-vp-url]').forEach(b => b.classList.remove('active'));
          btn.classList.add('active');
          setViewportUrls(btn.dataset.dcVpUrl);
        });
      });
    }
    setViewportUrls(entries[0]?.url || '');
  }

  function showModal() {
    document.getElementById('dcDetailModal')?.classList.add('open');
    ensureModalViewportAutoScaling();
    requestAnimationFrame(applyModalViewportScales);
  }
  function closeModal() {
    document.getElementById('dcDetailModal')?.classList.remove('open');
    const dFrame = document.getElementById('dcVpDesktopFrame');
    const mFrame = document.getElementById('dcVpMobileFrame');
    if (dFrame) dFrame.src = 'about:blank';
    if (mFrame) mFrame.src = 'about:blank';
  }

  async function openItemInspectorModal(itemId) {
    const res = await fetch(`/ops/design-catalog/theme?id=${encodeURIComponent(itemId)}`, { cache: 'no-store' });
    const d = await res.json().catch(() => null);
    if (!res.ok || !d || !d.ok) return;
    const item = d.theme;
    modalItem = item;

    const kindLabel = item.entry_kind === 'archive' ? 'ARCHIVE PORTFOLIO' : (item.entry_kind === 'deliverable' ? 'AI DELIVERABLE' : (item.catalog_track === 'benchmark' ? `BENCHMARK · ${(item.region || '').toUpperCase()}` : 'DESIGN THEME'));
    document.getElementById('dcModalTabs').style.display = 'flex';
    document.getElementById('dcModalEyebrow').textContent = `${kindLabel} · ${(item.industry_group || item.domainGroup || 'SYSTEM').toUpperCase()}`;
    document.getElementById('dcModalTitle').textContent = `${item.name || item.title} (${item.id})`;
    const benchStr = item.benchmark_brand ? ` · 기준: ${item.benchmark_brand}` : '';
    document.getElementById('dcModalSub').textContent = `${item.tagline || item.brief_excerpt || ''} · ${item.domains || ''}${benchStr}`;

    const specSections = [];
    if (item.brief_markdown) specSections.push(`=== 브리프 (brief.md) ===\n${item.brief_markdown}`);
    if (item.review_markdown) specSections.push(`=== 에이전시 검수 시트 (review_sheet.md) ===\n${item.review_markdown}`);
    if (item.extracted_css_vars && Object.keys(item.extracted_css_vars).length) {
      specSections.push(`=== 추출된 CSS 커스텀 프로퍼티 ===\n${JSON.stringify(item.extracted_css_vars, null, 2)}`);
    }
    const rawSpec = item.raw_markdown || item.markdown || specSections.join('\n\n') || item.html_summary || '상세 명세 원문이 없습니다.';
    document.getElementById('dcModalBodyPre').textContent = rawSpec;
    document.getElementById('dcModalPathHint').textContent = item.md_path || item.preview_url || item.id || '';

    const actBtn = document.getElementById('btnModalSetActiveTheme');
    const dispBtn = document.getElementById('btnModalDispatchTeam');
    if (actBtn) actBtn.style.display = 'inline-flex';
    if (dispBtn) dispBtn.style.display = 'inline-flex';

    renderModalPreviewTab(item);
    renderModalAuditTab(item);
    renderModalTokenFormat('css');
    switchModalTab('preview');
    showModal();
  }

  async function openGuideDocModal(key) {
    const res = await fetch(`/ops/design-catalog/doc?key=${encodeURIComponent(key)}`, { cache: 'no-store' });
    const d = await res.json().catch(() => null);
    if (!res.ok || !d || !d.ok) return;
    const doc = d.doc;
    modalItem = null;
    document.getElementById('dcModalTabs').style.display = 'none';
    switchModalTab('spec');
    document.getElementById('dcModalEyebrow').textContent = 'DESIGN TEAM GUIDE';
    document.getElementById('dcModalTitle').textContent = `${doc.icon || 'DOC'} ${doc.label}`;
    document.getElementById('dcModalSub').textContent = '디자인팀(team-design) 기준 문서 원문';
    document.getElementById('dcModalBodyPre').textContent = doc.content || '';
    document.getElementById('dcModalPathHint').textContent = doc.path || '';
    const actBtn = document.getElementById('btnModalSetActiveTheme');
    const dispBtn = document.getElementById('btnModalDispatchTeam');
    if (actBtn) actBtn.style.display = 'none';
    if (dispBtn) dispBtn.style.display = 'none';
    setViewportUrls('');
    showModal();
  }

  async function loadCatalog() {
    try {
      const res = await fetch('/ops/design-catalog', { cache: 'no-store' });
      const d = await res.json();
      if (res.ok && d && d.ok) {
        catalogData = d;
        updateHeaderAndKpis();
        renderOriginTabs();
        renderTrackTabs();
        renderDomainTabs();
        renderGuideDocsBar();
        renderCatalogGrid();
      }
    } catch (_) { }
  }

  document.querySelectorAll('[data-dc-card-palette]').forEach(btn => {
    btn.addEventListener('click', () => {
      cardPaletteMode = btn.dataset.dcCardPalette || 'light';
      document.querySelectorAll('[data-dc-card-palette]').forEach(b => b.classList.toggle('active', b === btn));
      renderCatalogGrid();
    });
  });

  document.getElementById('dcSortSelect')?.addEventListener('change', (ev) => {
    sortBy = ev.target.value || 'default';
    renderCatalogGrid();
  });
  document.getElementById('dcModeFilter')?.addEventListener('change', (ev) => {
    activeMode = ev.target.value || 'all';
    renderCatalogGrid();
  });
  document.getElementById('dcSearchInput')?.addEventListener('input', (ev) => {
    searchQuery = ev.target.value || '';
    renderCatalogGrid();
  });
  document.getElementById('dcAutoDesignChk')?.addEventListener('change', (ev) => {
    saveCatalogConfig({ auto_inject_design_team: Boolean(ev.target.checked) });
  });
  document.getElementById('dcAutoCoreChk')?.addEventListener('change', (ev) => {
    saveCatalogConfig({ auto_inject_core_team: Boolean(ev.target.checked) });
  });

  document.getElementById('btnRefreshCatalog')?.addEventListener('click', async (ev) => {
    const btn = ev.currentTarget;
    const orig = btn.textContent;
    btn.disabled = true;
    btn.textContent = '재스캔 중...';
    try {
      await loadCatalog();
      const msgEl = document.getElementById('dcSyncStatusMsg');
      if (msgEl && catalogData?.counts) {
        const c = catalogData.counts;
        msgEl.style.color = '#0f6848';
        msgEl.textContent = `내부 자산 재스캔 완료: 통합 ${c.total}종 (테마 ${c.themes} · 아카이브 ${c.archives} · 웹 산출물 ${c.deliverables})`;
      }
    } finally {
      btn.disabled = false;
      btn.textContent = orig;
    }
  });
  document.getElementById('btnSyncCatalogSource')?.addEventListener('click', async (ev) => {
    if (!window.confirm('모든 테마·포트폴리오·지식베이스는 이미 VINCO 내부로 이식되어 동작합니다.\n\n외부 my-paly-ground 원본 폴더를 별도로 수정해 다시 덮어쓰기 가져오시겠습니까?')) {
      return;
    }
    const btn = ev.currentTarget;
    const orig = btn.textContent;
    btn.disabled = true;
    btn.textContent = '가져오는 중...';
    try {
      const res = await fetch('/ops/design-catalog/sync-source', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({})
      });
      const d = await res.json().catch(() => null);
      const msgEl = document.getElementById('dcSyncStatusMsg');
      if (res.ok && d && d.ok) {
        catalogData = d;
        updateHeaderAndKpis();
        renderOriginTabs();
        renderTrackTabs();
        renderDomainTabs();
        renderGuideDocsBar();
        renderCatalogGrid();
        if (msgEl) msgEl.textContent = d.message || '동기화 완료';
      } else if (msgEl) {
        msgEl.style.color = '#b91c1c';
        msgEl.textContent = d?.error || '동기화 실패';
      }
    } finally {
      btn.disabled = false;
      btn.textContent = orig;
    }
  });

  document.querySelectorAll('[data-dc-mtab]').forEach(btn => {
    btn.addEventListener('click', () => switchModalTab(btn.dataset.dcMtab));
  });
  document.querySelectorAll('[data-dc-fmt]').forEach(btn => {
    btn.addEventListener('click', () => renderModalTokenFormat(btn.dataset.dcFmt));
  });
  document.querySelectorAll('[data-dc-vp]').forEach(btn => {
    btn.addEventListener('click', () => {
      const vp = btn.dataset.dcVp || 'split';
      document.querySelectorAll('[data-dc-vp]').forEach(b => b.classList.toggle('active', b === btn));
      const stage = document.getElementById('dcViewportStage');
      const dCard = document.getElementById('dcVpDesktopCard');
      const mCard = document.getElementById('dcVpMobileCard');
      const dFrame = document.getElementById('dcVpDesktopFrame');
      const mFrame = document.getElementById('dcVpMobileFrame');
      if (!stage) return;
      stage.classList.remove('single-desktop', 'single-mobile');
      if (vp === 'desktop') {
        stage.classList.add('single-desktop');
        if (dCard) dCard.style.display = 'flex';
        if (mCard) mCard.style.display = 'none';
      } else if (vp === 'mobile') {
        stage.classList.add('single-mobile');
        if (dCard) dCard.style.display = 'none';
        if (mCard) mCard.style.display = 'flex';
      } else {
        if (dCard) dCard.style.display = 'flex';
        if (mCard) mCard.style.display = 'flex';
      }
      requestAnimationFrame(applyModalViewportScales);
    });
  });

  document.getElementById('btnDcModalSync')?.addEventListener('click', (ev) => {
    modalSyncEnabled = !modalSyncEnabled;
    const btn = ev.currentTarget;
    btn.classList.toggle('active', modalSyncEnabled);
    btn.setAttribute('aria-pressed', modalSyncEnabled ? 'true' : 'false');
    btn.title = modalSyncEnabled ? '1440px · 390px 스크롤 & 테마 동기화 ON' : '스크롤 & 테마 동기화 OFF';
  });

  document.getElementById('btnDcModalThemeMode')?.addEventListener('click', () => {
    const dFrame = document.getElementById('dcVpDesktopFrame');
    const mFrame = document.getElementById('dcVpMobileFrame');
    let cur = '';
    try { cur = readFrameDocMode(dFrame?.contentDocument) || readFrameDocMode(mFrame?.contentDocument); } catch (_) { }
    const next = cur === 'dark' ? 'light' : 'dark';
    modalModeSyncLock = true;
    try {
      if (dFrame?.contentDocument) applyFrameDocMode(dFrame.contentDocument, next);
      if (mFrame?.contentDocument) applyFrameDocMode(mFrame.contentDocument, next);
      updateModalModeIcon(next);
    } catch (_) { }
    setTimeout(() => { modalModeSyncLock = false; }, 60);
  });

  document.getElementById('btnCopyDcTokenExport')?.addEventListener('click', async (ev) => {
    const txt = document.getElementById('dcModalTokensPre')?.textContent || '';
    if (!txt) return;
    try {
      await navigator.clipboard.writeText(txt);
      ev.currentTarget.textContent = '✓ 복사 완료';
      setTimeout(() => { ev.currentTarget.textContent = '현재 포맷 복사'; }, 1600);
    } catch (_) { }
  });
  document.getElementById('btnModalSetActiveTheme')?.addEventListener('click', async () => {
    if (!modalItem?.id) return;
    await setActiveTheme(modalItem.id);
    closeModal();
  });
  document.getElementById('btnModalDispatchTeam')?.addEventListener('click', async () => {
    if (!modalItem?.id) return;
    const tid = modalItem.id;
    const tname = modalItem.name || modalItem.title || tid;
    closeModal();
    await dispatchWithTheme(tid, tname);
  });

  document.getElementById('btnCloseDcModal')?.addEventListener('click', closeModal);
  document.getElementById('btnCloseDcModalFoot')?.addEventListener('click', closeModal);
  document.getElementById('dcDetailModal')?.addEventListener('click', (ev) => {
    if (ev.target === ev.currentTarget) closeModal();
  });

  loadCatalog();
})();

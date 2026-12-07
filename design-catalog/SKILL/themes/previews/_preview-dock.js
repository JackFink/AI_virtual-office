(() => {
  'use strict';
  if (window.__VINCO_PREVIEW_DOCK_INIT__) return;
  window.__VINCO_PREVIEW_DOCK_INIT__ = true;

  const VIEW_SELECTOR = '[role="group"][aria-label*="화면 보기"]';
  const MODE_SELECTORS = ['#modeToggleBtn', '#themeToggle', '#modeBtn'];
  const BACK_SELECTORS = ['#dashBackBtn'];
  const DOCK_POS_KEY = 'vinco_preview_dock_pos_v1';
  const DOCK_COLLAPSE_KEY = 'vinco_preview_dock_collapsed_v1';
  const DOCK_SYNC_KEY = 'vinco_preview_dock_sync_v1';

  const params = new URLSearchParams(window.location.search || '');
  const isEmbed = params.get('embed') === '1' || params.get('dock') === '0' || window.self !== window.top;

  function findFirst(selectors, rootDoc) {
    const doc = rootDoc || document;
    for (const sel of selectors) {
      const el = doc.querySelector(sel);
      if (el) return el;
    }
    return null;
  }

  function readDocMode(doc) {
    const d = doc || document;
    const html = d.documentElement;
    const body = d.body;
    const m = (
      html?.getAttribute('data-mode') ||
      html?.getAttribute('data-theme') ||
      body?.getAttribute('data-mode') ||
      body?.getAttribute('data-theme') ||
      ''
    ).toLowerCase();
    return m === 'dark' ? 'dark' : (m === 'light' ? 'light' : '');
  }

  function setDocMode(doc, targetMode) {
    if (!doc) return;
    const cur = readDocMode(doc);
    if (cur === targetMode) return;
    const btn = findFirst(MODE_SELECTORS, doc);
    if (btn) {
      btn.click();
      return;
    }
    const html = doc.documentElement;
    if (html) {
      const attr = html.hasAttribute('data-theme') ? 'data-theme' : 'data-mode';
      html.setAttribute(attr, targetMode);
    }
  }

  function buildEmbedUrl(modeHint) {
    try {
      const u = new URL(window.location.href);
      u.searchParams.delete('view');
      u.searchParams.set('embed', '1');
      if (modeHint) u.searchParams.set('mode', modeHint);
      return u.toString();
    } catch (_) {
      return window.location.href;
    }
  }

  function parkLegacyControls() {
    const viewGroup = document.querySelector(VIEW_SELECTOR);
    const modeBtn = findFirst(MODE_SELECTORS);
    const backBtn = findFirst(BACK_SELECTORS);
    const hasNativeView = Boolean(viewGroup);

    const controlsToPark = [];
    if (viewGroup) {
      controlsToPark.push(viewGroup);
      if (modeBtn) controlsToPark.push(modeBtn);
      if (backBtn) controlsToPark.push(backBtn);
    }

    if (controlsToPark.length) {
      let bridge = document.getElementById('dcDockLegacyBridge');
      if (!bridge) {
        bridge = document.createElement('div');
        bridge.id = 'dcDockLegacyBridge';
        bridge.hidden = true;
        bridge.setAttribute('aria-hidden', 'true');
        bridge.style.cssText = 'display:none!important;position:absolute!important;width:0!important;height:0!important;overflow:hidden!important;pointer-events:none!important;';
        (document.body || document.documentElement).appendChild(bridge);
      }
      const oldParents = new Set();
      for (const el of controlsToPark) {
        if (el.parentElement && el.parentElement !== bridge) {
          oldParents.add(el.parentElement);
        }
        bridge.appendChild(el);
      }
      for (const parent of oldParents) {
        const tag = (parent.tagName || '').toLowerCase();
        if (tag === 'div' && parent.children.length === 0 && !(parent.textContent || '').trim()) {
          parent.remove();
        }
      }
    }

    return { viewGroup, modeBtn, backBtn, hasNativeView };
  }

  function createDock(controls) {
    if (isEmbed) return;

    const host = document.createElement('div');
    host.id = 'dcFloatingPreviewDockHost';
    host.style.cssText = 'position:fixed;z-index:2147483000;pointer-events:auto;';
    (document.body || document.documentElement).appendChild(host);

    const shadow = host.attachShadow({ mode: 'open' });

    const ICONS = {
      grip: '<svg viewBox="0 0 24 24"><circle cx="9" cy="6" r="1.5" fill="currentColor" stroke="none"/><circle cx="15" cy="6" r="1.5" fill="currentColor" stroke="none"/><circle cx="9" cy="12" r="1.5" fill="currentColor" stroke="none"/><circle cx="15" cy="12" r="1.5" fill="currentColor" stroke="none"/><circle cx="9" cy="18" r="1.5" fill="currentColor" stroke="none"/><circle cx="15" cy="18" r="1.5" fill="currentColor" stroke="none"/></svg>',
      web: '<svg viewBox="0 0 24 24"><rect x="2" y="3" width="20" height="14" rx="2"/><path d="M8 21h8"/><path d="M12 17v4"/></svg>',
      mobile: '<svg viewBox="0 0 24 24"><rect x="5" y="2" width="14" height="20" rx="2"/><path d="M12 18h.01"/></svg>',
      split: '<svg viewBox="0 0 24 24"><rect x="3" y="4" width="18" height="16" rx="2"/><path d="M12 4v16"/></svg>',
      sync: '<svg viewBox="0 0 24 24"><path d="M10 13a5 5 0 0 0 7.54.54l3-3a5 5 0 0 0-7.07-7.07l-1.72 1.71"/><path d="M14 11a5 5 0 0 0-7.54-.54l-3 3a5 5 0 0 0 7.07 7.07l1.71-1.71"/></svg>',
      moon: '<svg viewBox="0 0 24 24"><path d="M12 3a6 6 0 0 0 9 9 9 9 0 1 1-9-9Z"/></svg>',
      sun: '<svg viewBox="0 0 24 24"><circle cx="12" cy="12" r="4"/><path d="M12 2v2"/><path d="M12 20v2"/><path d="m4.93 4.93 1.41 1.41"/><path d="m17.66 17.66 1.41 1.41"/><path d="M2 12h2"/><path d="M20 12h2"/><path d="m6.34 17.66-1.41 1.41"/><path d="m19.07 4.93-1.41 1.41"/></svg>',
      catalog: '<svg viewBox="0 0 24 24"><rect x="3" y="3" width="7" height="7" rx="1"/><rect x="14" y="3" width="7" height="7" rx="1"/><rect x="14" y="14" width="7" height="7" rx="1"/><rect x="3" y="14" width="7" height="7" rx="1"/></svg>',
      collapse: '<svg viewBox="0 0 24 24"><path d="m9 18 6-6-6-6"/></svg>',
      expand: '<svg viewBox="0 0 24 24"><circle cx="12" cy="12" r="2.5"/><path d="M2 12s3.5-6 10-6 10 6 10 6-3.5 6-10 6-10-6-10-6Z"/></svg>',
      close: '<svg viewBox="0 0 24 24"><path d="M18 6 6 18"/><path d="m6 6 12 12"/></svg>'
    };

    const style = document.createElement('style');
    style.textContent = `
      :host {
        all: initial;
        font-family: Pretendard, -apple-system, BlinkMacSystemFont, "Segoe UI", sans-serif;
      }
      .vp-overlay {
        position: fixed;
        inset: 0;
        background: rgba(15, 23, 42, 0.88);
        backdrop-filter: blur(10px);
        -webkit-backdrop-filter: blur(10px);
        display: none;
        padding: 16px 18px 80px;
        z-index: 1;
        box-sizing: border-box;
      }
      .vp-overlay.mode-mobile {
        display: flex;
        align-items: center;
        justify-content: center;
      }
      .vp-overlay.mode-split {
        display: grid;
        grid-template-columns: minmax(0, 1fr) 406px;
        gap: 16px;
        align-items: stretch;
      }
      @media (max-width: 980px) {
        .vp-overlay.mode-split {
          grid-template-columns: 1fr;
          grid-template-rows: 1fr 1fr;
        }
      }
      .vp-desk-pane {
        display: none;
        flex-direction: column;
        border-radius: 14px;
        border: 1px solid rgba(255, 255, 255, 0.16);
        background: #ffffff;
        overflow: hidden;
        box-shadow: 0 20px 50px rgba(0, 0, 0, 0.42);
      }
      .vp-overlay.mode-split .vp-desk-pane {
        display: flex;
      }
      .vp-pane-bar {
        height: 30px;
        background: #0f172a;
        color: #cbd5e1;
        font-size: 11px;
        font-weight: 700;
        padding: 0 14px;
        display: flex;
        align-items: center;
        justify-content: space-between;
        border-bottom: 1px solid rgba(255, 255, 255, 0.08);
        flex-shrink: 0;
      }
      .vp-pane-iframe {
        width: 100%;
        flex: 1;
        border: 0;
        background: #fff;
      }
      .phone-bezel {
        width: 390px;
        max-width: 100%;
        height: 100%;
        max-height: 820px;
        margin: 0 auto;
        background: #0f172a;
        border: 8px solid #1e293b;
        border-radius: 30px;
        box-shadow: 0 24px 56px rgba(0, 0, 0, 0.5);
        overflow: hidden;
        display: flex;
        flex-direction: column;
        box-sizing: border-box;
      }
      .vp-overlay.mode-mobile .phone-bezel {
        height: min(812px, calc(100vh - 110px));
      }
      .phone-close {
        border: 0;
        background: transparent;
        color: #94a3b8;
        width: 22px;
        height: 22px;
        display: inline-flex;
        align-items: center;
        justify-content: center;
        cursor: pointer;
        border-radius: 999px;
      }
      .phone-close:hover {
        background: rgba(255, 255, 255, 0.14);
        color: #fff;
      }
      .phone-close svg {
        width: 14px;
        height: 14px;
        fill: none;
        stroke: currentColor;
        stroke-width: 2;
      }
      .dock-shell {
        position: fixed;
        right: 20px;
        bottom: 20px;
        z-index: 10;
        display: flex;
        align-items: center;
        gap: 3px;
        padding: 5px;
        border-radius: 999px;
        background: rgba(15, 23, 42, 0.9);
        color: #f8fafc;
        border: 1px solid rgba(255, 255, 255, 0.16);
        box-shadow: 0 14px 36px rgba(2, 6, 23, 0.34), 0 2px 8px rgba(2, 6, 23, 0.22);
        backdrop-filter: blur(14px);
        -webkit-backdrop-filter: blur(14px);
        user-select: none;
        transition: opacity 0.18s ease, box-shadow 0.18s ease;
      }
      .dock-shell.is-dragging {
        opacity: 0.92;
        cursor: grabbing;
      }
      .dock-shell.is-collapsed {
        padding: 4px;
      }
      .dock-shell.is-collapsed .dock-item:not(.dock-expand) {
        display: none;
      }
      .dock-shell:not(.is-collapsed) .dock-expand {
        display: none;
      }
      .dock-grip {
        width: 24px;
        height: 34px;
        display: inline-flex;
        align-items: center;
        justify-content: center;
        color: rgba(203, 213, 225, 0.72);
        cursor: grab;
        border-radius: 999px;
        padding: 0;
        border: 0;
        background: transparent;
      }
      .dock-grip:hover {
        color: #ffffff;
        background: rgba(255, 255, 255, 0.08);
      }
      .dock-grip svg {
        width: 15px;
        height: 15px;
      }
      .dock-sep {
        width: 1px;
        height: 18px;
        background: rgba(255, 255, 255, 0.16);
        margin: 0 3px;
        flex-shrink: 0;
      }
      .dock-btn {
        position: relative;
        width: 36px;
        height: 36px;
        border-radius: 999px;
        border: 0;
        background: transparent;
        color: #cbd5e1;
        display: inline-flex;
        align-items: center;
        justify-content: center;
        cursor: pointer;
        text-decoration: none;
        padding: 0;
        transition: background 0.15s ease, color 0.15s ease, transform 0.12s ease;
      }
      .dock-btn:hover {
        background: rgba(255, 255, 255, 0.13);
        color: #ffffff;
      }
      .dock-btn:active {
        transform: scale(0.94);
      }
      .dock-btn:focus-visible {
        outline: 2px solid #38bdf8;
        outline-offset: 1px;
      }
      .dock-btn[aria-pressed="true"] {
        background: #ffffff;
        color: #0f172a;
        box-shadow: 0 2px 8px rgba(0, 0, 0, 0.25);
      }
      .dock-btn[data-act="sync"][aria-pressed="true"] {
        background: #10b981;
        color: #ffffff;
      }
      .dock-btn svg {
        width: 17px;
        height: 17px;
        fill: none;
        stroke: currentColor;
        stroke-width: 2;
        stroke-linecap: round;
        stroke-linejoin: round;
        pointer-events: none;
      }
      .dock-pages {
        display: inline-flex;
        align-items: center;
        gap: 2px;
        padding: 2px;
        border-radius: 999px;
        background: rgba(255, 255, 255, 0.08);
      }
      .dock-page-link {
        height: 30px;
        padding: 0 9px;
        border-radius: 999px;
        color: #cbd5e1;
        font-size: 11px;
        font-weight: 700;
        text-decoration: none;
        display: inline-flex;
        align-items: center;
        justify-content: center;
        white-space: nowrap;
        transition: background 0.14s ease, color 0.14s ease;
      }
      .dock-page-link:hover {
        background: rgba(255, 255, 255, 0.14);
        color: #ffffff;
      }
      .dock-page-link[aria-current="page"] {
        background: #ffffff;
        color: #0f172a;
      }
      @media (max-width: 640px) {
        .dock-shell {
          max-width: calc(100vw - 16px);
          overflow-x: auto;
          scrollbar-width: none;
        }
        .dock-shell::-webkit-scrollbar { display: none; }
        .dock-page-link {
          padding: 0 7px;
          font-size: 10.5px;
        }
      }
      .dock-btn::after {
        content: attr(data-tip);
        position: absolute;
        bottom: calc(100% + 9px);
        left: 50%;
        transform: translateX(-50%) translateY(4px);
        background: rgba(15, 23, 42, 0.96);
        color: #f8fafc;
        border: 1px solid rgba(255, 255, 255, 0.14);
        font-size: 11px;
        font-weight: 600;
        line-height: 1;
        white-space: nowrap;
        padding: 6px 9px;
        border-radius: 7px;
        box-shadow: 0 6px 18px rgba(0, 0, 0, 0.28);
        opacity: 0;
        pointer-events: none;
        transition: opacity 0.14s ease, transform 0.14s ease;
      }
      .dock-btn:hover::after,
      .dock-btn:focus-visible::after {
        opacity: 1;
        transform: translateX(-50%) translateY(0);
      }
      .dock-expand {
        width: 38px;
        height: 38px;
        color: #f8fafc;
      }
      @media (prefers-reduced-motion: reduce) {
        .dock-shell, .dock-btn, .dock-btn::after {
          transition: none !important;
        }
      }
    `;
    shadow.appendChild(style);

    const overlay = document.createElement('div');
    overlay.className = 'vp-overlay';
    overlay.setAttribute('role', 'dialog');
    overlay.setAttribute('aria-label', '웹/모바일 미리보기');
    overlay.innerHTML = `
      <div class="vp-desk-pane">
        <div class="vp-pane-bar">
          <span>DESKTOP VIEWPORT · LIVE WEB</span>
          <span class="vp-sync-pill" style="font-size:10px;opacity:.85">스크롤 · 테마 동기화 ON</span>
        </div>
        <iframe class="vp-pane-iframe" data-frame="desk" title="데스크톱 뷰포트"></iframe>
      </div>
      <div class="phone-bezel">
        <div class="vp-pane-bar">
          <span>390 × 844 MOBILE VIEWPORT</span>
          <button type="button" class="phone-close" aria-label="웹 단독 보기로 돌아가기">${ICONS.close}</button>
        </div>
        <iframe class="vp-pane-iframe" data-frame="mobile" title="모바일 390px 뷰포트"></iframe>
      </div>
    `;
    shadow.appendChild(overlay);
    const deskFrame = overlay.querySelector('[data-frame="desk"]');
    const phoneFrame = overlay.querySelector('[data-frame="mobile"]');
    const phoneCloseBtn = overlay.querySelector('.phone-close');
    const syncPillLabel = overlay.querySelector('.vp-sync-pill');

    let universalMode = 'web'; // 'web' | 'mobile' | 'split'
    let syncEnabled = true;
    try {
      if (sessionStorage.getItem(DOCK_SYNC_KEY) === '0') syncEnabled = false;
    } catch (_) { }

    let activeScrollLock = null;
    let scrollUnlockTimer = null;
    let modeSyncLock = false;
    const frameObservers = new Map();

    function getMaxScroll(doc) {
      const se = doc?.scrollingElement || doc?.documentElement || doc?.body;
      if (!se) return 0;
      return Math.max(0, se.scrollHeight - se.clientHeight);
    }

    function mirrorScroll(srcFrame, dstFrame, targetEl) {
      if (!syncEnabled || universalMode !== 'split') return;
      if (activeScrollLock && activeScrollLock !== srcFrame) return;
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
        const srcMax = getMaxScroll(srcDoc);
        if (srcMax <= 0) return;
        ratio = (srcRoot.scrollTop || srcFrame.contentWindow?.scrollY || 0) / srcMax;
      } else {
        const elMax = Math.max(0, targetEl.scrollHeight - targetEl.clientHeight);
        if (elMax <= 0) return;
        ratio = targetEl.scrollTop / elMax;
        if (targetEl.id && dstDoc.getElementById(targetEl.id)) {
          dstEl = dstDoc.getElementById(targetEl.id);
        } else {
          // Match scrollable container proportionally when single inner container scrolls
          const dstMaxRoot = getMaxScroll(dstDoc);
          if (dstMaxRoot > 10) {
            dstEl = dstRoot;
          } else if (targetEl.className && typeof targetEl.className === 'string') {
            const firstCls = targetEl.className.trim().split(/\s+/)[0];
            const cand = firstCls ? dstDoc.querySelector(`.${CSS.escape(firstCls)}`) : null;
            if (cand && cand.scrollHeight > cand.clientHeight) dstEl = cand;
          }
        }
      }

      if (!dstEl) return;
      const dstMax = Math.max(0, dstEl.scrollHeight - dstEl.clientHeight);
      if (dstMax <= 0) return;

      activeScrollLock = srcFrame;
      clearTimeout(scrollUnlockTimer);
      dstEl.scrollTop = Math.round(ratio * dstMax);
      scrollUnlockTimer = setTimeout(() => { activeScrollLock = null; }, 70);
    }

    function mirrorModeFromFrame(srcFrame, dstFrame) {
      if (!syncEnabled || modeSyncLock) return;
      let srcDoc, dstDoc;
      try {
        srcDoc = srcFrame.contentDocument;
        dstDoc = dstFrame?.contentDocument;
      } catch (_) { return; }
      const newMode = readDocMode(srcDoc);
      if (!newMode) return;

      modeSyncLock = true;
      try {
        if (dstDoc && readDocMode(dstDoc) !== newMode) {
          setDocMode(dstDoc, newMode);
        }
        if (controls.modeBtn && readDocMode(document) !== newMode) {
          setDocMode(document, newMode);
        }
      } finally {
        setTimeout(() => { modeSyncLock = false; }, 40);
      }
      syncDockState();
    }

    function attachFrameListeners(srcFrame, peerFrame) {
      if (!srcFrame) return;
      srcFrame.addEventListener('load', () => {
        let doc;
        try { doc = srcFrame.contentDocument; } catch (_) { return; }
        if (!doc || !doc.documentElement) return;

        // Align freshly loaded frame mode to current outer mode
        const curOuterMode = readDocMode(document);
        if (syncEnabled && curOuterMode && readDocMode(doc) !== curOuterMode) {
          modeSyncLock = true;
          setDocMode(doc, curOuterMode);
          setTimeout(() => { modeSyncLock = false; }, 50);
        }

        // Scroll sync (document + inner scrollable containers)
        const onScroll = (ev) => mirrorScroll(srcFrame, peerFrame, ev.target);
        srcFrame.contentWindow?.addEventListener('scroll', () => mirrorScroll(srcFrame, peerFrame, doc), { passive: true });
        doc.addEventListener('scroll', onScroll, { capture: true, passive: true });

        // Theme mode observer inside frame
        const oldObs = frameObservers.get(srcFrame);
        if (oldObs) oldObs.disconnect();
        const obs = new MutationObserver(() => mirrorModeFromFrame(srcFrame, peerFrame));
        obs.observe(doc.documentElement, { attributes: true, attributeFilter: ['data-mode', 'data-theme'] });
        frameObservers.set(srcFrame, obs);
      });
    }

    attachFrameListeners(deskFrame, phoneFrame);
    attachFrameListeners(phoneFrame, deskFrame);

    // Optional native split-view scroll sync if a theme preview has an independently scrollable mobile pane
    if (controls.hasNativeView) {
      let nativeLock = null;
      let nativeUnlock = null;
      window.addEventListener('scroll', () => {
        if (!syncEnabled || document.documentElement.getAttribute('data-view') !== 'split') return;
        if (nativeLock === 'mob') return;
        const mob = document.querySelector('.mobile-shell, .mobile-screen, .phone-screen');
        if (!mob || mob.scrollHeight <= mob.clientHeight + 24) return;
        const maxWin = Math.max(1, (document.scrollingElement?.scrollHeight || 0) - window.innerHeight);
        const ratio = Math.min(1, Math.max(0, window.scrollY / maxWin));
        nativeLock = 'win';
        clearTimeout(nativeUnlock);
        mob.scrollTop = Math.round(ratio * (mob.scrollHeight - mob.clientHeight));
        nativeUnlock = setTimeout(() => { nativeLock = null; }, 70);
      }, { passive: true });
      document.addEventListener('scroll', (ev) => {
        if (!syncEnabled || document.documentElement.getAttribute('data-view') !== 'split') return;
        const el = ev.target;
        if (!(el instanceof Element) || !el.matches('.mobile-shell, .mobile-screen, .phone-screen')) return;
        if (nativeLock === 'win' || el.scrollHeight <= el.clientHeight + 24) return;
        const maxMob = Math.max(1, el.scrollHeight - el.clientHeight);
        const ratio = Math.min(1, Math.max(0, el.scrollTop / maxMob));
        const maxWin = Math.max(1, (document.scrollingElement?.scrollHeight || 0) - window.innerHeight);
        nativeLock = 'mob';
        clearTimeout(nativeUnlock);
        window.scrollTo({ top: Math.round(ratio * maxWin), behavior: 'auto' });
        nativeUnlock = setTimeout(() => { nativeLock = null; }, 70);
      }, { capture: true, passive: true });
    }

    function setUniversalViewportMode(mode) {
      universalMode = (mode === 'mobile' || mode === 'split') ? mode : 'web';
      overlay.classList.remove('mode-mobile', 'mode-split');
      if (universalMode === 'mobile') overlay.classList.add('mode-mobile');
      if (universalMode === 'split') overlay.classList.add('mode-split');

      const curOuterMode = readDocMode(document);
      const targetUrl = buildEmbedUrl(curOuterMode);
      if (deskFrame) {
        if (universalMode === 'split') {
          if (deskFrame.src !== targetUrl) deskFrame.src = targetUrl;
        } else {
          deskFrame.src = 'about:blank';
        }
      }
      if (phoneFrame) {
        if (universalMode === 'mobile' || universalMode === 'split') {
          if (phoneFrame.src !== targetUrl) phoneFrame.src = targetUrl;
        } else {
          phoneFrame.src = 'about:blank';
        }
      }

      syncDockState();
    }

    phoneCloseBtn?.addEventListener('click', () => setUniversalViewportMode('web'));
    overlay.addEventListener('click', (ev) => {
      if (ev.target === overlay && universalMode === 'mobile') setUniversalViewportMode('web');
    });
    document.addEventListener('keydown', (ev) => {
      if (ev.key === 'Escape' && universalMode !== 'web') setUniversalViewportMode('web');
    });

    const shell = document.createElement('div');
    shell.className = 'dock-shell';
    shell.setAttribute('role', 'toolbar');
    shell.setAttribute('aria-label', '플로팅 미리보기 제어 메뉴');

    try {
      if (sessionStorage.getItem(DOCK_COLLAPSE_KEY) === '1') {
        shell.classList.add('is-collapsed');
      }
      const savedPos = JSON.parse(sessionStorage.getItem(DOCK_POS_KEY) || 'null');
      if (savedPos && Number.isFinite(savedPos.right) && Number.isFinite(savedPos.bottom)) {
        shell.style.right = `${Math.max(8, Math.min(window.innerWidth - 64, savedPos.right))}px`;
        shell.style.bottom = `${Math.max(8, Math.min(window.innerHeight - 64, savedPos.bottom))}px`;
      }
    } catch (_) { }

    const SUFFIXES = ['-category', '-detail', '-company', '-culture', '-editorial', '-compare', '-brand', '-checkout'];
    const pathMatch = (window.location.pathname || '').match(/\/previews\/([a-z0-9-]+)\.html$/i);
    let pageBaseId = '';
    let curPageSuffix = '';
    if (pathMatch) {
      const stem = pathMatch[1];
      pageBaseId = stem;
      for (const sfx of SUFFIXES) {
        if (stem.endsWith(sfx)) {
          pageBaseId = stem.slice(0, -sfx.length);
          curPageSuffix = sfx;
          break;
        }
      }
    }

    const htmlParts = [];
    htmlParts.push(`<button type="button" class="dock-btn dock-item dock-expand" data-act="expand" data-tip="미리보기 메뉴 펼치기" aria-label="미리보기 메뉴 펼치기">${ICONS.expand}</button>`);
    htmlParts.push(`<button type="button" class="dock-grip dock-item" data-act="drag" title="드래그하여 위치 이동" aria-label="플로팅 바 이동">${ICONS.grip}</button>`);
    if (pageBaseId) {
      const pageItems = [
        { sfx: '', label: '홈' },
        { sfx: '-category', label: '목록' },
        { sfx: '-detail', label: '상세' },
        { sfx: '-company', label: '소개' },
      ];
      const pills = pageItems.map((p) => {
        const isCur = p.sfx === curPageSuffix;
        return `<a class="dock-page-link" href="./${pageBaseId}${p.sfx}.html" data-dock-suffix="${p.sfx}"${isCur ? ' aria-current="page"' : ''}>${p.label}</a>`;
      }).join('');
      htmlParts.push(`<nav class="dock-pages dock-item" aria-label="세부 페이지 이동">${pills}</nav>`);
      htmlParts.push('<span class="dock-sep dock-item" aria-hidden="true"></span>');
    }
    htmlParts.push(`<button type="button" class="dock-btn dock-item" data-dock-view="web" data-tip="웹 보기 (데스크톱)" aria-label="웹 보기" aria-pressed="false">${ICONS.web}</button>`);
    htmlParts.push(`<button type="button" class="dock-btn dock-item" data-dock-view="mobile" data-tip="모바일 보기 (390px)" aria-label="모바일 보기" aria-pressed="false">${ICONS.mobile}</button>`);
    htmlParts.push(`<button type="button" class="dock-btn dock-item" data-dock-view="split" data-tip="분할 보기 (웹 + 모바일)" aria-label="분할 보기" aria-pressed="false">${ICONS.split}</button>`);
    htmlParts.push(`<button type="button" class="dock-btn dock-item" data-act="sync" data-tip="분할 스크롤 · 테마 동기화 ON" aria-label="분할 동기화 전환" aria-pressed="true">${ICONS.sync}</button>`);

    if (controls.modeBtn) {
      htmlParts.push('<span class="dock-sep dock-item" aria-hidden="true"></span>');
      htmlParts.push(`<button type="button" class="dock-btn dock-item" data-act="mode" data-tip="다크 / 라이트 양쪽 동시 전환" aria-label="다크 또는 라이트 모드 전환">${ICONS.moon}</button>`);
    }

    htmlParts.push('<span class="dock-sep dock-item" aria-hidden="true"></span>');
    htmlParts.push(`<a class="dock-btn dock-item" href="/design-catalog.html" data-tip="디자인 카탈로그로 복귀" aria-label="디자인 카탈로그로 복귀">${ICONS.catalog}</a>`);
    htmlParts.push(`<button type="button" class="dock-btn dock-item" data-act="collapse" data-tip="미리보기 메뉴 접기" aria-label="미리보기 메뉴 접기">${ICONS.collapse}</button>`);

    shell.innerHTML = htmlParts.join('');
    shadow.appendChild(shell);

    const viewButtons = Array.from(shell.querySelectorAll('[data-dock-view]'));
    const modeDockBtn = shell.querySelector('[data-act="mode"]');
    const syncDockBtn = shell.querySelector('[data-act="sync"]');
    const pageLinks = Array.from(shell.querySelectorAll('[data-dock-suffix]'));

    function syncDockState() {
      let curView = '';
      if (controls.hasNativeView) {
        curView = document.documentElement.getAttribute('data-view') || '';
        if (!curView && controls.viewGroup) {
          const pressed = controls.viewGroup.querySelector('[data-view-target][aria-pressed="true"]');
          curView = pressed?.dataset?.viewTarget || '';
        }
        if (!curView) curView = 'web';
      } else {
        curView = universalMode;
      }

      const activeColorMode = readDocMode(document);
      pageLinks.forEach((a) => {
        const sfx = a.dataset.dockSuffix || '';
        if (!pageBaseId) return;
        const qp = new URLSearchParams();
        if (curView && curView !== 'web') qp.set('view', curView);
        if (activeColorMode) qp.set('mode', activeColorMode);
        const qs = qp.toString();
        a.setAttribute('href', `./${pageBaseId}${sfx}.html${qs ? '?' + qs : ''}`);
      });

      viewButtons.forEach((btn) => {
        btn.setAttribute('aria-pressed', btn.dataset.dockView === curView ? 'true' : 'false');
      });

      if (syncDockBtn) {
        syncDockBtn.setAttribute('aria-pressed', syncEnabled ? 'true' : 'false');
        syncDockBtn.setAttribute('data-tip', syncEnabled ? '분할 스크롤 · 테마 동기화 ON' : '분할 스크롤 · 테마 동기화 OFF');
      }
      if (syncPillLabel) {
        syncPillLabel.textContent = syncEnabled ? '스크롤 · 테마 동기화 ON' : '동기화 OFF';
      }

      if (modeDockBtn) {
        let activeMode = readDocMode(document);
        if (!activeMode && deskFrame) {
          try { activeMode = readDocMode(deskFrame.contentDocument); } catch (_) { }
        }
        const btnText = (controls.modeBtn?.textContent || '').trim();
        const isDark = activeMode ? activeMode === 'dark' : btnText.includes('라이트');
        modeDockBtn.innerHTML = isDark ? ICONS.sun : ICONS.moon;
        modeDockBtn.setAttribute('data-tip', isDark ? '라이트 모드로 전환 (동시 반영)' : '다크 모드로 전환 (동시 반영)');
        modeDockBtn.setAttribute('aria-label', isDark ? '라이트 모드로 전환' : '다크 모드로 전환');
      }
    }

    viewButtons.forEach((btn) => {
      btn.addEventListener('click', () => {
        const target = btn.dataset.dockView;
        if (controls.hasNativeView) {
          const origBtn = controls.viewGroup?.querySelector(`[data-view-target="${target}"]`);
          if (origBtn) {
            origBtn.click();
          } else {
            document.documentElement.setAttribute('data-view', target);
          }
          setTimeout(syncDockState, 0);
        } else {
          setUniversalViewportMode(target);
        }
      });
    });

    if (syncDockBtn) {
      syncDockBtn.addEventListener('click', () => {
        syncEnabled = !syncEnabled;
        try { sessionStorage.setItem(DOCK_SYNC_KEY, syncEnabled ? '1' : '0'); } catch (_) { }
        syncDockState();
      });
    }

    if (modeDockBtn && controls.modeBtn) {
      modeDockBtn.addEventListener('click', () => {
        const prevMode = readDocMode(document);
        controls.modeBtn.click();
        const nextMode = readDocMode(document) || (prevMode === 'dark' ? 'light' : 'dark');
        if (!controls.hasNativeView && syncEnabled) {
          modeSyncLock = true;
          try {
            if (deskFrame?.contentDocument) setDocMode(deskFrame.contentDocument, nextMode);
            if (phoneFrame?.contentDocument) setDocMode(phoneFrame.contentDocument, nextMode);
          } catch (_) { }
          setTimeout(() => { modeSyncLock = false; }, 50);
        }
        setTimeout(syncDockState, 0);
      });
    }

    shell.querySelector('[data-act="collapse"]')?.addEventListener('click', () => {
      shell.classList.add('is-collapsed');
      try { sessionStorage.setItem(DOCK_COLLAPSE_KEY, '1'); } catch (_) { }
    });
    shell.querySelector('[data-act="expand"]')?.addEventListener('click', () => {
      shell.classList.remove('is-collapsed');
      try { sessionStorage.setItem(DOCK_COLLAPSE_KEY, '0'); } catch (_) { }
    });

    const grip = shell.querySelector('[data-act="drag"]');
    if (grip) {
      let dragState = null;
      grip.addEventListener('pointerdown', (ev) => {
        if (ev.button !== 0) return;
        const rect = shell.getBoundingClientRect();
        dragState = {
          startX: ev.clientX,
          startY: ev.clientY,
          startRight: window.innerWidth - rect.right,
          startBottom: window.innerHeight - rect.bottom,
        };
        shell.classList.add('is-dragging');
        grip.setPointerCapture(ev.pointerId);
        ev.preventDefault();
      });
      grip.addEventListener('pointermove', (ev) => {
        if (!dragState) return;
        const dx = ev.clientX - dragState.startX;
        const dy = ev.clientY - dragState.startY;
        const rect = shell.getBoundingClientRect();
        const maxR = Math.max(8, window.innerWidth - rect.width - 8);
        const maxB = Math.max(8, window.innerHeight - rect.height - 8);
        const nextR = Math.max(8, Math.min(maxR, dragState.startRight - dx));
        const nextB = Math.max(8, Math.min(maxB, dragState.startBottom - dy));
        shell.style.right = `${Math.round(nextR)}px`;
        shell.style.bottom = `${Math.round(nextB)}px`;
      });
      const finishDrag = (ev) => {
        if (!dragState) return;
        dragState = null;
        shell.classList.remove('is-dragging');
        try {
          if (grip.hasPointerCapture(ev.pointerId)) grip.releasePointerCapture(ev.pointerId);
          const rect = shell.getBoundingClientRect();
          sessionStorage.setItem(DOCK_POS_KEY, JSON.stringify({
            right: Math.round(window.innerWidth - rect.right),
            bottom: Math.round(window.innerHeight - rect.bottom),
          }));
        } catch (_) { }
      };
      grip.addEventListener('pointerup', finishDrag);
      grip.addEventListener('pointercancel', finishDrag);
    }

    const reqView = (params.get('view') || '').toLowerCase();
    if (!controls.hasNativeView && (reqView === 'split' || reqView === 'mobile')) {
      setUniversalViewportMode(reqView);
    } else {
      syncDockState();
    }

    const obs = new MutationObserver(() => syncDockState());
    obs.observe(document.documentElement, { attributes: true, attributeFilter: ['data-view', 'data-mode', 'data-theme'] });
    if (document.body) {
      obs.observe(document.body, { attributes: true, attributeFilter: ['data-view', 'data-mode', 'data-theme'] });
    }
    if (controls.viewGroup) {
      obs.observe(controls.viewGroup, { attributes: true, subtree: true, attributeFilter: ['aria-pressed'] });
    }
    if (controls.modeBtn) {
      obs.observe(controls.modeBtn, { childList: true, characterData: true, subtree: true });
    }
  }

  function boot() {
    // Also honor ?mode=dark|light passed to embed iframes before creating dock
    const reqMode = (params.get('mode') || '').toLowerCase();
    if (reqMode === 'dark' || reqMode === 'light') {
      if (readDocMode(document) !== reqMode) {
        setDocMode(document, reqMode);
      }
    }
    const controls = parkLegacyControls();
    createDock(controls);
  }

  if (document.readyState === 'loading') {
    document.addEventListener('DOMContentLoaded', boot, { once: true });
  } else {
    boot();
  }
})();

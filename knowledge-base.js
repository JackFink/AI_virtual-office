(() => {
  'use strict';

  /* ==========================================================================
     1. Constants & Domain Helpers
     ========================================================================== */
  const SCOPE_DEFS = [
    { key: 'all', label: '전체' },
    { key: 'vault', label: '볼트 지식' },
    { key: 'design', label: '디자인 테마' },
    { key: 'skill', label: 'AI 스킬' },
    { key: 'archive', label: '아카이브·산출물' },
  ];

  const GROUP_COLORS = {
    vault: '#F59E0B',
    hub: '#F59E0B',
    design: '#2563EB',
    game: '#10B981',
    music: '#EC4899',
    stock: '#0EA5E9',
    notes: '#8B5CF6',
    architecture: '#6366F1',
    theme: '#F97316',
    archive: '#64748B',
    skill: '#14B8A6',
    deliverable: '#84CC16',
    '볼트 · 허브': '#0f6848',
    '볼트 · 디자인': '#2563eb',
    '볼트 · 음악': '#ec4899',
    '볼트 · 게임': '#10b981',
    '볼트 · 주식': '#0ea5e9',
    '볼트 · 노트': '#8b5cf6',
    '지식베이스': '#0f766e',
    '디자인 테마': '#f97316',
    'AI 스킬': '#14b8a6',
    '에이전트 스킬': '#14b8a6',
    '아카이브·산출물': '#64748b',
    '산출물': '#84cc16',
    '핵심 기준 문서': '#334155',
  };

  const GROUP_LABELS = {
    vault: '볼트 허브',
    hub: '볼트 허브',
    design: '디자인',
    game: '게임',
    music: '음악',
    stock: '주식',
    notes: '메모 · 노트',
    architecture: '아키텍처',
    theme: '디자인 테마',
    archive: '아카이브',
    skill: '에이전트 스킬',
    deliverable: '산출물',
  };

  const FALLBACK_PALETTE = [
    '#0f6848', '#2563eb', '#7c3aed', '#0284c7',
    '#ea580c', '#059669', '#b45309', '#be185d', '#475569',
  ];

  const CALLOUT_META = {
    NOTE: { cls: 'is-note', icon: 'ℹ️', label: 'NOTE' },
    INFO: { cls: 'is-note', icon: 'ℹ️', label: 'INFO' },
    ABSTRACT: { cls: 'is-note', icon: '📄', label: 'SUMMARY' },
    TIP: { cls: 'is-tip', icon: '💡', label: 'TIP' },
    SUCCESS: { cls: 'is-tip', icon: '✅', label: 'SUCCESS' },
    TODO: { cls: 'is-tip', icon: '☑️', label: 'TODO' },
    IMPORTANT: { cls: 'is-important', icon: '📌', label: 'IMPORTANT' },
    QUESTION: { cls: 'is-important', icon: '❓', label: 'QUESTION' },
    WARNING: { cls: 'is-warning', icon: '⚠️', label: 'WARNING' },
    EXAMPLE: { cls: 'is-note', icon: '🧩', label: 'EXAMPLE' },
    QUOTE: { cls: 'is-note', icon: '💬', label: 'QUOTE' },
    CAUTION: { cls: 'is-caution', icon: '🚨', label: 'CAUTION' },
    DANGER: { cls: 'is-caution', icon: '🚨', label: 'DANGER' },
    FAILURE: { cls: 'is-caution', icon: '❌', label: 'FAILURE' },
    BUG: { cls: 'is-caution', icon: '🐞', label: 'BUG' },
  };

  const DEFAULT_FORCES = { repel: 2400, linkDist: 95, gravity: 4.2 };

  function escapeHtml(str) {
    return String(str ?? '')
      .replace(/&/g, '&amp;')
      .replace(/</g, '&lt;')
      .replace(/>/g, '&gt;')
      .replace(/"/g, '&quot;')
      .replace(/'/g, '&#39;');
  }

  function sanitizeUrl(raw) {
    const val = String(raw || '').trim();
    if (!val) return '';
    // Strip control characters/spaces before scheme check
    const compact = val.replace(/[\u0000-\u0020\u007F]+/g, '').toLowerCase();
    if (compact.startsWith('javascript:') || compact.startsWith('vbscript:') || compact.startsWith('data:')) {
      return '';
    }
    if (
      val.startsWith('http://') ||
      val.startsWith('https://') ||
      val.startsWith('#') ||
      val.startsWith('/') ||
      val.startsWith('./') ||
      val.startsWith('../') ||
      !/^[a-zA-Z][a-zA-Z0-9+.-]*:/.test(val)
    ) {
      return val;
    }
    return '';
  }

  function normPath(p) {
    return String(p || '').replace(/\\/g, '/').replace(/^\.\//, '').replace(/^\/+/, '');
  }

  function basenameNoExt(p) {
    const clean = normPath(p);
    const base = clean.split('/').pop() || clean;
    return base.replace(/\.md$/i, '');
  }

  function slugify(text) {
    const raw = String(text || '')
      .trim()
      .toLowerCase()
      .replace(/[\s_]+/g, '-')
      .replace(/[^a-z0-9가-힣-]/g, '')
      .replace(/-+/g, '-')
      .replace(/^-|-$/g, '');
    return raw || 'untitled-note';
  }

  function formatBytes(bytes) {
    const n = Number(bytes || 0);
    if (!Number.isFinite(n) || n <= 0) return '0 B';
    if (n < 1024) return `${n} B`;
    return `${(n / 1024).toFixed(1)} KB`;
  }

  function getGroupColor(groupName, explicitColor = '') {
    if (explicitColor) return String(explicitColor);
    const g = String(groupName || 'notes');
    if (GROUP_COLORS[g]) return GROUP_COLORS[g];
    let hash = 0;
    for (let i = 0; i < g.length; i++) {
      hash = ((hash << 5) - hash + g.charCodeAt(i)) | 0;
    }
    return FALLBACK_PALETTE[Math.abs(hash) % FALLBACK_PALETTE.length];
  }

  function getGroupLabel(groupKey, explicitLabel = '') {
    if (explicitLabel) return String(explicitLabel);
    const g = String(groupKey || 'notes');
    return GROUP_LABELS[g] || g;
  }

  function inferScope(node) {
    const sk = String(node.source_kind || node.scope || node.source_scope || '').trim().toLowerCase();
    if (sk) {
      if (['vault', 'notes', 'knowledge', '볼트', '볼트 지식'].includes(sk)) return 'vault';
      if (['theme', 'themes', 'design', 'design-catalog', '디자인', '디자인 테마'].includes(sk)) return 'design';
      if (['skill', 'skills', 'ai 스킬', '스킬', '에이전트 스킬'].includes(sk)) return 'skill';
      if (['archive', 'deliverable', 'deliverables', 'output', '아카이브', '산출물', '아카이브·산출물'].includes(sk)) return 'archive';
    }
    const p = normPath(node.path || node.rel_path || node.id || '').toLowerCase();
    const g = String(node.group || '').toLowerCase();
    if (p.startsWith('deliverables/') || p.startsWith('catalog-archive/') || p.startsWith('작업물/') || g.includes('산출물') || g.includes('아카이브')) {
      return 'archive';
    }
    if (p.startsWith('catalog-skill/') || p.includes('themes/') || p.startsWith('design-catalog/') || p.endsWith('design.md') || g.includes('테마')) {
      return 'design';
    }
    if (p.startsWith('agent-skill/') || p.startsWith('.agents/') || p.startsWith('skill/') || p.startsWith('skills/') || p.endsWith('skill.md') || g.includes('스킬')) {
      return 'skill';
    }
    return 'vault';
  }

  function inferEditable(item) {
    if (typeof item.editable === 'boolean') return item.editable;
    if (typeof item.writable === 'boolean') return item.writable;
    return true;
  }

  function inferDeletable(item) {
    if (typeof item.deletable === 'boolean') return item.deletable;
    const p = normPath(item.path || item.rel_path || item.id || '').toLowerCase();
    return (p.startsWith('vault/') || p.startsWith('notes/') || p.startsWith('architecture/')) && p !== 'vault/index.md';
  }

  function normalizeEdgeKind(rawKind) {
    const k = String(rawKind || 'link').toLowerCase().trim();
    if (k === 'wikilink' || k === 'wiki') return 'wikilink';
    if (k === 'ref' || k === 'reference' || k === 'tag') return 'ref';
    return 'link';
  }

  /* ==========================================================================
     2. Toast & DOM Shortcuts
     ========================================================================== */
  const el = {
    workspace: document.getElementById('kbWorkspace'),
    toggleRailBtn: document.getElementById('kbToggleRailBtn'),
    layoutSwitch: document.getElementById('kbLayoutSwitch'),
    syncBtn: document.getElementById('kbSyncBtn'),
    newNoteBtn: document.getElementById('kbNewNoteBtn'),
    fitTopBtn: document.getElementById('kbFitTopBtn'),
    navNodeBadge: document.getElementById('kbNavNodeBadge'),
    sidebarStats: document.getElementById('kbSidebarStats'),

    searchInput: document.getElementById('kbSearchInput'),
    searchClearBtn: document.getElementById('kbSearchClearBtn'),
    resetAllFiltersBtn: document.getElementById('kbResetAllFiltersBtn'),
    filterSummaryText: document.getElementById('kbFilterSummaryText'),
    syncTimeText: document.getElementById('kbSyncTimeText'),
    scopePills: document.getElementById('kbScopePills'),
    modeToggle: document.getElementById('kbModeToggle'),
    sliderRepel: document.getElementById('kbSliderRepel'),
    sliderLinkDist: document.getElementById('kbSliderLinkDist'),
    sliderGravity: document.getElementById('kbSliderGravity'),
    valRepel: document.getElementById('kbValRepel'),
    valLinkDist: document.getElementById('kbValLinkDist'),
    valGravity: document.getElementById('kbValGravity'),
    physicsToggleBtn: document.getElementById('kbPhysicsToggleBtn'),
    physicsResetBtn: document.getElementById('kbPhysicsResetBtn'),
    groupList: document.getElementById('kbGroupList'),
    groupsSelectAllBtn: document.getElementById('kbGroupsSelectAllBtn'),
    tagCloud: document.getElementById('kbTagCloud'),
    tagClearBtn: document.getElementById('kbTagClearBtn'),
    quickIndexCount: document.getElementById('kbQuickIndexCount'),
    quickIndexList: document.getElementById('kbQuickIndexList'),

    stage: document.getElementById('kbGraphStage'),
    canvas: document.getElementById('kb-graph-canvas'),
    focusPill: document.getElementById('kbStageFocusPill'),
    hudZoom: document.getElementById('kbHudZoom'),
    hudCounts: document.getElementById('kbHudCounts'),
    hudZoomOutBtn: document.getElementById('kbHudZoomOutBtn'),
    hudZoomInBtn: document.getElementById('kbHudZoomInBtn'),
    hudFitBtn: document.getElementById('kbHudFitBtn'),
    hudRecenterBtn: document.getElementById('kbHudRecenterBtn'),
    stageOverlay: document.getElementById('kbStageOverlay'),
    overlayCard: document.getElementById('kbOverlayCard'),

    docGroupBadge: document.getElementById('kbDocGroupBadge'),
    docAccessBadge: document.getElementById('kbDocAccessBadge'),
    docPathBadge: document.getElementById('kbDocPathBadge'),
    docTitle: document.getElementById('kbDocTitle'),
    docMeta: document.getElementById('kbDocMeta'),
    editBtn: document.getElementById('kbEditBtn'),
    forkBtn: document.getElementById('kbForkBtn'),
    dispatchBtn: document.getElementById('kbDispatchBtn'),
    copyLinkBtn: document.getElementById('kbCopyLinkBtn'),
    downloadMdBtn: document.getElementById('kbDownloadMdBtn'),
    deleteNoteBtn: document.getElementById('kbDeleteNoteBtn'),
    quickTagBtn: document.getElementById('kbQuickTagBtn'),

    editTabsBar: document.getElementById('kbEditTabsBar'),
    editDirtyBadge: document.getElementById('kbEditDirtyBadge'),
    saveBtn: document.getElementById('kbSaveBtn'),
    saveCloseBtn: document.getElementById('kbSaveCloseBtn'),
    cancelEditBtn: document.getElementById('kbCancelEditBtn'),
    tagAdderBar: document.getElementById('kbTagAdderBar'),
    newTagInput: document.getElementById('kbNewTagInput'),
    addTagSubmitBtn: document.getElementById('kbAddTagSubmitBtn'),
    tagAdderCloseBtn: document.getElementById('kbTagAdderCloseBtn'),

    readerBody: document.getElementById('kbReaderBody'),
    viewerScroll: document.getElementById('kbViewerScroll'),
    frontmatterCard: document.getElementById('kbFrontmatterCard'),
    tocBox: document.getElementById('kbTocBox'),
    tocCount: document.getElementById('kbTocCount'),
    tocList: document.getElementById('kbTocList'),
    viewerBody: document.getElementById('kbViewerBody'),
    connectionsFooter: document.getElementById('kbConnectionsFooter'),

    editorSplit: document.getElementById('kbEditorSplit'),
    editorToolbar: document.getElementById('kbEditorToolbar'),
    markdownEditor: document.getElementById('kbMarkdownEditor'),
    wikiSuggestPopover: document.getElementById('kbWikiSuggestPopover'),
    editorStatsText: document.getElementById('kbEditorStatsText'),
    editorCursorText: document.getElementById('kbEditorCursorText'),

    newNoteModal: document.getElementById('kbNewNoteModal'),
    newNoteForm: document.getElementById('kbNewNoteForm'),
    newNoteTitle: document.getElementById('kbNewNoteTitle'),
    newNoteFolder: document.getElementById('kbNewNoteFolder'),
    newNoteSlug: document.getElementById('kbNewNoteSlug'),
    newNoteTags: document.getElementById('kbNewNoteTags'),
    newNoteContent: document.getElementById('kbNewNoteContent'),
    newNotePathPreview: document.getElementById('kbNewNotePathPreview'),
    newNoteError: document.getElementById('kbNewNoteError'),
    closeNewNoteModalBtn: document.getElementById('kbCloseNewNoteModalBtn'),
    cancelNewNoteBtn: document.getElementById('kbCancelNewNoteBtn'),
    submitNewNoteBtn: document.getElementById('kbSubmitNewNoteBtn'),

    dispatchModal: document.getElementById('kbDispatchModal'),
    dispatchTeamSelect: document.getElementById('kbDispatchTeamSelect'),
    dispatchPrompt: document.getElementById('kbDispatchPrompt'),
    dispatchCopyBtn: document.getElementById('kbDispatchCopyBtn'),
    dispatchSecretaryBtn: document.getElementById('kbDispatchSecretaryBtn'),
    dispatchGoBtn: document.getElementById('kbDispatchGoBtn'),
    closeDispatchModalBtn: document.getElementById('kbCloseDispatchModalBtn'),

    toast: document.getElementById('kbToast'),
  };

  let toastTimer = null;
  function showToast(msg) {
    if (!el.toast) return;
    el.toast.textContent = String(msg || '');
    el.toast.classList.add('is-show');
    clearTimeout(toastTimer);
    toastTimer = setTimeout(() => {
      el.toast.classList.remove('is-show');
    }, 2600);
  }

  /* ==========================================================================
     3. Global State
     ========================================================================== */
  const state = {
    nodes: [],
    edges: [],
    nodeMap: new Map(),
    pathIndex: new Map(),
    stemIndex: new Map(),
    titleIndex: new Map(),
    adj: new Map(),
    outAdj: new Map(),
    inAdj: new Map(),

    visibleNodes: [],
    visibleSet: new Set(),
    visibleEdges: [],

    activeScope: 'all',
    enabledGroups: new Set(),
    allGroups: [],
    activeTag: '',
    searchQuery: '',
    viewMode: 'all', // 'all' | 'hop1'
    selectedId: null,
    hoveredId: null,

    currentDoc: null,
    docCache: new Map(),
    docFetchSeq: 0,
    editMode: false,
    editTab: 'view', // 'view' | 'edit' | 'split'
    editDraft: '',
    editDirty: false,
    prevLayoutBeforeEdit: '',
    wikiSuggestItems: [],
    wikiSuggestIdx: 0,
    wikiSuggestRange: null,
    lastCodeBlocks: [],

    physicsPaused: false,
    forceParams: { ...DEFAULT_FORCES },
    alpha: 1.0,
    camX: 0,
    camY: 0,
    camZoom: 1.0,
    userMovedCamera: false,
    stageW: 720,
    stageH: 520,
    canvasDirty: true,
    syncedAt: '',
    loadError: '',
    isLoading: true,
  };

  const reduceMotion = window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)').matches;

  /* ==========================================================================
     4. Frontmatter & XSS-Safe Rich Markdown Renderer
     ========================================================================== */
  function parseFrontmatter(rawText) {
    const normalized = String(rawText || '').replace(/\r\n/g, '\n');
    const lines = normalized.split('\n');
    if (!lines.length || lines[0].trim() !== '---') {
      return { frontmatter: {}, body: normalized };
    }
    let endIdx = -1;
    for (let i = 1; i < lines.length; i++) {
      if (lines[i].trim() === '---') {
        endIdx = i;
        break;
      }
    }
    if (endIdx === -1) {
      return { frontmatter: {}, body: normalized };
    }

    const fm = {};
    let activeListKey = null;
    for (let i = 1; i < endIdx; i++) {
      const line = lines[i];
      const trimmed = line.trim();
      if (!trimmed || trimmed.startsWith('#')) continue;

      if (activeListKey && trimmed.startsWith('- ')) {
        const item = trimmed.slice(2).trim().replace(/^['"]|['"]$/g, '');
        if (item) fm[activeListKey].push(item);
        continue;
      }

      const kv = line.match(/^([a-zA-Z0-9_-]+)\s*:\s*(.*)$/);
      if (kv) {
        const key = kv[1].trim();
        const rest = kv[2].trim();
        if (!rest) {
          fm[key] = [];
          activeListKey = key;
        } else if (rest.startsWith('[') && rest.endsWith(']')) {
          fm[key] = rest
            .slice(1, -1)
            .split(',')
            .map((s) => s.trim().replace(/^['"]|['"]$/g, ''))
            .filter(Boolean);
          activeListKey = null;
        } else {
          fm[key] = rest.replace(/^['"]|['"]$/g, '');
          activeListKey = null;
        }
      } else {
        activeListKey = null;
      }
    }

    return {
      frontmatter: fm,
      body: lines.slice(endIdx + 1).join('\n'),
    };
  }

  function resolvePosixRelative(fromFilePath, relHref) {
    const cleanTarget = normPath(relHref);
    if (!fromFilePath) return cleanTarget;
    const baseParts = normPath(fromFilePath).split('/');
    baseParts.pop();
    const targetParts = cleanTarget.split('/');
    for (const seg of targetParts) {
      if (!seg || seg === '.') continue;
      if (seg === '..') {
        if (baseParts.length) baseParts.pop();
      } else {
        baseParts.push(seg);
      }
    }
    return baseParts.join('/');
  }

  function resolveInternalTarget(rawTarget, currentDocPath) {
    let raw = String(rawTarget || '').trim();
    if (!raw) return { node: null, anchor: '' };
    let anchor = '';
    const hashIdx = raw.indexOf('#');
    if (hashIdx !== -1) {
      anchor = raw.slice(hashIdx + 1).trim();
      raw = raw.slice(0, hashIdx).trim();
    }
    const qIdx = raw.indexOf('?');
    if (qIdx !== -1) {
      raw = raw.slice(0, qIdx).trim();
    }
    try {
      raw = decodeURIComponent(raw);
    } catch (_) { }

    if (!raw) return { node: null, anchor };

    // 1. Direct ID match
    if (state.nodeMap.has(raw)) {
      return { node: state.nodeMap.get(raw), anchor };
    }

    // 2. Relative path resolution against currentDocPath
    const candidates = [];
    if (raw.startsWith('./') || raw.startsWith('../')) {
      candidates.push(resolvePosixRelative(currentDocPath, raw));
    }
    const cleaned = normPath(raw);
    candidates.push(cleaned);
    if (!cleaned.toLowerCase().endsWith('.md')) {
      candidates.push(`${cleaned}.md`);
    }
    if (currentDocPath) {
      candidates.push(resolvePosixRelative(currentDocPath, raw));
      if (!raw.toLowerCase().endsWith('.md')) {
        candidates.push(resolvePosixRelative(currentDocPath, `${raw}.md`));
      }
    }

    for (const c of candidates) {
      const lc = normPath(c).toLowerCase();
      const stripped = lc.replace(/^(?:\.\.\/|\.\/|\/+)+/, '');
      const virtualCands = [lc, stripped];
      if (stripped.startsWith('skill/')) {
        const sub = stripped.slice('skill/'.length);
        virtualCands.push(`catalog-skill/${sub}`, `agent-skill/${sub}`);
      } else if (stripped.startsWith('archive_projects/')) {
        virtualCands.push(`catalog-archive/${stripped.slice('archive_projects/'.length)}`);
      } else if (stripped.startsWith('.archive_projects/')) {
        virtualCands.push(`catalog-archive/${stripped.slice('.archive_projects/'.length)}`);
      } else if (stripped.startsWith('.agents/skills/')) {
        virtualCands.push(`agent-skill/${stripped.slice('.agents/skills/'.length)}`);
      }
      for (const vc of virtualCands) {
        if (state.pathIndex.has(vc)) {
          return { node: state.pathIndex.get(vc), anchor };
        }
        for (const prefix of ['knowledge/', 'vault/', 'notes/', 'catalog-skill/', 'agent-skill/', 'deliverables/']) {
          if (state.pathIndex.has(prefix + vc)) {
            return { node: state.pathIndex.get(prefix + vc), anchor };
          }
        }
      }
    }

    // 3. Suffix match on normalized path
    const suffixTarget = '/' + cleaned.toLowerCase();
    const suffixMdTarget = cleaned.toLowerCase().endsWith('.md') ? suffixTarget : `${suffixTarget}.md`;
    for (const n of state.nodes) {
      const np = normPath(n.path).toLowerCase();
      if (np.endsWith(suffixTarget) || np.endsWith(suffixMdTarget)) {
        return { node: n, anchor };
      }
    }

    // 4. Stem (filename without .md) & title fallback for [[wikilink]]
    const stemKey = basenameNoExt(cleaned).toLowerCase();
    if (stemKey && state.stemIndex.has(stemKey)) {
      return { node: state.stemIndex.get(stemKey), anchor };
    }
    const titleKey = raw.toLowerCase();
    if (titleKey && state.titleIndex.has(titleKey)) {
      return { node: state.titleIndex.get(titleKey), anchor };
    }

    return { node: null, anchor };
  }

  function applySafeInlineFormatting(escapedText) {
    let out = escapedText;
    // Bold (**...** or __...__)
    out = out.replace(/\*\*([^\n*][\s\S]*?[^\n*]?)\*\*/g, '<strong>$1</strong>');
    out = out.replace(/__([^\n_][\s\S]*?[^\n_]?)__/g, '<strong>$1</strong>');
    // Strikethrough
    out = out.replace(/~~([^\n~]+?)~~/g, '<del>$1</del>');
    // Highlight ==...==
    out = out.replace(/==([^\n=]+?)==/g, '<mark class="kb-mark">$1</mark>');
    // Italic (*...* or _..._)
    out = out.replace(/(^|[\s(])\*([^*\n]+?)\*(?=[\s).,!?:;]|$)/g, '$1<em>$2</em>');
    out = out.replace(/(^|[\s(])_([^_\n]+?)_(?=[\s).,!?:;]|$)/g, '$1<em>$2</em>');
    // Inline #tag chips (avoid hex colors or anchor fragments by requiring non-numeric start or Korean/alpha)
    out = out.replace(/(^|[\s(])#([a-zA-Z가-힣][a-zA-Z0-9가-힣_\/-]{0,38})/g, (m, pre, tag) => {
      return `${pre}<button type="button" class="kb-inline-tag" data-kb-tag="${tag}">#${tag}</button>`;
    });
    return out;
  }

  function renderInline(rawText, ctx) {
    const text = String(rawText || '');
    const tokens = [];
    const putToken = (html) => {
      const idx = tokens.length;
      tokens.push(html);
      return `\u0000TKN${idx}\u0000`;
    };

    // 1. Protect inline code spans first so markers inside backticks stay literal
    let staged = text.replace(/`([^`\n]+)`/g, (_, code) => {
      return putToken(`<code class="kb-inline-code">${escapeHtml(code)}</code>`);
    });

    // 2. Protect Obsidian [[wikilinks]]
    staged = staged.replace(/\[\[([^\]\n]+)\]\]/g, (_, inner) => {
      const pipeIdx = inner.indexOf('|');
      const rawTarget = (pipeIdx !== -1 ? inner.slice(0, pipeIdx) : inner).trim();
      const alias = pipeIdx !== -1 ? inner.slice(pipeIdx + 1).trim() : '';
      const resolved = resolveInternalTarget(rawTarget, ctx.docPath);
      const label = alias || rawTarget;
      if (resolved.node) {
        ctx.outlinkIds.add(resolved.node.id);
        return putToken(
          `<button type="button" class="kb-wikilink is-resolved" data-kb-node-id="${escapeHtml(resolved.node.id)}" data-kb-anchor="${escapeHtml(resolved.anchor)}" title="${escapeHtml(resolved.node.path)}">${escapeHtml(label)}</button>`
        );
      }
      return putToken(
        `<span class="kb-wikilink is-unresolved" title="연결 대상 문서 없음: ${escapeHtml(rawTarget)}">${escapeHtml(label)}</span>`
      );
    });

    // 3. Protect Markdown images ![alt](url)
    staged = staged.replace(/!\[([^\]\n]*)\]\(([^)\n]+)\)/g, (_, alt, rawHref) => {
      const safe = sanitizeUrl(rawHref);
      if (!safe) return escapeHtml(alt || '');
      return putToken(
        `<img src="${escapeHtml(safe)}" alt="${escapeHtml(alt)}" loading="lazy" style="max-width:100%;border-radius:8px;border:1px solid var(--line,#e2e8f0);margin:6px 0">`
      );
    });

    // 4. Protect Markdown links [label](url)
    staged = staged.replace(/\[([^\]\n]+)\]\(([^)\n]+)\)/g, (_, label, rawHref) => {
      const href = String(rawHref || '').trim().replace(/^<|>$/g, '');
      const cleanHref = href.split(/\s+/)[0] || '';
      const labelHtml = applySafeInlineFormatting(escapeHtml(label));

      const isHttp = /^https?:\/\//i.test(cleanHref);
      if (!isHttp && /\.md(?:$|[#?])/i.test(cleanHref)) {
        const resolved = resolveInternalTarget(cleanHref, ctx.docPath);
        if (resolved.node) {
          ctx.outlinkIds.add(resolved.node.id);
          return putToken(
            `<button type="button" class="kb-internal-link is-resolved" data-kb-node-id="${escapeHtml(resolved.node.id)}" data-kb-anchor="${escapeHtml(resolved.anchor)}" title="${escapeHtml(resolved.node.path)}">${labelHtml}</button>`
          );
        }
        return putToken(
          `<span class="kb-internal-link is-unresolved" title="연결 대상 문서 없음: ${escapeHtml(cleanHref)}">${labelHtml}</span>`
        );
      }

      if (cleanHref.startsWith('#')) {
        return putToken(
          `<a href="${escapeHtml(cleanHref)}" class="kb-internal-link" data-kb-scroll-anchor="${escapeHtml(cleanHref.slice(1))}">${labelHtml}</a>`
        );
      }

      const safe = sanitizeUrl(cleanHref);
      if (!safe) {
        return labelHtml;
      }
      return putToken(
        `<a href="${escapeHtml(safe)}" class="kb-ext-link" target="_blank" rel="noopener noreferrer">${labelHtml} ↗</a>`
      );
    });

    // 5. Escape ALL remaining raw text BEFORE applying bold/italic/strike/tag formatting
    let formatted = applySafeInlineFormatting(escapeHtml(staged));

    // 6. Restore protected tokens (loop handles nested inline code inside links)
    let pass = 0;
    while (/\u0000TKN(\d+)\u0000/.test(formatted) && pass < 5) {
      formatted = formatted.replace(/\u0000TKN(\d+)\u0000/g, (_, i) => tokens[Number(i)] ?? '');
      pass++;
    }
    return formatted;
  }

  function splitTableRow(line) {
    let s = line.trim();
    if (s.startsWith('|')) s = s.slice(1);
    if (s.endsWith('|')) s = s.slice(0, -1);
    const cells = [];
    let cur = '';
    let inBacktick = false;
    for (let i = 0; i < s.length; i++) {
      const ch = s[i];
      if (ch === '`') inBacktick = !inBacktick;
      if (ch === '\\' && i + 1 < s.length && s[i + 1] === '|') {
        cur += '|';
        i++;
        continue;
      }
      if (ch === '|' && !inBacktick) {
        cells.push(cur.trim());
        cur = '';
      } else {
        cur += ch;
      }
    }
    cells.push(cur.trim());
    return cells;
  }

  function isTableSeparator(line) {
    return /^\s*\|?\s*:?-{2,}:?\s*(\|\s*:?-{2,}:?\s*)+\|?\s*$/.test(line) ||
      /^\s*\|\s*:?-{2,}:?\s*\|?\s*$/.test(line);
  }

  function parseTableAlignments(sepLine) {
    return splitTableRow(sepLine).map((cell) => {
      const left = cell.startsWith(':');
      const right = cell.endsWith(':');
      if (left && right) return 'center';
      if (right) return 'right';
      return 'left';
    });
  }

  function renderMarkdown(rawBody, docPath) {
    const codeBlocks = [];
    const normalized = String(rawBody || '').replace(/\r\n/g, '\n');
    const rawLines = normalized.split('\n');
    const preprocessed = [];

    // 1. Extract fenced code blocks safely
    for (let i = 0; i < rawLines.length; i++) {
      const line = rawLines[i];
      const fenceMatch = line.match(/^\s*(```|~~~)\s*([a-zA-Z0-9_+#.-]*)\s*$/);
      if (fenceMatch) {
        const fenceChar = fenceMatch[1][0];
        const fenceLen = fenceMatch[1].length;
        const lang = fenceMatch[2] || '';
        const buf = [];
        i++;
        while (i < rawLines.length) {
          const endLine = rawLines[i];
          const closeRe = new RegExp(`^\\s*${fenceChar}{${fenceLen},}\\s*$`);
          if (closeRe.test(endLine)) {
            break;
          }
          buf.push(endLine);
          i++;
        }
        const idx = codeBlocks.length;
        codeBlocks.push({ lang, code: buf.join('\n') });
        preprocessed.push(`\u0000CODEBLOCK_${idx}\u0000`);
      } else {
        preprocessed.push(line);
      }
    }

    const headings = [];
    const usedIds = new Map();
    const outlinkIds = new Set();
    let taskCounter = 0;
    const ctx = {
      docPath: docPath || '',
      headings,
      outlinkIds,
      nextTaskIndex: () => taskCounter++,
    };

    function makeHeadingId(text) {
      const base = `kb-h-${slugify(text.replace(/[`*_~[\]]/g, ''))}`;
      const cnt = usedIds.get(base) || 0;
      usedIds.set(base, cnt + 1);
      return cnt === 0 ? base : `${base}-${cnt}`;
    }

    function renderBlocks(lines) {
      const html = [];
      let i = 0;

      const isBlockStart = (idx) => {
        if (idx >= lines.length) return true;
        const ln = lines[idx];
        const t = ln.trim();
        if (!t) return true;
        if (/^\u0000CODEBLOCK_\d+\u0000$/.test(t)) return true;
        if (/^#{1,4}\s+/.test(t)) return true;
        if (/^(?:-\s*){3,}$|^(?:\*\s*){3,}$|^(?:_\s*){3,}$/.test(t)) return true;
        if (/^>/.test(t)) return true;
        if (/^\s*(?:[-*+]|\d+\.)\s+/.test(ln)) return true;
        if (t.includes('|') && idx + 1 < lines.length && isTableSeparator(lines[idx + 1])) return true;
        return false;
      };

      while (i < lines.length) {
        const line = lines[i];
        const trimmed = line.trim();

        if (!trimmed) {
          i++;
          continue;
        }

        // Code block placeholder
        const cbMatch = trimmed.match(/^\u0000CODEBLOCK_(\d+)\u0000$/);
        if (cbMatch) {
          const cbIdx = Number(cbMatch[1]);
          const cb = codeBlocks[cbIdx] || { lang: '', code: '' };
          html.push(
            `<div class="kb-code-block"><div class="kb-code-head"><span>${escapeHtml(cb.lang || 'text')}</span><button type="button" class="kb-code-copy" data-kb-copy-code="${cbIdx}">복사</button></div><pre><code>${escapeHtml(cb.code)}</code></pre></div>`
          );
          i++;
          continue;
        }

        // Horizontal rule
        if (/^(?:-\s*){3,}$|^(?:\*\s*){3,}$|^(?:_\s*){3,}$/.test(trimmed)) {
          html.push('<hr>');
          i++;
          continue;
        }

        // Heading H1..H4
        const hMatch = trimmed.match(/^(#{1,4})\s+(.+?)\s*#*\s*$/);
        if (hMatch) {
          const level = hMatch[1].length;
          const rawTitle = hMatch[2].trim();
          const id = makeHeadingId(rawTitle);
          const cleanLabel = rawTitle.replace(/\[\[([^\]|]+)\|([^\]]+)\]\]/g, '$2').replace(/\[\[([^\]]+)\]\]/g, '$1').replace(/\[([^\]]+)\]\([^)]+\)/g, '$1').replace(/[`*_~]/g, '');
          headings.push({ level, text: cleanLabel, id });
          html.push(`<h${level} id="${escapeHtml(id)}">${renderInline(rawTitle, ctx)}</h${level}>`);
          i++;
          continue;
        }

        // GFM Table
        if (trimmed.includes('|') && i + 1 < lines.length && isTableSeparator(lines[i + 1])) {
          const headers = splitTableRow(line);
          const aligns = parseTableAlignments(lines[i + 1]);
          i += 2;
          const rows = [];
          while (i < lines.length && lines[i].trim() && lines[i].includes('|')) {
            rows.push(splitTableRow(lines[i]));
            i++;
          }
          const thHtml = headers
            .map((cell, ci) => `<th style="text-align:${aligns[ci] || 'left'}">${renderInline(cell, ctx)}</th>`)
            .join('');
          const bodyHtml = rows
            .map((r) => {
              const tds = headers
                .map((_, ci) => `<td style="text-align:${aligns[ci] || 'left'}">${renderInline(r[ci] ?? '', ctx)}</td>`)
                .join('');
              return `<tr>${tds}</tr>`;
            })
            .join('');
          html.push(
            `<div class="kb-md-table-wrap"><table class="kb-md-table"><thead><tr>${thHtml}</tr></thead><tbody>${bodyHtml}</tbody></table></div>`
          );
          continue;
        }

        // Callouts & Blockquotes
        if (/^\s*>/.test(line)) {
          const qLines = [];
          while (i < lines.length && /^\s*>/.test(lines[i])) {
            qLines.push(lines[i].replace(/^\s*>\s?/, ''));
            i++;
          }
          const calloutMatch = (qLines[0] || '').trim().match(/^\[!([A-Za-z]+)\](?:\s+(.*))?$/);
          if (calloutMatch) {
            const cKey = calloutMatch[1].toUpperCase();
            const meta = CALLOUT_META[cKey] || { cls: 'is-note', icon: 'ℹ️', label: cKey };
            const customTitle = (calloutMatch[2] || '').trim();
            const innerHtml = renderBlocks(qLines.slice(1));
            html.push(
              `<div class="kb-callout ${meta.cls}"><div class="kb-callout-head"><span>${meta.icon}</span><span>${escapeHtml(customTitle || meta.label)}</span></div><div class="kb-callout-body">${innerHtml}</div></div>`
            );
          } else {
            html.push(`<blockquote class="kb-md-blockquote">${renderBlocks(qLines)}</blockquote>`);
          }
          continue;
        }

        // Lists (unordered, ordered, task lists, nested indent)
        const listMatch = line.match(/^(\s*)([-*+]|\d+\.)\s+(.*)$/);
        if (listMatch) {
          const parseListAtIndent = (startIdx, minIndent) => {
            const firstMatch = lines[startIdx].match(/^(\s*)([-*+]|\d+\.)\s+(.*)$/);
            const ordered = /\d+\./.test(firstMatch[2]);
            const tag = ordered ? 'ol' : 'ul';
            const items = [];
            let cur = startIdx;

            while (cur < lines.length) {
              const ln = lines[cur];
              if (!ln.trim()) {
                // Blank line inside list ends list unless next line is same-indent list item
                if (cur + 1 < lines.length && /^\s*(?:[-*+]|\d+\.)\s+/.test(lines[cur + 1])) {
                  cur++;
                  continue;
                }
                break;
              }
              const m = ln.match(/^(\s*)([-*+]|\d+\.)\s+(.*)$/);
              if (!m) break;
              const indent = m[1].length;
              if (indent < minIndent) break;

              if (indent > minIndent) {
                if (items.length) {
                  const sub = parseListAtIndent(cur, indent);
                  items[items.length - 1] += sub.html;
                  cur = sub.nextIdx;
                  continue;
                }
              }

              const itemOrdered = /\d+\./.test(m[2]);
              if (indent === minIndent && itemOrdered !== ordered) break;

              let itemText = m[3];
              cur++;
              // Continuation lines for this item
              while (cur < lines.length && lines[cur].trim() && !/^\s*(?:[-*+]|\d+\.)\s+/.test(lines[cur]) && !isBlockStart(cur)) {
                itemText += ' ' + lines[cur].trim();
                cur++;
              }

              const taskMatch = !ordered ? itemText.match(/^\[([ xX])\]\s+(.*)$/) : null;
              let inner = '';
              let liClass = '';
              if (taskMatch) {
                const done = taskMatch[1].toLowerCase() === 'x';
                const taskIdx = typeof ctx.nextTaskIndex === 'function' ? ctx.nextTaskIndex() : 0;
                liClass = ' class="kb-task-item"';
                inner = `<button type="button" class="kb-task-box${done ? ' is-done' : ''}" data-kb-task-idx="${taskIdx}" aria-pressed="${done ? 'true' : 'false'}" title="체크 상태 토글 (자동 저장)" aria-label="체크리스트 토글">${done ? '✓' : ''}</button><span>${renderInline(taskMatch[2], ctx)}</span>`;
              } else {
                inner = renderInline(itemText, ctx);
              }

              // Check if next line starts a nested sublist
              let nestedHtml = '';
              if (cur < lines.length) {
                const nm = lines[cur].match(/^(\s*)([-*+]|\d+\.)\s+/);
                if (nm && nm[1].length > indent) {
                  const sub = parseListAtIndent(cur, nm[1].length);
                  nestedHtml = sub.html;
                  cur = sub.nextIdx;
                }
              }

              items.push(`<li${liClass}>${inner}${nestedHtml}</li>`);
            }
            return { html: `<${tag}>${items.join('')}</${tag}>`, nextIdx: cur };
          };

          const listRes = parseListAtIndent(i, listMatch[1].length);
          html.push(listRes.html);
          i = listRes.nextIdx;
          continue;
        }

        // Paragraph
        const pLines = [];
        while (i < lines.length && lines[i].trim() && !isBlockStart(i)) {
          pLines.push(lines[i]);
          i++;
        }
        const joined = pLines
          .map((pl, idx) => {
            const hardBreak = /  $/.test(pl);
            const cleanPl = pl.trim();
            if (idx < pLines.length - 1) {
              return renderInline(cleanPl, ctx) + (hardBreak ? '<br>' : ' ');
            }
            return renderInline(cleanPl, ctx);
          })
          .join('');
        html.push(`<p>${joined}</p>`);
      }

      return html.join('\n');
    }

    const html = renderBlocks(preprocessed);
    return {
      html,
      headings,
      codeBlocks,
      outlinkIds: Array.from(outlinkIds),
    };
  }

  /* ==========================================================================
     5. Graph Data Normalization & Force-Directed Canvas 2D Engine
     ========================================================================== */
  const ctx = el.canvas ? el.canvas.getContext('2d') : null;

  function buildIndices() {
    state.nodeMap.clear();
    state.pathIndex.clear();
    state.stemIndex.clear();
    state.titleIndex.clear();
    state.adj.clear();
    state.outAdj.clear();
    state.inAdj.clear();

    state.nodes.forEach((n) => {
      state.nodeMap.set(n.id, n);
    });
    const nameCounts = new Map();
    const stemCounts = new Map();
    for (const n of state.nodes) {
      state.adj.set(n.id, new Set());
      state.outAdj.set(n.id, new Set());
      state.inAdj.set(n.id, new Set());

      const pKey = normPath(n.path).toLowerCase();
      if (pKey) state.pathIndex.set(pKey, n);
      const idKey = String(n.id || '').toLowerCase();
      if (idKey) state.pathIndex.set(idKey, n);

      const fileName = (normPath(n.path).split('/').pop() || '').toLowerCase();
      if (fileName) nameCounts.set(fileName, (nameCounts.get(fileName) || 0) + 1);

      const stem = basenameNoExt(n.path).toLowerCase();
      if (stem) stemCounts.set(stem, (stemCounts.get(stem) || 0) + 1);

      const tKey = String(n.title || '').trim().toLowerCase();
      if (tKey && !state.titleIndex.has(tKey)) state.titleIndex.set(tKey, n);
    }

    for (const n of state.nodes) {
      const fileName = (normPath(n.path).split('/').pop() || '').toLowerCase();
      if (fileName && nameCounts.get(fileName) === 1) {
        state.pathIndex.set(fileName, n);
      }
      const stem = basenameNoExt(n.path).toLowerCase();
      if (stem && stemCounts.get(stem) === 1) {
        state.stemIndex.set(stem, n);
      }
    }

    for (const e of state.edges) {
      if (state.adj.has(e.source) && state.adj.has(e.target) && e.source !== e.target) {
        state.adj.get(e.source).add(e.target);
        state.adj.get(e.target).add(e.source);
        state.outAdj.get(e.source).add(e.target);
        state.inAdj.get(e.target).add(e.source);
      }
    }

    for (const n of state.nodes) {
      const deg = (state.adj.get(n.id) || new Set()).size;
      n.deg = deg;
      n.isHub = isHubNode(n, deg);
      n.r = n.isHub ? Math.min(12, 8.2 + Math.sqrt(deg) * 0.65) : Math.min(8.8, 4.4 + Math.sqrt(deg) * 1.05);
    }
  }

  function isHubNode(n, deg) {
    const p = normPath(n.path).toLowerCase();
    const nm = String(n.name || '').toLowerCase();
    return (
      p.endsWith('index.md') ||
      nm.endsWith('-hub.md') ||
      nm === 'design.md' ||
      nm === 'agents.md' ||
      nm === 'skill.md' ||
      deg >= 10
    );
  }

  function ingestGraphPayload(payload, options = {}) {
    const rawNodes = Array.isArray(payload.nodes) ? payload.nodes : (payload.graph?.nodes || []);
    const rawEdges = Array.isArray(payload.edges) ? payload.edges : (payload.graph?.edges || []);

    const prevCoords = new Map();
    for (const old of state.nodes) {
      prevCoords.set(old.id, { x: old.x, y: old.y, vx: old.vx, vy: old.vy });
    }

    state.nodes = rawNodes.map((raw) => {
      const id = String(raw.id || raw.path || raw.rel_path || '');
      const path = normPath(raw.path || raw.rel_path || id);
      const name = raw.name || (path.split('/').pop() || id);
      const group = String(raw.group || raw.category || 'notes');
      const groupLabel = getGroupLabel(group, raw.group_label);
      const color = getGroupColor(group, raw.color);
      const prev = prevCoords.get(id);
      return {
        id,
        path,
        name,
        title: String(raw.title || raw.label || basenameNoExt(path) || name),
        group,
        groupLabel,
        color,
        source_kind: String(raw.source_kind || ''),
        scope: inferScope({ ...raw, path, group }),
        tags: Array.isArray(raw.tags) ? raw.tags.map((t) => String(t).replace(/^#+/, '').trim()).filter(Boolean) : [],
        lines: Number(raw.line_count ?? raw.lines ?? 0),
        bytes: Number(raw.size_bytes ?? raw.bytes ?? 0),
        wordCount: Number(raw.word_count ?? 0),
        excerpt: String(raw.summary ?? raw.excerpt ?? ''),
        editable: inferEditable({ ...raw, path }),
        deletable: inferDeletable({ ...raw, path }),
        updated: String(raw.updated || ''),
        x: prev ? prev.x : 0,
        y: prev ? prev.y : 0,
        vx: prev ? prev.vx : 0,
        vy: prev ? prev.vy : 0,
        deg: 0,
        r: 5,
        isHub: false,
      };
    });

    const nodeIdSet = new Set(state.nodes.map((n) => n.id));
    state.edges = [];
    const seenEdges = new Set();
    for (const rawE of rawEdges) {
      const s = String(typeof rawE.source === 'object' ? rawE.source.id : rawE.source || '');
      const t = String(typeof rawE.target === 'object' ? rawE.target.id : rawE.target || '');
      if (!s || !t || s === t || !nodeIdSet.has(s) || !nodeIdSet.has(t)) continue;
      const kind = normalizeEdgeKind(rawE.kind || rawE.type);
      const key = `${s}->${t}:${kind}`;
      if (seenEdges.has(key)) continue;
      seenEdges.add(key);
      state.edges.push({ source: s, target: t, kind });
    }

    buildIndices();

    // Link edge references directly to node objects for fast physics/draw loops
    for (const e of state.edges) {
      e.s = state.nodeMap.get(e.source);
      e.t = state.nodeMap.get(e.target);
    }

    const groupsSet = new Set(state.nodes.map((n) => n.group));
    const prevAllGroups = new Set(state.allGroups);
    state.allGroups = Array.from(groupsSet);
    if (!options.preserveGroups || state.enabledGroups.size === 0) {
      state.enabledGroups = new Set(state.allGroups);
    } else {
      // Enable any brand-new groups automatically
      for (const g of state.allGroups) {
        if (!prevAllGroups.has(g)) state.enabledGroups.add(g);
      }
    }

    state.syncedAt = String(payload.config?.last_synced_at || payload.synced_at || payload.stats?.synced_at || '');
    if (el.navNodeBadge) el.navNodeBadge.textContent = String(state.nodes.length);
    if (el.sidebarStats) el.sidebarStats.textContent = `${state.nodes.length} 노드 · ${state.edges.length} 연결`;
    if (el.syncTimeText && state.syncedAt) {
      el.syncTimeText.textContent = state.syncedAt.replace('T', ' ').slice(0, 16);
    }

    if (!options.keepPositions) {
      seedPositions();
      prewarmPhysics(75);
    } else {
      for (const n of state.nodes) {
        if (!prevCoords.has(n.id)) {
          n.x = (Math.random() - 0.5) * 140;
          n.y = (Math.random() - 0.5) * 140;
        }
      }
      state.alpha = Math.max(state.alpha, 0.55);
    }

    syncVisibleGraph();
    if (!options.keepCamera) {
      fitCamera();
    }
  }

  function seedPositions() {
    const anchors = {
      vault: { x: 0, y: 0 },
      hub: { x: 0, y: 0 },
      design: { x: 0, y: -210 },
      music: { x: -250, y: -95 },
      game: { x: 250, y: -95 },
      stock: { x: 0, y: 210 },
      notes: { x: -220, y: 155 },
      architecture: { x: -120, y: 190 },
      theme: { x: 240, y: 165 },
      skill: { x: -160, y: -225 },
      archive: { x: 210, y: -225 },
      deliverable: { x: 250, y: -155 },
      '볼트 · 허브': { x: 0, y: 0 },
      '볼트 · 디자인': { x: 0, y: -210 },
      '볼트 · 음악': { x: -250, y: -95 },
      '볼트 · 게임': { x: 250, y: -95 },
      '볼트 · 주식': { x: 0, y: 210 },
      '볼트 · 노트': { x: -220, y: 155 },
      '지식베이스': { x: -120, y: 185 },
      '디자인 테마': { x: 240, y: 165 },
      'AI 스킬': { x: -180, y: -220 },
      '에이전트 스킬': { x: -180, y: -220 },
      '아카이브·산출물': { x: 220, y: -220 },
      '산출물': { x: 255, y: -145 },
      '아카이브': { x: 185, y: -235 },
      '핵심 기준 문서': { x: -255, y: 20 },
    };

    state.nodes.forEach((n, idx) => {
      const a = anchors[n.group];
      if (a) {
        const ang = (idx * 2.39996) % (Math.PI * 2);
        const rad = n.isHub ? 12 : (38 + (idx % 19) * 7.5);
        n.x = a.x + Math.cos(ang) * rad;
        n.y = a.y + Math.sin(ang) * rad;
      } else {
        const ang = (idx * 2.39996) % (Math.PI * 2);
        const rad = 120 + (idx % 14) * 14;
        n.x = Math.cos(ang) * rad;
        n.y = Math.sin(ang) * rad;
      }
      n.vx = 0;
      n.vy = 0;
    });
    state.alpha = 1.0;
    state.canvasDirty = true;
  }

  function prewarmPhysics(steps) {
    const saved = state.physicsPaused;
    state.physicsPaused = false;
    for (let i = 0; i < steps; i++) {
      stepPhysics(true);
    }
    state.physicsPaused = saved;
    state.alpha = 0.28;
    state.canvasDirty = true;
  }

  function reheat(val = 0.72) {
    state.alpha = Math.max(state.alpha, val);
    state.canvasDirty = true;
  }

  let draggingNode = null;
  function stepPhysics(forceRun = false) {
    if (!forceRun && (state.physicsPaused || state.alpha <= 0.004)) return false;
    const list = state.visibleNodes;
    const nCount = list.length;
    if (!nCount) return false;

    const alpha = Math.max(state.alpha, 0.015);
    const repelStrength = state.forceParams.repel;
    const baseDist = state.forceParams.linkDist;
    const springK = 0.042;
    const gravity = state.forceParams.gravity * 0.001 * Math.max(alpha, 0.12);

    // Pairwise repulsion (O(N^2) with distance cutoff — fast for N <= 350)
    for (let i = 0; i < nCount; i++) {
      const a = list[i];
      for (let j = i + 1; j < nCount; j++) {
        const b = list[j];
        const dx = b.x - a.x;
        const dy = b.y - a.y;
        const d2 = dx * dx + dy * dy + 0.6;
        if (d2 > 95000) continue;
        const dist = Math.sqrt(d2);
        const force = (repelStrength / d2) * alpha;
        const fx = (dx / dist) * force;
        const fy = (dy / dist) * force;
        a.vx -= fx;
        a.vy -= fy;
        b.vx += fx;
        b.vy += fy;
      }
    }

    // Spring attraction along visible edges
    for (let i = 0; i < state.visibleEdges.length; i++) {
      const e = state.visibleEdges[i];
      const a = e.s;
      const b = e.t;
      if (!a || !b) continue;
      const dx = b.x - a.x;
      const dy = b.y - a.y;
      const dist = Math.sqrt(dx * dx + dy * dy) || 1;
      const sameGroup = a.group === b.group;
      const restLen = sameGroup ? baseDist * 0.85 : baseDist * 1.65;
      const k = (sameGroup ? springK : springK * 0.45) * Math.max(alpha, 0.14);
      const f = (dist - restLen) * k;
      const fx = (dx / dist) * f;
      const fy = (dy / dist) * f;
      a.vx += fx;
      a.vy += fy;
      b.vx -= fx;
      b.vy -= fy;
    }

    // Center gravity + velocity damping (settles smoothly with zero endless jitter)
    const damping = 0.82;
    let moved = false;
    for (let i = 0; i < nCount; i++) {
      const n = list[i];
      if (n === draggingNode) {
        n.vx = 0;
        n.vy = 0;
        continue;
      }
      n.vx -= n.x * gravity;
      n.vy -= n.y * gravity;
      n.vx *= damping;
      n.vy *= damping;

      // Clamp velocity spikes
      const maxV = 28;
      if (n.vx > maxV) n.vx = maxV;
      else if (n.vx < -maxV) n.vx = -maxV;
      if (n.vy > maxV) n.vy = maxV;
      else if (n.vy < -maxV) n.vy = -maxV;

      if (Math.abs(n.vx) > 0.01 || Math.abs(n.vy) > 0.01) {
        n.x += n.vx;
        n.y += n.vy;
        moved = true;
      }
    }

    state.alpha = state.alpha * 0.984;
    if (state.alpha < 0.004 && !moved) {
      state.alpha = 0;
    }
    state.canvasDirty = true;
    return true;
  }

  function resizeCanvas() {
    if (!el.stage || !el.canvas || !ctx) return;
    const rect = el.stage.getBoundingClientRect();
    const prevW = state.stageW;
    const prevH = state.stageH;
    state.stageW = Math.max(240, Math.round(rect.width));
    state.stageH = Math.max(240, Math.round(rect.height));
    el.stage.classList.toggle('is-narrow-stage', rect.width < 700);
    const dpr = Math.min(window.devicePixelRatio || 1, 2);
    el.canvas.width = Math.round(state.stageW * dpr);
    el.canvas.height = Math.round(state.stageH * dpr);
    ctx.setTransform(dpr, 0, 0, dpr, 0, 0);
    if (!state.userMovedCamera && state.visibleNodes.length && (Math.abs(state.stageW - prevW) > 6 || Math.abs(state.stageH - prevH) > 6)) {
      fitCamera();
    } else {
      state.canvasDirty = true;
    }
  }

  function screenToWorld(sx, sy) {
    return {
      x: (sx - state.stageW / 2) / state.camZoom + state.camX,
      y: (sy - state.stageH / 2) / state.camZoom + state.camY,
    };
  }

  function fitCamera() {
    state.userMovedCamera = false;
    if (!state.visibleNodes.length) {
      state.camX = 0;
      state.camY = 0;
      state.camZoom = 1;
      updateHud();
      state.canvasDirty = true;
      return;
    }
    let minX = Infinity;
    let maxX = -Infinity;
    let minY = Infinity;
    let maxY = -Infinity;
    for (const n of state.visibleNodes) {
      if (n.x < minX) minX = n.x;
      if (n.x > maxX) maxX = n.x;
      if (n.y < minY) minY = n.y;
      if (n.y > maxY) maxY = n.y;
    }
    state.camX = (minX + maxX) / 2;
    state.camY = (minY + maxY) / 2;
    const usableW = Math.max(200, state.stageW - 44);
    const usableH = Math.max(200, state.stageH - 110);
    const spanX = Math.max(180, maxX - minX + 110);
    const spanY = Math.max(160, maxY - minY + 110);
    state.camZoom = Math.max(0.28, Math.min(1.85, Math.min(usableW / spanX, usableH / spanY)));
    updateHud();
    state.canvasDirty = true;
  }

  function centerOnNode(node, targetZoom = null) {
    if (!node) {
      fitCamera();
      return;
    }
    state.camX = node.x;
    state.camY = node.y;
    if (targetZoom !== null) {
      state.camZoom = Math.max(0.35, Math.min(3.5, targetZoom));
    }
    updateHud();
    state.canvasDirty = true;
  }

  function updateHud() {
    if (el.hudZoom) el.hudZoom.textContent = `${Math.round(state.camZoom * 100)}%`;
    if (el.hudCounts) {
      el.hudCounts.textContent = `${state.visibleNodes.length} 노드 · ${state.visibleEdges.length} 연결`;
    }
    if (el.focusPill) {
      el.focusPill.classList.toggle('is-on', state.viewMode === 'hop1' && Boolean(state.selectedId));
    }
  }

  function drawGraph() {
    if (!ctx) return;
    const W = state.stageW;
    const H = state.stageH;
    ctx.clearRect(0, 0, W, H);

    if (!state.visibleNodes.length) return;

    const focusId = state.hoveredId || state.selectedId;
    const focusNeighbors = focusId ? (state.adj.get(focusId) || new Set()) : new Set();

    ctx.save();
    ctx.translate(W / 2, H / 2);
    ctx.scale(state.camZoom, state.camZoom);
    ctx.translate(-state.camX, -state.camY);

    const invZoomSqrt = 1 / Math.sqrt(Math.max(0.3, state.camZoom));

    // 1. Edges (solid link, dashed blue wikilink, dotted ref)
    for (let i = 0; i < state.visibleEdges.length; i++) {
      const e = state.visibleEdges[i];
      const a = e.s;
      const b = e.t;
      if (!a || !b) continue;
      const isActive = Boolean(focusId && (e.source === focusId || e.target === focusId));

      ctx.beginPath();
      if (e.kind === 'wikilink') {
        ctx.setLineDash([5 * invZoomSqrt, 4 * invZoomSqrt]);
        ctx.strokeStyle = isActive ? '#2563eb' : '#93c5fd';
      } else if (e.kind === 'ref') {
        ctx.setLineDash([2 * invZoomSqrt, 4 * invZoomSqrt]);
        ctx.strokeStyle = isActive ? '#64748b' : '#cbd5e1';
      } else {
        ctx.setLineDash([]);
        ctx.strokeStyle = isActive ? '#0f6848' : '#cbd5e1';
      }

      ctx.lineWidth = (isActive ? 1.9 : 1.0) * invZoomSqrt;
      ctx.globalAlpha = isActive ? 0.92 : (focusId ? 0.22 : 0.68);
      ctx.moveTo(a.x, a.y);
      ctx.lineTo(b.x, b.y);
      ctx.stroke();

      // Subtle directional arrow on active edges
      if (isActive) {
        const dx = b.x - a.x;
        const dy = b.y - a.y;
        const dist = Math.hypot(dx, dy);
        if (dist > b.r + 10) {
          const ang = Math.atan2(dy, dx);
          const tipX = b.x - (dx / dist) * (b.r + 3);
          const tipY = b.y - (dy / dist) * (b.r + 3);
          const headLen = 6 * invZoomSqrt;
          ctx.setLineDash([]);
          ctx.beginPath();
          ctx.moveTo(tipX, tipY);
          ctx.lineTo(tipX - headLen * Math.cos(ang - Math.PI / 7), tipY - headLen * Math.sin(ang - Math.PI / 7));
          ctx.lineTo(tipX - headLen * Math.cos(ang + Math.PI / 7), tipY - headLen * Math.sin(ang + Math.PI / 7));
          ctx.closePath();
          ctx.fillStyle = e.kind === 'wikilink' ? '#2563eb' : '#0f6848';
          ctx.fill();
        }
      }
    }
    ctx.setLineDash([]);

    // 2. Nodes
    for (let i = 0; i < state.visibleNodes.length; i++) {
      const n = state.visibleNodes[i];
      const isHover = n.id === state.hoveredId;
      const isSel = n.id === state.selectedId;
      const isFocus = isHover || isSel;
      const isNb = focusNeighbors.has(n.id);
      const isDim = Boolean(focusId && !isFocus && !isNb);
      const col = n.color || getGroupColor(n.group);
      const rad = isHover ? n.r * 1.28 : (isSel ? n.r * 1.18 : n.r);

      // Soft outer halo on hovered/selected node
      if (isFocus) {
        ctx.globalAlpha = 0.22;
        ctx.beginPath();
        ctx.arc(n.x, n.y, rad + 6 * invZoomSqrt, 0, Math.PI * 2);
        ctx.fillStyle = isSel ? '#0f6848' : col;
        ctx.fill();
      }

      ctx.globalAlpha = isDim ? 0.24 : 1.0;
      ctx.beginPath();
      ctx.arc(n.x, n.y, rad, 0, Math.PI * 2);

      if (isSel) {
        ctx.fillStyle = '#0f6848';
        ctx.fill();
        ctx.lineWidth = 2.2 * invZoomSqrt;
        ctx.strokeStyle = '#ffffff';
        ctx.stroke();
      } else if (isHover) {
        ctx.fillStyle = col;
        ctx.fill();
        ctx.lineWidth = 2.0 * invZoomSqrt;
        ctx.strokeStyle = '#0f172a';
        ctx.stroke();
      } else if (isNb) {
        ctx.fillStyle = '#ffffff';
        ctx.fill();
        ctx.lineWidth = 2.2 * invZoomSqrt;
        ctx.strokeStyle = col;
        ctx.stroke();
      } else {
        ctx.fillStyle = col;
        ctx.fill();
        if (n.isHub) {
          ctx.lineWidth = 1.6 * invZoomSqrt;
          ctx.strokeStyle = '#ffffff';
          ctx.stroke();
        }
      }
    }

    // 3. Level-of-Detail (LOD) Labels
    const fontSize = Math.max(8.5, Math.min(12.5, 11 * invZoomSqrt));
    ctx.font = `600 ${fontSize.toFixed(1)}px "DM Sans", "Noto Sans KR", sans-serif`;
    ctx.textAlign = 'center';
    ctx.textBaseline = 'top';
    const showAllLabels = state.visibleNodes.length <= 26 || state.camZoom >= 1.38;

    for (let i = 0; i < state.visibleNodes.length; i++) {
      const n = state.visibleNodes[i];
      const isFocus = n.id === state.hoveredId || n.id === state.selectedId;
      const isNb = focusNeighbors.has(n.id);
      const shouldShow = showAllLabels || isFocus || n.isHub || (isNb && focusNeighbors.size <= 14);
      if (!shouldShow) continue;

      const label = n.title.length > 20 ? `${n.title.slice(0, 19)}…` : n.title;
      const lx = n.x;
      const ly = n.y + n.r + 4 * invZoomSqrt;

      ctx.globalAlpha = focusId && !isFocus && !isNb && !n.isHub ? 0.34 : 0.96;
      // Clean white halo behind text so edges don't cut through typography
      ctx.lineWidth = 3.2 * invZoomSqrt;
      ctx.strokeStyle = 'rgba(248, 250, 252, 0.92)';
      ctx.strokeText(label, lx, ly);
      ctx.fillStyle = isFocus ? '#0f172a' : '#334155';
      ctx.fillText(label, lx, ly);
    }

    ctx.restore();
    ctx.globalAlpha = 1.0;
  }

  function hitTestNode(clientX, clientY) {
    if (!el.stage) return { node: null };
    const rect = el.stage.getBoundingClientRect();
    const w = screenToWorld(clientX - rect.left, clientY - rect.top);
    let best = null;
    let bestDist = Infinity;
    for (let i = 0; i < state.visibleNodes.length; i++) {
      const n = state.visibleNodes[i];
      const hitR = Math.max(n.r + 6 / state.camZoom, 11 / state.camZoom);
      const d = Math.hypot(n.x - w.x, n.y - w.y);
      if (d <= hitR && d < bestDist) {
        best = n;
        bestDist = d;
      }
    }
    return { node: best, world: w };
  }

  /* ==========================================================================
     6. Filtering & Left Rail UI Renderers
     ========================================================================== */
  function getBaseFilteredNodes() {
    const q = state.searchQuery.trim().toLowerCase();
    return state.nodes.filter((n) => {
      if (state.activeScope !== 'all' && n.scope !== state.activeScope) return false;
      if (state.enabledGroups.size && !state.enabledGroups.has(n.group)) return false;
      if (state.activeTag && !n.tags.includes(state.activeTag)) return false;
      if (q) {
        const hay = `${n.title} ${n.path} ${n.group} ${n.tags.join(' ')} ${n.excerpt}`.toLowerCase();
        if (!hay.includes(q)) return false;
      }
      return true;
    });
  }

  function syncVisibleGraph() {
    const baseNodes = getBaseFilteredNodes();

    if (state.viewMode === 'hop1' && state.selectedId && state.nodeMap.has(state.selectedId)) {
      const nbs = state.adj.get(state.selectedId) || new Set();
      const hopSet = new Set([state.selectedId, ...nbs]);
      state.visibleNodes = state.nodes.filter((n) => hopSet.has(n.id));
    } else {
      state.visibleNodes = baseNodes;
    }

    state.visibleSet = new Set(state.visibleNodes.map((n) => n.id));
    state.visibleEdges = state.edges.filter((e) => state.visibleSet.has(e.source) && state.visibleSet.has(e.target));

    if (state.selectedId && !state.nodeMap.has(state.selectedId) && state.visibleNodes.length) {
      const firstHub = state.visibleNodes.find((n) => n.isHub) || state.visibleNodes[0];
      if (firstHub) state.selectedId = firstHub.id;
    }

    renderFilterSummary(baseNodes.length);
    renderScopePills();
    renderGroupList();
    renderTagCloud();
    renderQuickIndex(baseNodes);
    renderOverlayState();
    updateHud();
    state.canvasDirty = true;
  }

  function renderFilterSummary(matchCount) {
    if (!el.filterSummaryText) return;
    el.filterSummaryText.textContent = `${matchCount} / ${state.nodes.length}개 문서 일치`;
  }

  function renderScopePills() {
    if (!el.scopePills) return;
    const counts = { all: state.nodes.length, vault: 0, design: 0, skill: 0, archive: 0 };
    for (const n of state.nodes) {
      counts[n.scope] = (counts[n.scope] || 0) + 1;
    }
    el.scopePills.innerHTML = SCOPE_DEFS.map((s) => {
      const active = state.activeScope === s.key;
      return `<button type="button" class="kb-pill-btn${active ? ' active' : ''}" data-kb-scope="${escapeHtml(s.key)}" aria-pressed="${active}"><span>${escapeHtml(s.label)}</span><span class="kb-pill-count">${counts[s.key] || 0}</span></button>`;
    }).join('');
    el.scopePills.querySelectorAll('[data-kb-scope]').forEach((btn) => {
      btn.addEventListener('click', () => {
        state.activeScope = btn.dataset.kbScope || 'all';
        reheat(0.6);
        syncVisibleGraph();
        fitCamera();
      });
    });
  }

  function renderGroupList() {
    if (!el.groupList) return;
    const scopeNodes = state.activeScope === 'all'
      ? state.nodes
      : state.nodes.filter((n) => n.scope === state.activeScope);

    const counts = new Map();
    for (const g of state.allGroups) counts.set(g, 0);
    for (const n of scopeNodes) counts.set(n.group, (counts.get(n.group) || 0) + 1);

    const sortedGroups = Array.from(counts.entries())
      .filter(([, cnt]) => cnt > 0 || state.enabledGroups.size < state.allGroups.length)
      .sort((a, b) => b[1] - a[1] || a[0].localeCompare(b[0]));

    if (!sortedGroups.length) {
      el.groupList.innerHTML = '<div style="font-size:11px;color:var(--muted-subtle);padding:4px">표시할 그룹이 없습니다.</div>';
      return;
    }

    el.groupList.innerHTML = sortedGroups.map(([g, cnt]) => {
      const checked = state.enabledGroups.has(g);
      const isSolo = checked && state.enabledGroups.size === 1;
      const sampleNode = scopeNodes.find((n) => n.group === g) || state.nodes.find((n) => n.group === g);
      const col = sampleNode?.color || getGroupColor(g);
      const label = sampleNode?.groupLabel || getGroupLabel(g);
      return `
        <div class="kb-group-item${isSolo ? ' is-active' : ''}${!checked ? ' is-off' : ''}" data-kb-group-row="${escapeHtml(g)}" title="클릭: 이 그룹만 보기 / 체크박스: 표시 켜고 끄기">
          <input type="checkbox" class="kb-group-chk" data-kb-group-chk="${escapeHtml(g)}" ${checked ? 'checked' : ''} aria-label="${escapeHtml(label)} 그룹 표시">
          <i class="kb-dot" style="background:${escapeHtml(col)}"></i>
          <span class="kb-group-name">${escapeHtml(label)}</span>
          <span class="kb-group-cnt">${cnt}</span>
        </div>
      `;
    }).join('');

    el.groupList.querySelectorAll('[data-kb-group-chk]').forEach((chk) => {
      chk.addEventListener('click', (ev) => ev.stopPropagation());
      chk.addEventListener('change', () => {
        const g = chk.dataset.kbGroupChk;
        if (chk.checked) state.enabledGroups.add(g);
        else state.enabledGroups.delete(g);
        reheat(0.6);
        syncVisibleGraph();
      });
    });

    el.groupList.querySelectorAll('[data-kb-group-row]').forEach((row) => {
      row.addEventListener('click', () => {
        const g = row.dataset.kbGroupRow;
        if (state.enabledGroups.size === 1 && state.enabledGroups.has(g)) {
          state.enabledGroups = new Set(state.allGroups);
        } else {
          state.enabledGroups = new Set([g]);
        }
        reheat(0.65);
        syncVisibleGraph();
        fitCamera();
      });
    });
  }

  function renderTagCloud() {
    if (!el.tagCloud) return;
    const tagCounts = new Map();
    for (const n of state.nodes) {
      if (state.activeScope !== 'all' && n.scope !== state.activeScope) continue;
      for (const t of n.tags) {
        tagCounts.set(t, (tagCounts.get(t) || 0) + 1);
      }
    }
    const sorted = Array.from(tagCounts.entries())
      .sort((a, b) => b[1] - a[1] || a[0].localeCompare(b[0]))
      .slice(0, 26);

    if (el.tagClearBtn) {
      el.tagClearBtn.style.display = state.activeTag ? 'inline-block' : 'none';
    }

    if (!sorted.length) {
      el.tagCloud.innerHTML = '<span style="font-size:11px;color:var(--muted-subtle)">등록된 태그가 없습니다.</span>';
      return;
    }

    el.tagCloud.innerHTML = sorted.map(([tag, cnt]) => {
      const act = state.activeTag === tag;
      return `<button type="button" class="kb-tag-pill${act ? ' active' : ''}" data-kb-filter-tag="${escapeHtml(tag)}">#${escapeHtml(tag)} <span class="kb-pill-count">${cnt}</span></button>`;
    }).join('');

    el.tagCloud.querySelectorAll('[data-kb-filter-tag]').forEach((btn) => {
      btn.addEventListener('click', () => {
        const tag = btn.dataset.kbFilterTag || '';
        state.activeTag = state.activeTag === tag ? '' : tag;
        reheat(0.6);
        syncVisibleGraph();
        fitCamera();
      });
    });
  }

  function renderQuickIndex(baseNodes) {
    if (!el.quickIndexList) return;
    const list = (baseNodes || state.visibleNodes).slice(0, 120);
    if (el.quickIndexCount) el.quickIndexCount.textContent = String((baseNodes || state.visibleNodes).length);

    if (!list.length) {
      el.quickIndexList.innerHTML = '<div style="font-size:11.5px;color:var(--muted-subtle);padding:8px 4px">일치하는 문서가 없습니다.</div>';
      return;
    }

    el.quickIndexList.innerHTML = list.map((n) => {
      const act = n.id === state.selectedId;
      const col = n.color || getGroupColor(n.group);
      return `
        <button type="button" class="kb-index-item${act ? ' active' : ''}" data-kb-open-id="${escapeHtml(n.id)}">
          <div class="kb-index-top">
            <i class="kb-dot" style="background:${escapeHtml(col)}"></i>
            <span class="kb-index-title">${escapeHtml(n.title)}</span>
            ${n.editable ? '<span class="kb-index-edit-dot" title="편집 가능"><svg class="ui-ico" style="width:11px;height:11px" viewBox="0 0 24 24" aria-hidden="true"><path d="M11 4H4a2 2 0 0 0-2 2v14a2 2 0 0 0 2 2h14a2 2 0 0 0 2-2v-7"/><path d="M18.5 2.5a2.121 2.121 0 0 1 3 3L12 15l-4 1 1-4 9.5-9.5z"/></svg></span>' : ''}
          </div>
          <div class="kb-index-path">${escapeHtml(n.path)}</div>
        </button>
      `;
    }).join('');

    el.quickIndexList.querySelectorAll('[data-kb-open-id]').forEach((btn) => {
      btn.addEventListener('click', () => {
        selectAndOpenNode(btn.dataset.kbOpenId, { centerCamera: true });
      });
    });
  }

  function renderOverlayState() {
    if (!el.stageOverlay || !el.overlayCard) return;
    if (state.isLoading) {
      el.stageOverlay.classList.add('is-visible');
      el.overlayCard.innerHTML = `
        <h3>지식 그래프를 불러오는 중입니다</h3>
        <p>내부 볼트와 디자인·스킬·산출물 마크다운 색인을 스캔하고 있습니다.</p>
      `;
      return;
    }
    if (state.loadError) {
      el.stageOverlay.classList.add('is-visible');
      el.overlayCard.innerHTML = `
        <h3>지식베이스 서버 연결 확인 필요</h3>
        <p>${escapeHtml(state.loadError)}</p>
        <button type="button" class="btn small primary" id="kbOverlayRetryBtn">다시 시도</button>
      `;
      document.getElementById('kbOverlayRetryBtn')?.addEventListener('click', () => loadGraph());
      return;
    }
    if (!state.visibleNodes.length) {
      el.stageOverlay.classList.add('is-visible');
      el.overlayCard.innerHTML = `
        <h3>조건에 맞는 문서가 없습니다</h3>
        <p>검색어, 소스 범위, 그룹 또는 태그 필터를 초기화하면 전체 그래프를 확인할 수 있습니다.</p>
        <button type="button" class="btn small primary" id="kbOverlayResetBtn">필터 초기화</button>
      `;
      document.getElementById('kbOverlayResetBtn')?.addEventListener('click', resetAllFilters);
      return;
    }
    el.stageOverlay.classList.remove('is-visible');
  }

  /* ==========================================================================
     7. Document Viewer, Editor, Frontmatter, ToC & Connections
     ========================================================================== */
  function setWorkspaceLayout(mode, opts = {}) {
    if (!el.workspace) return;
    const valid = ['split', 'graph', 'reader'];
    const next = valid.includes(mode) ? mode : 'split';
    el.workspace.dataset.kbLayout = next;
    el.layoutSwitch?.querySelectorAll('[data-kb-layout]').forEach((b) => {
      const act = b.dataset.kbLayout === next;
      b.classList.toggle('active', act);
      b.setAttribute('aria-pressed', act ? 'true' : 'false');
    });
    if (!opts.skipResize) {
      state.userMovedCamera = false;
      requestAnimationFrame(() => {
        resizeCanvas();
        if (!opts.skipFit) fitCamera();
      });
    }
  }

  function updateEditBtnVisual() {
    if (!el.editBtn) return;
    const span = el.editBtn.querySelector('span');
    if (span) span.textContent = state.editMode ? '편집 닫기' : '편집';
    el.editBtn.classList.toggle('mint', state.editMode);
    el.editBtn.classList.toggle('primary', !state.editMode);
  }

  function updateEditorStatusBar() {
    if (!el.markdownEditor) return;
    const val = el.markdownEditor.value || '';
    const lines = val ? val.split('\n').length : 0;
    const words = val.trim() ? val.trim().split(/\s+/).length : 0;
    const chars = val.length;
    if (el.editorStatsText) {
      el.editorStatsText.textContent = `${lines}줄 · ${words}단어 · ${chars}자`;
    }
    if (el.editorCursorText) {
      const pos = el.markdownEditor.selectionStart || 0;
      const before = val.slice(0, pos);
      const beforeLines = before.split('\n');
      const ln = beforeLines.length;
      const col = beforeLines[beforeLines.length - 1].length + 1;
      el.editorCursorText.textContent = `Ln ${ln}, Col ${col} · [[ 입력 시 문서 자동완성 · Ctrl+S 저장`;
    }
  }

  function closeWikiSuggest() {
    state.wikiSuggestItems = [];
    state.wikiSuggestIdx = 0;
    state.wikiSuggestRange = null;
    if (el.wikiSuggestPopover) {
      el.wikiSuggestPopover.classList.remove('is-open');
      el.wikiSuggestPopover.innerHTML = '';
    }
  }

  function insertWikiSuggestion(node) {
    if (!el.markdownEditor || !node || !state.wikiSuggestRange) return;
    const ta = el.markdownEditor;
    const { start, end } = state.wikiSuggestRange;
    const stem = basenameNoExt(node.path);
    const sameStemCount = state.nodes.filter((n) => basenameNoExt(n.path).toLowerCase() === stem.toLowerCase()).length;
    const linkTarget = sameStemCount === 1 ? stem : node.id;
    const snippet = linkTarget.toLowerCase() === (node.title || '').trim().toLowerCase()
      ? `[[${linkTarget}]]`
      : `[[${linkTarget}|${node.title}]]`;
    const val = ta.value;
    ta.value = val.slice(0, start) + snippet + val.slice(end);
    const nextPos = start + snippet.length;
    ta.focus();
    ta.setSelectionRange(nextPos, nextPos);
    closeWikiSuggest();
    onEditorInputChanged();
  }

  function renderWikiSuggestList() {
    if (!el.wikiSuggestPopover) return;
    if (!state.wikiSuggestItems.length) {
      closeWikiSuggest();
      return;
    }
    const itemsHtml = state.wikiSuggestItems.map((n, idx) => {
      const act = idx === state.wikiSuggestIdx;
      const col = n.color || getGroupColor(n.group);
      return `
        <button type="button" class="kb-wiki-opt${act ? ' is-selected' : ''}" data-kb-wiki-idx="${idx}" role="option" aria-selected="${act}">
          <i class="kb-dot" style="background:${escapeHtml(col)}"></i>
          <span class="kb-wiki-opt-title">${escapeHtml(n.title)}</span>
          <span class="kb-wiki-opt-path">${escapeHtml(n.path)}</span>
        </button>
      `;
    }).join('');
    el.wikiSuggestPopover.innerHTML = `
      <div class="kb-wiki-suggest-head">
        <span>문서 연결 [[위키링크]]</span>
        <span>↑↓ 이동 · Enter 삽입 · Esc 닫기</span>
      </div>
      ${itemsHtml}
    `;
    el.wikiSuggestPopover.classList.add('is-open');
    el.wikiSuggestPopover.querySelectorAll('[data-kb-wiki-idx]').forEach((btn) => {
      btn.addEventListener('mousedown', (ev) => {
        ev.preventDefault();
        const item = state.wikiSuggestItems[Number(btn.dataset.kbWikiIdx)];
        if (item) insertWikiSuggestion(item);
      });
    });
  }

  function updateWikiSuggest() {
    if (!el.markdownEditor || !state.editMode) {
      closeWikiSuggest();
      return;
    }
    const ta = el.markdownEditor;
    const pos = ta.selectionStart || 0;
    const before = ta.value.slice(0, pos);
    const m = before.match(/\[\[([^\[\]\n]{0,48})$/);
    if (!m) {
      closeWikiSuggest();
      return;
    }
    const query = m[1].trim().toLowerCase();
    const start = pos - m[0].length;
    let end = pos;
    if (ta.value.slice(pos, pos + 2) === ']]') {
      end = pos + 2;
    }

    const curId = state.currentDoc?.id;
    const scored = [];
    for (const n of state.nodes) {
      if (n.id === curId) continue;
      const tLow = (n.title || '').toLowerCase();
      const pLow = (n.path || '').toLowerCase();
      const sLow = basenameNoExt(n.path).toLowerCase();
      let score = 0;
      if (!query) {
        score = n.isHub ? 50 : Math.min(30, n.deg || 0);
      } else {
        if (tLow.startsWith(query) || sLow.startsWith(query)) score += 60;
        else if (tLow.includes(query)) score += 40;
        else if (pLow.includes(query)) score += 25;
        else if ((n.tags || []).some((t) => t.toLowerCase().includes(query))) score += 18;
        else continue;
        if (n.isHub) score += 8;
      }
      scored.push({ n, score });
    }
    scored.sort((a, b) => b.score - a.score || (b.n.deg || 0) - (a.n.deg || 0));
    state.wikiSuggestItems = scored.slice(0, 8).map((x) => x.n);
    state.wikiSuggestIdx = 0;
    state.wikiSuggestRange = { start, end };
    renderWikiSuggestList();
  }

  function onEditorInputChanged() {
    if (!el.markdownEditor) return;
    state.editDraft = el.markdownEditor.value;
    state.editDirty = state.editDraft !== (state.currentDoc?.rawMarkdown || state.currentDoc?.content || '');
    updateEditDirtyBadge();
    updateEditorStatusBar();
    updateWikiSuggest();
    if (state.editTab === 'split') {
      clearTimeout(window.__kbSplitPreviewTimer);
      window.__kbSplitPreviewTimer = setTimeout(renderSplitPreview, 100);
    }
  }

  function applyMarkdownFormat(cmd) {
    const ta = el.markdownEditor;
    if (!ta) return;
    const scrollTop = ta.scrollTop;
    const val = ta.value;
    const start = ta.selectionStart || 0;
    const end = ta.selectionEnd || 0;
    const selected = val.slice(start, end);

    const wrap = (prefix, suffix, placeholder) => {
      const inner = selected || placeholder;
      const replacement = `${prefix}${inner}${suffix}`;
      ta.value = val.slice(0, start) + replacement + val.slice(end);
      const selStart = start + prefix.length;
      const selEnd = selStart + inner.length;
      ta.focus();
      ta.setSelectionRange(selStart, selEnd);
    };

    const prefixLine = (linePrefix) => {
      const lineStart = val.lastIndexOf('\n', Math.max(0, start - 1)) + 1;
      const currentLineEndRaw = val.indexOf('\n', end);
      const lineEnd = currentLineEndRaw === -1 ? val.length : currentLineEndRaw;
      const block = val.slice(lineStart, lineEnd);
      const updated = block.split('\n').map((ln) => {
        if (ln.startsWith(linePrefix)) return ln.slice(linePrefix.length);
        const cleanedHeading = /^#{1,4}\s+/.test(linePrefix) ? ln.replace(/^#{1,6}\s+/, '') : ln;
        return `${linePrefix}${cleanedHeading}`;
      }).join('\n');
      ta.value = val.slice(0, lineStart) + updated + val.slice(lineEnd);
      ta.focus();
      ta.setSelectionRange(lineStart + updated.length, lineStart + updated.length);
    };

    const insertBlock = (blockText, cursorOffset = null) => {
      const needLeadNl = start > 0 && val[start - 1] !== '\n' ? '\n\n' : '';
      const needTrailNl = end < val.length && val[end] !== '\n' ? '\n' : '';
      const insertion = `${needLeadNl}${blockText}${needTrailNl}`;
      ta.value = val.slice(0, start) + insertion + val.slice(end);
      const caret = start + needLeadNl.length + (cursorOffset !== null ? cursorOffset : blockText.length);
      ta.focus();
      ta.setSelectionRange(caret, caret);
    };

    if (cmd === 'h1') prefixLine('# ');
    else if (cmd === 'h2') prefixLine('## ');
    else if (cmd === 'h3') prefixLine('### ');
    else if (cmd === 'bold') wrap('**', '**', '굵은 텍스트');
    else if (cmd === 'italic') wrap('*', '*', '기울임 텍스트');
    else if (cmd === 'strike') wrap('~~', '~~', '취소선');
    else if (cmd === 'highlight') wrap('==', '==', '강조 내용');
    else if (cmd === 'code') wrap('`', '`', 'code');
    else if (cmd === 'checklist') prefixLine('- [ ] ');
    else if (cmd === 'callout') insertBlock(`> [!NOTE] 핵심 요약\n> ${selected || '여기에 참고 내용을 작성하세요.'}`);
    else if (cmd === 'codeblock') insertBlock(`\`\`\`markdown\n${selected || '# 코드 또는 설정 예시'}\n\`\`\``);
    else if (cmd === 'table') insertBlock('| 항목 | 설명 | 상태 |\n| :--- | :--- | :---: |\n| 예시 1 | 세부 내용 | 진행 중 |');
    else if (cmd === 'hr') insertBlock('---\n');
    else if (cmd === 'wikilink') {
      ta.value = val.slice(0, start) + '[[' + val.slice(end);
      ta.focus();
      ta.setSelectionRange(start + 2, start + 2);
    }

    ta.scrollTop = scrollTop;
    onEditorInputChanged();
  }

  function setEditMode(on, tab = 'split') {
    if (on && (!state.currentDoc || !state.currentDoc.editable)) {
      showToast('이 문서는 편집할 수 없습니다');
      return;
    }
    state.editMode = Boolean(on);
    state.editTab = state.editMode ? tab : 'view';

    if (el.editTabsBar) el.editTabsBar.classList.toggle('is-open', state.editMode);

    if (state.editMode) {
      if (!state.prevLayoutBeforeEdit) {
        state.prevLayoutBeforeEdit = el.workspace?.dataset.kbLayout || 'split';
      }
      el.workspace?.classList.add('is-edit-2col');
      state.editDraft = state.currentDoc.rawMarkdown || state.currentDoc.content || '';
      state.editDirty = false;
      if (el.markdownEditor) el.markdownEditor.value = state.editDraft;
      updateEditDirtyBadge();
      applyEditTabUI();
      updateEditorStatusBar();
    } else {
      closeWikiSuggest();
      state.prevLayoutBeforeEdit = '';
      el.workspace?.classList.remove('is-edit-2col');
      el.readerBody?.classList.remove('is-split-2col', 'is-edit-only');
      el.editorSplit?.classList.remove('is-open');
      if (el.viewerScroll) el.viewerScroll.style.display = 'flex';
      if (state.currentDoc) {
        renderDocumentBody(state.currentDoc);
      }
      requestAnimationFrame(() => {
        resizeCanvas();
        if (!state.userMovedCamera) fitCamera();
        else state.canvasDirty = true;
      });
    }
    updateEditBtnVisual();
  }

  function applyEditTabUI() {
    if (!state.editMode) return;
    document.querySelectorAll('[data-edit-tab]').forEach((btn) => {
      btn.classList.toggle('active', btn.dataset.editTab === state.editTab);
    });

    if (state.editTab === 'view') {
      closeWikiSuggest();
      el.readerBody?.classList.remove('is-split-2col', 'is-edit-only');
      el.editorSplit?.classList.remove('is-open');
      if (el.viewerScroll) el.viewerScroll.style.display = 'flex';
      renderSplitPreview();
    } else if (state.editTab === 'edit') {
      el.readerBody?.classList.add('is-edit-only');
      el.readerBody?.classList.remove('is-split-2col');
      el.editorSplit?.classList.add('is-open');
      if (el.viewerScroll) el.viewerScroll.style.display = 'none';
      updateEditorStatusBar();
      el.markdownEditor?.focus();
    } else {
      el.readerBody?.classList.add('is-split-2col');
      el.readerBody?.classList.remove('is-edit-only');
      el.editorSplit?.classList.add('is-open');
      if (el.viewerScroll) el.viewerScroll.style.display = 'flex';
      renderSplitPreview();
      updateEditorStatusBar();
      el.markdownEditor?.focus();
    }
  }

  function updateEditDirtyBadge() {
    if (el.editDirtyBadge) {
      el.editDirtyBadge.style.display = state.editDirty ? 'inline' : 'none';
    }
  }

  function renderSplitPreview() {
    if (!state.currentDoc) return;
    renderDocumentBody(
      { ...state.currentDoc, rawMarkdown: state.editDraft, content: state.editDraft },
      '',
      { preserveScroll: true }
    );
  }

  function renderFrontmatterCard(fm, tags) {
    if (!el.frontmatterCard) return;
    const entries = Object.entries(fm || {}).filter(([k]) => k !== 'tags');
    const allTags = Array.from(new Set([...(tags || []), ...(Array.isArray(fm?.tags) ? fm.tags : [])]));

    if (!entries.length && !allTags.length) {
      el.frontmatterCard.style.display = 'none';
      el.frontmatterCard.innerHTML = '';
      return;
    }

    const kvHtml = entries.map(([k, v]) => {
      if (Array.isArray(v)) {
        const listHtml = v.map((item) => {
          const safe = sanitizeUrl(item);
          if (safe && /^https?:\/\//i.test(safe)) {
            return `<div><a href="${escapeHtml(safe)}" class="kb-ext-link" target="_blank" rel="noopener noreferrer">${escapeHtml(item)} ↗</a></div>`;
          }
          return `<div>${escapeHtml(item)}</div>`;
        }).join('');
        return `<div class="kb-fm-item"><span class="kb-fm-key">${escapeHtml(k)}</span><div class="kb-fm-val">${listHtml || '-'}</div></div>`;
      }
      return `<div class="kb-fm-item"><span class="kb-fm-key">${escapeHtml(k)}</span><div class="kb-fm-val">${escapeHtml(v)}</div></div>`;
    }).join('');

    const canEditTags = Boolean(state.currentDoc?.editable);
    const tagsHtml = allTags.length
      ? `<div class="kb-fm-tags">${allTags.map((t) => (
        canEditTags
          ? `<span class="kb-fm-tag-chip"><button type="button" class="kb-tag-pill" data-kb-fm-tag="${escapeHtml(t)}">#${escapeHtml(t)}</button><button type="button" class="kb-tag-remove-btn" data-kb-remove-tag="${escapeHtml(t)}" title="#${escapeHtml(t)} 태그 제거" aria-label="#${escapeHtml(t)} 태그 제거">×</button></span>`
          : `<button type="button" class="kb-tag-pill" data-kb-fm-tag="${escapeHtml(t)}">#${escapeHtml(t)}</button>`
      )).join('')}</div>`
      : '';

    el.frontmatterCard.innerHTML = `
      ${entries.length ? `<div class="kb-fm-grid">${kvHtml}</div>` : ''}
      ${tagsHtml}
    `;
    el.frontmatterCard.style.display = 'flex';

    el.frontmatterCard.querySelectorAll('[data-kb-fm-tag]').forEach((btn) => {
      btn.addEventListener('click', () => {
        const tag = btn.dataset.kbFmTag || '';
        state.activeTag = state.activeTag === tag ? '' : tag;
        reheat(0.55);
        syncVisibleGraph();
        fitCamera();
        showToast(state.activeTag ? `#${tag} 태그로 그래프 필터링` : '태그 필터 해제');
      });
    });

    el.frontmatterCard.querySelectorAll('[data-kb-remove-tag]').forEach((btn) => {
      btn.addEventListener('click', (ev) => {
        ev.stopPropagation();
        const tag = btn.dataset.kbRemoveTag || '';
        if (tag) removeTagFromCurrentDoc(tag);
      });
    });
  }

  function renderToc(headings) {
    if (!el.tocBox || !el.tocList) return;
    if (!headings || headings.length < 2) {
      el.tocBox.style.display = 'none';
      el.tocList.innerHTML = '';
      return;
    }
    if (el.tocCount) el.tocCount.textContent = `${headings.length}개 항목`;
    el.tocList.innerHTML = headings.map((h) => `
      <li>
        <button type="button" class="kb-toc-link lvl-${h.level}" data-kb-toc-id="${escapeHtml(h.id)}">${escapeHtml(h.text)}</button>
      </li>
    `).join('');
    el.tocBox.style.display = 'block';

    el.tocList.querySelectorAll('[data-kb-toc-id]').forEach((btn) => {
      btn.addEventListener('click', () => {
        const target = document.getElementById(btn.dataset.kbTocId);
        if (target) target.scrollIntoView({ behavior: 'smooth', block: 'start' });
      });
    });
  }

  function renderConnectionsFooter(doc, parsedOutlinkIds) {
    if (!el.connectionsFooter) return;
    const outIds = new Set([...(parsedOutlinkIds || []), ...(state.outAdj.get(doc.id) || [])]);
    if (Array.isArray(doc.outlinks)) {
      doc.outlinks.forEach((x) => { if (x?.id) outIds.add(String(x.id)); });
    }
    const inIds = new Set([...(state.inAdj.get(doc.id) || [])]);
    if (Array.isArray(doc.backlinks)) {
      doc.backlinks.forEach((x) => { if (x?.id) inIds.add(String(x.id)); });
    }

    const toNodes = (idList) => Array.from(idList)
      .filter((id) => id !== doc.id)
      .map((id) => state.nodeMap.get(id))
      .filter(Boolean);

    const outNodes = toNodes(outIds);
    const backNodes = toNodes(inIds);

    let relatedNodes = [];
    if (Array.isArray(doc.related) && doc.related.length) {
      relatedNodes = doc.related.map((r) => state.nodeMap.get(r.id) || r).filter(Boolean);
    } else {
      // Compute related nodes by shared tags (fallback to same group hubs)
      const docTags = new Set(doc.tags || []);
      const connectedSet = new Set([...outIds, ...inIds, doc.id]);
      const scoredRelated = [];
      for (const n of state.nodes) {
        if (connectedSet.has(n.id)) continue;
        let score = 0;
        for (const t of n.tags) {
          if (docTags.has(t)) score += 3;
        }
        if (n.group === doc.group) score += n.isHub ? 2 : 1;
        if (score > 0) scoredRelated.push({ n, score });
      }
      scoredRelated.sort((a, b) => b.score - a.score || b.n.deg - a.n.deg);
      relatedNodes = scoredRelated.slice(0, 8).map((x) => x.n);
    }

    const renderChips = (list, emptyText) => {
      if (!list.length) return `<span class="kb-conn-empty">${escapeHtml(emptyText)}</span>`;
      return list.map((n) => `
        <button type="button" class="kb-conn-chip" data-kb-jump-id="${escapeHtml(n.id)}" title="${escapeHtml(n.path || n.id)}">
          <i class="kb-dot" style="background:${escapeHtml(n.color || getGroupColor(n.group))}"></i>
          <span>${escapeHtml(n.title)}</span>
        </button>
      `).join('');
    };

    el.connectionsFooter.innerHTML = `
      <div class="kb-conn-group">
        <div class="kb-conn-title">나가는 연결 (Outlinks · ${outNodes.length})</div>
        <div class="kb-conn-chips">${renderChips(outNodes, '본문에서 연결된 문서가 없습니다.')}</div>
      </div>
      <div class="kb-conn-group">
        <div class="kb-conn-title">들어오는 역링크 (Backlinks · ${backNodes.length})</div>
        <div class="kb-conn-chips">${renderChips(backNodes, '이 문서를 참조하는 역링크가 없습니다.')}</div>
      </div>
      <div class="kb-conn-group">
        <div class="kb-conn-title">연관 문서 (태그 · 그룹 기반 · ${relatedNodes.length})</div>
        <div class="kb-conn-chips">${renderChips(relatedNodes, '연관 문서가 없습니다.')}</div>
      </div>
    `;
    el.connectionsFooter.style.display = 'flex';

    el.connectionsFooter.querySelectorAll('[data-kb-jump-id]').forEach((btn) => {
      btn.addEventListener('click', () => {
        selectAndOpenNode(btn.dataset.kbJumpId, { centerCamera: true });
      });
    });
  }

  function bindMarkdownInteractiveEvents(container) {
    if (!container) return;

    // Clickable internal wikilinks & relative markdown links
    container.querySelectorAll('[data-kb-node-id]').forEach((btn) => {
      btn.addEventListener('click', () => {
        const targetId = btn.dataset.kbNodeId;
        const anchor = btn.dataset.kbAnchor || '';
        selectAndOpenNode(targetId, { centerCamera: true, scrollAnchor: anchor });
      });
    });

    // Same-document heading anchor links
    container.querySelectorAll('[data-kb-scroll-anchor]').forEach((link) => {
      link.addEventListener('click', (ev) => {
        ev.preventDefault();
        const rawAnchor = link.dataset.kbScrollAnchor || '';
        const target = document.getElementById(rawAnchor) || document.getElementById(`kb-h-${slugify(rawAnchor)}`);
        if (target) target.scrollIntoView({ behavior: 'smooth', block: 'start' });
      });
    });

    // One-click code block copy
    container.querySelectorAll('[data-kb-copy-code]').forEach((btn) => {
      btn.addEventListener('click', async () => {
        const idx = Number(btn.dataset.kbCopyCode);
        const code = state.lastCodeBlocks[idx]?.code || '';
        try {
          await navigator.clipboard.writeText(code);
          btn.textContent = '복사됨 ✓';
          setTimeout(() => { btn.textContent = '복사'; }, 1500);
        } catch (_) {
          showToast('클립보드 복사가 차단되어 있습니다');
        }
      });
    });

    // Inline #tag clicks
    container.querySelectorAll('[data-kb-tag]').forEach((btn) => {
      btn.addEventListener('click', () => {
        const tag = btn.dataset.kbTag || '';
        state.activeTag = state.activeTag === tag ? '' : tag;
        reheat(0.55);
        syncVisibleGraph();
        fitCamera();
      });
    });

    // Interactive checklist toggle (- [ ] <-> - [x])
    container.querySelectorAll('[data-kb-task-idx]').forEach((btn) => {
      btn.addEventListener('click', () => {
        const idx = Number(btn.dataset.kbTaskIdx);
        if (!Number.isFinite(idx) || idx < 0) return;
        toggleTaskCheckboxByIndex(idx);
      });
    });
  }

  function toggleTaskInMarkdown(rawMarkdown, targetIdx) {
    const lines = String(rawMarkdown || '').replace(/\r\n/g, '\n').split('\n');
    let fenceChar = null;
    let fenceLen = 0;
    let seen = 0;
    for (let i = 0; i < lines.length; i++) {
      const ln = lines[i];
      const fm = ln.match(/^\s{0,3}(`{3,}|~{3,})(.*)$/);
      if (fm) {
        const ch = fm[1][0];
        const mlen = fm[1].length;
        const rest = (fm[2] || '').trim();
        if (!fenceChar) {
          if (!(ch === '`' && rest.includes('`'))) {
            fenceChar = ch;
            fenceLen = mlen;
            continue;
          }
        } else if (ch === fenceChar && mlen >= fenceLen && !rest) {
          fenceChar = null;
          fenceLen = 0;
          continue;
        }
      }
      if (fenceChar) continue;
      const tm = ln.match(/^(\s*[-*+]\s+\[)([ xX])(\]\s+.*)$/);
      if (tm) {
        if (seen === targetIdx) {
          const nextMark = tm[2].toLowerCase() === 'x' ? ' ' : 'x';
          lines[i] = `${tm[1]}${nextMark}${tm[3]}`;
          return { changed: true, text: lines.join('\n'), checked: nextMark === 'x' };
        }
        seen++;
      }
    }
    return { changed: false, text: rawMarkdown, checked: false };
  }

  async function toggleTaskCheckboxByIndex(taskIdx) {
    if (!state.currentDoc || !state.currentDoc.editable) return;
    if (state.editMode && el.markdownEditor) {
      const toggled = toggleTaskInMarkdown(el.markdownEditor.value, taskIdx);
      if (!toggled.changed) return;
      el.markdownEditor.value = toggled.text;
      onEditorInputChanged();
      renderSplitPreview();
      return;
    }
    const baseText = state.currentDoc.rawMarkdown || state.currentDoc.content || '';
    const toggled = toggleTaskInMarkdown(baseText, taskIdx);
    if (!toggled.changed) return;
    state.currentDoc.rawMarkdown = toggled.text;
    if (state.editMode && el.markdownEditor) {
      el.markdownEditor.value = toggled.text;
      state.editDraft = toggled.text;
    }
    renderDocumentBody(state.currentDoc);
    try {
      const { res, data } = await fetchJson('/ops/kb/note', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({
          id: state.currentDoc.id,
          path: state.currentDoc.path,
          rel_path: state.currentDoc.path,
          raw_markdown: toggled.text,
          mode: 'update',
          overwrite: true,
        }),
      });
      if (!res.ok || !data || data.ok === false) {
        throw new Error(data?.error || `HTTP ${res.status}`);
      }
      state.docCache.delete(state.currentDoc.id);
      showToast(toggled.checked ? '체크리스트 항목을 완료 처리했습니다' : '체크리스트 항목을 미완료로 되돌렸습니다');
    } catch (err) {
      showToast(`체크상태 저장 실패: ${err?.message || '오류'}`);
    }
  }

  function renderDocumentBody(doc, scrollAnchor = '', opts = {}) {
    const rawContent = String(doc.rawMarkdown || doc.content || '');
    const { frontmatter, body } = parseFrontmatter(rawContent);
    const mergedFm = { ...(doc.frontmatter || {}), ...frontmatter };
    const rendered = renderMarkdown(body, doc.path);
    state.lastCodeBlocks = rendered.codeBlocks;

    renderFrontmatterCard(mergedFm, doc.tags);
    renderToc(rendered.headings);
    if (el.viewerBody) {
      el.viewerBody.innerHTML = rendered.html || '<p style="color:var(--muted-subtle)">문서 내용이 비어 있습니다.</p>';
      bindMarkdownInteractiveEvents(el.viewerBody);
    }
    renderConnectionsFooter(doc, rendered.outlinkIds);

    if (el.viewerScroll) {
      if (scrollAnchor) {
        requestAnimationFrame(() => {
          const target = document.getElementById(scrollAnchor) || document.getElementById(`kb-h-${slugify(scrollAnchor)}`);
          if (target) target.scrollIntoView({ behavior: 'smooth', block: 'start' });
          else el.viewerScroll.scrollTop = 0;
        });
      } else if (!opts.preserveScroll) {
        el.viewerScroll.scrollTop = 0;
      }
    }
  }

  function renderReaderHeader(doc) {
    const col = doc.color || getGroupColor(doc.group);
    const grpLabel = doc.groupLabel || getGroupLabel(doc.group);
    if (el.docGroupBadge) {
      el.docGroupBadge.innerHTML = `<i class="kb-dot" style="background:${escapeHtml(col)}"></i><span>${escapeHtml(grpLabel)}</span>`;
    }
    if (el.docAccessBadge) {
      if (doc.editable) {
        const pLow = normPath(doc.path).toLowerCase();
        const isVaultRoot = pLow.startsWith('vault/') || pLow.startsWith('notes/') || pLow.startsWith('architecture/') || !pLow.includes('/');
        el.docAccessBadge.className = 'kb-badge is-writable';
        el.docAccessBadge.innerHTML = `<svg class="ui-ico" viewBox="0 0 24 24" aria-hidden="true"><path d="M11 4H4a2 2 0 0 0-2 2v14a2 2 0 0 0 2 2h14a2 2 0 0 0 2-2v-7"/><path d="M18.5 2.5a2.121 2.121 0 0 1 3 3L12 15l-4 1 1-4 9.5-9.5z"/></svg><span>${isVaultRoot ? '편집 가능 (볼트)' : '편집 가능 (워크스페이스)'}</span>`;
      } else {
        el.docAccessBadge.className = 'kb-badge is-readonly';
        el.docAccessBadge.innerHTML = '<svg class="ui-ico" viewBox="0 0 24 24" aria-hidden="true"><rect x="3" y="11" width="18" height="11" rx="2"/><path d="M7 11V7a5 5 0 0 1 10 0v4"/></svg><span>읽기 전용 레퍼런스</span>';
      }
    }
    if (el.docPathBadge) el.docPathBadge.textContent = doc.path || '-';
    if (el.docTitle) el.docTitle.textContent = doc.title || '제목 없음';

    const deg = (state.adj.get(doc.id) || new Set()).size;
    if (el.docMeta) {
      el.docMeta.textContent = `${doc.lines || 0}줄 · ${formatBytes(doc.bytes)} · 연결 ${deg}건${doc.updated ? ` · ${doc.updated}` : ''}`;
    }

    if (el.editBtn) {
      el.editBtn.disabled = !doc.editable;
      el.editBtn.title = doc.editable ? '마크다운 편집 열기 (Ctrl+E)' : '편집할 수 없는 문서입니다';
      updateEditBtnVisual();
    }
    if (el.forkBtn) el.forkBtn.disabled = false;
    if (el.downloadMdBtn) el.downloadMdBtn.disabled = false;
    if (el.deleteNoteBtn) {
      const canDelete = Boolean(doc.deletable ?? inferDeletable(doc));
      el.deleteNoteBtn.style.display = canDelete ? 'inline-flex' : 'none';
      el.deleteNoteBtn.disabled = !canDelete;
    }
    if (el.dispatchBtn) el.dispatchBtn.disabled = false;
    if (el.copyLinkBtn) el.copyLinkBtn.disabled = false;
    if (el.quickTagBtn) {
      el.quickTagBtn.disabled = !doc.editable;
      el.quickTagBtn.title = doc.editable ? '문서 태그 빠르게 추가' : '편집 가능 문서에만 태그를 추가할 수 있습니다';
    }
    if (!doc.editable && el.tagAdderBar) {
      el.tagAdderBar.classList.remove('is-open');
    }
  }

  /* ==========================================================================
     8. API Client (/ops/kb/*)
     ========================================================================== */
  async function fetchJson(url, opts = {}) {
    const res = await fetch(url, { cache: 'no-store', ...opts });
    const data = await res.json().catch(() => null);
    return { res, data };
  }

  async function loadGraph(options = {}) {
    state.isLoading = true;
    state.loadError = '';
    if (!options.silentOverlay) renderOverlayState();

    try {
      const qs = options.refresh ? '?refresh=1' : '';
      let { res, data } = await fetchJson(`/ops/kb/graph${qs}`);
      if (res.status === 404) {
        ({ res, data } = await fetchJson(`/ops/kb${qs}`));
      }
      if (!res.ok || !data) {
        throw new Error(data?.error || `HTTP ${res.status} — /ops/kb/graph 응답을 확인할 수 없습니다.`);
      }

      state.isLoading = false;
      ingestGraphPayload(data, options);

      const desiredTarget = options.selectTarget || getUrlDocParam() || data.config?.pinned_note_id || '';
      let initialNode = desiredTarget ? resolveInternalTarget(desiredTarget, '').node : null;
      if (!initialNode && state.selectedId && state.nodeMap.has(state.selectedId)) {
        initialNode = state.nodeMap.get(state.selectedId);
      }
      if (!initialNode) {
        initialNode =
          state.nodes.find((n) => normPath(n.path).toLowerCase().endsWith('vault/index.md')) ||
          state.nodes.find((n) => n.name === 'DESIGN.md') ||
          state.nodes.find((n) => n.isHub) ||
          state.nodes[0] ||
          null;
      }

      if (initialNode) {
        await selectAndOpenNode(initialNode.id, {
          centerCamera: Boolean(options.centerCamera),
          forceReload: Boolean(options.forceReload),
          keepEditMode: Boolean(options.keepEditMode),
        });
        if (!options.centerCamera) fitCamera();
      } else {
        renderOverlayState();
      }
    } catch (err) {
      state.isLoading = false;
      state.loadError = err?.message || '지식 그래프 데이터를 불러오지 못했습니다.';
      renderOverlayState();
      showToast('지식 그래프 로드 실패');
    }
  }

  async function selectAndOpenNode(nodeId, options = {}) {
    const node = state.nodeMap.get(nodeId) || resolveInternalTarget(nodeId, '').node;
    if (!node) {
      showToast('연결된 문서를 찾을 수 없습니다');
      return;
    }

    const preservingEdit = Boolean(options.keepEditMode && state.editMode && state.currentDoc?.id === node.id);
    if (!preservingEdit && state.editMode && state.editDirty) {
      const discard = window.confirm('저장하지 않은 편집 내용이 있습니다. 다른 문서로 이동할까요?');
      if (!discard) return;
    }

    if (!preservingEdit) {
      setEditMode(false);
    }
    state.selectedId = node.id;

    if (state.viewMode === 'hop1') {
      syncVisibleGraph();
    } else {
      renderQuickIndex(getBaseFilteredNodes());
      updateHud();
    }

    if (options.centerCamera) {
      centerOnNode(node, Math.max(state.camZoom, 1.15));
    }
    state.canvasDirty = true;

    // Immediate header & loading preview while fetching full markdown
    renderReaderHeader({ ...node, content: '' });
    if (el.viewerBody && !state.docCache.has(node.id)) {
      el.viewerBody.innerHTML = '<p style="color:var(--muted-subtle)">마크다운 원문을 불러오는 중입니다...</p>';
    }

    const seq = ++state.docFetchSeq;
    try {
      let docObj = null;
      if (!options.forceReload && state.docCache.has(node.id)) {
        docObj = state.docCache.get(node.id);
      } else {
        let { res, data } = await fetchJson(`/ops/kb/doc?id=${encodeURIComponent(node.id)}&path=${encodeURIComponent(node.path)}`);
        if (res.status === 404) {
          ({ res, data } = await fetchJson(`/ops/kb/note?id=${encodeURIComponent(node.id)}&path=${encodeURIComponent(node.path)}`));
        }
        if (!res.ok || !data) {
          throw new Error(data?.error || `HTTP ${res.status}`);
        }
        const raw = data.doc || data.note || data.node || data;
        const bodyOrRaw = String(raw.raw_markdown ?? raw.content ?? raw.markdown ?? raw.body ?? '');
        docObj = {
          ...node,
          ...raw,
          id: String(raw.id || node.id),
          path: normPath(raw.path || raw.id || node.path),
          title: String(raw.title || node.title),
          group: String(raw.group || node.group),
          groupLabel: getGroupLabel(raw.group || node.group, raw.group_label || node.groupLabel),
          color: raw.color || node.color || getGroupColor(raw.group || node.group),
          tags: Array.isArray(raw.tags) ? raw.tags.map((t) => String(t).replace(/^#+/, '').trim()).filter(Boolean) : node.tags,
          lines: Number(raw.line_count ?? raw.lines ?? node.lines ?? 0),
          bytes: Number(raw.size_bytes ?? raw.bytes ?? node.bytes ?? 0),
          editable: inferEditable({ ...node, ...raw }),
          deletable: inferDeletable({ ...node, ...raw }),
          rawMarkdown: bodyOrRaw,
          content: String(raw.content ?? bodyOrRaw),
          frontmatter: raw.frontmatter && typeof raw.frontmatter === 'object' ? raw.frontmatter : {},
        };
        state.docCache.set(node.id, docObj);
      }

      if (seq !== state.docFetchSeq) return;
      state.currentDoc = docObj;
      renderReaderHeader(docObj);
      if (preservingEdit) {
        state.editDraft = docObj.rawMarkdown || docObj.content || '';
        state.editDirty = false;
        updateEditDirtyBadge();
        if (state.editTab === 'split') renderSplitPreview();
        else if (state.editTab === 'view') renderDocumentBody(docObj, options.scrollAnchor || '');
      } else {
        renderDocumentBody(docObj, options.scrollAnchor || '');
      }
      try {
        const url = new URL(window.location.href);
        url.searchParams.set('doc', docObj.id);
        window.history.replaceState(null, '', url.toString());
      } catch (_) { }
    } catch (err) {
      if (seq !== state.docFetchSeq) return;
      state.currentDoc = { ...node, content: `> [!WARNING] 문서를 불러오지 못했습니다\n> ${err?.message || '오류 발생'}\n\n${node.excerpt || ''}` };
      renderReaderHeader(state.currentDoc);
      renderDocumentBody(state.currentDoc);
    }
  }

  async function saveCurrentDocument({ closeAfter = false } = {}) {
    if (!state.currentDoc || !state.currentDoc.editable) return;
    const content = el.markdownEditor ? el.markdownEditor.value : state.editDraft;
    if (el.saveBtn) el.saveBtn.disabled = true;
    if (el.saveCloseBtn) el.saveCloseBtn.disabled = true;

    try {
      const payload = {
        id: state.currentDoc.id,
        path: state.currentDoc.path,
        rel_path: state.currentDoc.path,
        title: state.currentDoc.title,
        tags: state.currentDoc.tags,
        content,
        raw_markdown: content,
        markdown: content,
        mode: 'update',
        overwrite: true,
      };
      let { res, data } = await fetchJson('/ops/kb/note', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify(payload),
      });
      if (res.status === 404 || res.status === 405) {
        ({ res, data } = await fetchJson('/ops/kb/doc', {
          method: 'POST',
          headers: { 'Content-Type': 'application/json' },
          body: JSON.stringify(payload),
        }));
      }
      if (!res.ok || !data || data.ok === false) {
        throw new Error(data?.error || `저장 실패 (HTTP ${res.status})`);
      }

      state.docCache.delete(state.currentDoc.id);
      state.currentDoc.rawMarkdown = content;
      state.editDirty = false;
      updateEditDirtyBadge();
      if (closeAfter) {
        setEditMode(false);
      }
      await loadGraph({
        refresh: true,
        keepPositions: true,
        keepCamera: true,
        preserveGroups: true,
        selectTarget: state.currentDoc.id,
        forceReload: true,
        silentOverlay: true,
        keepEditMode: !closeAfter,
      });
      showToast(closeAfter ? '저장 후 뷰어로 전환했습니다' : '마크다운 문서가 저장되었습니다');
    } catch (err) {
      showToast(`저장 오류: ${err?.message || '실패'}`);
    } finally {
      if (el.saveBtn) el.saveBtn.disabled = false;
      if (el.saveCloseBtn) el.saveCloseBtn.disabled = false;
    }
  }

  async function mutateCurrentDocTag(rawTag, action = 'add') {
    if (!state.currentDoc || !state.currentDoc.editable) {
      showToast('편집 가능 문서에만 태그를 변경할 수 있습니다');
      return;
    }
    const cleanTag = String(rawTag || '').trim().replace(/^#+/, '').replace(/\s+/g, '-');
    if (!cleanTag) return;

    const curTags = state.currentDoc.tags || [];
    const nextTags = action === 'remove'
      ? curTags.filter((t) => t.toLowerCase() !== cleanTag.toLowerCase())
      : Array.from(new Set([...curTags, cleanTag]));

    try {
      const { res, data } = await fetchJson('/ops/kb/tags', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({
          id: state.currentDoc.id,
          path: state.currentDoc.path,
          rel_path: state.currentDoc.path,
          tag: cleanTag,
          add: action === 'add' ? cleanTag : '',
          action,
          tags: nextTags,
        }),
      });
      if (!res.ok || !data || data.ok === false) {
        throw new Error(data?.error || `HTTP ${res.status}`);
      }

      const returnedTags = Array.isArray(data.tags) ? data.tags : (Array.isArray(data.doc?.tags) ? data.doc.tags : nextTags);
      state.currentDoc.tags = returnedTags;
      const node = state.nodeMap.get(state.currentDoc.id);
      if (node) node.tags = [...returnedTags];
      state.docCache.delete(state.currentDoc.id);

      if (action === 'add' && el.newTagInput) el.newTagInput.value = '';
      await selectAndOpenNode(state.currentDoc.id, { forceReload: true, keepEditMode: state.editMode });
      syncVisibleGraph();
      showToast(action === 'remove' ? `#${cleanTag} 태그가 제거되었습니다` : `#${cleanTag} 태그가 추가되었습니다`);
    } catch (err) {
      showToast(`태그 처리 실패: ${err?.message || '오류'}`);
    }
  }

  function addTagToCurrentDoc(rawTag) {
    return mutateCurrentDocTag(rawTag, 'add');
  }

  function removeTagFromCurrentDoc(rawTag) {
    return mutateCurrentDocTag(rawTag, 'remove');
  }

  async function forkCurrentDocument() {
    if (!state.currentDoc) return;
    const src = state.currentDoc;
    const baseStem = slugify(`${basenameNoExt(src.path)}-copy`);
    const candidateId = state.nodeMap.has(`notes/${baseStem}.md`)
      ? `notes/${baseStem}-${Date.now().toString().slice(-5)}.md`
      : `notes/${baseStem}.md`;
    const copyTitle = `${src.title} (사본)`;
    const rawBody = src.rawMarkdown || src.content || `# ${copyTitle}\n`;

    if (el.forkBtn) el.forkBtn.disabled = true;
    try {
      const { res, data } = await fetchJson('/ops/kb/note', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({
          id: candidateId,
          path: candidateId,
          rel_path: candidateId,
          title: copyTitle,
          tags: src.tags || [],
          content: rawBody,
          raw_markdown: rawBody,
          markdown: rawBody,
          mode: 'create',
        }),
      });
      if (!res.ok || !data || data.ok === false) {
        throw new Error(data?.error || `복제 실패 (HTTP ${res.status})`);
      }
      const targetId = data.id || data.doc?.id || candidateId;
      state.docCache.clear();
      await loadGraph({
        refresh: true,
        keepPositions: true,
        preserveGroups: true,
        selectTarget: targetId,
        centerCamera: true,
        forceReload: true,
        silentOverlay: true,
      });
      if (state.currentDoc && state.currentDoc.id === targetId) {
        setEditMode(true, 'split');
      }
      showToast(`볼트 사본 생성 후 편집 열림: ${targetId}`);
    } catch (err) {
      showToast(`볼트 복제 실패: ${err?.message || '오류'}`);
    } finally {
      if (el.forkBtn) el.forkBtn.disabled = false;
    }
  }

  function downloadCurrentMarkdown() {
    if (!state.currentDoc) return;
    const content = state.editMode && el.markdownEditor
      ? el.markdownEditor.value
      : (state.currentDoc.rawMarkdown || state.currentDoc.content || '');
    const fileName = `${basenameNoExt(state.currentDoc.path) || 'note'}.md`;
    const blob = new Blob([content], { type: 'text/markdown;charset=utf-8' });
    const url = URL.createObjectURL(blob);
    const a = document.createElement('a');
    a.href = url;
    a.download = fileName;
    document.body.appendChild(a);
    a.click();
    a.remove();
    setTimeout(() => URL.revokeObjectURL(url), 500);
    showToast(`${fileName} 다운로드를 시작했습니다`);
  }

  async function deleteCurrentDocument() {
    if (!state.currentDoc) return;
    const doc = state.currentDoc;
    if (!(doc.deletable ?? inferDeletable(doc))) {
      showToast('외부 레퍼런스 및 루트 인덱스 문서는 삭제할 수 없습니다');
      return;
    }
    const ok = window.confirm(`"${doc.title}" (${doc.path}) 문서를 삭제할까요?\n(knowledge/.trash 폴더로 안전하게 이동됩니다)`);
    if (!ok) return;

    if (el.deleteNoteBtn) el.deleteNoteBtn.disabled = true;
    try {
      const { res, data } = await fetchJson('/ops/kb/delete', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ id: doc.id, path: doc.path, rel_path: doc.path }),
      });
      if (!res.ok || !data || data.ok === false) {
        throw new Error(data?.error || `삭제 실패 (HTTP ${res.status})`);
      }
      setEditMode(false);
      state.docCache.delete(doc.id);
      state.selectedId = null;
      state.currentDoc = null;
      await loadGraph({
        refresh: true,
        keepPositions: true,
        preserveGroups: true,
        selectTarget: 'vault/INDEX.md',
        forceReload: true,
        silentOverlay: true,
      });
      showToast(data.message || '문서를 휴지통(.trash)으로 이동했습니다');
    } catch (err) {
      showToast(`삭제 실패: ${err?.message || '오류'}`);
    } finally {
      if (el.deleteNoteBtn) el.deleteNoteBtn.disabled = false;
    }
  }

  async function createNewNote(title, slug, tagsArr, content, folder = 'notes') {
    if (el.submitNewNoteBtn) el.submitNewNoteBtn.disabled = true;
    if (el.newNoteError) el.newNoteError.style.display = 'none';

    const cleanFolder = normPath(folder || 'notes').replace(/\/+$/, '') || 'notes';
    const relPath = `${cleanFolder}/${slug}.md`;

    try {
      const { res, data } = await fetchJson('/ops/kb/note', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({
          id: relPath,
          path: relPath,
          rel_path: relPath,
          title,
          slug,
          tags: tagsArr,
          content,
          raw_markdown: content,
          markdown: content,
          mode: 'create',
        }),
      });
      if (!res.ok || !data || data.ok === false) {
        throw new Error(data?.error || `노트 생성 실패 (HTTP ${res.status})`);
      }

      closeNewNoteModal();
      const targetId = data.doc?.id || data.node?.id || data.id || data.path || relPath;
      state.docCache.clear();
      await loadGraph({
        refresh: true,
        keepPositions: true,
        preserveGroups: true,
        selectTarget: targetId,
        centerCamera: true,
        forceReload: true,
        silentOverlay: true,
      });
      showToast(`새 노트 (${relPath}) 생성 완료`);
    } catch (err) {
      if (el.newNoteError) {
        el.newNoteError.textContent = err?.message || '노트 생성 중 오류가 발생했습니다.';
        el.newNoteError.style.display = 'block';
      }
    } finally {
      if (el.submitNewNoteBtn) el.submitNewNoteBtn.disabled = false;
    }
  }

  async function syncVault() {
    if (!el.syncBtn) return;
    const origHtml = el.syncBtn.innerHTML;
    el.syncBtn.disabled = true;
    el.syncBtn.textContent = '동기화 중...';
    try {
      let { res, data } = await fetchJson('/ops/kb/sync', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({}),
      });
      if (res.status === 404 || res.status === 405) {
        state.docCache.clear();
        await loadGraph({ refresh: true, keepPositions: true, keepCamera: true, preserveGroups: true, silentOverlay: true });
        showToast('볼트 그래프를 다시 동기화했습니다');
        return;
      }
      if (!res.ok || !data || data.ok === false) {
        throw new Error(data?.error || `HTTP ${res.status}`);
      }
      state.docCache.clear();
      if (Array.isArray(data.nodes) || Array.isArray(data.graph?.nodes)) {
        ingestGraphPayload(data, { keepPositions: true, keepCamera: true, preserveGroups: true });
        if (state.selectedId && state.nodeMap.has(state.selectedId)) {
          await selectAndOpenNode(state.selectedId, { forceReload: true });
        }
      } else {
        await loadGraph({ refresh: true, keepPositions: true, keepCamera: true, preserveGroups: true, silentOverlay: true });
      }
      showToast(data.message || `볼트 동기화 완료 (${state.nodes.length}개 문서)`);
    } catch (err) {
      showToast(`볼트 동기화 실패: ${err?.message || '오류'}`);
    } finally {
      el.syncBtn.disabled = false;
      el.syncBtn.innerHTML = origHtml;
    }
  }

  /* ==========================================================================
     9. Modals, Handoff, Reset & Event Wiring
     ========================================================================== */
  function getUrlDocParam() {
    try {
      const qs = new URLSearchParams(window.location.search);
      return (qs.get('doc') || qs.get('note') || qs.get('id') || '').trim();
    } catch (_) {
      return '';
    }
  }

  function resetAllFilters() {
    state.activeScope = 'all';
    state.enabledGroups = new Set(state.allGroups);
    state.activeTag = '';
    state.searchQuery = '';
    if (el.searchInput) el.searchInput.value = '';
    if (el.searchClearBtn) el.searchClearBtn.classList.remove('is-visible');
    reheat(0.7);
    syncVisibleGraph();
    fitCamera();
  }

  let slugManuallyEdited = false;
  let contentManuallyEdited = false;
  function buildStarterTemplate(title, tagsArr) {
    const today = new Date().toISOString().slice(0, 10);
    const tagYaml = tagsArr.length ? tagsArr.map((t) => `  - ${t}`).join('\n') : '  - type/note';
    return [
      '---',
      `title: ${title || '새 마크다운 노트'}`,
      `created: ${today}`,
      `updated: ${today}`,
      'tags:',
      tagYaml,
      'status: active',
      '---',
      '',
      `# ${title || '새 마크다운 노트'}`,
      '',
      '> [!NOTE] 작성 가이드',
      '> `[[INDEX]]` 또는 `[관련 문서](../vault/INDEX.md)` 형식으로 다른 노트를 연결하면 그래프에 즉시 반영됩니다.',
      '',
      '## 핵심 내용',
      '- ',
      '',
      '## 연결할 문서',
      '- [[INDEX]]',
      '',
    ].join('\n');
  }

  function openNewNoteModal() {
    slugManuallyEdited = false;
    contentManuallyEdited = false;
    if (el.newNoteError) el.newNoteError.style.display = 'none';
    if (el.newNoteTitle) el.newNoteTitle.value = '';
    if (el.newNoteFolder) {
      el.newNoteFolder.value = 'notes';
      el.newNoteFolder.dispatchEvent(new Event('change', { bubbles: true }));
    }
    if (el.newNoteSlug) el.newNoteSlug.value = '';
    if (el.newNoteTags) el.newNoteTags.value = 'type/note, research';
    if (el.newNoteContent) el.newNoteContent.value = buildStarterTemplate('새 마크다운 노트', ['type/note', 'research']);
    if (el.newNotePathPreview) el.newNotePathPreview.textContent = 'knowledge/notes/untitled-note.md';
    el.newNoteModal?.classList.add('open');
    setTimeout(() => el.newNoteTitle?.focus(), 40);
  }

  function closeNewNoteModal() {
    el.newNoteModal?.classList.remove('open');
  }

  async function loadTeamsForDispatch() {
    if (!el.dispatchTeamSelect) return;
    try {
      const { res, data } = await fetchJson('/ops/teams');
      const teams = Array.isArray(data?.teams) ? data.teams : (Array.isArray(data) ? data : []);
      if (res.ok && teams.length) {
        const opts = ['<option value="auto">자동 추천 · 현황판 기본 팀</option>'];
        for (const t of teams) {
          const tid = String(t.id || '');
          const name = String(t.name || tid);
          if (tid) opts.push(`<option value="${escapeHtml(tid)}">${escapeHtml(name)} (${escapeHtml(tid)})</option>`);
        }
        el.dispatchTeamSelect.innerHTML = opts.join('');
      }
    } catch (_) { }
  }

  function openDispatchModal() {
    if (!state.currentDoc) return;
    const doc = state.currentDoc;
    const excerpt = doc.excerpt || String(doc.content || '').replace(/^---[\s\S]*?---/, '').trim().slice(0, 260);
    if (el.dispatchPrompt) {
      el.dispatchPrompt.value = [
        `[참조 지식 문서] ${doc.title} (${doc.path})`,
        excerpt ? `요약: ${excerpt}` : '',
        '',
        '위 지식 문서를 바탕으로 다음 작업을 진행해 주세요:',
      ].filter((line) => line !== undefined).join('\n');
    }
    if (el.dispatchSecretaryBtn) {
      const hasSec = Boolean(window.VincoSecretary && typeof window.VincoSecretary.openAndGetInput === 'function');
      el.dispatchSecretaryBtn.style.display = hasSec ? 'inline-flex' : 'none';
    }
    el.dispatchModal?.classList.add('open');
  }

  function closeDispatchModal() {
    el.dispatchModal?.classList.remove('open');
  }

  function saveHandoffPayload() {
    if (!state.currentDoc) return null;
    const doc = state.currentDoc;
    const teamId = el.dispatchTeamSelect?.value || 'auto';
    const prompt = el.dispatchPrompt?.value || '';
    const excerpt = doc.excerpt || String(doc.content || '').replace(/^---[\s\S]*?---/, '').trim().slice(0, 260);
    const payload = {
      id: doc.id,
      path: doc.path,
      title: doc.title,
      excerpt,
      tags: doc.tags || [],
      teamId,
      prompt,
      createdAt: new Date().toISOString(),
    };
    try {
      sessionStorage.setItem('vinco_kb_handoff', JSON.stringify(payload));
    } catch (_) { }
    return payload;
  }

  function wireEvents() {
    // Topbar actions & Aside-inspired workspace rail/layout controls
    const syncRailBtnText = () => {
      if (!el.toggleRailBtn || !el.workspace) return;
      const collapsed = el.workspace.classList.contains('is-rail-collapsed');
      el.toggleRailBtn.innerHTML = `<svg class="ui-ico" viewBox="0 0 24 24" aria-hidden="true"><line x1="4" y1="21" x2="4" y2="14"/><line x1="4" y1="10" x2="4" y2="3"/><line x1="12" y1="21" x2="12" y2="12"/><line x1="12" y1="8" x2="12" y2="3"/><line x1="20" y1="21" x2="20" y2="16"/><line x1="20" y1="12" x2="20" y2="3"/><line x1="2" y1="14" x2="6" y2="14"/><line x1="10" y1="8" x2="14" y2="8"/><line x1="18" y1="16" x2="22" y2="16"/></svg><span>${collapsed ? '필터 열기' : '필터 접기'}</span>`;
      el.toggleRailBtn.setAttribute('aria-expanded', collapsed ? 'false' : 'true');
    };
    if (el.workspace && window.innerWidth <= 1024) {
      el.workspace.classList.add('is-rail-collapsed');
    }
    syncRailBtnText();
    el.toggleRailBtn?.addEventListener('click', () => {
      if (!el.workspace) return;
      el.workspace.classList.toggle('is-rail-collapsed');
      syncRailBtnText();
      state.userMovedCamera = false;
      requestAnimationFrame(() => {
        resizeCanvas();
        fitCamera();
      });
    });
    el.layoutSwitch?.querySelectorAll('[data-kb-layout]').forEach((btn) => {
      btn.addEventListener('click', () => {
        const mode = btn.dataset.kbLayout || 'split';
        if (state.editMode) {
          if (state.editDirty && !window.confirm('저장하지 않은 변경사항을 버리고 3단 레이아웃으로 돌아갈까요?')) return;
          setEditMode(false);
        }
        state.prevLayoutBeforeEdit = '';
        setWorkspaceLayout(mode);
      });
    });
    el.syncBtn?.addEventListener('click', syncVault);
    el.newNoteBtn?.addEventListener('click', openNewNoteModal);
    el.fitTopBtn?.addEventListener('click', fitCamera);

    // Search & Filters
    el.searchInput?.addEventListener('input', (ev) => {
      state.searchQuery = ev.target.value || '';
      el.searchClearBtn?.classList.toggle('is-visible', Boolean(state.searchQuery));
      reheat(0.5);
      syncVisibleGraph();
    });
    el.searchClearBtn?.addEventListener('click', () => {
      state.searchQuery = '';
      if (el.searchInput) el.searchInput.value = '';
      el.searchClearBtn.classList.remove('is-visible');
      reheat(0.5);
      syncVisibleGraph();
    });
    el.resetAllFiltersBtn?.addEventListener('click', resetAllFilters);
    el.groupsSelectAllBtn?.addEventListener('click', () => {
      state.enabledGroups = new Set(state.allGroups);
      reheat(0.6);
      syncVisibleGraph();
      fitCamera();
    });
    el.tagClearBtn?.addEventListener('click', () => {
      state.activeTag = '';
      reheat(0.5);
      syncVisibleGraph();
      fitCamera();
    });

    // Mode toggle (All vs 1-Hop)
    el.modeToggle?.querySelectorAll('[data-kb-mode]').forEach((btn) => {
      btn.addEventListener('click', () => {
        const mode = btn.dataset.kbMode === 'hop1' ? 'hop1' : 'all';
        state.viewMode = mode;
        el.modeToggle.querySelectorAll('[data-kb-mode]').forEach((b) => {
          const isAct = b.dataset.kbMode === mode;
          b.classList.toggle('active', isAct);
          b.setAttribute('aria-pressed', isAct ? 'true' : 'false');
        });
        reheat(0.7);
        syncVisibleGraph();
        fitCamera();
      });
    });

    // Physics sliders & pause/reset
    el.sliderRepel?.addEventListener('input', () => {
      state.forceParams.repel = Number(el.sliderRepel.value);
      if (el.valRepel) el.valRepel.textContent = String(state.forceParams.repel);
      reheat(0.75);
    });
    el.sliderLinkDist?.addEventListener('input', () => {
      state.forceParams.linkDist = Number(el.sliderLinkDist.value);
      if (el.valLinkDist) el.valLinkDist.textContent = `${state.forceParams.linkDist}px`;
      reheat(0.75);
    });
    el.sliderGravity?.addEventListener('input', () => {
      state.forceParams.gravity = Number(el.sliderGravity.value);
      if (el.valGravity) el.valGravity.textContent = state.forceParams.gravity.toFixed(1);
      reheat(0.75);
    });
    el.physicsToggleBtn?.addEventListener('click', () => {
      state.physicsPaused = !state.physicsPaused;
      el.physicsToggleBtn.textContent = state.physicsPaused ? '▶ 물리 재개' : '⏸ 물리 정지';
      if (!state.physicsPaused) reheat(0.55);
    });
    el.physicsResetBtn?.addEventListener('click', () => {
      state.forceParams = { ...DEFAULT_FORCES };
      if (el.sliderRepel) el.sliderRepel.value = String(DEFAULT_FORCES.repel);
      if (el.sliderLinkDist) el.sliderLinkDist.value = String(DEFAULT_FORCES.linkDist);
      if (el.sliderGravity) el.sliderGravity.value = String(DEFAULT_FORCES.gravity);
      if (el.valRepel) el.valRepel.textContent = String(DEFAULT_FORCES.repel);
      if (el.valLinkDist) el.valLinkDist.textContent = `${DEFAULT_FORCES.linkDist}px`;
      if (el.valGravity) el.valGravity.textContent = DEFAULT_FORCES.gravity.toFixed(1);
      state.physicsPaused = false;
      if (el.physicsToggleBtn) el.physicsToggleBtn.textContent = '⏸ 물리 정지';
      seedPositions();
      prewarmPhysics(65);
      fitCamera();
    });

    // Canvas HUD
    el.hudZoomInBtn?.addEventListener('click', () => {
      state.userMovedCamera = true;
      state.camZoom = Math.min(4.0, state.camZoom * 1.25);
      updateHud();
      state.canvasDirty = true;
    });
    el.hudZoomOutBtn?.addEventListener('click', () => {
      state.userMovedCamera = true;
      state.camZoom = Math.max(0.25, state.camZoom * 0.8);
      updateHud();
      state.canvasDirty = true;
    });
    el.hudFitBtn?.addEventListener('click', fitCamera);
    el.hudRecenterBtn?.addEventListener('click', () => {
      state.userMovedCamera = true;
      const target = state.selectedId ? state.nodeMap.get(state.selectedId) : null;
      centerOnNode(target, target ? Math.max(state.camZoom, 1.2) : null);
    });

    // Canvas Pointer & Wheel Events
    if (el.canvas) {
      let isPanning = false;
      let panStartX = 0;
      let panStartY = 0;
      let camStartX = 0;
      let camStartY = 0;
      let downX = 0;
      let downY = 0;
      let clickedNodeId = null;

      el.canvas.addEventListener('pointerdown', (e) => {
        el.canvas.setPointerCapture(e.pointerId);
        downX = e.clientX;
        downY = e.clientY;
        const { node } = hitTestNode(e.clientX, e.clientY);
        if (node) {
          draggingNode = node;
          clickedNodeId = node.id;
          reheat(0.6);
          el.canvas.style.cursor = 'grabbing';
        } else {
          clickedNodeId = null;
          isPanning = true;
          panStartX = e.clientX;
          panStartY = e.clientY;
          camStartX = state.camX;
          camStartY = state.camY;
          el.canvas.classList.add('is-panning');
        }
      });

      el.canvas.addEventListener('pointermove', (e) => {
        if (draggingNode) {
          const rect = el.stage.getBoundingClientRect();
          const w = screenToWorld(e.clientX - rect.left, e.clientY - rect.top);
          draggingNode.x = w.x;
          draggingNode.y = w.y;
          reheat(0.55);
          state.canvasDirty = true;
          return;
        }
        if (isPanning) {
          state.userMovedCamera = true;
          state.camX = camStartX - (e.clientX - panStartX) / state.camZoom;
          state.camY = camStartY - (e.clientY - panStartY) / state.camZoom;
          state.canvasDirty = true;
          return;
        }
        const { node } = hitTestNode(e.clientX, e.clientY);
        const nextHover = node ? node.id : null;
        if (nextHover !== state.hoveredId) {
          state.hoveredId = nextHover;
          el.canvas.style.cursor = state.hoveredId ? 'pointer' : 'grab';
          state.canvasDirty = true;
        }
      });

      const endPointer = (e) => {
        if (el.canvas.hasPointerCapture(e.pointerId)) {
          try { el.canvas.releasePointerCapture(e.pointerId); } catch (_) { }
        }
        const dist = Math.hypot(e.clientX - downX, e.clientY - downY);
        if (draggingNode && clickedNodeId && dist < 6) {
          selectAndOpenNode(clickedNodeId, { centerCamera: false });
        }
        draggingNode = null;
        isPanning = false;
        clickedNodeId = null;
        el.canvas.classList.remove('is-panning');
        el.canvas.style.cursor = state.hoveredId ? 'pointer' : 'grab';
      };

      el.canvas.addEventListener('pointerup', endPointer);
      el.canvas.addEventListener('pointercancel', endPointer);
      el.canvas.addEventListener('pointerleave', () => {
        if (!draggingNode && state.hoveredId) {
          state.hoveredId = null;
          state.canvasDirty = true;
        }
      });

      el.canvas.addEventListener('dblclick', (e) => {
        const { node } = hitTestNode(e.clientX, e.clientY);
        if (node) {
          state.userMovedCamera = true;
          selectAndOpenNode(node.id, { centerCamera: true });
          centerOnNode(node, Math.max(state.camZoom, 1.35));
        }
      });

      el.canvas.addEventListener('wheel', (e) => {
        e.preventDefault();
        state.userMovedCamera = true;
        const rect = el.stage.getBoundingClientRect();
        const sx = e.clientX - rect.left;
        const sy = e.clientY - rect.top;
        const before = screenToWorld(sx, sy);
        const factor = e.deltaY < 0 ? 1.12 : 0.89;
        state.camZoom = Math.max(0.25, Math.min(4.0, state.camZoom * factor));
        const after = screenToWorld(sx, sy);
        state.camX += before.x - after.x;
        state.camY += before.y - after.y;
        updateHud();
        state.canvasDirty = true;
      }, { passive: false });
    }

    // Reader & Editor Actions
    el.editBtn?.addEventListener('click', () => {
      if (state.editMode) {
        if (state.editDirty && !window.confirm('저장하지 않은 편집 내용이 있습니다. 편집을 닫을까요?')) return;
        setEditMode(false);
      } else {
        setEditMode(true, 'split');
      }
    });

    el.forkBtn?.addEventListener('click', forkCurrentDocument);
    el.downloadMdBtn?.addEventListener('click', downloadCurrentMarkdown);
    el.deleteNoteBtn?.addEventListener('click', deleteCurrentDocument);

    document.querySelectorAll('[data-edit-tab]').forEach((btn) => {
      btn.addEventListener('click', () => {
        state.editTab = btn.dataset.editTab || 'view';
        applyEditTabUI();
      });
    });

    el.editorToolbar?.querySelectorAll('[data-kb-md-cmd]').forEach((btn) => {
      btn.addEventListener('click', () => {
        applyMarkdownFormat(btn.dataset.kbMdCmd || '');
      });
    });

    el.markdownEditor?.addEventListener('input', onEditorInputChanged);
    el.markdownEditor?.addEventListener('click', () => {
      updateEditorStatusBar();
      updateWikiSuggest();
    });
    el.markdownEditor?.addEventListener('keyup', (e) => {
      if (['ArrowUp', 'ArrowDown', 'Enter', 'Escape'].includes(e.key)) return;
      updateEditorStatusBar();
      updateWikiSuggest();
    });
    el.markdownEditor?.addEventListener('scroll', () => {
      if (state.editTab !== 'split' || !el.viewerScroll || !el.markdownEditor) return;
      const ta = el.markdownEditor;
      const maxTa = ta.scrollHeight - ta.clientHeight;
      const maxPrev = el.viewerScroll.scrollHeight - el.viewerScroll.clientHeight;
      if (maxTa > 0 && maxPrev > 0) {
        el.viewerScroll.scrollTop = (ta.scrollTop / maxTa) * maxPrev;
      }
    });

    el.markdownEditor?.addEventListener('keydown', (e) => {
      const suggestOpen = Boolean(el.wikiSuggestPopover?.classList.contains('is-open') && state.wikiSuggestItems.length);
      if (suggestOpen) {
        if (e.key === 'ArrowDown') {
          e.preventDefault();
          state.wikiSuggestIdx = (state.wikiSuggestIdx + 1) % state.wikiSuggestItems.length;
          renderWikiSuggestList();
          return;
        }
        if (e.key === 'ArrowUp') {
          e.preventDefault();
          state.wikiSuggestIdx = (state.wikiSuggestIdx - 1 + state.wikiSuggestItems.length) % state.wikiSuggestItems.length;
          renderWikiSuggestList();
          return;
        }
        if (e.key === 'Enter' || e.key === 'Tab') {
          e.preventDefault();
          const chosen = state.wikiSuggestItems[state.wikiSuggestIdx];
          if (chosen) insertWikiSuggestion(chosen);
          return;
        }
        if (e.key === 'Escape') {
          e.preventDefault();
          closeWikiSuggest();
          return;
        }
      }

      if (e.key === 'Tab') {
        e.preventDefault();
        const ta = el.markdownEditor;
        const start = ta.selectionStart || 0;
        const end = ta.selectionEnd || 0;
        const val = ta.value;
        ta.value = `${val.slice(0, start)}  ${val.slice(end)}`;
        ta.setSelectionRange(start + 2, start + 2);
        onEditorInputChanged();
        return;
      }

      if ((e.ctrlKey || e.metaKey)) {
        const k = e.key.toLowerCase();
        if (k === 's') {
          e.preventDefault();
          saveCurrentDocument({ closeAfter: false });
        } else if (k === 'b') {
          e.preventDefault();
          applyMarkdownFormat('bold');
        } else if (k === 'i') {
          e.preventDefault();
          applyMarkdownFormat('italic');
        } else if (k === 'k') {
          e.preventDefault();
          e.stopPropagation();
          applyMarkdownFormat('wikilink');
        }
      }
    });

    el.saveBtn?.addEventListener('click', () => saveCurrentDocument({ closeAfter: false }));
    el.saveCloseBtn?.addEventListener('click', () => saveCurrentDocument({ closeAfter: true }));
    el.cancelEditBtn?.addEventListener('click', () => {
      if (state.editDirty && !window.confirm('저장하지 않은 변경사항을 취소할까요?')) return;
      setEditMode(false);
    });

    // Quick Tag Adder
    el.quickTagBtn?.addEventListener('click', () => {
      if (!state.currentDoc || !state.currentDoc.editable) return;
      const open = el.tagAdderBar?.classList.toggle('is-open');
      if (open) setTimeout(() => el.newTagInput?.focus(), 30);
    });
    el.tagAdderCloseBtn?.addEventListener('click', () => el.tagAdderBar?.classList.remove('is-open'));
    el.addTagSubmitBtn?.addEventListener('click', () => addTagToCurrentDoc(el.newTagInput?.value));
    el.newTagInput?.addEventListener('keydown', (e) => {
      if (e.key === 'Enter') {
        e.preventDefault();
        addTagToCurrentDoc(el.newTagInput.value);
      }
    });

    // Copy Link
    el.copyLinkBtn?.addEventListener('click', async () => {
      if (!state.currentDoc) return;
      const doc = state.currentDoc;
      const shareText = `[[${basenameNoExt(doc.path)}]] (${doc.path})`;
      try {
        await navigator.clipboard.writeText(shareText);
        showToast(`링크 복사됨: ${shareText}`);
      } catch (_) {
        showToast('클립보드 복사를 지원하지 않는 환경입니다');
      }
    });

    // Dispatch Modal
    el.dispatchBtn?.addEventListener('click', openDispatchModal);
    el.closeDispatchModalBtn?.addEventListener('click', closeDispatchModal);
    el.dispatchModal?.addEventListener('click', (e) => {
      if (e.target === el.dispatchModal) closeDispatchModal();
    });
    el.dispatchCopyBtn?.addEventListener('click', async () => {
      saveHandoffPayload();
      const txt = el.dispatchPrompt?.value || '';
      try {
        await navigator.clipboard.writeText(txt);
        showToast('지시 프롬프트를 복사했습니다');
      } catch (_) {
        showToast('클립보드 복사 실패');
      }
    });
    el.dispatchSecretaryBtn?.addEventListener('click', () => {
      saveHandoffPayload();
      const txt = el.dispatchPrompt?.value || '';
      closeDispatchModal();
      const inp = window.VincoSecretary?.openAndGetInput?.();
      if (inp) {
        inp.value = txt;
        inp.focus();
        showToast('전담 비서 입력창에 문서 컨텍스트를 전달했습니다');
      }
    });
    el.dispatchGoBtn?.addEventListener('click', () => {
      const handoff = saveHandoffPayload();
      if (!handoff) return;
      showToast('현황판 팀 지시로 이동합니다');
      const teamParam = handoff.teamId && handoff.teamId !== 'auto'
        ? `&team=${encodeURIComponent(handoff.teamId)}`
        : '';
      window.location.href = `/index.html?kb_note=${encodeURIComponent(handoff.id)}${teamParam}#dashboardTeamsSection`;
    });

    // New Note Modal
    const syncStarterTemplate = () => {
      if (contentManuallyEdited || !el.newNoteContent) return;
      const title = (el.newNoteTitle?.value || '').trim();
      const tags = (el.newNoteTags?.value || '')
        .split(',')
        .map((t) => t.trim().replace(/^#+/, ''))
        .filter(Boolean);
      el.newNoteContent.value = buildStarterTemplate(title, tags);
    };
    const updateNewNotePathPreview = () => {
      const folder = normPath(el.newNoteFolder?.value || 'notes').replace(/\/+$/, '') || 'notes';
      const slug = slugify(el.newNoteSlug?.value || el.newNoteTitle?.value || '');
      if (el.newNotePathPreview) el.newNotePathPreview.textContent = `knowledge/${folder}/${slug}.md`;
    };
    el.newNoteTitle?.addEventListener('input', () => {
      const title = el.newNoteTitle.value || '';
      if (!slugManuallyEdited && el.newNoteSlug) {
        el.newNoteSlug.value = slugify(title);
      }
      updateNewNotePathPreview();
      syncStarterTemplate();
    });
    el.newNoteFolder?.addEventListener('change', updateNewNotePathPreview);
    el.newNoteTags?.addEventListener('input', syncStarterTemplate);
    el.newNoteContent?.addEventListener('input', () => {
      contentManuallyEdited = true;
    });
    el.newNoteSlug?.addEventListener('input', () => {
      slugManuallyEdited = Boolean(el.newNoteSlug.value.trim());
      updateNewNotePathPreview();
    });
    el.newNoteForm?.addEventListener('submit', (e) => {
      e.preventDefault();
      const title = (el.newNoteTitle?.value || '').trim();
      const folder = normPath(el.newNoteFolder?.value || 'notes').replace(/\/+$/, '') || 'notes';
      const slug = slugify(el.newNoteSlug?.value || title);
      const tags = (el.newNoteTags?.value || '')
        .split(',')
        .map((t) => t.trim().replace(/^#+/, ''))
        .filter(Boolean);
      const content = el.newNoteContent?.value || buildStarterTemplate(title, tags);
      if (!title) {
        if (el.newNoteError) {
          el.newNoteError.textContent = '문서 제목을 입력해 주세요.';
          el.newNoteError.style.display = 'block';
        }
        return;
      }
      createNewNote(title, slug, tags, content, folder);
    });
    el.closeNewNoteModalBtn?.addEventListener('click', closeNewNoteModal);
    el.cancelNewNoteBtn?.addEventListener('click', closeNewNoteModal);
    el.newNoteModal?.addEventListener('click', (e) => {
      if (e.target === el.newNoteModal) closeNewNoteModal();
    });

    // Global shortcuts (Escape closes modals; Ctrl+E toggles editor; / or Ctrl+K focuses search)
    document.addEventListener('keydown', (e) => {
      if (e.key === 'Escape') {
        if (el.newNoteModal?.classList.contains('open')) closeNewNoteModal();
        if (el.dispatchModal?.classList.contains('open')) closeDispatchModal();
        closeWikiSuggest();
      } else if ((e.ctrlKey || e.metaKey) && e.key.toLowerCase() === 'e') {
        if (state.currentDoc?.editable && !el.newNoteModal?.classList.contains('open') && !el.dispatchModal?.classList.contains('open')) {
          e.preventDefault();
          if (state.editMode) {
            if (!state.editDirty || window.confirm('저장하지 않은 편집 내용이 있습니다. 편집을 닫을까요?')) {
              setEditMode(false);
            }
          } else {
            setEditMode(true, 'split');
          }
        }
      } else if ((e.key === 'k' && (e.ctrlKey || e.metaKey) && document.activeElement !== el.markdownEditor) || (e.key === '/' && !/INPUT|TEXTAREA|SELECT/.test(document.activeElement?.tagName || ''))) {
        if (el.searchInput) {
          e.preventDefault();
          if (el.workspace?.classList.contains('is-rail-collapsed')) {
            el.toggleRailBtn?.click();
          }
          el.searchInput.focus();
          el.searchInput.select?.();
        }
      }
    });

    // Responsive ResizeObserver for Retina Canvas
    if (el.stage && typeof ResizeObserver !== 'undefined') {
      const ro = new ResizeObserver(() => {
        resizeCanvas();
      });
      ro.observe(el.stage);
    } else {
      window.addEventListener('resize', resizeCanvas);
    }
  }

  /* ==========================================================================
     10. Animation Loop & Init
     ========================================================================== */
  function startRenderLoop() {
    function tick() {
      const stepped = stepPhysics(false);
      if (stepped || state.canvasDirty) {
        drawGraph();
        state.canvasDirty = false;
      }
      requestAnimationFrame(tick);
    }
    requestAnimationFrame(tick);
  }

  resizeCanvas();
  wireEvents();
  if (reduceMotion) {
    state.physicsPaused = true;
    if (el.physicsToggleBtn) el.physicsToggleBtn.textContent = '▶ 물리 재개';
  }
  startRenderLoop();
  loadTeamsForDispatch();
  loadGraph();
})();

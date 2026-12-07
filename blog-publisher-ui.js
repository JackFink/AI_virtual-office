/* Blog Publishing Control Panel (Google Blogger API v3 & Naver SmartEditor ONE CDP) */
(() => {
  'use strict';

  function $(id) {
    return document.getElementById(id);
  }

  function escapeHtml(str) {
    return String(str == null ? '' : str)
      .replace(/&/g, '&amp;')
      .replace(/</g, '&lt;')
      .replace(/>/g, '&gt;')
      .replace(/"/g, '&quot;')
      .replace(/'/g, '&#39;');
  }

  async function apiJson(url, opts) {
    const res = await fetch(url, opts || {});
    let data = {};
    try {
      data = await res.json();
    } catch (_) {
      data = { ok: false, error: `HTTP ${res.status}` };
    }
    if (!res.ok && data.ok !== false) {
      data.ok = false;
      data.error = data.error || `HTTP ${res.status}`;
    }
    return data;
  }

  function showLog(obj, isError) {
    const box = $('blogPubResultBox');
    if (!box) return;
    box.style.display = 'block';
    box.style.border = isError ? '1px solid #ef4444' : '1px solid #334155';
    if (obj && typeof obj === 'object' && obj.needs_interactive_desktop) {
      const msg = obj.error || '사용자 데스크톱에서 start_server.bat 또는 open_naver_whale_login.bat을 직접 실행해 주세요.';
      box.textContent = `[브라우저 실행 안내]\n${msg}\n\n` + JSON.stringify(obj, null, 2);
      const summary = $('naverSummaryText');
      if (summary) {
        summary.innerHTML = `<strong style="color:var(--red)">[사용자 직접 실행 필요]</strong> ${escapeHtml(msg)}`;
      }
      window.alert(msg);
      return;
    }
    box.textContent = typeof obj === 'string' ? obj : JSON.stringify(obj, null, 2);
  }

  function getSelectedMdPath() {
    const inp = $('blogMdPathInput');
    return (inp && inp.value ? inp.value.trim() : '');
  }

  function getTagsList() {
    const raw = ($('blogTagsInput') && $('blogTagsInput').value) || '';
    return raw.split(',').map(s => s.trim()).filter(Boolean);
  }

  function getOptimizeImages() {
    const chk = $('blogOptImagesChk');
    return chk ? Boolean(chk.checked) : true;
  }

  function setSectionBusy(busy) {
    const sec = $('blogPublishingSection');
    if (!sec) return;
    sec.querySelectorAll('button').forEach(btn => {
      btn.disabled = Boolean(busy);
    });
  }

  function setBadge(el, text, okState) {
    if (!el) return;
    el.textContent = text;
    el.className = 'settings-status-badge';
    if (okState === 'ok') {
      el.style.background = '#dcfce7';
      el.style.color = '#166534';
      el.style.borderColor = '#bbf7d0';
    } else if (okState === 'warn') {
      el.style.background = '#fef3c7';
      el.style.color = '#92400e';
      el.style.borderColor = '#fde68a';
    } else {
      el.style.background = '';
      el.style.color = '';
      el.style.borderColor = '';
    }
  }

  let _mdFiles = [];
  let _bloggerStatus = null;
  let _naverStatus = null;

  function renderOverallBadge() {
    const bOk = Boolean(_bloggerStatus && _bloggerStatus.connected);
    const nOk = Boolean(_naverStatus && _naverStatus.configured && _naverStatus.browser_running);
    const el = $('blogPubOverallBadge');
    if (bOk && nOk) {
      setBadge(el, 'Blogger · 네이버 모두 연결됨', 'ok');
    } else if (bOk || (_naverStatus && _naverStatus.configured)) {
      setBadge(el, `Blogger ${bOk ? '연결' : '미연결'} · 네이버 ${nOk ? '활성' : '대기'}`, 'warn');
    } else {
      setBadge(el, '연결 대기', 'idle');
    }
  }

  async function refreshMarkdownFiles() {
    const sel = $('blogMdSelect');
    const inp = $('blogMdPathInput');
    const data = await apiJson('/ops/blog/markdown-files');
    if (!data.ok) {
      if (sel) sel.innerHTML = '<option value="">목록 조회 실패</option>';
      return;
    }
    _mdFiles = Array.isArray(data.items) ? data.items : [];
    if (sel) {
      if (_mdFiles.length === 0) {
        sel.innerHTML = '<option value="">deliverables/ 내 블로그 원고 없음</option>';
      } else {
        sel.innerHTML = _mdFiles.map((it, idx) => {
          const stTag = it.blogger_post_id ? ` [${it.blogger_status || 'POST'}]` : '';
          return `<option value="${escapeHtml(it.rel_path)}"${idx === 0 ? ' selected' : ''}>${escapeHtml(it.title)}${escapeHtml(stTag)} (${escapeHtml(it.rel_path)})</option>`;
        }).join('');
        if (inp && !inp.value.trim()) {
          inp.value = _mdFiles[0].rel_path;
        }
      }
    }
  }

  async function refreshBloggerStatusAndPosts() {
    const st = await apiJson('/ops/blogger/status');
    _bloggerStatus = st;
    const badge = $('bloggerStatusBadge');
    const summary = $('bloggerSummaryText');
    const blogSel = $('bloggerBlogSelect');
    const postsBox = $('bloggerPostsList');

    if (!st.ok) {
      setBadge(badge, '오류', 'warn');
      if (summary) summary.textContent = st.error || '상태 조회 실패';
      renderOverallBadge();
      return;
    }

    if (!st.connected) {
      setBadge(badge, st.has_client ? '로그인 필요' : '클라이언트 미등록', st.has_client ? 'warn' : 'idle');
      if (summary) {
        summary.textContent = st.has_client
          ? `OAuth 클라이언트 등록됨 (${st.client_id_preview}). [Google OAuth 로그인]을 진행하세요.`
          : 'Google Cloud Console에서 발급받은 OAuth client_secret.json을 먼저 등록하세요.';
      }
      if (blogSel) blogSel.innerHTML = '<option value="">OAuth 로그인 후 조회됨</option>';
      if (postsBox) postsBox.textContent = 'Google OAuth 로그인 후 최근 글 목록이 표시됩니다.';
      renderOverallBadge();
      return;
    }

    setBadge(badge, `연결됨 (${st.email || 'Google'})`, 'ok');
    if (summary) {
      summary.innerHTML = `계정: <strong>${escapeHtml(st.email || '-')}</strong> · 기본 블로그 ID: <code>${escapeHtml(st.default_blog_id || '미지정')}</code> · Drive 이미지 권한: ${st.has_drive_scope ? '허용' : '없음'}`;
    }

    const blogsRes = await apiJson('/ops/blogger/blogs');
    if (blogsRes.ok && Array.isArray(blogsRes.items) && blogSel) {
      if (blogsRes.items.length === 0) {
        blogSel.innerHTML = '<option value="">계정에 블로그가 없습니다</option>';
      } else {
        blogSel.innerHTML = blogsRes.items.map(b => {
          const isDef = String(b.id) === String(st.default_blog_id || '');
          return `<option value="${escapeHtml(b.id)}"${isDef ? ' selected' : ''}>${escapeHtml(b.name)} (${escapeHtml(b.id)})</option>`;
        }).join('');
      }
    }

    if (postsBox && (st.default_blog_id || (blogsRes.items && blogsRes.items.length > 0))) {
      const targetBid = st.default_blog_id || blogsRes.items[0].id;
      const postsRes = await apiJson(`/ops/blogger/posts?blog_id=${encodeURIComponent(targetBid)}&status=all&max_results=6`);
      if (!postsRes.ok) {
        postsBox.textContent = postsRes.error || '글 목록을 불러오지 못했습니다.';
      } else {
        const items = Array.isArray(postsRes.items) ? postsRes.items : [];
        if (items.length === 0) {
          postsBox.textContent = '등록된 게시물이 없습니다.';
        } else {
          postsBox.innerHTML = items.map(p => {
            const pStatus = String(p.status || 'LIVE').toUpperCase();
            const isDraft = pStatus === 'DRAFT';
            const linkHtml = p.url
              ? `<a href="${escapeHtml(p.url)}" target="_blank" rel="noopener noreferrer" style="color:var(--accent);text-decoration:underline;font-weight:600">${escapeHtml(p.title || '(제목 없음)')}</a>`
              : `<strong>${escapeHtml(p.title || '(제목 없음)')}</strong>`;
            const actBtn = isDraft
              ? `<button type="button" class="btn small primary" data-blogger-act="publish" data-post-id="${escapeHtml(p.id)}" data-blog-id="${escapeHtml(targetBid)}" style="height:26px;padding:0 8px;font-size:11px">발행</button>`
              : `<button type="button" class="btn small" data-blogger-act="revert" data-post-id="${escapeHtml(p.id)}" data-blog-id="${escapeHtml(targetBid)}" style="height:26px;padding:0 8px;font-size:11px">초안 복귀</button>`;
            const delBtn = `<button type="button" class="btn small" data-blogger-act="delete" data-post-id="${escapeHtml(p.id)}" data-blog-id="${escapeHtml(targetBid)}" style="height:26px;padding:0 8px;font-size:11px;color:var(--red)">삭제</button>`;
            return `<div style="display:flex;justify-content:space-between;align-items:center;gap:8px;padding:6px 8px;border:1px solid var(--line);border-radius:8px;background:var(--surface-subtle)">
              <div style="min-width:0;flex:1;overflow:hidden;text-overflow:ellipsis;white-space:nowrap">
                <span style="display:inline-block;padding:1px 6px;border-radius:4px;font-size:10.5px;font-weight:700;margin-right:6px;background:${isDraft ? '#fef3c7' : '#dcfce7'};color:${isDraft ? '#92400e' : '#166534'}">${escapeHtml(pStatus)}</span>
                ${linkHtml}
              </div>
              <div style="display:flex;gap:4px;flex-shrink:0">${actBtn}${delBtn}</div>
            </div>`;
          }).join('');
        }
      }
    }
    renderOverallBadge();
  }

  function browserLabel(btype) {
    const key = String(btype || 'whale').toLowerCase();
    if (key === 'whale') return '웨일(Whale)';
    if (key === 'edge') return 'Edge';
    return 'Chrome';
  }

  async function refreshNaverStatus() {
    const st = await apiJson('/ops/naver/status');
    _naverStatus = st;
    const badge = $('naverStatusBadge');
    const summary = $('naverSummaryText');
    const bidInp = $('naverBlogIdInput');
    const brSel = $('naverBrowserSelect');
    const portInp = $('naverCdpPortInput');
    const tagsInp = $('blogTagsInput');
    const btnLaunch = $('btnNaverLaunchLogin');

    if (!st.ok) {
      setBadge(badge, '오류', 'warn');
      renderOverallBadge();
      return;
    }

    const btype = String(st.browser_type || 'whale').toLowerCase();
    const bLabel = browserLabel(btype);
    if (bidInp && !bidInp.value.trim() && st.blog_id) bidInp.value = st.blog_id;
    if (brSel) brSel.value = btype;
    if (portInp && st.cdp_port) portInp.value = String(st.cdp_port);
    if (tagsInp && !tagsInp.value.trim() && Array.isArray(st.default_tags) && st.default_tags.length > 0) {
      tagsInp.value = st.default_tags.join(',');
    }
    if (btnLaunch) {
      btnLaunch.textContent = `전용 ${btype === 'whale' ? '웨일' : bLabel} 로그인 열기`;
    }

    if (st.browser_running) {
      setBadge(badge, `${bLabel} CDP 활성 (:${st.cdp_port})`, 'ok');
    } else if (st.configured) {
      setBadge(badge, `설정됨 · ${bLabel} 대기`, 'warn');
    } else {
      setBadge(badge, 'ID 미설정', 'idle');
    }

    if (summary) {
      const exeState = st.browser_exe ? `<code>${escapeHtml(st.browser_exe)}</code>` : '<span style="color:var(--red)">미탐지</span>';
      summary.innerHTML = `대상 블로그: <code>${escapeHtml(st.blog_id || '미지정')}</code> · 브라우저: <strong>${escapeHtml(bLabel)}</strong> · CDP 포트: <code>${escapeHtml(st.cdp_port)}</code> · 상태: <strong>${st.browser_running ? '실행 중' : '미실행'}</strong><br><span style="font-size:11px;color:var(--muted)">실행 파일: ${exeState}<br>${escapeHtml(st.official_api_notice || '')}</span>`;
    }
    renderOverallBadge();
  }

  async function refreshAll() {
    await Promise.all([
      refreshMarkdownFiles(),
      refreshBloggerStatusAndPosts(),
      refreshNaverStatus(),
    ]);
  }

  function bindEvents() {
    const sec = $('blogPublishingSection');
    if (!sec) return;

    const mdSel = $('blogMdSelect');
    if (mdSel) {
      mdSel.addEventListener('change', () => {
        if ($('blogMdPathInput') && mdSel.value) {
          $('blogMdPathInput').value = mdSel.value;
        }
      });
    }

    const btnRefresh = $('btnBlogRefreshAll');
    if (btnRefresh) {
      btnRefresh.addEventListener('click', () => refreshAll());
    }

    // Blogger Client JSON upload
    const btnUpClient = $('btnBloggerUploadClient');
    const fileInp = $('bloggerClientFileInput');
    if (btnUpClient && fileInp) {
      btnUpClient.addEventListener('click', () => fileInp.click());
      fileInp.addEventListener('change', async () => {
        const f = fileInp.files && fileInp.files[0];
        if (!f) return;
        setSectionBusy(true);
        try {
          const text = await f.text();
          const res = await apiJson('/ops/blogger/connect', {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify({ action: 'save_client', client_secret_json: text }),
          });
          showLog(res, !res.ok);
          await refreshBloggerStatusAndPosts();
        } finally {
          fileInp.value = '';
          setSectionBusy(false);
        }
      });
    }

    const btnOAuth = $('btnBloggerOAuthStart');
    if (btnOAuth) {
      btnOAuth.addEventListener('click', () => {
        window.open('/ops/blogger/oauth/start', 'nexus_blogger_oauth', 'width=560,height=700');
      });
    }

    const btnDisc = $('btnBloggerDisconnect');
    if (btnDisc) {
      btnDisc.addEventListener('click', async () => {
        if (!window.confirm('저장된 Google Blogger OAuth 토큰을 해제할까요?')) return;
        setSectionBusy(true);
        try {
          const res = await apiJson('/ops/blogger/connect', {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify({ action: 'disconnect' }),
          });
          showLog(res, !res.ok);
          await refreshBloggerStatusAndPosts();
        } finally {
          setSectionBusy(false);
        }
      });
    }

    const btnSetBlog = $('btnBloggerSetBlog');
    if (btnSetBlog) {
      btnSetBlog.addEventListener('click', async () => {
        const bid = ($('bloggerBlogSelect') && $('bloggerBlogSelect').value) || '';
        if (!bid) return showLog('먼저 블로그를 선택하세요.', true);
        setSectionBusy(true);
        try {
          const res = await apiJson('/ops/blogger/connect', {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify({ action: 'set_blog', blog_id: bid }),
          });
          showLog(res, !res.ok);
          await refreshBloggerStatusAndPosts();
        } finally {
          setSectionBusy(false);
        }
      });
    }

    async function handleBloggerMarkdown(mode, isDraft) {
      const mdPath = getSelectedMdPath();
      if (!mdPath) return showLog('대상 마크다운 파일 경로를 선택 또는 입력하세요.', true);
      if (!isDraft && mode === 'create') {
        if (!window.confirm('Blogger에 즉시 공개 발행할까요?')) return;
      }
      setSectionBusy(true);
      try {
        const res = await apiJson('/ops/blogger/posts', {
          method: 'POST',
          headers: { 'Content-Type': 'application/json' },
          body: JSON.stringify({
            action: 'publish_markdown',
            mode,
            md_path: mdPath,
            blog_id: ($('bloggerBlogSelect') && $('bloggerBlogSelect').value) || undefined,
            labels: getTagsList(),
            is_draft: Boolean(isDraft),
            upload_images: true,
            optimize_images: getOptimizeImages(),
          }),
        });
        showLog(res, !res.ok);
        await refreshAll();
      } finally {
        setSectionBusy(false);
      }
    }

    if ($('btnBloggerCreateDraft')) $('btnBloggerCreateDraft').addEventListener('click', () => handleBloggerMarkdown('create', true));
    if ($('btnBloggerCreateLive')) $('btnBloggerCreateLive').addEventListener('click', () => handleBloggerMarkdown('create', false));
    if ($('btnBloggerUpdatePost')) $('btnBloggerUpdatePost').addEventListener('click', () => handleBloggerMarkdown('update', true));

    const postsBox = $('bloggerPostsList');
    if (postsBox) {
      postsBox.addEventListener('click', async ev => {
        const btn = ev.target && ev.target.closest ? ev.target.closest('button[data-blogger-act]') : null;
        if (!btn) return;
        const act = btn.getAttribute('data-blogger-act');
        const pid = btn.getAttribute('data-post-id');
        const bid = btn.getAttribute('data-blog-id');
        if (act === 'publish' && !window.confirm(`글(${pid})을 즉시 공개 발행할까요?`)) return;
        if (act === 'delete' && !window.confirm(`글(${pid})을 휴지통으로 삭제할까요?`)) return;
        setSectionBusy(true);
        try {
          const res = await apiJson('/ops/blogger/posts', {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify({ action: act, post_id: pid, blog_id: bid }),
          });
          showLog(res, !res.ok);
          await refreshBloggerStatusAndPosts();
        } finally {
          setSectionBusy(false);
        }
      });
    }

    // Naver controls
    if ($('naverBrowserSelect')) {
      $('naverBrowserSelect').addEventListener('change', () => {
        const btype = $('naverBrowserSelect').value || 'whale';
        if ($('btnNaverLaunchLogin')) {
          $('btnNaverLaunchLogin').textContent = `전용 ${btype === 'whale' ? '웨일' : browserLabel(btype)} 로그인 열기`;
        }
      });
    }

    if ($('btnNaverSaveCfg')) {
      $('btnNaverSaveCfg').addEventListener('click', async () => {
        const bid = ($('naverBlogIdInput') && $('naverBlogIdInput').value.trim()) || '';
        const br = ($('naverBrowserSelect') && $('naverBrowserSelect').value) || 'whale';
        const port = Number(($('naverCdpPortInput') && $('naverCdpPortInput').value) || 19288);
        setSectionBusy(true);
        try {
          const res = await apiJson('/ops/naver/connect', {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify({
              action: 'configure',
              blog_id: bid,
              browser_type: br,
              cdp_port: port,
              default_tags: getTagsList(),
            }),
          });
          showLog(res, !res.ok);
          await refreshNaverStatus();
        } finally {
          setSectionBusy(false);
        }
      });
    }

    if ($('btnNaverLaunchLogin')) {
      $('btnNaverLaunchLogin').addEventListener('click', async () => {
        const bid = ($('naverBlogIdInput') && $('naverBlogIdInput').value.trim()) || '';
        const br = ($('naverBrowserSelect') && $('naverBrowserSelect').value) || 'whale';
        const port = Number(($('naverCdpPortInput') && $('naverCdpPortInput').value) || 19288);
        setSectionBusy(true);
        try {
          const res = await apiJson('/ops/naver/connect', {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify({ action: 'launch_login', blog_id: bid || undefined, browser_type: br, cdp_port: port, open_login: true }),
          });
          showLog(res, !res.ok);
          await refreshNaverStatus();
        } finally {
          setSectionBusy(false);
        }
      });
    }

    if ($('btnNaverStopBrowser')) {
      $('btnNaverStopBrowser').addEventListener('click', async () => {
        setSectionBusy(true);
        try {
          const res = await apiJson('/ops/naver/connect', {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify({ action: 'stop' }),
          });
          showLog(res, !res.ok);
          await refreshNaverStatus();
        } finally {
          setSectionBusy(false);
        }
      });
    }

    async function handleNaverAction(action) {
      const mdPath = getSelectedMdPath();
      if (!mdPath) return showLog('대상 마크다운 파일 경로를 선택 또는 입력하세요.', true);
      const isPrivate = Boolean($('naverPrivateChk') && $('naverPrivateChk').checked);
      if (action === 'publish') {
        const modeTxt = isPrivate ? '비공개 자동 발행' : '공개 자동 발행';
        if (!window.confirm(`네이버 스마트에디터 ONE에 입력 후 ${modeTxt}까지 실행할까요?`)) return;
      }
      setSectionBusy(true);
      try {
        const res = await apiJson('/ops/naver/posts', {
          method: 'POST',
          headers: { 'Content-Type': 'application/json' },
          body: JSON.stringify({
            action,
            md_path: mdPath,
            blog_id: ($('naverBlogIdInput') && $('naverBlogIdInput').value.trim()) || undefined,
            cdp_port: Number(($('naverCdpPortInput') && $('naverCdpPortInput').value) || 19288),
            tags: getTagsList(),
            is_private: isPrivate,
            optimize_images: getOptimizeImages(),
          }),
        });
        showLog(res, !res.ok);
        await refreshNaverStatus();
      } finally {
        setSectionBusy(false);
      }
    }

    if ($('btnNaverPostDraft')) $('btnNaverPostDraft').addEventListener('click', () => handleNaverAction('draft'));
    if ($('btnNaverPostPublish')) $('btnNaverPostPublish').addEventListener('click', () => handleNaverAction('publish'));
    if ($('btnNaverPrepareHtml')) $('btnNaverPrepareHtml').addEventListener('click', () => handleNaverAction('prepare'));

    window.addEventListener('message', ev => {
      if (ev && ev.data && ev.data.type === 'NEXUS_BLOGGER_CONNECTED') {
        refreshBloggerStatusAndPosts();
        showLog(ev.data, !ev.data.ok);
      }
    });
  }

  document.addEventListener('DOMContentLoaded', () => {
    if (!$('blogPublishingSection')) return;
    bindEvents();
    refreshAll();
  });
})();

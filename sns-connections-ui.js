/* SNS Channels Connection Control Panel (Instagram · Threads · X · YouTube · Facebook · LinkedIn) */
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
    const box = $('snsConnResultBox');
    if (!box) return;
    box.style.display = 'block';
    box.style.border = isError ? '1px solid #ef4444' : '1px solid #334155';
    if (obj && typeof obj === 'object' && obj.needs_interactive_desktop) {
      const msg = obj.error || '사용자 데스크톱에서 start_server.bat을 직접 실행해 서버를 기동한 뒤 다시 눌러주세요.';
      box.textContent = `[브라우저 실행 안내]\n${msg}\n\n` + JSON.stringify(obj, null, 2);
      window.alert(msg);
      return;
    }
    box.textContent = typeof obj === 'string' ? obj : JSON.stringify(obj, null, 2);
  }

  function setBadge(el, text, state) {
    if (!el) return;
    el.textContent = text;
    el.className = 'settings-status-badge';
    if (state === 'ok') {
      el.style.background = '#dcfce7';
      el.style.color = '#166534';
      el.style.borderColor = '#bbf7d0';
    } else if (state === 'warn') {
      el.style.background = '#fef3c7';
      el.style.color = '#92400e';
      el.style.borderColor = '#fde68a';
    } else {
      el.style.background = '';
      el.style.color = '';
      el.style.borderColor = '';
    }
  }

  function setSectionBusy(busy) {
    const sec = $('snsConnectionsSection');
    if (!sec) return;
    sec.querySelectorAll('button').forEach(btn => {
      btn.disabled = Boolean(busy);
    });
  }

  function browserLabel(btype) {
    const key = String(btype || 'whale').toLowerCase();
    if (key === 'whale') return '웨일(Whale)';
    if (key === 'edge') return 'Edge';
    return 'Chrome';
  }

  let _latestStatus = null;

  function renderInstalledBar(installed) {
    const bar = $('snsInstalledBrowsersBar');
    if (!bar) return;
    const map = installed || {};
    const pills = [
      { key: 'whale', label: '네이버 웨일' },
      { key: 'chrome', label: 'Google Chrome' },
      { key: 'edge', label: 'Microsoft Edge' },
    ].map(it => {
      const found = Boolean(map[it.key]);
      const bg = found ? '#dcfce7' : '#f1f5f9';
      const fg = found ? '#166534' : '#64748b';
      return `<span style="display:inline-flex;align-items:center;gap:4px;padding:2px 8px;border-radius:999px;font-size:11px;font-weight:600;background:${bg};color:${fg}" title="${escapeHtml(map[it.key] || '미설치')}">${escapeHtml(it.label)}: ${found ? '탐지됨' : '없음'}</span>`;
    }).join(' ');
    bar.innerHTML = `<span style="font-weight:600;color:var(--ink);margin-right:8px">로컬 CDP 브라우저:</span>${pills}`;
  }

  function renderQuickNav(items) {
    const nav = $('snsQuickNavBar');
    if (!nav) return;
    nav.innerHTML = items.map(it => {
      const ok = Boolean(it.connected);
      const cfg = Boolean(it.configured);
      const bg = ok ? '#dcfce7' : (cfg ? '#fef3c7' : 'var(--panel)');
      const fg = ok ? '#166534' : (cfg ? '#92400e' : 'var(--ink)');
      const dot = ok ? '●' : (cfg ? '◐' : '○');
      return `<a href="#snsCard_${escapeHtml(it.platform)}" class="btn small" style="height:28px;padding:0 10px;font-size:11.5px;background:${bg};color:${fg};text-decoration:none">${dot} ${escapeHtml(it.name)} (${escapeHtml(it.label_ko)})</a>`;
    }).join('');
  }

  function renderCard(it) {
    const pid = escapeHtml(it.platform);
    const btype = String(it.browser_type || 'whale').toLowerCase();
    const mode = String(it.connection_mode || 'hybrid').toLowerCase();
    let badgeText = '미연결';
    let badgeBg = '#f1f5f9';
    let badgeFg = '#475569';
    if (it.api_connected && it.browser_running) {
      badgeText = 'API + 브라우저 활성';
      badgeBg = '#dcfce7';
      badgeFg = '#166534';
    } else if (it.api_connected) {
      badgeText = '공식 API 연결됨';
      badgeBg = '#dcfce7';
      badgeFg = '#166534';
    } else if (it.browser_running) {
      badgeText = `${browserLabel(btype)} 활성 (:${it.cdp_port})`;
      badgeBg = '#dcfce7';
      badgeFg = '#166534';
    } else if (it.configured) {
      badgeText = '설정됨 (검증/실행 대기)';
      badgeBg = '#fef3c7';
      badgeFg = '#92400e';
    }

    const verifiedInfo = it.verified_account && (it.verified_account.name || it.verified_account.id)
      ? `<span style="color:#166534;font-weight:600">인증 계정: ${escapeHtml(it.verified_account.name || it.verified_account.id)}</span>`
      : '';
    const errInfo = it.last_error
      ? `<div style="margin-top:4px;color:var(--red);font-size:11px">최근 오류: ${escapeHtml(it.last_error)}</div>`
      : '';
    const tokHint = it.has_access_token
      ? `저장됨 (${escapeHtml(it.access_token_preview)}) · 미변경 시 비워둠`
      : '새 Access Token 입력';
    const keyHint = it.has_api_key
      ? `저장됨 (${escapeHtml(it.api_key_preview)}) · 미변경 시 비워둠`
      : '선택 입력';

    return `<div id="snsCard_${pid}" data-sns-card="${pid}" style="border:1px solid var(--line);border-radius:10px;padding:14px;display:flex;flex-direction:column;gap:9px;background:var(--panel)">
      <div style="display:flex;justify-content:space-between;align-items:center;gap:8px;flex-wrap:wrap">
        <div>
          <strong style="font-size:13.5px;color:var(--ink)">${escapeHtml(it.name)}</strong>
          <span style="font-size:12px;color:var(--muted);margin-left:4px">(${escapeHtml(it.label_ko)})</span>
        </div>
        <span style="padding:2px 8px;border-radius:999px;font-size:11px;font-weight:700;background:${badgeBg};color:${badgeFg}">${escapeHtml(badgeText)}</span>
      </div>

      <div class="right-note" style="margin:0;padding:8px 10px;font-size:11.5px;line-height:1.45">
        ${escapeHtml(it.api_guide)}
        ${verifiedInfo ? `<div style="margin-top:4px">${verifiedInfo}</div>` : ''}
        ${errInfo}
      </div>

      <div style="display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1fr) minmax(0,84px);gap:8px;align-items:end">
        <label style="display:flex;flex-direction:column;gap:3px;min-width:0;font-size:11px;color:var(--muted)">
          <span style="font-weight:600;color:var(--ink)">연결 방식</span>
          <select id="snsMode_${pid}" class="triad-cli-select" style="width:100%;min-width:0;box-sizing:border-box;height:30px;font-size:11.5px;background:var(--surface-subtle)">
            <option value="hybrid"${mode === 'hybrid' ? ' selected' : ''}>하이브리드 (API+브라우저)</option>
            <option value="api"${mode === 'api' ? ' selected' : ''}>공식 API 전용</option>
            <option value="browser"${mode === 'browser' ? ' selected' : ''}>전용 브라우저 세션</option>
          </select>
        </label>
        <label style="display:flex;flex-direction:column;gap:3px;min-width:0;font-size:11px;color:var(--muted)">
          <span style="font-weight:600;color:var(--ink)">전용 브라우저</span>
          <select id="snsBrowser_${pid}" class="triad-cli-select" style="width:100%;min-width:0;box-sizing:border-box;height:30px;font-size:11.5px;background:var(--surface-subtle)">
            <option value="whale"${btype === 'whale' ? ' selected' : ''}>네이버 웨일</option>
            <option value="chrome"${btype === 'chrome' ? ' selected' : ''}>Chrome</option>
            <option value="edge"${btype === 'edge' ? ' selected' : ''}>Edge</option>
          </select>
        </label>
        <label style="display:flex;flex-direction:column;gap:3px;min-width:0;font-size:11px;color:var(--muted)">
          <span style="font-weight:600;color:var(--ink)">CDP 포트</span>
          <input type="number" id="snsPort_${pid}" class="triad-goal-input" style="width:100%;min-width:0;box-sizing:border-box;height:30px;font-size:11.5px;background:var(--surface-subtle)" value="${escapeHtml(it.cdp_port)}">
        </label>
      </div>

      <div style="display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1fr);gap:8px">
        <label style="display:flex;flex-direction:column;gap:3px;min-width:0;font-size:11px;color:var(--muted)">
          <span style="font-weight:600;color:var(--ink)">계정 핸들 / 표시명</span>
          <input type="text" id="snsHandle_${pid}" class="triad-goal-input" style="width:100%;min-width:0;box-sizing:border-box;height:30px;font-size:11.5px;background:var(--surface-subtle)" placeholder="@account" value="${escapeHtml(it.account_handle)}">
        </label>
        <label style="display:flex;flex-direction:column;gap:3px;min-width:0;font-size:11px;color:var(--muted)">
          <span style="font-weight:600;color:var(--ink)">${escapeHtml(it.account_id_label)}</span>
          <input type="text" id="snsAccountId_${pid}" class="triad-goal-input" style="width:100%;min-width:0;box-sizing:border-box;height:30px;font-size:11.5px;background:var(--surface-subtle)" placeholder="ID (선택)" value="${escapeHtml(it.account_id)}">
        </label>
      </div>

      <div style="display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1fr);gap:8px">
        <label style="display:flex;flex-direction:column;gap:3px;min-width:0;font-size:11px;color:var(--muted)">
          <span style="font-weight:600;color:var(--ink)">${escapeHtml(it.token_label)}</span>
          <input type="password" id="snsToken_${pid}" class="triad-goal-input" style="width:100%;min-width:0;box-sizing:border-box;height:30px;font-size:11.5px;background:var(--surface-subtle)" placeholder="${escapeHtml(tokHint)}">
        </label>
        <label style="display:flex;flex-direction:column;gap:3px;min-width:0;font-size:11px;color:var(--muted)">
          <span style="font-weight:600;color:var(--ink)">${escapeHtml(it.api_key_label)}</span>
          <input type="password" id="snsApiKey_${pid}" class="triad-goal-input" style="width:100%;min-width:0;box-sizing:border-box;height:30px;font-size:11.5px;background:var(--surface-subtle)" placeholder="${escapeHtml(keyHint)}">
        </label>
      </div>

      <div style="display:flex;gap:6px;flex-wrap:wrap;padding-top:4px;border-top:1px dashed var(--line)">
        <button type="button" class="btn small" data-sns-act="configure" data-platform="${pid}">설정 저장</button>
        <button type="button" class="btn small primary" data-sns-act="verify_api" data-platform="${pid}">API 연결 확인</button>
        <button type="button" class="btn small mint" data-sns-act="launch_browser" data-platform="${pid}">전용 브라우저 열기</button>
        <button type="button" class="btn small" data-sns-act="stop_browser" data-platform="${pid}">브라우저 종료</button>
        <button type="button" class="btn small" data-sns-act="disconnect" data-platform="${pid}" style="color:var(--red)">해제</button>
        <a href="${escapeHtml(it.dev_console_url)}" target="_blank" rel="noopener noreferrer" class="btn small" style="text-decoration:none">개발자 콘솔 ↗</a>
      </div>
    </div>`;
  }

  function renderSnsState(statusRes) {
    _latestStatus = statusRes;
    const badge = $('snsOverallBadge');
    const grid = $('snsCardsGrid');
    if (!statusRes || !statusRes.ok) {
      setBadge(badge, '조회 오류', 'warn');
      if (grid) grid.innerHTML = `<div style="grid-column:1/-1;color:var(--red);padding:12px">${escapeHtml((statusRes && statusRes.error) || 'SNS 상태를 불러오지 못했습니다.')}</div>`;
      return;
    }
    const items = Array.isArray(statusRes.items) ? statusRes.items : [];
    const total = Number(statusRes.total || items.length || 6);
    const conn = Number(statusRes.connected_count || 0);
    setBadge(badge, `${conn} / ${total} 채널 연결됨`, conn > 0 ? 'ok' : 'idle');
    renderInstalledBar(statusRes.installed_browsers);
    renderQuickNav(items);
    if (grid) {
      grid.innerHTML = items.map(renderCard).join('');
    }
  }

  async function refreshSnsStatus() {
    const res = await apiJson('/ops/sns/status');
    renderSnsState(res);
  }

  function collectCardPayload(pid, action) {
    return {
      action,
      platform: pid,
      connection_mode: ($('snsMode_' + pid) && $('snsMode_' + pid).value) || 'hybrid',
      browser_type: ($('snsBrowser_' + pid) && $('snsBrowser_' + pid).value) || 'whale',
      cdp_port: Number(($('snsPort_' + pid) && $('snsPort_' + pid).value) || 0) || undefined,
      account_handle: ($('snsHandle_' + pid) && $('snsHandle_' + pid).value.trim()) || '',
      account_id: ($('snsAccountId_' + pid) && $('snsAccountId_' + pid).value.trim()) || '',
      access_token: ($('snsToken_' + pid) && $('snsToken_' + pid).value.trim()) || '',
      api_key: ($('snsApiKey_' + pid) && $('snsApiKey_' + pid).value.trim()) || '',
    };
  }

  async function handleCardAction(pid, act) {
    if (act === 'disconnect' && !window.confirm(`${pid.toUpperCase()} 저장된 토큰 및 연결 정보를 해제할까요?`)) {
      return;
    }
    setSectionBusy(true);
    try {
      let payload;
      if (act === 'configure') {
        payload = collectCardPayload(pid, 'configure');
      } else if (act === 'verify_api') {
        const cfgPayload = collectCardPayload(pid, 'configure');
        if (cfgPayload.access_token || cfgPayload.api_key || cfgPayload.account_id || cfgPayload.account_handle) {
          await apiJson('/ops/sns/connect', {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify(cfgPayload),
          });
        }
        payload = { action: 'verify_api', platform: pid };
      } else if (act === 'launch_browser') {
        payload = {
          action: 'launch_browser',
          platform: pid,
          browser_type: ($('snsBrowser_' + pid) && $('snsBrowser_' + pid).value) || 'whale',
          cdp_port: Number(($('snsPort_' + pid) && $('snsPort_' + pid).value) || 0) || undefined,
          open_login: true,
        };
      } else if (act === 'stop_browser') {
        payload = { action: 'stop_browser', platform: pid };
      } else if (act === 'disconnect') {
        payload = { action: 'disconnect', platform: pid, stop_browser: false };
      } else {
        return;
      }

      const res = await apiJson('/ops/sns/connect', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify(payload),
      });
      showLog(res, !res.ok);
      if (res.sns_status) {
        renderSnsState(res.sns_status);
      } else {
        await refreshSnsStatus();
      }
    } finally {
      setSectionBusy(false);
    }
  }

  function bindEvents() {
    const btnRefresh = $('btnSnsRefreshAll');
    if (btnRefresh) {
      btnRefresh.addEventListener('click', () => refreshSnsStatus());
    }
    const grid = $('snsCardsGrid');
    if (grid) {
      grid.addEventListener('click', ev => {
        const btn = ev.target && ev.target.closest ? ev.target.closest('button[data-sns-act]') : null;
        if (!btn) return;
        const pid = btn.getAttribute('data-platform');
        const act = btn.getAttribute('data-sns-act');
        if (pid && act) {
          handleCardAction(pid, act);
        }
      });
    }
  }

  document.addEventListener('DOMContentLoaded', () => {
    if (!$('snsConnectionsSection')) return;
    bindEvents();
    refreshSnsStatus();
  });
})();

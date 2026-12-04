/* VINCO Autonomous Bots & Virtual Workstation Studio Controller */
(function () {
  "use strict";

  const state = {
    bots: [],
    selectedBotId: "",
    schedules: [],
    routines: [],
    approvals: [],
    runtime: null,
    localLlm: null,
    workstationSession: null,
    viewMode: "auto", // "auto" | "snapshot"
    recordingActive: false,
    pendingApprovalId: "",
    previewTimer: null,
    recPollTimer: null,
  };

  function $(id) {
    return document.getElementById(id);
  }

  function escHtml(str) {
    return String(str || "")
      .replace(/&/g, "&amp;")
      .replace(/</g, "&lt;")
      .replace(/>/g, "&gt;")
      .replace(/"/g, "&quot;");
  }

  function botSvgIco(kind) {
    const paths = {
      box: '<rect x="3" y="4" width="18" height="14" rx="2"/><line x1="8" y1="20" x2="16" y2="20"/>',
      globe: '<circle cx="12" cy="12" r="9"/><path d="M3.6 9h16.8M3.6 15h16.8M12 3a14 14 0 0 1 0 18M12 3a14 14 0 0 0 0 18"/>',
      clock: '<circle cx="12" cy="12" r="9"/><polyline points="12 7 12 12 15 15"/>',
      msg: '<path d="M21 15a2 2 0 0 1-2 2H7l-4 4V5a2 2 0 0 1 2-2h14a2 2 0 0 1 2 2z"/>',
      cpu: '<rect x="5" y="5" width="14" height="14" rx="2"/><rect x="9" y="9" width="6" height="6"/>',
      play: '<polygon points="6 4 20 12 6 20 6 4"/>',
      alert: '<path d="M10.29 3.86 1.82 18a2 2 0 0 0 1.71 3h16.94a2 2 0 0 0 1.71-3L13.71 3.86a2 2 0 0 0-3.42 0z"/><line x1="12" y1="9" x2="12" y2="13"/><line x1="12" y1="17" x2="12.01" y2="17"/>',
    };
    const inner = paths[kind] || paths.box;
    return `<svg class="ui-ico" viewBox="0 0 24 24" aria-hidden="true">${inner}</svg>`;
  }

  async function apiGet(url) {
    const res = await fetch(url, { cache: "no-store" });
    return await res.json();
  }

  async function apiPost(url, body) {
    const res = await fetch(url, {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify(body || {}),
    });
    return await res.json();
  }

  function getSelectedBot() {
    return state.bots.find((b) => b.id === state.selectedBotId) || state.bots[0] || null;
  }

  function setStatusText(msg) {
    const box = $("botRunOutputBox");
    if (box && msg) {
      box.textContent = msg;
    }
  }

  function renderHeaderBadges(channelsInfo, schedDaemonRunning) {
    const rt = state.runtime || {};
    const dockerBadge = $("hdrDockerBadge");
    const sideCap = $("sidebarWsStatusCaption");
    if (dockerBadge) {
      if (rt.docker_running && rt.image_ready) {
        dockerBadge.className = "bchip docker";
        dockerBadge.innerHTML = `${botSvgIco("box")}<span>Docker ${escHtml(rt.server_version || "")} · noVNC 준비됨</span>`;
      } else if (rt.docker_running) {
        dockerBadge.className = "bchip warn";
        dockerBadge.innerHTML = `${botSvgIco("box")}<span>Docker 가동 (이미지 빌드 필요)</span>`;
      } else {
        dockerBadge.className = "bchip warn";
        dockerBadge.innerHTML = `${botSvgIco("globe")}<span>로컬 Chrome CDP 폴백</span>`;
      }
    }
    if (sideCap) {
      sideCap.innerHTML = rt.docker_running && rt.image_ready
        ? `Docker Engine ${escHtml(rt.server_version || "")}<br>noVNC 격리 PC · Chrome CDP 지원`
        : "로컬 Chrome CDP 격리 실행<br>Docker 켜면 noVNC 자동 전환";
    }
    const schedBadge = $("hdrSchedBadge");
    if (schedBadge) {
      schedBadge.className = schedDaemonRunning ? "bchip ok" : "bchip warn";
      schedBadge.innerHTML = `${botSvgIco("clock")}<span>${schedDaemonRunning ? "상시 스케줄러 가동 중" : "스케줄러 대기"}</span>`;
    }
    const chanBadge = $("hdrChannelBadge");
    if (chanBadge && channelsInfo) {
      const tgOn = !!(channelsInfo.telegram && channelsInfo.telegram.enabled && channelsInfo.telegram.has_token);
      const dcOn = !!(channelsInfo.discord && channelsInfo.discord.enabled && (channelsInfo.discord.has_token || channelsInfo.discord.has_webhook_url));
      const slOn = !!(channelsInfo.slack && channelsInfo.slack.enabled);
      if (tgOn || dcOn || slOn) {
        const parts = [];
        if (tgOn) parts.push("Telegram");
        if (dcOn) parts.push("Discord");
        if (slOn) parts.push("Slack");
        chanBadge.className = "bchip ok";
        chanBadge.innerHTML = `${botSvgIco("msg")}<span>${escHtml(parts.join(" · "))} 연결됨</span>`;
      } else {
        chanBadge.className = "bchip";
        chanBadge.innerHTML = `${botSvgIco("msg")}<span>메신저 미연결</span>`;
      }
    }
    const llmBadge = $("hdrLocalLlmBadge");
    if (llmBadge && state.localLlm) {
      const lms = state.localLlm.lmstudio || {};
      const ol = state.localLlm.ollama || {};
      const rec = state.localLlm.recommended;
      if (state.localLlm.any_local_ready && rec) {
        llmBadge.className = "bchip ok";
        llmBadge.innerHTML = `${botSvgIco("cpu")}<span>${escHtml(rec.provider === "lmstudio" ? "LM Studio" : "Ollama")} · ${escHtml(rec.id)} ($0 24h)</span>`;
      } else if (lms.running || ol.running) {
        llmBadge.className = "bchip warn";
        llmBadge.innerHTML = `${botSvgIco("cpu")}<span>로컬 서버 켜짐 (모델 로드 필요)</span>`;
      } else {
        llmBadge.className = "bchip warn";
        llmBadge.innerHTML = `${botSvgIco("cpu")}<span>로컬 LLM 미실행</span>`;
      }
    }
  }

  function populateLocalModelDropdown(selectedModel) {
    const sel = $("botEditLlmModelSelect");
    if (!sel) return;
    const probe = state.localLlm || {};
    const options = ['<option value="">자동 선택 (가용 로컬 채팅 모델 우선)</option>'];
    const addGroup = (label, list, prefix) => {
      (list || []).forEach((m) => {
        if (!m || m.is_embedding) return;
        const val = `${prefix}:${m.id}`;
        const tag = m.parameter_size ? ` (${m.parameter_size})` : "";
        options.push(`<option value="${escHtml(val)}">[${label}] ${escHtml(m.id)}${escHtml(tag)}</option>`);
      });
    };
    addGroup("LM Studio", (probe.lmstudio && probe.lmstudio.models) || [], "lmstudio");
    addGroup("Ollama", (probe.ollama && probe.ollama.models) || [], "ollama");
    sel.innerHTML = options.join("");
    if (selectedModel) {
      const hasExact = Array.from(sel.options).some((o) => o.value === selectedModel || o.value.endsWith(":" + selectedModel));
      if (hasExact) {
        const matched = Array.from(sel.options).find((o) => o.value === selectedModel || o.value.endsWith(":" + selectedModel));
        if (matched) sel.value = matched.value;
      }
    }
  }

  function renderBotRoster() {
    const wrap = $("botRosterList");
    if (!wrap) return;
    if (!state.bots.length) {
      wrap.innerHTML = '<div style="font-size:12px;color:var(--muted)">등록된 자율 봇이 없습니다. [+ 새 봇]을 눌러 추가하세요.</div>';
      return;
    }
    wrap.innerHTML = state.bots
      .map((b) => {
        const active = b.id === state.selectedBotId;
        const st = String(b.status || "IDLE").toUpperCase();
        const stCls = st === "AWAITING_APPROVAL" ? "warn" : st === "RUNNING" ? "docker" : "ok";
        return `
          <div class="bot-card ${active ? "active" : ""}" data-bot-id="${escHtml(b.id)}">
            <div class="bot-card-top">
              <span>${escHtml(b.name)}</span>
              <span class="bchip ${stCls}">${escHtml(st)}</span>
            </div>
            <div class="bot-card-meta">${escHtml(b.role || "")}</div>
            <div class="bot-chip-row">
              <span class="bchip">${escHtml(b.runtime_mode || "auto")}</span>
              <span class="bchip docker">${escHtml((b.llm_model || b.llm_provider || "inherit").slice(0, 26))}</span>
              <span class="bchip">기억 ${Number(b.memory_fact_count || 0)}건</span>
              <button type="button" class="btn small bots-edit-btn" data-edit-bot="${escHtml(b.id)}" style="margin-left:auto;font-size:11px;padding:0 9px">편집</button>
            </div>
          </div>
        `;
      })
      .join("");

    wrap.querySelectorAll(".bot-card").forEach((el) => {
      el.addEventListener("click", (ev) => {
        if (ev.target && ev.target.closest("[data-edit-bot]")) return;
        const bid = el.getAttribute("data-bot-id");
        if (bid && bid !== state.selectedBotId) {
          state.selectedBotId = bid;
          loadAllState();
        }
      });
    });

    wrap.querySelectorAll("[data-edit-bot]").forEach((btn) => {
      btn.addEventListener("click", (ev) => {
        ev.stopPropagation();
        const bid = btn.getAttribute("data-edit-bot");
        const b = state.bots.find((x) => x.id === bid);
        if (!b) return;
        $("botEditId").value = b.id;
        $("botEditName").value = b.name || "";
        $("botEditRole").value = b.role || "";
        $("botEditMode").value = b.runtime_mode || "auto";
        if ($("botEditLlmProvider")) $("botEditLlmProvider").value = b.llm_provider || "inherit";
        populateLocalModelDropdown(b.llm_model || "");
        if ($("botEditLlmModelCustom")) $("botEditLlmModelCustom").value = b.llm_model || "";
        if ($("botEditLlmUrl")) $("botEditLlmUrl").value = b.llm_base_url || "";
        $("botEditUrl").value = b.start_url || "";
        $("botEditPrompt").value = b.system_prompt || "";
        $("botFormWrap").style.display = "block";
      });
    });
  }

  function renderSelectedBotDetails() {
    const bot = getSelectedBot();
    if (!bot) return;
    $("activeBotTitle").textContent = `선택된 봇: ${bot.name} (${bot.id})`;
    const llmTxt = bot.llm_model ? `${bot.llm_provider || "inherit"}:${bot.llm_model}` : (bot.llm_provider || "inherit");
    $("activeBotMeta").textContent = `${bot.role} · LLM: ${llmTxt} · 워크스페이스: ${bot.workspace_dir || ""}`;
    if (!$("wsUrlInput").value) {
      $("wsUrlInput").value = bot.start_url || "http://127.0.0.1:8080/design-catalog.html";
    }
    $("wsModeSelect").value = bot.runtime_mode || "auto";
  }

  function renderSchedules() {
    const wrap = $("botSchedulesList");
    if (!wrap) return;
    const rows = state.schedules.filter((s) => !state.selectedBotId || s.bot_id === state.selectedBotId);
    if (!rows.length) {
      wrap.innerHTML = '<div style="font-size:12px;color:var(--muted)">등록된 스케줄이 없습니다. [+ 추가]로 정기 작업을 설정하세요.</div>';
      return;
    }
    wrap.innerHTML = rows
      .map((s) => {
        const enabled = !!s.enabled;
        const kindLabel =
          s.kind === "interval"
            ? `${s.interval_minutes}분마다`
            : s.kind === "daily"
            ? `매일 ${s.time_hhmm}`
            : s.kind === "weekly"
            ? `매주 ${s.time_hhmm}`
            : s.kind === "cron"
            ? `cron: ${s.cron_expr}`
            : `1회 (${s.run_at || ""})`;
        return `
          <div class="step-item">
            <div style="display:flex;align-items:center;justify-content:space-between;gap:6px">
              <strong>${escHtml(s.name)}</strong>
              <span class="bchip ${enabled ? "ok" : ""}">${enabled ? "ON" : "OFF"}</span>
            </div>
            <div style="color:var(--muted);margin-top:3px">주기: ${escHtml(kindLabel)} · 다음: ${escHtml(s.next_run_at || "-")}</div>
            <div style="display:flex;gap:5px;margin-top:6px;flex-wrap:wrap">
              <button type="button" class="btn small" data-sched-toggle="${escHtml(s.id)}">${enabled ? "일시정지" : "활성화"}</button>
              <button type="button" class="btn small primary" data-sched-run="${escHtml(s.id)}">${botSvgIco("play")}<span>즉시실행</span></button>
              <button type="button" class="btn small" data-sched-del="${escHtml(s.id)}">삭제</button>
            </div>
          </div>
        `;
      })
      .join("");

    wrap.querySelectorAll("[data-sched-toggle]").forEach((btn) => {
      btn.addEventListener("click", async () => {
        await apiPost("/ops/schedules", { action: "toggle", id: btn.getAttribute("data-sched-toggle") });
        await loadAllState();
      });
    });
    wrap.querySelectorAll("[data-sched-run]").forEach((btn) => {
      btn.addEventListener("click", async () => {
        const res = await apiPost("/ops/schedules", { action: "run_now", id: btn.getAttribute("data-sched-run") });
        setStatusText(res.ok ? `스케줄 즉시 실행 트리거 완료 (${res.schedule_id})` : `오류: ${res.error || ""}`);
        setTimeout(loadAllState, 1200);
      });
    });
    wrap.querySelectorAll("[data-sched-del]").forEach((btn) => {
      btn.addEventListener("click", async () => {
        await apiPost("/ops/schedules", { action: "delete", id: btn.getAttribute("data-sched-del") });
        await loadAllState();
      });
    });
  }

  function renderRoutines() {
    const wrap = $("savedRoutinesList");
    if (!wrap) return;
    const rows = state.routines.filter((r) => !state.selectedBotId || r.bot_id === state.selectedBotId);
    if (!rows.length) {
      wrap.innerHTML = '<div style="font-size:12px;color:var(--muted)">저장된 시연 루틴이 없습니다. 위에서 [시연 녹화 시작] 후 브라우저에서 동작을 보여주세요.</div>';
      return;
    }
    wrap.innerHTML = rows
      .map(
        (r) => `
      <div class="step-item">
        <div style="display:flex;justify-content:space-between;align-items:center;gap:6px">
          <strong>${escHtml(r.name)}</strong>
          <span class="bchip">${Number(r.step_count || (r.steps || []).length)}단계</span>
        </div>
        <div style="color:var(--muted);margin-top:2px;font-size:11px">${escHtml(r.start_url || "")}</div>
        <div style="display:flex;gap:6px;margin-top:6px">
          <button type="button" class="btn small primary" data-replay-routine="${escHtml(r.id)}">${botSvgIco("play")}<span>루틴 재실행</span></button>
          <button type="button" class="btn small" data-del-routine="${escHtml(r.id)}">삭제</button>
        </div>
      </div>`
      )
      .join("");

    wrap.querySelectorAll("[data-replay-routine]").forEach((btn) => {
      btn.addEventListener("click", async () => {
        const rid = btn.getAttribute("data-replay-routine");
        setStatusText(`루틴(${rid}) 재실행 중...`);
        const res = await apiPost("/ops/bots/recorder", {
          action: "replay",
          bot_id: state.selectedBotId,
          routine_id: rid,
        });
        if (res.status === "AWAITING_APPROVAL") {
          setStatusText(`[승인 필요] 게이트 정지: ${res.approval ? res.approval.reason : "사람 확인 필요"}`);
        } else if (res.ok) {
          setStatusText(`[완료] 루틴 재실행 (${(res.executed_steps || []).length}단계)\n페이지: ${(res.page_info && res.page_info.title) || ""}`);
        } else {
          setStatusText(`[오류] 루틴 재실행 실패: ${res.error || "알 수 없는 오류"}`);
        }
        await refreshWorkstationPreview();
        await loadAllState();
      });
    });

    wrap.querySelectorAll("[data-del-routine]").forEach((btn) => {
      btn.addEventListener("click", async () => {
        await apiPost("/ops/bots/recorder", { action: "delete", routine_id: btn.getAttribute("data-del-routine") });
        await loadAllState();
      });
    });
  }

  function renderMemory(detailBot) {
    const mem = (detailBot && detailBot.memory) || {};
    if ($("memSummaryInput") && document.activeElement !== $("memSummaryInput")) {
      $("memSummaryInput").value = mem.summary || "";
    }
    const list = $("botMemoryFactsList");
    if (!list) return;
    const facts = Array.isArray(mem.facts) ? [...mem.facts].reverse() : [];
    if (!facts.length) {
      list.innerHTML = '<div style="font-size:12px;color:var(--muted)">아직 축적된 메모리 항목이 없습니다.</div>';
      return;
    }
    list.innerHTML = facts
      .map(
        (f) => `
      <div class="step-item">
        <div style="font-size:10.5px;color:var(--muted)">${escHtml(f.at || "")} · ${escHtml(f.source || "bot")}</div>
        <div>${escHtml(f.text || "")}</div>
      </div>`
      )
      .join("");
  }

  function renderApprovalsAndRuns(detailBot) {
    const qWrap = $("approvalsQueueList");
    if (qWrap) {
      const relevant = state.approvals.filter((a) => !state.selectedBotId || a.bot_id === state.selectedBotId);
      const firstPending = relevant.find((a) => a.status === "PENDING");
      const banner = $("humanGateBanner");
      if (firstPending && banner) {
        state.pendingApprovalId = firstPending.id;
        $("gateBannerTitle").innerHTML = `${botSvgIco("alert")}<span>사람 승인 게이트 (${escHtml(firstPending.gate_type)}) — ${escHtml(firstPending.id)}</span>`;
        $("gateBannerReason").textContent = `${firstPending.reason} (${firstPending.target_url || ""})`;
        banner.classList.add("show");
      } else if (banner && !banner.dataset.domGateActive) {
        state.pendingApprovalId = "";
        banner.classList.remove("show");
      }

      qWrap.innerHTML = relevant.length
        ? relevant
            .slice(0, 10)
            .map(
              (a) => `
          <div class="step-item">
            <div style="display:flex;justify-content:space-between;align-items:center;gap:6px">
              <strong>${escHtml(a.id)} (${escHtml(a.gate_type)})</strong>
              <span class="bchip ${a.status === "PENDING" ? "warn" : a.status === "APPROVED" ? "ok" : "danger"}">${escHtml(a.status)}</span>
            </div>
            <div style="margin-top:3px">${escHtml(a.reason || "")}</div>
            ${
              a.status === "PENDING"
                ? `<div style="display:flex;gap:6px;margin-top:6px">
                     <button type="button" class="btn small primary" data-apr-ok="${escHtml(a.id)}">승인 재개</button>
                     <button type="button" class="btn small" data-apr-no="${escHtml(a.id)}">거절</button>
                   </div>`
                : ""
            }
          </div>`
            )
            .join("")
        : '<div style="font-size:12px;color:var(--muted)">대기 중인 승인 요청이 없습니다.</div>';

      qWrap.querySelectorAll("[data-apr-ok]").forEach((btn) => {
        btn.addEventListener("click", () => handleApprovalDecision(btn.getAttribute("data-apr-ok"), "approve"));
      });
      qWrap.querySelectorAll("[data-apr-no]").forEach((btn) => {
        btn.addEventListener("click", () => handleApprovalDecision(btn.getAttribute("data-apr-no"), "reject"));
      });
    }

    const rWrap = $("botRunsHistoryList");
    if (rWrap) {
      const runs = (detailBot && detailBot.recent_runs) || [];
      rWrap.innerHTML = runs.length
        ? runs
            .slice(0, 12)
            .map(
              (r) => `
          <div class="step-item">
            <div style="display:flex;justify-content:space-between;align-items:center">
              <strong>${escHtml(r.trigger || "manual")} · ${escHtml(r.run_id || "")}</strong>
              <span class="bchip ${r.status === "DONE" ? "ok" : r.status === "AWAITING_APPROVAL" ? "warn" : "danger"}">${escHtml(r.status)}</span>
            </div>
            <div style="color:var(--muted);font-size:11px;margin-top:2px">${escHtml(r.finished_at || r.started_at || "")}${r.llm_engine ? " · " + escHtml(r.llm_engine) : ""}</div>
            <div style="margin-top:3px">${escHtml(r.summary || "")}</div>
          </div>`
            )
            .join("")
        : '<div style="font-size:12px;color:var(--muted)">실행 이력이 없습니다.</div>';
    }
  }

  async function handleApprovalDecision(approvalId, decision) {
    if (!approvalId) return;
    const secretVal = ($("gateSecretOverride") && $("gateSecretOverride").value) || "";
    const res = await apiPost("/ops/bots/approvals", {
      action: decision,
      approval_id: approvalId,
      secret_value: secretVal,
      feedback: decision === "approve" ? "웹 콘솔 승인 재개" : "웹 콘솔 거절",
    });
    if ($("gateSecretOverride")) $("gateSecretOverride").value = "";
    setStatusText(res.ok ? `승인 게이트(${approvalId}) ${decision} 처리 완료` : `처리 오류: ${res.error || ""}`);
    await loadAllState();
    await refreshWorkstationPreview();
  }

  function renderWorkstationStage(sess, previewData) {
    const emptyEl = $("wsEmptyState");
    const vncFrame = $("wsNovncFrame");
    const imgEl = $("wsSnapshotImg");
    const viewBtn = $("btnViewToggle");
    const line = $("wsLiveStatusLine");

    if (!sess) {
      emptyEl.style.display = "block";
      vncFrame.style.display = "none";
      if (vncFrame.src) vncFrame.src = "about:blank";
      imgEl.style.display = "none";
      viewBtn.style.display = "none";
      line.textContent = "세션 상태: 대기 중";
      return;
    }

    emptyEl.style.display = "none";
    const hasNovnc = sess.mode === "docker_novnc" && sess.novnc_url;
    if (hasNovnc) {
      viewBtn.style.display = "inline-flex";
    } else {
      viewBtn.style.display = "none";
    }

    const showNovnc = hasNovnc && state.viewMode !== "snapshot";
    if (showNovnc) {
      if (vncFrame.getAttribute("data-loaded-url") !== sess.novnc_url) {
        vncFrame.src = sess.novnc_url;
        vncFrame.setAttribute("data-loaded-url", sess.novnc_url);
      }
      vncFrame.style.display = "block";
      imgEl.style.display = "none";
    } else {
      vncFrame.style.display = "none";
      if (previewData && previewData.screenshot_b64) {
        imgEl.src = "data:image/jpeg;base64," + previewData.screenshot_b64;
        imgEl.style.display = "block";
      }
    }

    const pageUrl = (previewData && previewData.page && previewData.page.url) || "";
    const pageTitle = (previewData && previewData.page && previewData.page.title) || "";
    line.textContent = `모드: ${sess.mode} · CDP:${sess.cdp_port}${sess.novnc_port ? " · noVNC:" + sess.novnc_port : ""} · ${pageTitle} (${pageUrl})`;

    const banner = $("humanGateBanner");
    if (previewData && previewData.human_gate && previewData.human_gate.needs_human) {
      banner.dataset.domGateActive = "1";
      $("gateBannerTitle").innerHTML = `${botSvgIco("alert")}<span>${escHtml(previewData.human_gate.gate_type.toUpperCase())} 감지 (실시간 화면)</span>`;
      $("gateBannerReason").textContent = previewData.human_gate.reason;
      banner.classList.add("show");
    } else if (banner) {
      delete banner.dataset.domGateActive;
    }
  }

  async function refreshWorkstationPreview() {
    if (!state.selectedBotId) return;
    const st = await apiGet(`/ops/bots/workstation?bot_id=${encodeURIComponent(state.selectedBotId)}`);
    state.runtime = st.runtime || state.runtime;
    const sess = (st.sessions && st.sessions[state.selectedBotId]) || null;
    state.workstationSession = sess;
    if (!sess) {
      renderWorkstationStage(null, null);
      return;
    }
    const prev = await apiGet(`/ops/bots/workstation/preview?bot_id=${encodeURIComponent(state.selectedBotId)}`);
    renderWorkstationStage(sess, prev.ok ? prev : null);
  }

  async function pollRecorderSteps() {
    if (!state.recordingActive || !state.selectedBotId) return;
    const res = await apiGet(`/ops/bots/recorder?bot_id=${encodeURIComponent(state.selectedBotId)}`);
    if (!res.active) return;
    const steps = res.steps || [];
    $("recStatusLabel").textContent = `녹화 중 · 캡처된 단계 ${steps.length}개`;
    $("recLiveStepsList").innerHTML = steps.length
      ? steps
          .map(
            (s) => `
        <div class="step-item">
          <strong>#${s.step_no} ${escHtml(s.action)}</strong> · <code>${escHtml(s.selector || "")}</code>
          ${s.value ? `<div>값: <code>${escHtml(s.value)}</code></div>` : ""}
        </div>`
          )
          .join("")
      : '<div style="font-size:12px;color:var(--muted)">열린 브라우저에서 클릭/입력을 시연하면 여기에 실시간 기록됩니다.</div>';
  }

  async function loadAllState() {
    const qs = state.selectedBotId ? `?bot_id=${encodeURIComponent(state.selectedBotId)}` : "";
    const data = await apiGet(`/ops/bots${qs}`);
    if (!data.ok) return;
    state.bots = data.bots || [];
    if (!state.selectedBotId && state.bots.length) {
      state.selectedBotId = state.bots[0].id;
    }
    state.schedules = data.schedules || [];
    state.routines = data.routines || [];
    state.approvals = data.approvals || [];
    state.runtime = (data.workstation && data.workstation.runtime) || data.runtime || null;
    state.localLlm = data.local_llm || state.localLlm;
    populateLocalModelDropdown(($("botEditLlmModelCustom") && $("botEditLlmModelCustom").value) || "");
    const detailBot = data.selected_bot || getSelectedBot();
    state.workstationSession =
      (data.workstation && data.workstation.sessions && data.workstation.sessions[state.selectedBotId]) || null;

    renderHeaderBadges(data.channels, data.scheduler_running);
    renderBotRoster();
    renderSelectedBotDetails();
    renderSchedules();
    renderRoutines();
    renderMemory(detailBot);
    renderApprovalsAndRuns(detailBot);
    await refreshWorkstationPreview();
  }

  function bindEvents() {
    document.querySelectorAll(".bots-tab-btn").forEach((btn) => {
      btn.addEventListener("click", () => {
        const tab = btn.getAttribute("data-tab");
        document.querySelectorAll(".bots-tab-btn").forEach((b) => b.classList.toggle("active", b === btn));
        document.querySelectorAll(".bots-tab-pane").forEach((p) => p.classList.toggle("active", p.getAttribute("data-pane") === tab));
      });
    });

    $("btnToggleNewBot").addEventListener("click", () => {
      $("botEditId").value = "";
      $("botEditName").value = "";
      $("botEditRole").value = "";
      $("botEditPrompt").value = "";
      if ($("botEditLlmProvider")) $("botEditLlmProvider").value = "inherit";
      populateLocalModelDropdown("");
      if ($("botEditLlmModelCustom")) $("botEditLlmModelCustom").value = "";
      if ($("botEditLlmUrl")) $("botEditLlmUrl").value = "";
      $("botFormWrap").style.display = $("botFormWrap").style.display === "none" ? "block" : "none";
    });
    if ($("botEditLlmModelSelect")) {
      $("botEditLlmModelSelect").addEventListener("change", () => {
        if ($("botEditLlmModelCustom")) $("botEditLlmModelCustom").value = $("botEditLlmModelSelect").value;
      });
    }
    if ($("btnRefreshBotModels")) {
      $("btnRefreshBotModels").addEventListener("click", async () => {
        const res = await apiGet("/ops/local-llm");
        if (res && res.ok) {
          state.localLlm = res;
          renderHeaderBadges(null, true);
          populateLocalModelDropdown(($("botEditLlmModelCustom") && $("botEditLlmModelCustom").value) || "");
        }
      });
    }
    $("btnCancelBotEdit").addEventListener("click", () => ($("botFormWrap").style.display = "none"));
    $("btnSaveBot").addEventListener("click", async () => {
      const chosenModel = (($("botEditLlmModelCustom") && $("botEditLlmModelCustom").value) || ($("botEditLlmModelSelect") && $("botEditLlmModelSelect").value) || "").trim();
      const payload = {
        action: "upsert",
        id: $("botEditId").value.trim() || undefined,
        name: $("botEditName").value.trim(),
        role: $("botEditRole").value.trim(),
        runtime_mode: $("botEditMode").value,
        llm_provider: ($("botEditLlmProvider") && $("botEditLlmProvider").value) || "inherit",
        llm_model: chosenModel,
        llm_base_url: ($("botEditLlmUrl") && $("botEditLlmUrl").value.trim()) || "",
        start_url: $("botEditUrl").value.trim(),
        system_prompt: $("botEditPrompt").value.trim(),
      };
      const res = await apiPost("/ops/bots", payload);
      if (res.ok && res.bot) {
        state.selectedBotId = res.bot.id;
        $("botFormWrap").style.display = "none";
      }
      await loadAllState();
    });

    $("btnToggleNewSched").addEventListener("click", () => {
      $("schedFormWrap").style.display = $("schedFormWrap").style.display === "none" ? "block" : "none";
    });
    $("btnCancelSched").addEventListener("click", () => ($("schedFormWrap").style.display = "none"));
    $("schedKind").addEventListener("change", () => {
      const k = $("schedKind").value;
      $("schedIntervalMin").style.display = k === "interval" ? "block" : "none";
      $("schedTimeHhmm").style.display = k === "daily" || k === "weekly" ? "block" : "none";
      $("schedCronExpr").style.display = k === "cron" ? "block" : "none";
    });
    $("btnSaveSched").addEventListener("click", async () => {
      const res = await apiPost("/ops/schedules", {
        action: "upsert",
        bot_id: state.selectedBotId,
        name: $("schedName").value.trim() || "정기 봇 작업",
        kind: $("schedKind").value,
        interval_minutes: Number($("schedIntervalMin").value || 60),
        time_hhmm: $("schedTimeHhmm").value || "09:00",
        cron_expr: $("schedCronExpr").value.trim() || "0 9 * * *",
        action_type: $("schedActionType").value,
        target_url: $("wsUrlInput").value.trim(),
        prompt: $("schedPrompt").value.trim(),
      });
      if (res.ok) $("schedFormWrap").style.display = "none";
      await loadAllState();
    });

    $("btnWsStart").addEventListener("click", async () => {
      setStatusText("격리 워크스테이션 기동 중...");
      const res = await apiPost("/ops/bots/workstation", {
        action: "start",
        bot_id: state.selectedBotId,
        mode: $("wsModeSelect").value,
        start_url: $("wsUrlInput").value.trim(),
      });
      setStatusText(res.ok ? `워크스테이션 기동 완료 (${res.mode} · CDP:${res.cdp_port})` : `기동 오류: ${res.error || ""}`);
      state.viewMode = "auto";
      await loadAllState();
    });

    $("btnWsStop").addEventListener("click", async () => {
      await apiPost("/ops/bots/workstation", { action: "stop", bot_id: state.selectedBotId });
      setStatusText("워크스테이션 세션을 종료했습니다.");
      await loadAllState();
    });

    $("btnWsNavigate").addEventListener("click", async () => {
      const res = await apiPost("/ops/bots/workstation", {
        action: "navigate",
        bot_id: state.selectedBotId,
        url: $("wsUrlInput").value.trim(),
      });
      if (!res.ok) setStatusText(`이동 실패: ${res.error || ""}`);
      await refreshWorkstationPreview();
    });

    $("btnViewToggle").addEventListener("click", () => {
      state.viewMode = state.viewMode === "snapshot" ? "auto" : "snapshot";
      refreshWorkstationPreview();
    });

    $("btnRefreshPreview").addEventListener("click", refreshWorkstationPreview);

    $("btnSnapshotDom").addEventListener("click", async () => {
      const res = await apiPost("/ops/bots/workstation", { action: "snapshot", bot_id: state.selectedBotId });
      if (res.ok) {
        const rows = (res.elements || []).slice(0, 15).map((e) => `[#${e.ref}] <${e.tag}> ${e.text || e.placeholder || e.selector}`);
        setStatusText(`상호작용 요소 ${res.elements.length}개 스캔:\n` + rows.join("\n"));
      } else {
        setStatusText(`요소 스캔 실패: ${res.error || ""}`);
      }
    });

    $("btnRunBotNow").addEventListener("click", async () => {
      const prompt = $("botAdhocPrompt").value.trim() || "현재 페이지를 점검하고 핵심 요약과 변경사항을 기록하세요.";
      setStatusText("자율 봇 실행 중 (페이지 추출 + 메모리 결합 + AI 요약)...");
      const res = await apiPost("/ops/bots", {
        action: "run",
        bot_id: state.selectedBotId,
        prompt,
        target_url: $("wsUrlInput").value.trim(),
      });
      if (res.status === "AWAITING_APPROVAL") {
        setStatusText(`[승인 필요] 게이트 멈춤: ${res.approval ? res.approval.reason : ""}`);
      } else if (res.ok) {
        const engLine = res.llm_engine ? `[엔진: ${res.llm_engine} · ${res.llm_seconds || 0}s]\n\n` : "";
        setStatusText(engLine + (res.summary || "완료되었습니다."));
      } else {
        setStatusText(`실행 오류: ${res.error || ""}`);
      }
      await loadAllState();
    });

    $("btnGateApprove").addEventListener("click", async () => {
      if (state.pendingApprovalId) {
        await handleApprovalDecision(state.pendingApprovalId, "approve");
      } else {
        await refreshWorkstationPreview();
      }
    });
    $("btnGateReject").addEventListener("click", async () => {
      if (state.pendingApprovalId) {
        await handleApprovalDecision(state.pendingApprovalId, "reject");
      }
    });

    $("btnRecStart").addEventListener("click", async () => {
      const res = await apiPost("/ops/bots/recorder", {
        action: "start",
        bot_id: state.selectedBotId,
        start_url: $("wsUrlInput").value.trim(),
      });
      if (res.ok) {
        state.recordingActive = true;
        $("btnRecStart").disabled = true;
        $("btnRecSave").disabled = false;
        $("recStatusLabel").textContent = "녹화 중 · 브라우저에서 작업을 시연하세요";
        if (state.recPollTimer) clearInterval(state.recPollTimer);
        state.recPollTimer = setInterval(pollRecorderSteps, 1200);
      } else {
        setStatusText(`녹화 시작 오류: ${res.error || ""}`);
      }
    });

    $("btnRecSave").addEventListener("click", async () => {
      const name = $("routineNameInput").value.trim() || "사용자 시연 루틴";
      const res = await apiPost("/ops/bots/recorder", {
        action: "stop_save",
        bot_id: state.selectedBotId,
        name,
      });
      state.recordingActive = false;
      if (state.recPollTimer) clearInterval(state.recPollTimer);
      $("btnRecStart").disabled = false;
      $("btnRecSave").disabled = true;
      $("recStatusLabel").textContent = res.ok ? `루틴 저장 완료 (${res.routine.step_count}단계)` : "저장 실패";
      $("recLiveStepsList").innerHTML = "";
      $("routineNameInput").value = "";
      await loadAllState();
    });

    $("btnSaveMemory").addEventListener("click", async () => {
      await apiPost("/ops/bots", {
        action: "memory_add",
        bot_id: state.selectedBotId,
        summary: $("memSummaryInput").value.trim(),
        fact: $("memFactInput").value.trim(),
      });
      $("memFactInput").value = "";
      await loadAllState();
    });

    $("btnClearMemory").addEventListener("click", async () => {
      await apiPost("/ops/bots", { action: "memory_clear", bot_id: state.selectedBotId });
      await loadAllState();
    });
  }

  function setupMobileSidebarDrawer() {
    const topbar = document.querySelector(".topbar");
    const sidebar = document.querySelector(".sidebar");
    if (!topbar || !sidebar || document.getElementById("mobileNavToggleBtn")) return;
    const btn = document.createElement("button");
    btn.type = "button";
    btn.id = "mobileNavToggleBtn";
    btn.className = "mobile-nav-btn";
    btn.setAttribute("aria-label", "내비게이션 메뉴 열기");
    btn.setAttribute("aria-expanded", "false");
    btn.innerHTML = '<svg viewBox="0 0 24 24" aria-hidden="true"><line x1="3" y1="6" x2="21" y2="6"/><line x1="3" y1="12" x2="21" y2="12"/><line x1="3" y1="18" x2="21" y2="18"/></svg>';
    const backdrop = document.createElement("div");
    backdrop.className = "mobile-sidebar-backdrop";
    document.body.appendChild(backdrop);
    topbar.insertBefore(btn, topbar.firstChild);
    const closeDrawer = () => {
      sidebar.classList.remove("is-mobile-open");
      backdrop.classList.remove("is-open");
      btn.setAttribute("aria-expanded", "false");
    };
    btn.addEventListener("click", () => {
      const open = !sidebar.classList.contains("is-mobile-open");
      sidebar.classList.toggle("is-mobile-open", open);
      backdrop.classList.toggle("is-open", open);
      btn.setAttribute("aria-expanded", open ? "true" : "false");
    });
    backdrop.addEventListener("click", closeDrawer);
    sidebar.querySelectorAll("a.nav-link").forEach((lnk) => lnk.addEventListener("click", closeDrawer));
    document.addEventListener("keydown", (ev) => {
      if (ev.key === "Escape") closeDrawer();
    });
  }

  function setupBotCustomSelects(rootEl) {
    if (!rootEl) return;
    if (typeof window.enhanceVincoCustomSelects === "function") {
      window.enhanceVincoCustomSelects(rootEl);
      return;
    }
    const ensurePortal = () => {
      let m = document.getElementById("vincoCselectPortalMenu");
      if (!m) {
        m = document.createElement("div");
        m.id = "vincoCselectPortalMenu";
        m.className = "vinco-cselect-menu";
        m.setAttribute("role", "listbox");
        document.body.appendChild(m);
      }
      return m;
    };
    const closeAll = (exceptWrap = null) => {
      document.querySelectorAll(".vinco-cselect.is-open").forEach((w) => {
        if (w === exceptWrap) return;
        w.classList.remove("is-open");
        w.querySelector(".vinco-cselect-btn")?.setAttribute("aria-expanded", "false");
      });
      if (!exceptWrap) {
        const m = document.getElementById("vincoCselectPortalMenu");
        if (m) {
          m.classList.remove("is-open");
          m.innerHTML = "";
        }
        window.__vincoBotsCselectActive = null;
      }
    };
    const syncTrig = (sel) => {
      const wrap = sel?.closest(".vinco-cselect");
      if (!wrap) return;
      const btn = wrap.querySelector(".vinco-cselect-btn");
      const lbl = wrap.querySelector(".vinco-cselect-label");
      if (btn) btn.disabled = Boolean(sel.disabled);
      if (!lbl) return;
      const opt = (sel.selectedIndex >= 0 ? sel.options[sel.selectedIndex] : null) || sel.options[0];
      lbl.textContent = opt ? (opt.textContent || "").trim() : "";
    };
    const reposition = () => {
      const st = window.__vincoBotsCselectActive;
      const m = document.getElementById("vincoCselectPortalMenu");
      if (!st || !m) return;
      const { btn, wrap } = st;
      if (!btn || !document.body.contains(btn) || !wrap.classList.contains("is-open")) {
        closeAll();
        return;
      }
      const r = btn.getBoundingClientRect();
      if (r.width < 2 || r.bottom < 0 || r.top > window.innerHeight) {
        closeAll();
        return;
      }
      m.style.minWidth = `${Math.round(r.width)}px`;
      const mr = m.getBoundingClientRect();
      const mw = Math.max(r.width, mr.width || r.width);
      const mh = mr.height || 180;
      const left = Math.max(8, Math.min(window.innerWidth - mw - 8, r.left));
      const sb = window.innerHeight - r.bottom - 8;
      const sa = r.top - 8;
      const top = (sb >= mh || sb >= sa)
        ? Math.min(window.innerHeight - mh - 8, r.bottom + 4)
        : Math.max(8, r.top - mh - 4);
      m.style.left = `${Math.round(left)}px`;
      m.style.top = `${Math.round(top)}px`;
    };
    if (!window.__vincoBotsCselectBound) {
      window.__vincoBotsCselectBound = true;
      document.addEventListener("click", (ev) => {
        if (!ev.target?.closest?.(".vinco-cselect") && !ev.target?.closest?.("#vincoCselectPortalMenu")) {
          closeAll();
        }
      });
      document.addEventListener("keydown", (ev) => {
        if (ev.key === "Escape") closeAll();
      });
      window.addEventListener("scroll", (ev) => {
        const m = document.getElementById("vincoCselectPortalMenu");
        if (window.__vincoBotsCselectActive && (!m || (ev.target !== m && !m.contains(ev.target)))) {
          reposition();
        }
      }, true);
      window.addEventListener("resize", () => {
        if (window.__vincoBotsCselectActive) reposition();
      });
    }
    rootEl.querySelectorAll("select:not([multiple])").forEach((sel) => {
      if (sel.multiple || Number(sel.size) > 1) return;
      if (sel.dataset.vincoEnhanced === "1") {
        syncTrig(sel);
        return;
      }
      sel.dataset.vincoEnhanced = "1";
      const inlineSt = sel.style || {};
      const cs = window.getComputedStyle ? getComputedStyle(sel) : null;
      const rawH = parseFloat(inlineSt.height || (cs ? cs.height : "") || "34") || 34;
      const wrap = document.createElement("div");
      wrap.className = "vinco-cselect is-block";
      if (rawH <= 27) wrap.classList.add("is-xs");
      else if (rawH <= 31) wrap.classList.add("is-sm");
      else if (rawH >= 36) wrap.classList.add("is-lg");
      if (inlineSt.flex) {
        wrap.classList.remove("is-block");
        wrap.style.flex = inlineSt.flex;
      }
      if (inlineSt.minWidth) wrap.style.minWidth = inlineSt.minWidth;
      if (inlineSt.maxWidth) wrap.style.maxWidth = inlineSt.maxWidth;
      if (inlineSt.width && inlineSt.width !== "100%") {
        wrap.classList.remove("is-block");
        wrap.style.width = inlineSt.width;
      }
      sel.parentNode.insertBefore(wrap, sel);
      wrap.appendChild(sel);
      sel.classList.add("vinco-cselect-native");
      sel.tabIndex = -1;
      sel.setAttribute("aria-hidden", "true");

      const btn = document.createElement("button");
      btn.type = "button";
      btn.className = "vinco-cselect-btn";
      btn.disabled = Boolean(sel.disabled);
      btn.setAttribute("aria-haspopup", "listbox");
      btn.setAttribute("aria-expanded", "false");
      btn.innerHTML = '<span class="vinco-cselect-label"></span><svg class="vinco-cselect-caret" viewBox="0 0 16 16" aria-hidden="true"><path d="M4 6l4 4 4-4"/></svg>';
      wrap.appendChild(btn);
      syncTrig(sel);

      if (sel.dataset.vincoPropsHooked !== "1") {
        sel.dataset.vincoPropsHooked = "1";
        const valDesc = Object.getOwnPropertyDescriptor(HTMLSelectElement.prototype, "value");
        if (valDesc && valDesc.get && valDesc.set) {
          Object.defineProperty(sel, "value", {
            configurable: true,
            get() { return valDesc.get.call(this); },
            set(v) {
              valDesc.set.call(this, v);
              syncTrig(this);
            },
          });
        }
      }
      if (!sel.__vincoObserver) {
        sel.__vincoObserver = new MutationObserver(() => syncTrig(sel));
        sel.__vincoObserver.observe(sel, { childList: true, subtree: true, attributes: true });
      }
      sel.addEventListener("change", () => syncTrig(sel));
      btn.addEventListener("click", (ev) => {
        ev.stopPropagation();
        if (sel.disabled) return;
        const willOpen = !wrap.classList.contains("is-open");
        closeAll(willOpen ? wrap : null);
        if (!willOpen) {
          wrap.classList.remove("is-open");
          btn.setAttribute("aria-expanded", "false");
          closeAll();
          return;
        }
        const m = ensurePortal();
        m.innerHTML = "";
        m.classList.remove("is-dark");
        const curVal = sel.value;
        Array.from(sel.options).forEach((opt) => {
          const isSel = opt.value === curVal;
          const ob = document.createElement("button");
          ob.type = "button";
          ob.className = "vinco-cselect-opt" + (isSel ? " is-selected" : "") + (opt.disabled ? " is-disabled" : "");
          ob.disabled = Boolean(opt.disabled);
          ob.setAttribute("role", "option");
          ob.setAttribute("aria-selected", isSel ? "true" : "false");
          const s = document.createElement("span");
          s.textContent = (opt.textContent || "").trim();
          ob.appendChild(s);
          if (isSel) {
            const c = document.createElement("span");
            c.className = "vinco-cselect-check";
            c.textContent = "✓";
            ob.appendChild(c);
          }
          ob.addEventListener("click", (oev) => {
            oev.stopPropagation();
            if (opt.disabled) return;
            sel.value = opt.value;
            syncTrig(sel);
            closeAll();
            sel.dispatchEvent(new Event("change", { bubbles: true }));
          });
          m.appendChild(ob);
        });
        wrap.classList.add("is-open");
        btn.setAttribute("aria-expanded", "true");
        m.classList.add("is-open");
        window.__vincoBotsCselectActive = { wrap, sel, btn };
        reposition();
      });
    });
  }

  document.addEventListener("DOMContentLoaded", async () => {
    setupMobileSidebarDrawer();
    setupBotCustomSelects(document.body);
    bindEvents();
    await loadAllState();
    state.previewTimer = setInterval(() => {
      if (state.workstationSession) refreshWorkstationPreview();
    }, 3500);
  });
})();

/**
 * NEXUS Virtual Office - Continuous Multi-Floor Building & Face-to-Face 6-Seat Controller
 * 1) 엘리베이터 계단 제거 완료 (assets/maple-gm-office.svg 평탄화 슬래브)
 * 2) 좌석 배치는 앞면(뒷줄)과 뒷면(앞줄)이 서로 마주보는 총 6자리 기본 구성
 * 3) 한 층의 자리(좌석) 수를 추가(＋)/제거(－)할 수 있는 기능 지원
 * 4) 자리가 없는 캐릭터는 자동으로 다른 층(2F -> 3F -> 4F...)의 빈자리로 순차 배치
 * 5) 맨 아래가 1층(1F)부터 위로 순차 상승하는 일체형 빌딩 구조 & 선택 층 중앙 정렬 & 드래그 앤 드롭 지원
 */
(() => {
  'use strict';

  const sceneCard = document.getElementById('officeSceneCard');
  const viewportEl = document.getElementById('maple2dViewport');
  const towerStackEl = document.getElementById('mapleTowerStack');
  if (!sceneCard || !viewportEl || !towerStackEl) return;

  const CLI_LABELS = {
    claude: 'Claude Code (claude)',
    antigravity: 'Google Antigravity (agy · 계정1)',
    antigravity_sdk: 'Antigravity SDK (구독·로컬 $0)',
    gemini: 'Google Gemini 2 (gemini · 계정2)',
    openai: 'OpenAI Codex (codex)',
    grok: 'xAI Grok (grok)'
  };
  const CLI_SHORT = {
    claude: 'Claude',
    antigravity: 'Antigravity',
    antigravity_sdk: 'AGY SDK',
    gemini: 'Gemini 2',
    openai: 'Codex',
    grok: 'Grok'
  };
  try {
    const dynSlots = JSON.parse(localStorage.getItem('nexus-cli-slots-v1') || 'null');
    if (Array.isArray(dynSlots)) {
      dynSlots.forEach(s => {
        if (s && s.key) {
          if (s.label) CLI_LABELS[s.key] = s.label;
          if (s.short) CLI_SHORT[s.key] = s.short;
        }
      });
    }
  } catch (_) { }

  const ROLE_STORAGE_KEY = 'nexus-triad-roles-v1';
  function loadLocalRoles() {
    try {
      const parsed = JSON.parse(localStorage.getItem(ROLE_STORAGE_KEY) || 'null');
      if (parsed && parsed.head && parsed.builder && parsed.reviewer) return parsed;
    } catch (_) { }
    return { head: 'claude', builder: 'antigravity', sub_builder: 'gemini', reviewer: 'openai', researcher: 'grok' };
  }
  let currentRoles = loadLocalRoles();

  // ==========================================================================
  // [1] 5색 3/4 치비 회전의자(뒤) + 캐릭터 착석(sit) + 대형 역방향 모니터·무서랍 책상(앞) 수평 중앙(50%) 대칭 배치
  //   - 단일 책상 실가시 폭: 11.20% (134.4px / 1200px)
  //   - 최대 수용 7석: 7 * 11.20% + 6 * 0.80% = 83.20% -> 좌측 여백 8.40% (100.8px) / 우측 여백 8.40% (100.8px), 정중앙 50.00%
  //   - 기본 5석: 5 * 11.20% + 4 * 2.50% = 66.00% -> 좌측 여백 17.00% (204.0px) / 우측 여백 17.00% (204.0px), 정중앙 50.00%
  // ==========================================================================
  const SEAT_CHAIR_COLORS = ['blue', 'orange', 'green', 'purple', 'red', 'blue', 'orange', 'purple'];
  const SEAT_DESK_SIDES = ['right', 'left', 'right', 'left', 'right', 'left', 'right', 'left'];
  const VISIBLE_DESK_WIDTH_PCT = 11.20;

  const DEFAULT_SEATS_PER_FLOOR = 5;
  const MIN_SEATS_PER_FLOOR = 1;
  const MAX_SEATS_PER_FLOOR = 8;

  let floors = [];

  function isGroundFloor(floorId) {
    if (Array.isArray(floors) && floors.length > 0) {
      return floors[0].id === floorId;
    }
    return floorId === 1;
  }

  function getFloorOrderNumber(floorId) {
    if (Array.isArray(floors) && floors.length > 0) {
      const idx = floors.findIndex(f => f.id === floorId);
      if (idx >= 0) return idx + 1;
    }
    return Math.max(1, Number(floorId) || 1);
  }

  function buildFloorSeatsForCount(rawCount, floorId = 1) {
    const count = Math.max(MIN_SEATS_PER_FLOOR, Math.min(MAX_SEATS_PER_FLOOR, Number(rawCount) || DEFAULT_SEATS_PER_FLOOR));
    const halfDesk = VISIBLE_DESK_WIDTH_PCT / 2; // 5.60%
    const seatYPct = isGroundFloor(floorId) ? 78.51 : 80.67;
    const colorKo = { blue: '파란', orange: '주황', green: '초록', purple: '보라', red: '빨간' };

    let deskCenters = [];
    if (count === 1) {
      deskCenters = [50.0];
    } else {
      const gapPct = count >= 8 ? 0.35 : count >= 7 ? 0.80 : count === 6 ? 1.50 : count === 5 ? 2.50 : 3.20;
      const totalGroupWidth = count * VISIBLE_DESK_WIDTH_PCT + (count - 1) * gapPct;
      const startLeftPct = 50.0 - totalGroupWidth / 2;
      deskCenters = Array.from({ length: count }, (_, i) =>
        Number((startLeftPct + halfDesk + i * (VISIBLE_DESK_WIDTH_PCT + gapPct)).toFixed(2))
      );
    }

    return deskCenters.map((dx, i) => {
      const chairColor = SEAT_CHAIR_COLORS[i % SEAT_CHAIR_COLORS.length];
      const deskSide = SEAT_DESK_SIDES[i % SEAT_DESK_SIDES.length];
      const isRightSide = deskSide === 'right';
      const xPct = Number((dx + (isRightSide ? -2.1 : 2.1)).toFixed(2));
      const chairXPct = Number((dx + (isRightSide ? -2.6 : 2.6)).toFixed(2));
      return {
        xPct,
        chairXPct,
        deskXPct: dx,
        yPct: seatYPct,
        chairColor,
        deskSide,
        facing: 'front',
        flip: isRightSide,
        podGroup: i + 1,
        label: `${i + 1}번석 · ${colorKo[chairColor] || ''} 의자 (모니터 ${isRightSide ? '우측' : '좌측'})`
      };
    });
  }

  const MASTER_SEAT_CATALOG = buildFloorSeatsForCount(MAX_SEATS_PER_FLOOR, 2);

  const DEFAULT_TEAM_PLAQUES_BY_FLOOR = {
    1: 'R&D팀',
    2: '디자인팀',
    3: '개발팀',
    4: 'QA팀',
    5: '마케팅팀',
    6: '경영지원팀'
  };

  function getZoneBadgeLabel(fl) {
    if (fl && (fl.isExecutive || fl.id === 6)) return 'TOP';
    const ord = fl ? getFloorOrderNumber(fl.id) : 1;
    return `T${String(ord).padStart(2, '0')}`;
  }

  function getDefaultTeamPlaque(floorId) {
    const liveTeams = window.NEXUS_TEAMS_SUMMARY?.teams;
    if (Array.isArray(liveTeams) && liveTeams.length) {
      const byFloor = liveTeams.find(t => (parseInt(String(t?.floor || ''), 10) || -1) === floorId);
      if (byFloor?.name) return String(byFloor.name).trim();
      const idx = floorId - 1;
      if (idx >= 0 && idx < liveTeams.length && liveTeams[idx]?.name) {
        return String(liveTeams[idx].name).trim();
      }
    }
    return DEFAULT_TEAM_PLAQUES_BY_FLOOR[floorId] || `신규 팀 구역 #${floorId}`;
  }

  function resolveFloorTeamPlaque(fl) {
    if (!fl) return '전담 팀 구역';
    if (fl.customPlaqueSet && fl.teamPlaque) return String(fl.teamPlaque).trim();
    return String(fl.teamPlaque || getDefaultTeamPlaque(fl.id)).trim();
  }

  function getFloorSurfaceYPct(floorId) {
    return isGroundFloor(floorId) ? 85.4 : 87.1;
  }

  function renderChairBgHtml(slot, floorId) {
    const floorY = getFloorSurfaceYPct(floorId);
    const side = slot.deskSide === 'right' ? 'right' : 'left';
    return `
      <div class="maple-seat-chair-bg" style="left:${slot.chairXPct || slot.xPct}%;top:${(floorY - 0.54).toFixed(2)}%">
        <img src="assets/chair-${slot.chairColor || 'blue'}-${side}.png?v=triad97" alt="" />
      </div>
    `;
  }

  function renderDeskFgHtml(slot, seatIdx, floorId) {
    const floorY = getFloorSurfaceYPct(floorId);
    return `
      <div class="maple-seat-desk-fg" style="left:${slot.deskXPct || slot.xPct}%;top:${(floorY + 0.54).toFixed(2)}%">
        <img src="assets/desk-fg-${slot.deskSide || 'left'}.png?v=triad97" alt="책상 #${seatIdx + 1}" />
      </div>
    `;
  }

  // ==========================================================================
  // [2] 팀 구역(Floors) · 구역별 좌석 수(seatCount) · 나무 현판 팀명 · 중간 삽입 및 순서 이동 관리
  // ==========================================================================
  const FLOORS_STORAGE_KEY = 'nexus-office-floors-v11';
  const PLACEMENT_STORAGE_KEY = 'nexus-office-5seat-placements-v11';

  function loadFloors() {
    try {
      const parsed = JSON.parse(localStorage.getItem(FLOORS_STORAGE_KEY) || 'null');
      if (Array.isArray(parsed) && parsed.length && parsed.every(f => Number.isInteger(f.id))) {
        return parsed.map(f => ({
          ...f,
          name: String(f.name || f.teamPlaque || getDefaultTeamPlaque(f.id)).trim(),
          teamPlaque: String(f.teamPlaque || getDefaultTeamPlaque(f.id)).trim(),
          customPlaqueSet: Boolean(f.customPlaqueSet),
          isExecutive: Boolean(f.isExecutive || f.id === 6),
          seatCount: Math.max(MIN_SEATS_PER_FLOOR, Math.min(MAX_SEATS_PER_FLOOR, Number(f.seatCount) || (f.id === 6 ? 3 : DEFAULT_SEATS_PER_FLOOR)))
        }));
      }
    } catch (_) { }
    return [
      { id: 1, name: 'R&D팀 구역', teamPlaque: getDefaultTeamPlaque(1), customPlaqueSet: false, description: 'R&D팀 전담 구역 · 입체 착석 5석', seatCount: 5 },
      { id: 2, name: '디자인팀 구역', teamPlaque: getDefaultTeamPlaque(2), customPlaqueSet: false, description: '디자인팀 전담 구역 · 입체 착석 5석', seatCount: 5 },
      { id: 3, name: '개발팀 구역', teamPlaque: getDefaultTeamPlaque(3), customPlaqueSet: false, description: '개발팀 전담 구역 · 입체 착석 8석', seatCount: 8 },
      { id: 4, name: 'QA팀 구역', teamPlaque: getDefaultTeamPlaque(4), customPlaqueSet: false, description: 'QA팀 전담 구역 · 입체 착석 5석', seatCount: 5 },
      { id: 5, name: '마케팅팀 구역', teamPlaque: getDefaultTeamPlaque(5), customPlaqueSet: false, description: '마케팅팀 전담 구역 · 입체 착석 5석', seatCount: 5 },
      { id: 6, name: '경영지원팀', teamPlaque: '경영지원팀', customPlaqueSet: true, isExecutive: true, description: '최상위 경영지원팀 · 입체 착석 3석', seatCount: 3 }
    ];
  }
  floors = loadFloors();
  let activeFloorId = floors[0]?.id || 1;

  function saveFloors() {
    try { localStorage.setItem(FLOORS_STORAGE_KEY, JSON.stringify(floors)); } catch (_) { }
  }

  function getFloorSeats(floorId) {
    const fl = floors.find(f => f.id === floorId);
    const count = fl ? fl.seatCount : DEFAULT_SEATS_PER_FLOOR;
    return buildFloorSeatsForCount(count, floorId);
  }

  function getActiveCharIds() {
    const studioList = Array.isArray(window.modularAgents) && window.modularAgents.length
      ? window.modularAgents
      : [];
    if (studioList.length) return studioList.map(a => a.id);
    return ['01', '02', '03', '04', '05'];
  }

  function loadSavedPlacements() {
    try {
      const parsed = JSON.parse(localStorage.getItem(PLACEMENT_STORAGE_KEY) || 'null');
      if (parsed && typeof parsed === 'object' && Object.keys(parsed).length >= 1) return parsed;
    } catch (_) { }
    const def = {};
    const cids = getActiveCharIds();
    cids.forEach((idStr, idx) => {
      const floorId = Math.floor(idx / DEFAULT_SEATS_PER_FLOOR) + 1;
      const seatIndex = idx % DEFAULT_SEATS_PER_FLOOR;
      def[idStr] = { floorId, seatIndex };
    });
    return def;
  }
  let charPlacements = loadSavedPlacements();

  function savePlacements() {
    try { localStorage.setItem(PLACEMENT_STORAGE_KEY, JSON.stringify(charPlacements)); } catch (_) { }
  }

  function rebalanceOverflowCharacters(preferredCharId = null) {
    // Keep user-arranged team zone order in `floors` intact (do NOT sort by numeric id)
    const occupied = new Set();
    const displacedCharIds = [];

    const allCharIds = getActiveCharIds();
    if (preferredCharId && allCharIds.includes(preferredCharId)) {
      allCharIds.splice(allCharIds.indexOf(preferredCharId), 1);
      allCharIds.unshift(preferredCharId);
    }

    for (const cid of allCharIds) {
      const p = charPlacements[cid];
      const fl = floors.find(f => f.id === p?.floorId);
      const maxSeats = fl ? fl.seatCount : 0;
      if (!fl || typeof p.seatIndex !== 'number' || p.seatIndex < 0 || p.seatIndex >= maxSeats) {
        displacedCharIds.push(cid);
        continue;
      }
      const key = `${fl.id}:${p.seatIndex}`;
      if (occupied.has(key)) {
        displacedCharIds.push(cid);
      } else {
        occupied.add(key);
      }
    }

    const movedLog = [];
    for (const cid of displacedCharIds) {
      let placed = false;
      for (const fl of floors) {
        for (let s = 0; s < fl.seatCount; s++) {
          const key = `${fl.id}:${s}`;
          if (!occupied.has(key)) {
            occupied.add(key);
            charPlacements[cid] = { floorId: fl.id, seatIndex: s };
            movedLog.push(`#${cid}→${fl.id}층(${s + 1}번석)`);
            placed = true;
            break;
          }
        }
        if (placed) break;
      }
      if (!placed) {
        const nextId = Math.max(0, ...floors.map(f => f.id)) + 1;
        const newFl = {
          id: nextId,
          name: `${nextId}층`,
          teamPlaque: getDefaultTeamPlaque(nextId),
          customPlaqueSet: false,
          description: `자동 확장 오피스 · 입체 착석 ${DEFAULT_SEATS_PER_FLOOR}석`,
          seatCount: DEFAULT_SEATS_PER_FLOOR
        };
        floors.push(newFl);
        occupied.add(`${nextId}:0`);
        charPlacements[cid] = { floorId: nextId, seatIndex: 0 };
        movedLog.push(`#${cid}→${nextId}층(1번석 신설)`);
      }
    }

    saveFloors();
    savePlacements();
    return movedLog;
  }

  rebalanceOverflowCharacters();

  function findNearestSeatOnFloor(floorId, xPct, yPct) {
    const seats = getFloorSeats(floorId);
    let bestIdx = 0;
    let bestDist = Infinity;
    seats.forEach((s, idx) => {
      const dx = s.xPct - xPct;
      const dy = (s.yPct - yPct) * 1.4;
      const d = Math.hypot(dx, dy);
      if (d < bestDist) {
        bestDist = d;
        bestIdx = idx;
      }
    });
    return { index: bestIdx, dist: bestDist, slot: seats[bestIdx] || MASTER_SEAT_CATALOG[0] };
  }

  function getAgentAvatarSvg(studioAgent, view = 'front', options = {}) {
    if (studioAgent && window.CharacterEngine && typeof window.CharacterEngine.render === 'function') {
      const stance = options.stance || studioAgent.mapleAnim || 'stand1';
      const animated = options.animated !== undefined
        ? options.animated
        : (!paused && Boolean(studioAgent.mapleAnimated));
      const flipped = options.flipped !== undefined
        ? options.flipped
        : Boolean(studioAgent.mapleFlipped);
      return window.CharacterEngine.render(studioAgent, { view, stance, animated, flipped });
    }
    return '';
  }

  function loadSavedCharAiMap() {
    try {
      return JSON.parse(localStorage.getItem('nexus-character-ai-configs-v1') || '{}') || {};
    } catch (_) {
      return {};
    }
  }

  async function persistOfficeCharAppearance(studioAgent) {
    if (!studioAgent) return;
    try {
      const saved = loadSavedCharAiMap();
      saved[studioAgent.id] = {
        ...(saved[studioAgent.id] || {}),
        id: studioAgent.id,
        name: studioAgent.name,
        floor: studioAgent.floor,
        dept: studioAgent.dept,
        triadRole: studioAgent.triadRole,
        cliProvider: studioAgent.cliProvider,
        mapleEquipped: studioAgent.mapleEquipped ? { ...studioAgent.mapleEquipped } : {},
        mapleAnim: studioAgent.mapleAnim || 'sit',
        officeStance: studioAgent.officeStance || studioAgent.mapleAnim || 'sit',
        mapleAnimated: Boolean(studioAgent.mapleAnimated),
        mapleFlipped: Boolean(studioAgent.mapleFlipped),
        hasOfficeFlipOverride: Boolean(studioAgent.hasOfficeFlipOverride),
        updatedAt: new Date().toISOString()
      };
      localStorage.setItem('nexus-character-ai-configs-v1', JSON.stringify(saved));
      await officeApiFetch('/ops/character-config', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ configs: saved })
      });
    } catch (_) { }
  }

  function buildAgentSpecsFromStudio() {
    const studioList = Array.isArray(window.modularAgents) && window.modularAgents.length
      ? window.modularAgents
      : [];
    const savedCharMap = loadSavedCharAiMap();

    const specs = [];
    studioList.forEach((sa, idx) => {
      const saved = charPlacements[sa.id] || { floorId: 1, seatIndex: 0 };
      const floorSeats = getFloorSeats(saved.floorId);
      const seatIdx = Math.min(Math.max(0, saved.seatIndex ?? 0), Math.max(0, floorSeats.length - 1));
      const slot = floorSeats[seatIdx] || MASTER_SEAT_CATALOG[0];

      const svCfg = savedCharMap[sa.id];
      if (svCfg) {
        if (svCfg.officeStance) sa.officeStance = svCfg.officeStance;
        if (svCfg.mapleAnim) sa.mapleAnim = svCfg.mapleAnim;
        if (svCfg.mapleAnimated !== undefined) sa.mapleAnimated = Boolean(svCfg.mapleAnimated);
        if (svCfg.mapleFlipped !== undefined) sa.mapleFlipped = Boolean(svCfg.mapleFlipped);
        if (svCfg.hasOfficeFlipOverride !== undefined) sa.hasOfficeFlipOverride = Boolean(svCfg.hasOfficeFlipOverride);
      }
      const effectiveFlip = sa.hasOfficeFlipOverride ? Boolean(sa.mapleFlipped) : Boolean(slot.flip);
      const effectiveSeatStance = sa.officeStance || ((sa.mapleAnim && sa.mapleAnim !== 'stand1') ? sa.mapleAnim : 'sit');

      const triadRole = sa.triadRole || (idx % 3 === 0 ? 'HEAD' : idx % 3 === 1 ? 'BUILDER' : 'REVIEWER');
      const orgRank = sa.orgRank || (triadRole === 'LEAD' || triadRole === 'HEAD' ? 'LEAD' : 'PART_LEAD');
      const rankBadge = orgRank === 'SECRETARY' ? '📋비서' : orgRank === 'LEAD' ? '👑총괄' : orgRank === 'STAFF' ? '👤사원' : '⭐파트장';
      const cliKey = sa.cliProvider || 'antigravity_sdk';
      const statusKey = triadRole === 'REVIEWER' ? 'review' : 'running';

      specs.push({
        id: sa.id === '01' ? 'head' : sa.id === '05' ? 'builder' : sa.id === '13' ? 'reviewer' : sa.id === '06' ? 'director' : `char_${sa.id}`,
        charId: sa.id,
        studioAgent: sa,
        triadRole,
        orgRank,
        name: sa.name,
        role: `${rankBadge} · ${triadRole}`,
        dept: `${sa.floor} · ${rankBadge} ${triadRole}`,
        cliKey,
        task: `${slot.label} · ${rankBadge} ${triadRole}`,
        statusKey,
        xPct: slot.xPct,
        yPct: slot.yPct,
        facing: slot.facing || 'front',
        flip: effectiveFlip,
        mapleAnim: effectiveSeatStance,
        mapleAnimated: Boolean(sa.mapleAnimated),
        seatIndex: seatIdx,
        seatLabel: slot.label,
        floorId: saved.floorId || 1
      });
    });
    return specs;
  }

  let agentSpecs = buildAgentSpecsFromStudio();
  let selectedAgentId = agentSpecs[0]?.id || 'head';

  let paused = false;
  let currentZoom = 1;
  let thinkingAgentId = null;
  let parallelThinkingAgentIds = new Set();
  let officeBubbleOpen = false;
  const agentChatState = {};
  const agentExchangesState = {};
  const agentVoiceTurnsState = {};
  const activeCollabBubbles = {}; // charId -> { text, isSender }
  let activeSpeakingCharId = null;
  let preGatherPlacementsSnapshot = null;

  function closeSpeechBubble() {
    officeBubbleOpen = false;
    speechBubbleEl?.classList.add('is-hidden');
  }

  const CROWN_SVG = '<span class="actor-crown-mark" title="지휘 상관 (총괄·파트장·부하 보유)"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M3 18h18l-2-10-5 4-2-6-2 6-5-4-2 10Z"/></svg></span>';

  function getRelInfo(charId) {
    const roster = window.VINCO_RELATIONSHIPS?.roster || {};
    return roster[String(charId).padStart(2, '0')] || null;
  }

  window.addEventListener('vinco:dialogue-turn', (ev) => {
    const det = ev.detail || {};
    activeSpeakingCharId = det.done ? null : (det.activeAgentId ? String(det.activeAgentId).padStart(2, '0') : null);
    towerStackEl?.querySelectorAll('.maple-seat-collab-bubble').forEach(b => {
      b.classList.toggle('is-speaking-now', Boolean(activeSpeakingCharId && b.dataset.charId === activeSpeakingCharId));
    });
    document.querySelectorAll('#bubbleExchangesContainer .collab-exchange-row').forEach(r => {
      r.classList.toggle('is-active-voice', Boolean(activeSpeakingCharId && r.dataset.charId === activeSpeakingCharId));
    });
  });

  window.addEventListener('nexus:relationships-updated', () => {
    agentSpecs = buildAgentSpecsFromStudio();
    buildOffice();
    renderFloorAgents();
    centerSelectedFloorInView(false);
  });

  const floorSwitcher = document.getElementById('floorSwitcher');
  const teamList = document.getElementById('teamList');
  const selectedAgentPanel = document.getElementById('selectedAgent');
  const summonCharSelect = document.getElementById('summonCharSelect');
  const btnSummonChar = document.getElementById('btnSummonChar');
  const btnRemoveFloorSeat = document.getElementById('btnRemoveFloorSeat');
  const btnAddFloorSeat = document.getElementById('btnAddFloorSeat');
  const floorSeatCapacityLabel = document.getElementById('floorSeatCapacityLabel');

  const speechBubbleEl = document.getElementById('officeSpeechBubble');
  const bubbleRolePillEl = document.getElementById('bubbleRolePill');
  const bubbleAgentNameEl = document.getElementById('bubbleAgentName');
  const bubbleMessageTextEl = document.getElementById('bubbleMessageText');
  const bubbleAskFormEl = document.getElementById('bubbleAskForm');
  const bubbleAskInputEl = document.getElementById('bubbleAskInput');
  const bubbleAskSendEl = document.getElementById('bubbleAskSend');
  const bubbleCloseBtnEl = document.getElementById('bubbleCloseBtn');

  function activeFloor() {
    return floors.find(f => f.id === activeFloorId) || floors[0];
  }

  function adjustFloorSeatCount(floorId, delta) {
    const fl = floors.find(f => f.id === floorId);
    if (!fl) return;
    const prevCount = fl.seatCount;
    const nextCount = Math.max(MIN_SEATS_PER_FLOOR, Math.min(MAX_SEATS_PER_FLOOR, prevCount + delta));
    const note = document.getElementById('floorActionFeedback');

    if (nextCount === prevCount) {
      if (note) {
        note.textContent = delta > 0
          ? `⚠️ 우측 책장 침범 및 책상 겹침 없이 한 층 가로폭에는 최대 ${MAX_SEATS_PER_FLOOR}석까지 배치할 수 있습니다.`
          : `⚠️ 한 층에는 최소 ${MIN_SEATS_PER_FLOOR}석 이상이 필요합니다.`;
      }
      return;
    }

    fl.seatCount = nextCount;
    fl.description = `${fl.name} 오피스 · 일렬 착석 ${nextCount}석`;
    const movedLog = rebalanceOverflowCharacters();
    agentSpecs = buildAgentSpecsFromStudio();
    renderFloorSwitcher();
    buildOffice();
    renderFloorAgents();

    if (note) {
      if (movedLog.length) {
        note.textContent = `🪑 ${fl.name} 좌석을 ${prevCount}석 → ${nextCount}석으로 변경했습니다. 자리가 부족해진 직원(${movedLog.join(', ')})을 다른 층 빈자리로 자동 이동했습니다!`;
      } else {
        note.textContent = `🪑 ${fl.name} 좌석을 ${prevCount}석 → ${nextCount}석으로 변경했습니다.`;
      }
    }
  }

  btnRemoveFloorSeat?.addEventListener('click', () => adjustFloorSeatCount(activeFloorId, -1));
  btnAddFloorSeat?.addEventListener('click', () => adjustFloorSeatCount(activeFloorId, +1));

  let programmaticScrollUntil = 0;
  let lastAppliedPadTop = -1;
  let lastAppliedPadBottom = -1;

  function updateViewportVerticalPadding() {
    if (!viewportEl || !towerStackEl) return;
    const vpH = viewportEl.clientHeight || 720;
    const firstSec = towerStackEl.querySelector('.maple-floor-section.is-floor-1f')
      || towerStackEl.querySelector('.maple-floor-section');
    const topSec = towerStackEl.querySelector('.maple-floor-section');
    const firstSecH = firstSec
      ? ((firstSec.offsetHeight || 0) * currentZoom || firstSec.getBoundingClientRect().height)
      : vpH * 0.52;
    const topSecH = topSec
      ? ((topSec.offsetHeight || 0) * currentZoom || topSec.getBoundingClientRect().height)
      : vpH * 0.55;

    const minVisualMargin = Math.max(110, Math.round(vpH * 0.22));
    const neededTopForCenter = Math.ceil((vpH - topSecH) / 2) + 28;
    const neededBottomForCenter = Math.ceil((vpH - firstSecH) / 2) + 28;
    const zoomExtraBottom = currentZoom > 1 ? Math.ceil((currentZoom - 1) * (towerStackEl.offsetHeight || 0)) : 0;

    const padTop = Math.max(minVisualMargin, neededTopForCenter);
    const padBottom = Math.max(minVisualMargin, neededBottomForCenter) + zoomExtraBottom;

    if (padTop === lastAppliedPadTop && padBottom === lastAppliedPadBottom) return;
    lastAppliedPadTop = padTop;
    lastAppliedPadBottom = padBottom;

    if (typeof viewportEl.style?.setProperty === 'function') {
      viewportEl.style.setProperty('--office-vp-pad-top', `${padTop}px`);
      viewportEl.style.setProperty('--office-vp-pad-bottom', `${padBottom}px`);
    } else if (viewportEl.style) {
      viewportEl.style['--office-vp-pad-top'] = `${padTop}px`;
      viewportEl.style['--office-vp-pad-bottom'] = `${padBottom}px`;
    }
  }

  function centerSelectedFloorInView(smooth = true) {
    updateViewportVerticalPadding();
    const targetSection = towerStackEl.querySelector(`.maple-floor-section[data-floor-id="${activeFloorId}"]`);
    if (!targetSection || !viewportEl) return;
    const reducedMotion = Boolean(window.matchMedia?.('(prefers-reduced-motion: reduce)')?.matches);
    const useSmooth = Boolean(smooth && !reducedMotion);
    programmaticScrollUntil = Date.now() + (useSmooth ? 640 : 140);
    const vpRect = viewportEl.getBoundingClientRect();
    const secRect = targetSection.getBoundingClientRect();
    if (vpRect.height && secRect.height) {
      const currentDelta = (secRect.top + secRect.height / 2) - (vpRect.top + vpRect.height / 2);
      const maxScroll = Math.max(0, viewportEl.scrollHeight - viewportEl.clientHeight);
      const targetScrollTop = Math.max(0, Math.min(maxScroll, viewportEl.scrollTop + currentDelta));
      if (useSmooth) {
        viewportEl.scrollTo({
          top: targetScrollTop,
          behavior: 'smooth'
        });
      } else {
        viewportEl.scrollTop = targetScrollTop;
      }
    } else {
      const viewH = viewportEl.clientHeight;
      const secTop = targetSection.offsetTop * currentZoom;
      const secH = targetSection.offsetHeight * currentZoom;
      const fallbackTop = Math.max(0, secTop - (viewH - secH) / 2);
      if (useSmooth) {
        viewportEl.scrollTo({ top: fallbackTop, behavior: 'smooth' });
      } else {
        viewportEl.scrollTop = fallbackTop;
      }
    }
    setTimeout(updateSpeechBubblePosition, useSmooth ? 360 : 20);
  }

  function resolveNametagRoleTitle(spec, rankKey, savedCharMap = null, floorObj = null) {
    const cid = String(spec?.charId || '').trim();
    const svCfg = savedCharMap?.[cid] || {};
    const liveTeams = Array.isArray(window.NEXUS_TEAMS_SUMMARY?.teams) ? window.NEXUS_TEAMS_SUMMARY.teams : [];
    const matchedTeam = liveTeams.find(t => Array.isArray(t.member_ids) && t.member_ids.includes(cid));
    const tid = String(spec?.studioAgent?.teamId || svCfg.teamId || matchedTeam?.id || '').trim();
    const tShortMap = {
      'team-mgmt': '경영지원',
      'team-rnd': 'R&D',
      'team-design': '디자인',
      'team-core': '개발',
      'team-qa': 'QA',
      'team-marketing': '마케팅'
    };
    const plaqueFallback = floorObj ? String(resolveFloorTeamPlaque(floorObj) || '').replace(/팀$/, '').trim() : '';
    const teamShort = tShortMap[tid]
      || String(spec?.studioAgent?.teamName || svCfg.teamName || matchedTeam?.name || '').replace(/팀$/, '').trim()
      || plaqueFallback;
    if (rankKey === 'SECRETARY') return `${teamShort || '경영지원'} 전담비서`;
    if (rankKey === 'LEAD') return `${teamShort ? `${teamShort} ` : ''}총괄팀장`;

    const rankSuffix = rankKey === 'STAFF' ? '사원' : '파트장';
    const roleId = String(spec?.triadRole || '').toUpperCase();
    const taskByTeamRole = {
      'team-rnd': {
        PART_RESEARCH: '리서치',
        PART_STRUCTURE: '기획·설계',
        PART_BUILD: '스펙·문서'
      },
      'team-design': {
        PART_RESEARCH: 'UX·IA',
        PART_STRUCTURE: '토큰·시스템',
        PART_BUILD: 'UI·QA'
      },
      'team-core': {
        PART_REVERSE_ENGINEER: 'REA 역공학',
        PART_STRUCTURE: rankKey === 'STAFF' ? '데이터·API' : '아키텍처',
        PART_BOOKING_ENGINE: '예약·요금',
        PART_GEO_SEARCH_FILTER: '지도·필터',
        PART_BUILD: '핵심구현'
      },
      'team-qa': {
        PART_RESEARCH: '기능·회귀',
        PART_STRUCTURE: '자동화·성능',
        PART_BUILD: '판정·리포트'
      },
      'team-marketing': {
        PART_RESEARCH: '트렌드·조사',
        PART_STRUCTURE: '캠페인·기획',
        PART_BUILD: '카피·콘텐츠'
      },
      'team-mgmt': {
        PART_RESEARCH: '현황·리스크',
        PART_STRUCTURE: '발주·기획',
        PART_BUILD: '경영보고'
      }
    };
    const mappedTask = taskByTeamRole[tid]?.[roleId];
    if (mappedTask) return `${mappedTask} ${rankSuffix}`;

    try {
      const prDoc = JSON.parse(localStorage.getItem('nexus-part-roles-v1') || 'null');
      const partsArr = prDoc?.by_team?.[tid]?.parts || prDoc?.parts || [];
      const foundPart = Array.isArray(partsArr) ? partsArr.find(p => String(p.id || '').toUpperCase() === roleId) : null;
      if (foundPart?.stage_label) {
        const cleanLbl = String(foundPart.stage_label).split('·')[0].trim();
        if (cleanLbl) return `${cleanLbl} ${rankSuffix}`;
      }
    } catch (_) { }
    return rankSuffix;
  }

  let lastBuiltFloorsHtml = '';

  function buildOffice() {
    agentSpecs = buildAgentSpecsFromStudio();
    const savedCharMap = loadSavedCharAiMap();

    const floorsAsc = [...floors];
    const floorsTopToBottom = [...floors].reverse();

    const floorsHtml = floorsTopToBottom.map(fl => {
      const assigned = agentSpecs.filter(a => {
        if (a.floorId !== fl.id) return false;
        const pState = a.studioAgent?.presenceState || getRelInfo(a.charId)?.presenceState || 'active';
        // Off-duty employees stay in waiting room unless actively participating in a live collaboration bubble
        if (pState === 'off_duty' && !activeCollabBubbles[a.charId]) return false;
        return true;
      });
      const isAct = fl.id === activeFloorId;
      const isFirstFloor = isGroundFloor(fl.id);
      const ord = getFloorOrderNumber(fl.id);
      const floorSeats = getFloorSeats(fl.id);
      const bgImgSrc = isFirstFloor
        ? 'assets/maple-office-floor-1f.png?v=triad99'
        : 'assets/maple-office-floor-upper.png?v=triad99';
      const floorTitleTxt = resolveFloorTeamPlaque(fl);
      const plaqueTeamTxt = floorTitleTxt;

      const chairsHtml = floorSeats.map(s => renderChairBgHtml(s, fl.id)).join('');
      const desksFgHtml = floorSeats.map((s, sIdx) => renderDeskFgHtml(s, sIdx, fl.id)).join('');
      const pinsHtml = floorSeats.map((s, sIdx) => `
        <div class="maple-2d-slot-pin" data-seat-idx="${sIdx}" style="left:${s.xPct}%;top:${s.yPct}%" title="${s.label}"></div>
      `).join('');

      const actorsHtml = assigned.map(spec => {
        const rel = getRelInfo(spec.charId);
        const pState = spec.studioAgent?.presenceState || rel?.presenceState || 'active';
        const isSleeping = pState === 'sleeping' && !activeCollabBubbles[spec.charId];
        const isHandRaised = Boolean(spec.studioAgent?.handRaised || rel?.handRaised);
        const isCommander = Boolean(
          spec.orgRank === 'LEAD' ||
          spec.orgRank === 'PART_LEAD' ||
          (rel && (rel.isCommander || (rel.subordinateIds && rel.subordinateIds.length > 0)))
        );
        const viewMode = spec.facing === 'back' ? 'back' : 'front';
        const effStance = isSleeping ? 'sit' : (spec.mapleAnim || 'sit');
        const svg = getAgentAvatarSvg(spec.studioAgent, viewMode, {
          stance: effStance,
          animated: !paused && !isSleeping && Boolean(spec.mapleAnimated),
          flipped: Boolean(spec.flip)
        });
        const petId = spec.studioAgent?.mapleEquipped?.pet;
        const petHtml = petId
          ? `<img src="character-images/images/pet/${petId}.png" alt="동행 펫" style="position:absolute;right:-21%;bottom:18%;width:31%;height:31%;object-fit:contain;image-rendering:pixelated;filter:drop-shadow(0 2px 3px rgba(0,0,0,0.3));pointer-events:none" onerror="this.style.display='none'" />`
          : '';
        const isSel = spec.id === selectedAgentId;
        const isThink = spec.id === thinkingAgentId || parallelThinkingAgentIds.has(spec.id);
        const dirBadge = effStance === 'sit' ? '의자 착석' : effStance;
        const flipLabel = spec.flip ? '우향' : '좌향';

        const collabInfo = activeCollabBubbles[spec.charId];
        const isActiveCollab = Boolean(collabInfo);
        const topStatusBadgeHtml = isHandRaised
          ? `<div class="actor-hand-badge" title="${spec.studioAgent?.handRaisedNote || rel?.handRaisedNote || '클릭하여 보고 확인'}">✋ 확인 대기</div>`
          : (isThink || isActiveCollab)
            ? `<div class="maple-2d-quest-bulb">💭</div>`
            : isSleeping
              ? `<div class="actor-sleep-badge">ZZZ · 휴식</div>`
              : '';

        const rankKey = String(spec.orgRank || 'PART_LEAD').toUpperCase();
        const rankLabel = resolveNametagRoleTitle(spec, rankKey, savedCharMap, fl);

        return `
          <div class="maple-2d-actor${isSel ? ' is-selected' : ''}${isThink ? ' is-thinking' : ''}${isSleeping ? ' is-sleeping' : ''}"
               data-agent-id="${spec.id}"
               data-char-id="${spec.charId}"
               data-floor-id="${fl.id}"
               style="left:calc(${spec.xPct}% - 3.2%);bottom:${(100 - spec.yPct).toFixed(2)}%;${paused ? 'animation-play-state:paused' : ''}"
               title="#${spec.charId} ${spec.name} · ${rankLabel} · ${spec.seatLabel} [${dirBadge} · ${flipLabel}] (좌클릭 말풍선 · 우클릭 상관/부하/취침 메뉴)">
            ${topStatusBadgeHtml}
            <div class="maple-2d-sprite" style="${paused ? 'animation:none' : ''}">${svg}${petHtml}</div>
            <div class="maple-2d-nametag">
              <span class="maple-2d-rank-line rank-${rankKey}">${rankLabel}</span>
              <span class="maple-2d-name-line">${spec.name}</span>
            </div>
          </div>
        `;
      }).join('');

      const safePlaqueHtml = plaqueTeamTxt.replace(/&/g, '&amp;').replace(/</g, '&lt;');
      const ascIdx = floorsAsc.findIndex(f => f.id === fl.id);
      const upFloor = ascIdx >= 0 && ascIdx < floorsAsc.length - 1 ? floorsAsc[ascIdx + 1] : null;
      const downFloor = ascIdx > 0 ? floorsAsc[ascIdx - 1] : null;
      const upTitle = (upFloor ? `위 구역: ${resolveFloorTeamPlaque(upFloor)} 이동` : '최상단 팀 구역입니다').replace(/"/g, '&quot;');
      const downTitle = (downFloor ? `아래 구역: ${resolveFloorTeamPlaque(downFloor)} 이동` : '1번(기준) 팀 구역입니다').replace(/"/g, '&quot;');
      const coolerNavHtml = `
        <div class="maple-cooler-floor-nav" role="group" aria-label="${floorTitleTxt} 위아래 팀 구역 이동">
          <button type="button" class="maple-cooler-nav-btn" data-cooler-target-floor="${upFloor ? upFloor.id : ''}" ${upFloor ? '' : 'disabled'} title="${upTitle}" aria-label="${upTitle}">
            <svg viewBox="0 0 16 16" aria-hidden="true"><path d="M8 2.8 14.2 12.6H1.8Z"/></svg>
          </button>
          <span class="maple-cooler-floor-pill" data-cooler-center-floor="${fl.id}" title="${safePlaqueHtml} (${fl.isExecutive || fl.id === 6 ? '최상위 경영지원팀' : `${ord}번 팀 구역`}) · 클릭 시 정중앙 정렬">${fl.isExecutive || fl.id === 6 ? 'TOP' : `T${ord}`}</span>
          <button type="button" class="maple-cooler-nav-btn" data-cooler-target-floor="${downFloor ? downFloor.id : ''}" ${downFloor ? '' : 'disabled'} title="${downTitle}" aria-label="${downTitle}">
            <svg viewBox="0 0 16 16" aria-hidden="true"><path d="M8 13.2 1.8 3.4h12.4Z"/></svg>
          </button>
        </div>
      `;

      return `
        <div class="maple-floor-section${isFirstFloor ? ' is-floor-1f' : ''}${isAct ? ' is-active-floor' : ''}" data-floor-id="${fl.id}">
          <div class="maple-wood-floor-sign" data-sign-kind="plaque" data-floor="${fl.id}" title="클릭하여 나무 현판 팀명 수정 (현재: ${safePlaqueHtml})">${safePlaqueHtml}</div>
          ${coolerNavHtml}
          <img src="${bgImgSrc}" alt="${safePlaqueHtml} 사무실 배경" class="maple-2d-bg" decoding="sync">
          <div class="maple-2d-layer" data-layer-floor="${fl.id}">
            ${chairsHtml}
            ${actorsHtml}
            ${desksFgHtml}
            ${pinsHtml}
          </div>
        </div>
      `;
    }).join('');

    if (towerStackEl.children.length > 0 && floorsHtml === lastBuiltFloorsHtml) {
      updateViewportVerticalPadding();
      return;
    }
    lastBuiltFloorsHtml = floorsHtml;
    towerStackEl.innerHTML = floorsHtml;
    updateViewportVerticalPadding();

    towerStackEl.querySelectorAll('.maple-cooler-nav-btn').forEach(navBtn => {
      navBtn.addEventListener('pointerdown', (ev) => ev.stopPropagation());
      navBtn.addEventListener('click', (ev) => {
        ev.stopPropagation();
        const targetFid = Number(navBtn.dataset.coolerTargetFloor);
        if (!targetFid || navBtn.disabled) return;
        closeSpeechBubble();
        activeFloorId = targetFid;
        renderFloorSwitcher();
        buildOffice();
        renderFloorAgents();
        centerSelectedFloorInView(true);
      });
    });

    towerStackEl.querySelectorAll('.maple-cooler-floor-pill').forEach(pillEl => {
      pillEl.addEventListener('pointerdown', (ev) => ev.stopPropagation());
      pillEl.addEventListener('click', (ev) => {
        ev.stopPropagation();
        const targetFid = Number(pillEl.dataset.coolerCenterFloor);
        if (!targetFid) return;
        closeSpeechBubble();
        if (targetFid !== activeFloorId) {
          activeFloorId = targetFid;
          renderFloorSwitcher();
          buildOffice();
          renderFloorAgents();
        }
        centerSelectedFloorInView(true);
      });
    });

    towerStackEl.querySelectorAll('[data-sign-kind="plaque"]').forEach(signEl => {
      signEl.addEventListener('click', (ev) => {
        ev.stopPropagation();
        if (signEl.querySelector('input')) return;
        const fid = Number(signEl.dataset.floor);
        const targetFl = floors.find(f => f.id === fid);
        if (!targetFl) return;
        activeFloorId = fid;
        const curVal = resolveFloorTeamPlaque(targetFl);
        const inp = document.createElement('input');
        inp.type = 'text';
        inp.className = 'maple-sign-inline-input';
        inp.value = curVal;
        inp.maxLength = 26;
        signEl.innerHTML = '';
        signEl.appendChild(inp);
        inp.focus();
        inp.select();

        let committed = false;
        const commitSign = () => {
          if (committed) return;
          committed = true;
          const nextTxt = inp.value.trim();
          targetFl.teamPlaque = nextTxt || getDefaultTeamPlaque(fid);
          targetFl.customPlaqueSet = Boolean(nextTxt);
          saveFloors();
          renderFloorSwitcher();
          buildOffice();
          renderFloorAgents();
          window.VincoVoice?.showToast?.(`[${targetFl.name}] 현판 팀명이 '${targetFl.teamPlaque}'(으)로 저장되었습니다.`, 2200);
        };
        inp.addEventListener('keydown', (ke) => {
          if (ke.key === 'Enter') {
            ke.preventDefault();
            commitSign();
          } else if (ke.key === 'Escape') {
            committed = true;
            buildOffice();
          }
        });
        inp.addEventListener('blur', commitSign);
      });
    });

    towerStackEl.querySelectorAll('.maple-floor-section').forEach(secEl => {
      secEl.addEventListener('click', (e) => {
        if (
          e.target.closest('.maple-2d-actor') ||
          e.target.closest('[data-sign-kind]') ||
          e.target.closest('.maple-cooler-floor-nav')
        ) return;
        closeSpeechBubble();
        const fid = Number(secEl.dataset.floorId);
        if (fid && fid !== activeFloorId) {
          activeFloorId = fid;
          renderFloorSwitcher();
          buildOffice();
          renderFloorAgents();
          centerSelectedFloorInView(true);
        } else if (fid) {
          centerSelectedFloorInView(true);
        }
      });
    });

    bindActorDragAndClick();

    const fl = activeFloor();
    const activeAssigned = agentSpecs.filter(a => a.floorId === activeFloorId);
    const floorName = document.getElementById('officeSceneLabel');
    if (floorName && fl) {
      const ordStr = String(getFloorOrderNumber(fl.id)).padStart(2, '0');
      floorName.textContent = `팀 구역 타워 (${floors.length}개 팀) · T${ordStr} [${resolveFloorTeamPlaque(fl)}] (${activeAssigned.length}/${fl.seatCount}석 착석)`;
    }
    if (floorSeatCapacityLabel && fl) {
      floorSeatCapacityLabel.textContent = `${fl.seatCount}석`;
    }
    renderWaitingRoomBar();
    updateSpeechBubblePosition();
  }

  function renderWaitingRoomBar() {
    const barEl = document.getElementById('officeWaitingRoomBar');
    const chipsEl = document.getElementById('officeWaitingRoomChips');
    if (!barEl || !chipsEl) return;
    const offDutyList = agentSpecs.filter(a => {
      const ps = a.studioAgent?.presenceState || getRelInfo(a.charId)?.presenceState || 'active';
      return ps === 'off_duty';
    });
    if (!offDutyList.length) {
      barEl.style.display = 'none';
      chipsEl.innerHTML = '';
      return;
    }
    barEl.style.display = 'flex';
    chipsEl.innerHTML = offDutyList.map(a => `
      <span class="waiting-room-chip">
        <span>#${a.charId} ${a.name} (${a.floorId}F)</span>
        <button type="button" data-return-cid="${a.charId}">좌석 복귀</button>
      </span>
    `).join('');
    chipsEl.querySelectorAll('[data-return-cid]').forEach(btn => {
      btn.addEventListener('click', async () => {
        const cid = btn.dataset.returnCid;
        if (cid && window.mutateRelationship) {
          await window.mutateRelationship({ action: 'set_presence', agent_id: cid, presence_state: 'active' });
        }
      });
    });
  }

  function gatherSubordinatesToBossFloor(bossCharId) {
    const bossSpec = agentSpecs.find(a => a.charId === bossCharId);
    const rel = getRelInfo(bossCharId);
    const subs = rel?.subordinateIds || [];
    if (!bossSpec || !subs.length) return;

    if (!preGatherPlacementsSnapshot) {
      preGatherPlacementsSnapshot = JSON.parse(JSON.stringify(charPlacements));
    }
    const targetFloorId = bossSpec.floorId;
    const fl = floors.find(f => f.id === targetFloorId);
    if (fl && fl.seatCount < Math.min(MAX_SEATS_PER_FLOOR, 1 + subs.length)) {
      fl.seatCount = Math.min(MAX_SEATS_PER_FLOOR, Math.max(fl.seatCount, 1 + subs.length));
    }

    const occupied = new Set([bossSpec.seatIndex]);
    subs.forEach(subCid => {
      let chosenSeat = 0;
      const cap = fl ? fl.seatCount : 6;
      for (let s = 0; s < cap; s++) {
        if (!occupied.has(s)) {
          chosenSeat = s;
          occupied.add(s);
          break;
        }
      }
      charPlacements[subCid] = { floorId: targetFloorId, seatIndex: chosenSeat };
    });
    rebalanceOverflowCharacters(bossCharId);
    activeFloorId = targetFloorId;
    agentSpecs = buildAgentSpecsFromStudio();
    renderFloorSwitcher();
    buildOffice();
    renderFloorAgents();
    centerSelectedFloorInView(true);
    window.VincoVoice?.showToast?.(`[#${bossCharId} ${bossSpec.name}] 직속 부하 ${subs.length}명을 ${targetFloorId}층으로 소집했습니다.`);
  }

  function restoreGatheredSubordinates() {
    if (!preGatherPlacementsSnapshot) {
      window.VincoVoice?.showToast?.('저장된 이전 좌석 스냅샷이 없습니다.');
      return;
    }
    Object.keys(preGatherPlacementsSnapshot).forEach(cid => {
      charPlacements[cid] = { ...preGatherPlacementsSnapshot[cid] };
    });
    preGatherPlacementsSnapshot = null;
    rebalanceOverflowCharacters();
    agentSpecs = buildAgentSpecsFromStudio();
    renderFloorSwitcher();
    buildOffice();
    renderFloorAgents();
    window.VincoVoice?.showToast?.('소집되었던 부하 직원들을 원래 층·좌석으로 복귀시켰습니다.');
  }

  function openActorContextMenu(spec, clientX, clientY) {
    const menuEl = document.getElementById('officeActorContextMenu');
    if (!menuEl || !spec) return;
    const rel = getRelInfo(spec.charId) || {};
    const subs = rel.subordinateIds || [];
    const curPresence = spec.studioAgent?.presenceState || rel.presenceState || 'active';
    const curEffort = spec.studioAgent?.effortLevel || rel.effortLevel || 'normal';
    const allowDel = spec.studioAgent?.allowDelegation !== undefined
      ? Boolean(spec.studioAgent.allowDelegation)
      : Boolean(rel.allowDelegation);
    const cfgBoss = spec.studioAgent?.bossId || rel.configuredBossId || '';

    const otherAgents = agentSpecs.filter(a => a.charId !== spec.charId);
    const myTeamSet = new Set(Array.isArray(rel.teamIds) ? rel.teamIds : []);
    const isSameTeam = (otherCharId) => {
      const oRel = getRelInfo(otherCharId);
      const oTeams = Array.isArray(oRel?.teamIds) ? oRel.teamIds : [];
      return oTeams.some(tid => myTeamSet.has(tid));
    };
    const sameTeamAgents = otherAgents.filter(a => isSameTeam(a.charId));
    const diffTeamAgents = otherAgents.filter(a => !isSameTeam(a.charId));
    const primaryTeamLbl = rel.primaryTeamName || (Array.isArray(rel.teamNames) && rel.teamNames[0]) || '소속 팀';
    const isSecSpec = spec.orgRank === 'SECRETARY';
    const teamBadgeTxt = Array.isArray(rel.teamNames) && rel.teamNames.length
      ? rel.teamNames.join(' · ')
      : (isSecSpec ? '대표 직속 · 전사 최상위 지휘' : (spec.studioAgent?.teamName || '독립'));

    const bossOpts = [
      `<option value="" ${!cfgBoss ? 'selected' : ''}>소속 팀 기본 계층 자동 (${rel.effectiveBossName || '최상위/없음'})</option>`,
      `<option value="__none__" ${cfgBoss === '__none__' ? 'selected' : ''}>직속 상관 없음 (독립)</option>`,
      ...(sameTeamAgents.length ? [
        `<optgroup label="같은 팀 동료 (${primaryTeamLbl})">`,
        ...sameTeamAgents.map(a => `<option value="${a.charId}" ${cfgBoss === a.charId ? 'selected' : ''}>#${a.charId} ${a.name} (${a.orgRank})</option>`),
        `</optgroup>`
      ] : []),
      ...(diffTeamAgents.length ? [
        `<optgroup label="타 팀 직원">`,
        ...diffTeamAgents.map(a => `<option value="${a.charId}" ${cfgBoss === a.charId ? 'selected' : ''}>#${a.charId} ${a.name} (${getRelInfo(a.charId)?.primaryTeamName || a.orgRank})</option>`),
        `</optgroup>`
      ] : [])
    ].join('');

    const subSameTeam = sameTeamAgents.filter(a => !subs.includes(a.charId));
    const subDiffTeam = diffTeamAgents.filter(a => !subs.includes(a.charId));
    const subCandidateOpts = [
      `<option value="">+ 부하로 묶을 직원 선택...</option>`,
      ...(subSameTeam.length ? [
        `<optgroup label="같은 팀 동료 (${primaryTeamLbl})">`,
        ...subSameTeam.map(a => `<option value="${a.charId}">#${a.charId} ${a.name} (${a.triadRole})</option>`),
        `</optgroup>`
      ] : []),
      ...(subDiffTeam.length ? [
        `<optgroup label="타 팀 직원">`,
        ...subDiffTeam.map(a => `<option value="${a.charId}">#${a.charId} ${a.name} (${getRelInfo(a.charId)?.primaryTeamName || a.triadRole})</option>`),
        `</optgroup>`
      ] : [])
    ].join('');

    menuEl.innerHTML = `
      <div class="ctx-menu-head" style="flex-direction:column;align-items:flex-start;gap:2px">
        <div style="display:flex;justify-content:space-between;width:100%;align-items:center;gap:6px">
          <strong>#${spec.charId} ${spec.name}</strong>
          <span style="font-size:10px;color:#0f6848;font-weight:700">${rel.isActingPartLead ? '파트장(대행)' : spec.orgRank} · 부하 ${subs.length}명</span>
        </div>
        <span style="font-size:9.5px;color:#475569">소속: ${teamBadgeTxt}${rel.effectiveBossId ? ` · 상관 #${rel.effectiveBossId} ${rel.effectiveBossName}` : ' · 팀 최고 지휘'}</span>
      </div>
      <div class="ctx-menu-field">
        <span>직속 상관 고르기</span>
        <select id="ctxBossSelect" class="studio-ai-select" style="height:28px;font-size:11px">${bossOpts}</select>
      </div>
      <div class="ctx-menu-field">
        <span>부하 직원 추가 고르기</span>
        <select id="ctxAddSubSelect" class="studio-ai-select" style="height:28px;font-size:11px">${subCandidateOpts}</select>
      </div>
      <label class="ctx-menu-btn" style="cursor:pointer">
        <span>부하에게 나눠 맡겨도 됨 (위임 허용)</span>
        <input type="checkbox" id="ctxAllowDelegationChk" ${allowDel ? 'checked' : ''}>
      </label>
      ${subs.length > 0 ? `
        <div class="ctx-menu-divider"></div>
        <button type="button" class="ctx-menu-btn" id="ctxBtnGatherSubs"><span>부하 모두 내 옆으로 붙이기 (${subs.length}명)</span><span>↗</span></button>
        <button type="button" class="ctx-menu-btn" id="ctxBtnRestoreSubs"><span>부하 모두 원래 자리로 떼어놓기</span><span>↺</span></button>
      ` : (preGatherPlacementsSnapshot ? `
        <div class="ctx-menu-divider"></div>
        <button type="button" class="ctx-menu-btn" id="ctxBtnRestoreSubs"><span>부하 모두 원래 자리로 떼어놓기</span><span>↺</span></button>
      ` : '')}
      <div class="ctx-menu-divider"></div>
      <div class="ctx-menu-field">
        <span>사고 노력도 (Effort)</span>
        <select id="ctxEffortSelect" class="studio-ai-select" style="height:28px;font-size:11px">
          <option value="normal" ${curEffort === 'normal' ? 'selected' : ''}>보통 (표준 응답)</option>
          <option value="high" ${curEffort === 'high' ? 'selected' : ''}>높음 (교차검증 강화)</option>
          <option value="max" ${curEffort === 'max' ? 'selected' : ''}>아주 높음 (심층 추론)</option>
        </select>
      </div>
      <button type="button" class="ctx-menu-btn" data-ctx-presence="active"><span>깨워두기 (근무 착석 유지)</span><span>${curPresence === 'active' ? '✓' : ''}</span></button>
      <button type="button" class="ctx-menu-btn" data-ctx-presence="sleeping"><span>재우기 (휴식 취침 ZZZ)</span><span>${curPresence === 'sleeping' ? '✓' : ''}</span></button>
      <button type="button" class="ctx-menu-btn" data-ctx-presence="off_duty"><span>대기실로 내보내기 (호출 시 자동 복귀)</span><span>${curPresence === 'off_duty' ? '✓' : ''}</span></button>
      <div class="ctx-menu-divider"></div>
      <button type="button" class="ctx-menu-btn" id="ctxToggleSecretaryRankBtn" style="color:${spec.orgRank === 'SECRETARY' ? '#b91c1c' : '#6d28d9'}">
        <span>${spec.orgRank === 'SECRETARY' ? '📋 전담 비서 직급 해제 (파트장 복귀)' : '📋 전담 비서(SECRETARY) 직급 지정'}</span>
        <span>${spec.orgRank === 'SECRETARY' ? '✕' : '＋'}</span>
      </button>
    `;

    if (menuEl.parentElement !== document.body) {
      document.body.appendChild(menuEl);
    }
    menuEl.style.visibility = 'hidden';
    menuEl.style.left = '0px';
    menuEl.style.top = '0px';
    menuEl.classList.add('is-open');

    const menuW = menuEl.offsetWidth || 280;
    const menuH = menuEl.offsetHeight || 460;
    const vw = window.innerWidth || document.documentElement.clientWidth || 1280;
    const vh = window.innerHeight || document.documentElement.clientHeight || 800;

    let nextX = clientX + 12;
    if (nextX + menuW + 12 > vw) {
      nextX = clientX - menuW - 12;
    }
    const clampX = Math.max(12, Math.min(vw - menuW - 12, nextX));
    const clampY = Math.max(12, Math.min(vh - menuH - 12, clientY));

    menuEl.style.left = `${Math.round(clampX)}px`;
    menuEl.style.top = `${Math.round(clampY)}px`;
    menuEl.style.visibility = 'visible';

    menuEl.querySelector('#ctxBossSelect')?.addEventListener('change', async (ev) => {
      const res = await window.mutateRelationship?.({ action: 'set_boss', agent_id: spec.charId, boss_id: ev.target.value });
      if (res && !res.ok && res.error) window.VincoVoice?.showToast?.(res.error, 3200);
      else if (res?.message) window.VincoVoice?.showToast?.(res.message, 2500);
      menuEl.classList.remove('is-open');
    });
    menuEl.querySelector('#ctxAddSubSelect')?.addEventListener('change', async (ev) => {
      const subId = ev.target.value;
      if (!subId) return;
      const res = await window.mutateRelationship?.({ action: 'add_subordinate', agent_id: spec.charId, subordinate_id: subId });
      if (res && !res.ok && res.error) window.VincoVoice?.showToast?.(res.error, 3200);
      else if (res?.message) window.VincoVoice?.showToast?.(res.message, 2500);
      menuEl.classList.remove('is-open');
    });
    menuEl.querySelector('#ctxAllowDelegationChk')?.addEventListener('change', async (ev) => {
      const res = await window.mutateRelationship?.({ action: 'set_delegation', agent_id: spec.charId, allow_delegation: ev.target.checked });
      if (res?.message) window.VincoVoice?.showToast?.(res.message, 2400);
    });
    menuEl.querySelector('#ctxEffortSelect')?.addEventListener('change', async (ev) => {
      const res = await window.mutateRelationship?.({ action: 'set_effort', agent_id: spec.charId, effort_level: ev.target.value });
      if (res?.message) window.VincoVoice?.showToast?.(res.message, 2400);
      menuEl.classList.remove('is-open');
    });
    menuEl.querySelector('#ctxBtnGatherSubs')?.addEventListener('click', () => {
      gatherSubordinatesToBossFloor(spec.charId);
      menuEl.classList.remove('is-open');
    });
    menuEl.querySelector('#ctxBtnRestoreSubs')?.addEventListener('click', () => {
      restoreGatheredSubordinates();
      menuEl.classList.remove('is-open');
    });
    menuEl.querySelectorAll('[data-ctx-presence]').forEach(btn => {
      btn.addEventListener('click', async () => {
        const nextP = btn.dataset.ctxPresence;
        const res = await window.mutateRelationship?.({ action: 'set_presence', agent_id: spec.charId, presence_state: nextP });
        if (res?.message) window.VincoVoice?.showToast?.(res.message, 2400);
        menuEl.classList.remove('is-open');
      });
    });
    menuEl.querySelector('#ctxToggleSecretaryRankBtn')?.addEventListener('click', async () => {
      const makeSec = spec.orgRank !== 'SECRETARY';
      if (window.VincoSecretary?.setEmployeeSecretaryRank) {
        await window.VincoSecretary.setEmployeeSecretaryRank(spec.charId, makeSec);
      } else {
        const res = await window.mutateRelationship?.({ action: 'set_rank', agent_id: spec.charId, org_rank: makeSec ? 'SECRETARY' : 'PART_LEAD' });
        if (res?.message) window.VincoVoice?.showToast?.(res.message, 2500);
      }
      menuEl.classList.remove('is-open');
    });
  }

  document.addEventListener('click', (ev) => {
    const menuEl = document.getElementById('officeActorContextMenu');
    if (
      menuEl &&
      menuEl.classList.contains('is-open') &&
      !menuEl.contains(ev.target) &&
      !ev.target?.closest?.('#vincoCselectPortalMenu, .vinco-cselect-menu')
    ) {
      menuEl.classList.remove('is-open');
    }
  });

  function bindActorDragAndClick() {
    towerStackEl.querySelectorAll('.maple-2d-actor').forEach(actorEl => {
      actorEl.addEventListener('pointerdown', onActorPointerDown);
      actorEl.addEventListener('contextmenu', (ev) => {
        ev.preventDefault();
        ev.stopPropagation();
        const aid = actorEl.dataset.agentId;
        const spec = agentSpecs.find(a => a.id === aid);
        if (spec) openActorContextMenu(spec, ev.clientX, ev.clientY);
      });
    });
  }

  function onActorPointerDown(e) {
    if (e.button !== 0 && e.pointerType === 'mouse') return;
    e.stopPropagation();

    const actorEl = e.currentTarget;
    const agentId = actorEl.dataset.agentId;
    const charId = actorEl.dataset.charId;
    const originFloorId = Number(actorEl.dataset.floorId);
    const originSeatIdx = charPlacements[charId]?.seatIndex ?? 0;
    const startX = e.clientX;
    const startY = e.clientY;
    let isDragging = false;
    let currentTargetFloorSection = actorEl.closest('.maple-floor-section');

    actorEl.setPointerCapture(e.pointerId);

    const onPointerMove = (moveEv) => {
      const dx = moveEv.clientX - startX;
      const dy = moveEv.clientY - startY;
      if (!isDragging && Math.hypot(dx, dy) > 5) {
        isDragging = true;
        actorEl.classList.add('is-dragging');
        towerStackEl.classList.add('is-dragging');
        speechBubbleEl?.classList.add('is-hidden');
      }
      if (!isDragging) return;

      const floorSections = Array.from(towerStackEl.querySelectorAll('.maple-floor-section'));
      let hoveredSection = currentTargetFloorSection;
      for (const sec of floorSections) {
        const r = sec.getBoundingClientRect();
        if (moveEv.clientY >= r.top && moveEv.clientY <= r.bottom) {
          hoveredSection = sec;
          break;
        }
      }

      floorSections.forEach(s => s.classList.toggle('is-drop-target', s === hoveredSection));
      if (hoveredSection && hoveredSection !== currentTargetFloorSection) {
        currentTargetFloorSection = hoveredSection;
        const targetLayer = hoveredSection.querySelector('.maple-2d-layer');
        if (targetLayer && actorEl.parentElement !== targetLayer) {
          targetLayer.appendChild(actorEl);
        }
      }

      if (currentTargetFloorSection) {
        const targetFloorId = Number(currentTargetFloorSection.dataset.floorId) || activeFloorId;
        const rect = currentTargetFloorSection.getBoundingClientRect();
        const rawXPct = ((moveEv.clientX - rect.left) / rect.width) * 100;
        const rawYPct = ((moveEv.clientY - rect.top) / rect.height) * 100;
        const clampedX = Math.max(5, Math.min(95, rawXPct));
        const clampedY = Math.max(15, Math.min(92, rawYPct));

        const nearest = findNearestSeatOnFloor(targetFloorId, clampedX, clampedY);
        currentTargetFloorSection.querySelectorAll('.maple-2d-slot-pin').forEach((pin, idx) => {
          pin.classList.toggle('is-snap-hover', idx === nearest.index);
        });

        actorEl.style.left = `calc(${nearest.slot.xPct}% - 3.2%)`;
        actorEl.style.bottom = `${(100 - nearest.slot.yPct).toFixed(2)}%`;
        actorEl.style.top = 'auto';
      }
    };

    const onPointerUp = (upEv) => {
      actorEl.removeEventListener('pointermove', onPointerMove);
      actorEl.removeEventListener('pointerup', onPointerUp);
      actorEl.removeEventListener('pointercancel', onPointerUp);
      try { actorEl.releasePointerCapture(upEv.pointerId); } catch (_) { }

      towerStackEl.classList.remove('is-dragging');
      towerStackEl.querySelectorAll('.maple-floor-section').forEach(s => s.classList.remove('is-drop-target'));
      towerStackEl.querySelectorAll('.maple-2d-slot-pin').forEach(p => p.classList.remove('is-snap-hover'));
      actorEl.classList.remove('is-dragging');

      if (!isDragging) {
        const clickedFloorId = Number(actorEl.dataset.floorId);
        const isSameAlreadyOpen = (selectedAgentId === agentId && officeBubbleOpen);
        if (clickedFloorId && clickedFloorId !== activeFloorId) {
          activeFloorId = clickedFloorId;
          renderFloorSwitcher();
          buildOffice();
          renderFloorAgents();
        }
        centerSelectedFloorInView(true);
        if (isSameAlreadyOpen) {
          closeSpeechBubble();
        } else {
          selectAgent(agentId, true);
        }
        return;
      }

      if (currentTargetFloorSection && charId) {
        const newFloorId = Number(currentTargetFloorSection.dataset.floorId) || activeFloorId;
        const rect = currentTargetFloorSection.getBoundingClientRect();
        const rawXPct = ((upEv.clientX - rect.left) / rect.width) * 100;
        const rawYPct = ((upEv.clientY - rect.top) / rect.height) * 100;
        const nearest = findNearestSeatOnFloor(newFloorId, rawXPct, rawYPct);

        const existingOccupant = Object.entries(charPlacements).find(
          ([otherCid, pos]) => otherCid !== charId && pos.floorId === newFloorId && pos.seatIndex === nearest.index
        );

        charPlacements[charId] = { floorId: newFloorId, seatIndex: nearest.index };
        if (existingOccupant) {
          const [otherCid] = existingOccupant;
          charPlacements[otherCid] = { floorId: originFloorId, seatIndex: originSeatIdx };
        }

        rebalanceOverflowCharacters(charId);

        const floorChanged = newFloorId !== activeFloorId;
        activeFloorId = newFloorId;
        selectedAgentId = agentId;
        closeSpeechBubble();

        renderFloorSwitcher();
        buildOffice();
        renderFloorAgents();
        selectAgent(agentId, false);
        if (floorChanged) centerSelectedFloorInView(true);

        const note = document.getElementById('floorActionFeedback');
        const spec = agentSpecs.find(a => a.id === agentId);
        if (note && spec) {
          const dirText = spec.facing === 'back' ? '뒷면 마주보기' : '앞면';
          note.textContent = `✋ #${charId} ${spec.name} 캐릭터를 ${newFloorId}층 [${spec.seatLabel} · ${dirText}] 좌석에 배치했습니다!`;
        }
      }
    };

    actorEl.addEventListener('pointermove', onPointerMove);
    actorEl.addEventListener('pointerup', onPointerUp);
    actorEl.addEventListener('pointercancel', onPointerUp);
  }

  function updateSpeechBubblePosition() {
    if (!speechBubbleEl) return;
    if (!officeBubbleOpen) {
      speechBubbleEl.classList.add('is-hidden');
      return;
    }
    const actorEl = towerStackEl.querySelector(`.maple-2d-actor[data-agent-id="${selectedAgentId}"]`);
    if (!actorEl) {
      speechBubbleEl.classList.add('is-hidden');
      return;
    }
    const cardRect = sceneCard.getBoundingClientRect();
    const actorRect = actorEl.getBoundingClientRect();
    if (!cardRect.width || !actorRect.width) return;

    const rawX = (actorRect.left + actorRect.width / 2) - cardRect.left;
    const rawY = actorRect.top - cardRect.top - 4;

    const minTopY = (sceneCard.querySelector('.scene-header-bar')?.offsetHeight || 48) + 18;
    const clampedX = Math.max(158, Math.min(cardRect.width - 158, rawX));
    const clampedY = Math.max(minTopY, Math.min(cardRect.height - 25, rawY));

    speechBubbleEl.classList.remove('is-hidden');
    speechBubbleEl.style.left = `${clampedX.toFixed(1)}px`;
    speechBubbleEl.style.top = `${clampedY.toFixed(1)}px`;
  }

  function syncActiveFloorFromScroll() {
    if (!viewportEl || Date.now() < programmaticScrollUntil) return;
    const sections = Array.from(towerStackEl.querySelectorAll('.maple-floor-section'));
    if (!sections.length) return;
    const vpRect = viewportEl.getBoundingClientRect();
    if (!vpRect.height) return;
    const vpCenterY = vpRect.top + vpRect.height / 2;

    let closestFloorId = activeFloorId;
    let bestDist = Infinity;
    for (const sec of sections) {
      const r = sec.getBoundingClientRect();
      const secCenterY = r.top + r.height / 2;
      const d = Math.abs(secCenterY - vpCenterY);
      if (d < bestDist) {
        bestDist = d;
        closestFloorId = Number(sec.dataset.floorId) || activeFloorId;
      }
    }

    if (closestFloorId && closestFloorId !== activeFloorId) {
      activeFloorId = closestFloorId;
      sections.forEach(sec => {
        sec.classList.toggle('is-active-floor', Number(sec.dataset.floorId) === activeFloorId);
      });
      floorSwitcher?.querySelectorAll('[data-floor-id]').forEach(btn => {
        const isAct = Number(btn.dataset.floorId) === activeFloorId;
        btn.classList.toggle('active', isAct);
        btn.setAttribute('aria-pressed', isAct ? 'true' : 'false');
      });
      const fl = activeFloor();
      const activeAssigned = agentSpecs.filter(a => a.floorId === activeFloorId);
      const ordStr = fl ? String(getFloorOrderNumber(fl.id)).padStart(2, '0') : '01';
      const floorName = document.getElementById('officeSceneLabel');
      if (floorName && fl) {
        floorName.textContent = `팀 구역 타워 (${floors.length}개 팀) · T${ordStr} [${resolveFloorTeamPlaque(fl)}] (${activeAssigned.length}/${fl.seatCount}석 착석)`;
      }
      if (floorSeatCapacityLabel && fl) {
        floorSeatCapacityLabel.textContent = `${fl.seatCount}석`;
      }
      const sub = document.getElementById('floorSummary');
      if (sub && fl) sub.textContent = `T${ordStr} · ${resolveFloorTeamPlaque(fl)} · ${fl.seatCount}인석`;
      const badge = document.getElementById('floorLiveBadge');
      if (badge && fl) badge.textContent = `${fl.seatCount} SEATS`;
      const plaqueInp = document.getElementById('floorTeamPlaqueInput');
      if (plaqueInp && fl && document.activeElement !== plaqueInp) {
        plaqueInp.value = resolveFloorTeamPlaque(fl);
      }
      updateFloorOrderButtonsState();
      renderFloorAgents();
    }
  }

  let scrollSyncRaf = 0;

  function onViewportScroll() {
    if (scrollSyncRaf) return;
    scrollSyncRaf = requestAnimationFrame(() => {
      scrollSyncRaf = 0;
      if (officeBubbleOpen) updateSpeechBubblePosition();
      syncActiveFloorFromScroll();
    });
  }

  let resizeSyncTimer = 0;
  function onOfficeViewportResize() {
    updateViewportVerticalPadding();
    updateSpeechBubblePosition();
    clearTimeout(resizeSyncTimer);
    resizeSyncTimer = setTimeout(() => {
      updateViewportVerticalPadding();
      updateSpeechBubblePosition();
    }, 90);
  }

  window.addEventListener('resize', onOfficeViewportResize);
  if (typeof ResizeObserver === 'function' && viewportEl) {
    const vpRo = new ResizeObserver(() => onOfficeViewportResize());
    vpRo.observe(viewportEl);
  }
  viewportEl.addEventListener('scroll', onViewportScroll, { passive: true });
  viewportEl.addEventListener('click', (ev) => {
    if (ev.target.closest('.maple-2d-actor') || ev.target.closest('[data-sign-kind]')) return;
    closeSpeechBubble();
  });
  document.addEventListener('keydown', (ev) => {
    if (ev.key === 'Escape' && officeBubbleOpen) {
      closeSpeechBubble();
    }
  });

  function syncSpeechBubbleContent(id) {
    const spec = agentSpecs.find(a => a.id === id);
    if (!spec || !speechBubbleEl) return;
    if (bubbleRolePillEl) bubbleRolePillEl.textContent = `${spec.triadRole}`;
    if (bubbleAgentNameEl) bubbleAgentNameEl.textContent = `#${spec.charId} ${spec.name}`;
    const defaultMsg = `🏢 안녕하세요! ${spec.floorId}층 [${spec.seatLabel}]에 착석한 ${spec.name}(${spec.triadRole})입니다. 무엇이든 물어보세요!`;
    const msg = agentChatState[id] || defaultMsg;
    if (bubbleMessageTextEl) bubbleMessageTextEl.textContent = msg;
    if (bubbleAskInputEl) bubbleAskInputEl.placeholder = `${spec.name}에게 질문하기...`;

    const sideReplyEl = document.getElementById('sideAskReply');
    if (sideReplyEl) sideReplyEl.textContent = msg;

    const exchBox = document.getElementById('bubbleExchangesContainer');
    const exchs = agentExchangesState[id] || [];
    if (exchBox) {
      if (!exchs.length) {
        exchBox.style.display = 'none';
        exchBox.innerHTML = '';
      } else {
        exchBox.style.display = 'flex';
        exchBox.innerHTML = exchs.map(ex => {
          const kindLbl = ex.kind === 'delegate' ? '부하 위임 회신' : '동료 검수 회신';
          const sumTag = ex.auto_summoned ? ' · 자동 호출 후 복귀' : '';
          return `
            <div class="collab-exchange-row" data-char-id="${ex.to_id}">
              <strong>#${ex.to_id} ${ex.to_name} (${kindLbl}${sumTag})</strong><br>
              <span>${ex.reply}</span>
            </div>
          `;
        }).join('');
      }
    }
  }

  async function officeApiFetch(path, options = {}) {
    if (window.location.protocol !== 'file:') {
      try {
        const res = await fetch(path, options);
        if (res.status !== 404 && res.status !== 405 && res.status !== 501) return res;
      } catch (_) { }
    }
    return fetch(`http://127.0.0.1:8080${path}`, options);
  }

  async function askOfficeAgentQuestion(id, question, options = {}) {
    const spec = agentSpecs.find(a => a.id === id);
    if (!spec || !question.trim()) return;
    const q = question.trim();
    const shouldShowBubble = Boolean(options.openBubble) || (officeBubbleOpen && selectedAgentId === id);

    if (shouldShowBubble) {
      officeBubbleOpen = true;
      speechBubbleEl?.classList.remove('is-hidden');
    } else {
      speechBubbleEl?.classList.add('is-hidden');
    }
    speechBubbleEl?.classList.add('thinking');
    thinkingAgentId = id;
    buildOffice();

    agentChatState[id] = `💭 "${q}" 질문을 읽고 답변을 작성하고 있습니다...`;
    syncSpeechBubbleContent(id);

    if (bubbleAskSendEl) { bubbleAskSendEl.disabled = true; bubbleAskSendEl.textContent = '생각 중...'; }
    const sideBtn = document.getElementById('sideAskSendBtn');
    if (sideBtn) { sideBtn.disabled = true; sideBtn.textContent = '생각 중...'; }

    let spokenReply = '';
    let voiceTurns = [];
    Object.keys(activeCollabBubbles).forEach(k => delete activeCollabBubbles[k]);
    activeCollabBubbles[spec.charId] = { text: `"${q.slice(0, 32)}${q.length > 32 ? '…' : ''}" 검토·협업 진행 중`, isSender: true };
    buildOffice();

    try {
      const res = await officeApiFetch('/ops/cli-ask', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({
          cli: (spec.triadRole || 'head').toLowerCase(),
          agent_id: spec.charId,
          agent_name: spec.name,
          custom_cli: spec.cliKey,
          custom_model: spec.studioAgent?.cliModel || '',
          system_prompt: spec.studioAgent?.systemPrompt || '',
          skills: Array.isArray(spec.studioAgent?.skills) ? spec.studioAgent.skills : [],
          question: q
        })
      });
      if (res.ok) {
        const data = await res.json();
        spokenReply = String(data.answer || '답변 완료').trim();
        const exchs = Array.isArray(data.exchanges) ? data.exchanges : [];
        agentExchangesState[id] = exchs;
        voiceTurns = Array.isArray(data.voice_turns) ? data.voice_turns : [];
        agentVoiceTurnsState[id] = voiceTurns;

        Object.keys(activeCollabBubbles).forEach(k => delete activeCollabBubbles[k]);
        if (exchs.length > 0) {
          activeCollabBubbles[spec.charId] = {
            text: `동료·부하 ${exchs.length}명 의견 종합 완료`,
            isSender: true
          };
          exchs.forEach(ex => {
            const shortRep = String(ex.reply || '').slice(0, 46);
            activeCollabBubbles[ex.to_id] = {
              text: `${shortRep}${String(ex.reply || '').length > 46 ? '…' : ''}`,
              isSender: false
            };
          });
          setTimeout(() => {
            Object.keys(activeCollabBubbles).forEach(k => delete activeCollabBubbles[k]);
            buildOffice();
          }, 14000);
        }
        if (spec.studioAgent) {
          spec.studioAgent.handRaised = true;
          spec.studioAgent.handRaisedNote = exchs.length ? `협업 보고 완료 (${exchs.length}명 연계)` : '보고 확인 대기';
        }
        agentChatState[id] = `${spokenReply} (${data.seconds || 1}초)`;
      } else {
        Object.keys(activeCollabBubbles).forEach(k => delete activeCollabBubbles[k]);
        spokenReply = `${spec.name} 직원이 '${q}' 질문을 확인했습니다.`;
        agentChatState[id] = `[${spec.name}] '${q}' 질문을 확인했습니다!`;
      }
    } catch (_) {
      Object.keys(activeCollabBubbles).forEach(k => delete activeCollabBubbles[k]);
      spokenReply = `${spec.name} 직원이 '${q}' 질문을 확인했습니다.`;
      agentChatState[id] = `[${spec.name}] '${q}' 질문을 확인했습니다!`;
    } finally {
      thinkingAgentId = null;
      speechBubbleEl?.classList.remove('thinking');
      if (bubbleAskSendEl) { bubbleAskSendEl.disabled = false; bubbleAskSendEl.textContent = '질문 ↗'; }
      if (sideBtn) { sideBtn.disabled = false; sideBtn.textContent = '질문 ↗'; }
      buildOffice();
      syncSpeechBubbleContent(id);
      if (window.VincoVoice?.isBubbleAutoSpeakEnabled?.()) {
        if (voiceTurns.length > 1 && window.VincoVoice.speakDialogue) {
          window.VincoVoice.speakDialogue(voiceTurns, {
            btnEl: document.getElementById('bubbleSpeakReplyBtn')
          });
        } else if (spokenReply) {
          window.VincoVoice.speak(spokenReply, {
            agentId: spec.charId,
            btnEl: document.getElementById('bubbleSpeakReplyBtn')
          });
        }
      }
    }
  }

  document.getElementById('bubbleMicBtn')?.addEventListener('click', (e) => {
    e.stopPropagation();
    const btn = e.currentTarget;
    if (bubbleAskInputEl && window.VincoVoice) {
      window.VincoVoice.toggleMic(bubbleAskInputEl, btn);
    }
  });

  document.getElementById('bubbleSpeakReplyBtn')?.addEventListener('click', (e) => {
    e.stopPropagation();
    const btn = e.currentTarget;
    const spec = agentSpecs.find(a => a.id === selectedAgentId);
    const savedTurns = agentVoiceTurnsState[selectedAgentId] || [];
    if (savedTurns.length > 1 && window.VincoVoice?.speakDialogue) {
      window.VincoVoice.speakDialogue(savedTurns, { btnEl: btn, forcePlay: true });
      return;
    }
    const txt = bubbleMessageTextEl?.textContent || '';
    if (txt && window.VincoVoice) {
      window.VincoVoice.speak(txt, {
        agentId: spec?.charId || '01',
        btnEl: btn,
        forcePlay: true
      });
    }
  });

  document.getElementById('bubbleAutoSpeakToggleBtn')?.addEventListener('click', (e) => {
    e.stopPropagation();
    if (window.VincoVoice) {
      const cur = window.VincoVoice.isBubbleAutoSpeakEnabled();
      window.VincoVoice.setBubbleAutoSpeak(!cur);
    }
  });

  bubbleCloseBtnEl?.addEventListener('click', (e) => {
    e.stopPropagation();
    officeBubbleOpen = false;
    speechBubbleEl?.classList.add('is-hidden');
  });

  bubbleAskFormEl?.addEventListener('submit', async (e) => {
    e.preventDefault();
    const q = bubbleAskInputEl?.value || '';
    if (!q.trim()) return;
    bubbleAskInputEl.value = '';
    await askOfficeAgentQuestion(selectedAgentId, q, { openBubble: true });
  });

  function populateSummonDropdown() {
    if (!summonCharSelect) return;
    summonCharSelect.innerHTML = agentSpecs.map(a => {
      const flObj = floors.find(f => f.id === a.floorId);
      const flLabel = flObj ? resolveFloorTeamPlaque(flObj) : `${a.floorId}번 구역`;
      return `<option value="${a.charId}">#${a.charId} ${a.name} (현재 ${flLabel} #${a.seatIndex + 1}번석)</option>`;
    }).join('');
  }

  btnSummonChar?.addEventListener('click', () => {
    const charId = summonCharSelect?.value;
    if (!charId) return;
    const fl = activeFloor();
    const onThisFloor = agentSpecs.filter(a => a.floorId === activeFloorId);
    const usedSeats = new Set(onThisFloor.map(a => a.seatIndex));
    let targetSeat = 0;
    let foundEmpty = false;
    for (let i = 0; i < fl.seatCount; i++) {
      if (!usedSeats.has(i)) {
        targetSeat = i;
        foundEmpty = true;
        break;
      }
    }
    if (!foundEmpty) {
      targetSeat = 0;
    }

    charPlacements[charId] = { floorId: activeFloorId, seatIndex: targetSeat };
    const movedLog = rebalanceOverflowCharacters(charId);
    agentSpecs = buildAgentSpecsFromStudio();
    const summoned = agentSpecs.find(a => a.charId === charId);
    if (summoned) selectedAgentId = summoned.id;

    populateSummonDropdown();
    buildOffice();
    renderFloorAgents();
    centerSelectedFloorInView(true);

    const note = document.getElementById('floorActionFeedback');
    if (note && summoned) {
      note.textContent = movedLog.length
        ? `🏢 #${charId} ${summoned.name} 캐릭터를 ${fl.name} #${targetSeat + 1}번석에 배치하고, 초과 인원(${movedLog.join(', ')})을 다른 층 빈자리로 자동 이동했습니다!`
        : `🏢 #${charId} ${summoned.name} 캐릭터를 ${fl.name} [${summoned.seatLabel}]에 배치했습니다!`;
    }
  });

  function updateFloorOrderButtonsState() {
    const idx = floors.findIndex(f => f.id === activeFloorId);
    const prevBtn = document.getElementById('btnMoveFloorPrev');
    const nextBtn = document.getElementById('btnMoveFloorNext');
    const delBtn = document.getElementById('btnDeleteEmptyFloor');
    const assignedCnt = agentSpecs.filter(a => a.floorId === activeFloorId).length;
    if (prevBtn) prevBtn.disabled = idx <= 0;
    if (nextBtn) nextBtn.disabled = idx < 0 || idx >= floors.length - 1;
    if (delBtn) delBtn.disabled = floors.length <= 1 || assignedCnt > 0;
  }

  function populateInsertPosSelect(defaultInsertIdx = floors.length) {
    const posSel = document.getElementById('insertFloorPosSelect');
    if (!posSel) return;
    const opts = [];
    for (let i = 0; i <= floors.length; i++) {
      let label = '';
      if (i === 0) {
        const firstName = floors[0] ? resolveFloorTeamPlaque(floors[0]) : '기준 구역';
        label = `맨 앞 · [${firstName}] 아래(이전)`;
      } else if (i === floors.length) {
        const lastName = floors[floors.length - 1] ? resolveFloorTeamPlaque(floors[floors.length - 1]) : '마지막 구역';
        label = `맨 뒤 · [${lastName}] 위(다음)`;
      } else {
        const prevName = resolveFloorTeamPlaque(floors[i - 1]);
        const nextName = resolveFloorTeamPlaque(floors[i]);
        label = `중간 · [${prevName}] ↔ [${nextName}] 사이`;
      }
      opts.push(`<option value="${i}">${label}</option>`);
    }
    posSel.innerHTML = opts.join('');
    const clamped = Math.max(0, Math.min(floors.length, Number(defaultInsertIdx)));
    posSel.value = String(clamped);
  }

  function openFloorInsertBar(defaultInsertIdx = floors.length) {
    const bar = document.getElementById('floorInsertBar');
    if (!bar) return;
    populateInsertPosSelect(defaultInsertIdx);
    const nameInp = document.getElementById('insertFloorNameInput');
    if (nameInp && !nameInp.value.trim()) {
      nameInp.value = '';
    }
    bar.hidden = false;
    nameInp?.focus();
  }

  function closeFloorInsertBar() {
    const bar = document.getElementById('floorInsertBar');
    if (bar) bar.hidden = true;
  }

  function insertTeamFloorAt(insertIdx, plaqueName, seatCount = DEFAULT_SEATS_PER_FLOOR) {
    const cleanName = String(plaqueName || '').trim() || `신규 팀 구역 #${floors.length + 1}`;
    const cleanSeats = Math.max(MIN_SEATS_PER_FLOOR, Math.min(MAX_SEATS_PER_FLOOR, Number(seatCount) || DEFAULT_SEATS_PER_FLOOR));
    const nextId = Math.max(0, ...floors.map(f => f.id)) + 1;
    const clampedIdx = Math.max(0, Math.min(floors.length, Number(insertIdx)));
    const newFl = {
      id: nextId,
      name: cleanName,
      teamPlaque: cleanName,
      customPlaqueSet: true,
      description: `${cleanName} 전담 구역 · 입체 착석 ${cleanSeats}석`,
      seatCount: cleanSeats
    };
    floors.splice(clampedIdx, 0, newFl);
    activeFloorId = nextId;
    closeSpeechBubble();
    closeFloorInsertBar();
    saveFloors();
    renderFloorSwitcher();
    buildOffice();
    renderFloorAgents();
    centerSelectedFloorInView(true);
    const ord = getFloorOrderNumber(nextId);
    const note = document.getElementById('floorActionFeedback');
    if (note) note.textContent = `🏗️ 새 팀 구역 [T${String(ord).padStart(2, '0')} ${cleanName} · ${cleanSeats}석]을 원하는 위치에 삽입했습니다!`;
    window.VincoVoice?.showToast?.(`[T${String(ord).padStart(2, '0')} ${cleanName}] 팀 구역이 ${ord}번째 위치에 삽입되었습니다.`, 2200);
  }

  function moveActiveFloorOrder(delta) {
    const idx = floors.findIndex(f => f.id === activeFloorId);
    if (idx < 0) return;
    const targetIdx = idx + delta;
    if (targetIdx < 0 || targetIdx >= floors.length) return;
    const moved = floors[idx];
    floors.splice(idx, 1);
    floors.splice(targetIdx, 0, moved);
    saveFloors();
    renderFloorSwitcher();
    buildOffice();
    renderFloorAgents();
    centerSelectedFloorInView(true);
    const ord = getFloorOrderNumber(moved.id);
    const note = document.getElementById('floorActionFeedback');
    if (note) note.textContent = `↕️ [${resolveFloorTeamPlaque(moved)}] 팀 구역을 T${String(ord).padStart(2, '0')} 위치로 이동했습니다 (착석 직원 배치는 그대로 유지됨).`;
  }

  function deleteActiveEmptyFloor() {
    if (floors.length <= 1) return;
    const idx = floors.findIndex(f => f.id === activeFloorId);
    if (idx < 0) return;
    const fl = floors[idx];
    const assignedCnt = agentSpecs.filter(a => a.floorId === fl.id).length;
    const note = document.getElementById('floorActionFeedback');
    if (assignedCnt > 0) {
      if (note) note.textContent = `⚠️ [${resolveFloorTeamPlaque(fl)}] 구역에 착석 중인 직원 ${assignedCnt}명을 다른 구역으로 옮긴 뒤 삭제할 수 있습니다.`;
      return;
    }
    const removedName = resolveFloorTeamPlaque(fl);
    floors.splice(idx, 1);
    const nextFl = floors[Math.max(0, Math.min(idx, floors.length - 1))];
    activeFloorId = nextFl.id;
    saveFloors();
    renderFloorSwitcher();
    buildOffice();
    renderFloorAgents();
    centerSelectedFloorInView(true);
    if (note) note.textContent = `🗑️ 빈 팀 구역 [${removedName}]을(를) 제거했습니다.`;
  }

  function renderFloorSwitcher() {
    if (!floorSwitcher) return;
    floorSwitcher.innerHTML = floors.map((f) => {
      const cnt = agentSpecs.filter(a => a.floorId === f.id).length;
      const pName = resolveFloorTeamPlaque(f);
      const badgeTag = getZoneBadgeLabel(f);
      return `<button class="floor-chip${f.id === activeFloorId ? ' active' : ''}" type="button" data-floor-id="${f.id}" aria-pressed="${f.id === activeFloorId}"><span>${badgeTag}</span><strong>${pName} (${cnt}/${f.seatCount})</strong></button>`;
    }).join('') + '<button class="floor-chip add-floor-chip" id="addFloor" type="button">＋ 팀 구역 추가</button>';

    floorSwitcher.querySelectorAll('[data-floor-id]').forEach(button => button.addEventListener('click', () => {
      activeFloorId = Number(button.dataset.floorId);
      closeSpeechBubble();
      buildOffice();
      renderFloorSwitcher();
      renderFloorAgents();
      centerSelectedFloorInView(true);
    }));

    floorSwitcher.querySelector('#addFloor')?.addEventListener('click', () => {
      const curIdx = floors.findIndex(f => f.id === activeFloorId);
      openFloorInsertBar(curIdx >= 0 ? curIdx + 1 : floors.length);
    });

    const fl = activeFloor();
    const ordStr = fl ? String(getFloorOrderNumber(fl.id)).padStart(2, '0') : '01';
    const sub = document.getElementById('floorSummary');
    if (sub && fl) sub.textContent = `T${ordStr} · ${resolveFloorTeamPlaque(fl)} · ${fl.seatCount}인석`;
    const badge = document.getElementById('floorLiveBadge');
    if (badge && fl) badge.textContent = `${fl.seatCount} SEATS`;

    const plaqueInp = document.getElementById('floorTeamPlaqueInput');
    if (plaqueInp && fl && document.activeElement !== plaqueInp) plaqueInp.value = resolveFloorTeamPlaque(fl);

    const signForm = document.getElementById('floorSignEditForm');
    if (signForm && !signForm.dataset.bound) {
      signForm.dataset.bound = '1';
      signForm.addEventListener('submit', (ev) => {
        ev.preventDefault();
        const curFl = activeFloor();
        if (!curFl) return;
        const pEl = document.getElementById('floorTeamPlaqueInput');
        const nextVal = String(pEl?.value || '').trim();
        curFl.teamPlaque = nextVal || getDefaultTeamPlaque(curFl.id);
        curFl.name = curFl.teamPlaque;
        curFl.customPlaqueSet = Boolean(nextVal);
        saveFloors();
        renderFloorSwitcher();
        buildOffice();
        renderFloorAgents();
        window.VincoVoice?.showToast?.(`나무 현판 팀명이 '${curFl.teamPlaque}'(으)로 저장되었습니다.`, 2200);
      });
    }

    const insertBarForm = document.getElementById('floorInsertBar');
    if (insertBarForm && !insertBarForm.dataset.bound) {
      insertBarForm.dataset.bound = '1';
      insertBarForm.addEventListener('submit', (ev) => {
        ev.preventDefault();
        const nameVal = document.getElementById('insertFloorNameInput')?.value || '';
        const posVal = Number(document.getElementById('insertFloorPosSelect')?.value ?? floors.length);
        const seatsVal = Number(document.getElementById('insertFloorSeatsSelect')?.value ?? DEFAULT_SEATS_PER_FLOOR);
        insertTeamFloorAt(posVal, nameVal, seatsVal);
      });
      document.getElementById('btnCancelFloorInsert')?.addEventListener('click', closeFloorInsertBar);
      document.getElementById('btnInsertFloorBefore')?.addEventListener('click', () => {
        const curIdx = Math.max(0, floors.findIndex(f => f.id === activeFloorId));
        openFloorInsertBar(curIdx);
      });
      document.getElementById('btnInsertFloorAfter')?.addEventListener('click', () => {
        const curIdx = Math.max(0, floors.findIndex(f => f.id === activeFloorId));
        openFloorInsertBar(curIdx + 1);
      });
      document.getElementById('btnMoveFloorPrev')?.addEventListener('click', () => moveActiveFloorOrder(-1));
      document.getElementById('btnMoveFloorNext')?.addEventListener('click', () => moveActiveFloorOrder(1));
      document.getElementById('btnDeleteEmptyFloor')?.addEventListener('click', deleteActiveEmptyFloor);
    }

    if (!document.getElementById('floorInsertBar')?.hidden) {
      const posSel = document.getElementById('insertFloorPosSelect');
      const prevIdx = posSel ? Number(posSel.value) : floors.length;
      populateInsertPosSelect(prevIdx);
    }
    updateFloorOrderButtonsState();
    populateSummonDropdown();
  }

  function renderFloorAgents() {
    const fl = activeFloor();
    const assigned = agentSpecs.filter(a => a.floorId === activeFloorId).sort((a, b) => a.seatIndex - b.seatIndex);
    const activeCount = document.getElementById('floorActiveCount');
    const reviewCount = document.getElementById('floorReviewCount');
    if (activeCount && fl) {
      activeCount.textContent = `${String(assigned.length).padStart(2, '0')} / ${String(fl.seatCount).padStart(2, '0')}`;
    }
    if (reviewCount) {
      reviewCount.textContent = String(assigned.filter(a => a.triadRole === 'REVIEWER').length).padStart(2, '0');
    }

    if (teamList) {
      if (!assigned.length) {
        teamList.innerHTML = `<div class="floor-empty"><strong>이 층(${fl?.name || ''})은 현재 ${fl?.seatCount || 6}석 모두 빈자리입니다.</strong><span>다른 층에서 캐릭터를 드래그해 오거나 위의 [＋ 이 층에 배치] 버튼을 눌러보세요!</span></div>`;
      } else {
        teamList.innerHTML = assigned.map(a => {
          const avatarSvg = getAgentAvatarSvg(a.studioAgent, 'front');
          const isSel = a.id === selectedAgentId;
          const dirBadge = a.facing === 'back' ? '뒷면(마주보기)' : '앞면';
          return `<button type="button" class="team-row${isSel ? ' selected' : ''}" data-agent="${a.id}">
            <span class="agent-avatar" title="${a.name}">${avatarSvg}</span>
            <span class="team-row-main"><strong>#${a.charId} ${a.name}</strong><small>#${a.seatIndex + 1}번석(${dirBadge}) · ${a.triadRole}</small></span>
            <span class="mini-online" style="background:${a.statusKey === 'review' ? '#f4bf60' : '#5ecda9'}"></span>
          </button>`;
        }).join('');
        teamList.querySelectorAll('.team-row').forEach(row => row.addEventListener('click', () => selectAgent(row.dataset.agent, false)));
      }
    }

    if (!assigned.length) {
      closeSpeechBubble();
      if (selectedAgentPanel) selectedAgentPanel.innerHTML = '<div class="floor-empty selected-empty"><strong>빈 층 (전체 공석)</strong><span>드롭다운에서 캐릭터를 소환하거나 다른 층에서 드래그해 배치하세요.</span></div>';
    } else {
      const targetId = assigned.some(a => a.id === selectedAgentId) ? selectedAgentId : assigned[0].id;
      selectAgent(targetId, false);
    }
  }

  function selectAgent(id, openBubble = false) {
    const prevId = selectedAgentId;
    selectedAgentId = id;
    const spec = agentSpecs.find(a => a.id === id);
    if (!spec) {
      closeSpeechBubble();
      return;
    }
    if (openBubble) {
      officeBubbleOpen = true;
      speechBubbleEl?.classList.remove('is-hidden');
    } else {
      if (prevId !== id) {
        closeSpeechBubble();
      } else if (!officeBubbleOpen) {
        speechBubbleEl?.classList.add('is-hidden');
      }
    }

    // Auto-clear handRaised when user clicks the character to open their speech bubble
    const rel = getRelInfo(spec.charId);
    if (openBubble && (spec.studioAgent?.handRaised || rel?.handRaised)) {
      if (spec.studioAgent) {
        spec.studioAgent.handRaised = false;
        spec.studioAgent.handRaisedNote = '';
      }
      if (rel) {
        rel.handRaised = false;
        rel.handRaisedNote = '';
      }
      buildOffice();
      window.mutateRelationship?.({ action: 'ack_hand', agent_id: spec.charId });
    }

    syncSpeechBubbleContent(id);
    teamList?.querySelectorAll('.team-row').forEach(el => el.classList.toggle('selected', el.dataset.agent === id));
    towerStackEl.querySelectorAll('.maple-2d-actor').forEach(el => el.classList.toggle('is-selected', el.dataset.agentId === id));
    updateSpeechBubblePosition();

    if (selectedAgentPanel) {
      const avatarSvg = getAgentAvatarSvg(spec.studioAgent, 'front');
      const specFlObj = floors.find(f => f.id === spec.floorId);
      const specFlLabel = specFlObj ? resolveFloorTeamPlaque(specFlObj) : `${spec.floorId}번 구역`;
      const currentReply = agentChatState[id] || `🏢 안녕하세요! ${specFlLabel} [${spec.seatLabel}]에 착석한 ${spec.name}입니다.`;
      const floorSeats = getFloorSeats(spec.floorId);
      const seatOptionsHtml = floorSeats.map((s, idx) =>
        `<option value="${idx}" ${idx === spec.seatIndex ? 'selected' : ''}>${s.label}</option>`
      ).join('');
      const skills = Array.isArray(spec.studioAgent?.skills) ? spec.studioAgent.skills : [];
      const officeIco = (kind, sz = 12) => {
        const p = {
          calendar: '<rect x="3" y="4" width="18" height="18" rx="2"/><line x1="16" y1="2" x2="16" y2="6"/><line x1="8" y1="2" x2="8" y2="6"/><line x1="3" y1="10" x2="21" y2="10"/>',
          palette: '<rect x="3" y="3" width="18" height="18" rx="3"/><circle cx="9" cy="9" r="2"/><circle cx="15" cy="9" r="2"/><circle cx="9" cy="15" r="2"/>',
          sliders: '<line x1="4" y1="21" x2="4" y2="14"/><line x1="4" y1="10" x2="4" y2="3"/><line x1="12" y1="21" x2="12" y2="12"/><line x1="12" y1="8" x2="12" y2="3"/><line x1="20" y1="21" x2="20" y2="16"/><line x1="20" y1="12" x2="20" y2="3"/>',
          zap: '<polygon points="13 2 3 14 12 14 11 22 21 10 12 10 13 2"/>',
        };
        return `<svg class="ui-ico" style="width:${sz}px;height:${sz}px" viewBox="0 0 24 24" aria-hidden="true">${p[kind] || p.zap}</svg>`;
      };
      const skillsHtml = skills.length
        ? skills.map(sk => `<span class="skill-chip" style="padding:2px 7px;font-size:10px">${officeIco('zap', 11)}<span>${sk}</span></span>`).join('')
        : '<span style="font-size:10px;color:#475569">장착된 스킬 없음</span>';
      const quotaInfo = window.NEXUS_CLI_QUOTA?.getCliQuotaStatus
        ? window.NEXUS_CLI_QUOTA.getCliQuotaStatus(spec.cliKey)
        : { isSubscribed: false, planName: '구독 확인 중', planLabel: '구독 확인 중', topSummaryText: '-', bottomMetaText: '-', statusBadgeText: '확인 중', dailyPct: 0, monthlyPct: 0, dailyRemainPct: 0, monthlyRemainPct: 0, calls: 0, maxCalls: 0, monthlyUsedCalls: 0, monthlyMaxCalls: 0, level: 'unsub' };

      const storedCliSlots = (() => {
        try {
          const parsed = JSON.parse(localStorage.getItem('nexus-cli-slots-v1') || 'null');
          if (Array.isArray(parsed) && parsed.length) return parsed;
        } catch (_) { }
        return Object.entries(CLI_LABELS).map(([k, lbl]) => ({ key: k, label: lbl }));
      })();
      const cliOptionsHtml = storedCliSlots.map(s =>
        `<option value="${s.key}" ${spec.cliKey === s.key ? 'selected' : ''}>${s.label}</option>`
      ).join('') + `<option value="__add_new_cli__">➕ 새 CLI 로그인 추가...</option>`;

      selectedAgentPanel.innerHTML = `
        <div class="selected-identity">
          <div class="agent-avatar">${avatarSvg}</div>
          <div>
            <strong>#${spec.charId} ${spec.name}</strong>
            <small>${specFlLabel} #${spec.seatIndex + 1}번석 (${spec.mapleAnim === 'sit' ? '의자 착석' : spec.mapleAnim} · ${spec.flip ? '우향' : '좌향'})</small>
          </div>
        </div>
        <div class="detail-line"><span>Triad 역할</span><strong>${spec.triadRole}${rel?.isActingPartLead ? ' (파트장 대행)' : ''}</strong></div>
        <div class="detail-line"><span>소속 팀</span><strong style="color:${spec.orgRank === 'SECRETARY' ? '#6d28d9' : '#0f6848'};text-align:right">${Array.isArray(rel?.teamNames) && rel.teamNames.length ? rel.teamNames.join(' · ') : (spec.orgRank === 'SECRETARY' ? '대표 직속 (전사 지휘)' : (spec.studioAgent?.teamName || '미배정'))}</strong></div>
        <div class="detail-line"><span>지휘 관계</span><strong style="text-align:right;font-size:10px">${rel?.effectiveBossId ? `상관 #${rel.effectiveBossId} ${rel.effectiveBossName}` : (spec.orgRank === 'SECRETARY' ? '대표 직속 최상위 지휘' : '팀 총괄 지휘')}${rel?.subordinateIds?.length ? ` · 부하 ${rel.subordinateIds.length}명` : ''}</strong></div>
        <div class="detail-line">
          <span>담당 AI CLI</span>
          <strong>
            <select id="officeAgentCliSelect" class="triad-cli-select" style="height:24px;font-size:10px;padding:0 6px">
              ${cliOptionsHtml}
            </select>
          </strong>
        </div>
        <div class="detail-line"><span>구독 중인 플랜</span><strong style="color:${quotaInfo.isSubscribed ? (quotaInfo.isPaid ? '#15803d' : '#0369a1') : '#475569'}">${quotaInfo.planName || quotaInfo.planLabel}</strong></div>
        <div class="cli-quota-box" style="margin:4px 0 6px">
          <div class="cli-quota-top"><span>${officeIco('calendar', 12)}<span>일일 제한 (Daily)</span></span><strong>${quotaInfo.isSubscribed ? `${quotaInfo.calls}/${quotaInfo.maxCalls}회 (잔여 ${quotaInfo.dailyRemainPct}%)` : '미구독 (0/0회)'}</strong></div>
          <div class="cli-quota-track"><span class="cli-quota-fill ${quotaInfo.level}" style="width:${quotaInfo.isSubscribed ? quotaInfo.dailyRemainPct : 0}%"></span></div>
          <div class="cli-quota-top" style="margin-top:2px"><span>${officeIco('calendar', 12)}<span>월간 제한 (Monthly)</span></span><strong>${quotaInfo.isSubscribed ? `${quotaInfo.monthlyUsedCalls}/${quotaInfo.monthlyMaxCalls}회 (잔여 ${quotaInfo.monthlyRemainPct}%)` : '미구독 (0/0회)'}</strong></div>
          <div class="cli-quota-track"><span class="cli-quota-fill ${quotaInfo.level}" style="width:${quotaInfo.isSubscribed ? quotaInfo.monthlyRemainPct : 0}%"></span></div>
          <div class="cli-quota-meta"><span>${quotaInfo.accountEmail || '로컬 세션 미연결'}</span><span class="cli-quota-pct ${quotaInfo.level}">${quotaInfo.statusBadgeText}</span></div>
        </div>
        <div class="detail-line">
          <span>이 층 좌석 변경</span>
          <strong>
            <select id="officeSeatSelect" class="triad-cli-select" style="height:24px;font-size:10px;padding:0 6px">
              ${seatOptionsHtml}
            </select>
          </strong>
        </div>
        <div class="detail-line">
          <span>모션 &amp; 방향 (시뮬레이터 연동)</span>
          <strong style="display:flex;align-items:center;gap:4px">
            <select id="officeStanceSelect" class="triad-cli-select" style="height:24px;font-size:10px;padding:0 4px">
              <option value="sit" ${(spec.mapleAnim || 'sit') === 'sit' ? 'selected' : ''}>의자 앉기 (sit · 기본)</option>
              <option value="stand1" ${spec.mapleAnim === 'stand1' ? 'selected' : ''}>기본 서기 (stand1)</option>
              <option value="walk1" ${spec.mapleAnim === 'walk1' ? 'selected' : ''}>걷기 (walk1)</option>
              <option value="alert" ${spec.mapleAnim === 'alert' ? 'selected' : ''}>경계 (alert)</option>
              <option value="jump" ${spec.mapleAnim === 'jump' ? 'selected' : ''}>점프 (jump)</option>
              <option value="fly" ${spec.mapleAnim === 'fly' ? 'selected' : ''}>비행 (fly)</option>
              <option value="prone" ${spec.mapleAnim === 'prone' ? 'selected' : ''}>엎드리기 (prone)</option>
            </select>
            <button type="button" id="officeFlipToggleBtn" class="btn small" style="min-height:26px;padding:0 8px;font-size:10.5px" title="좌우 바라보는 방향 반전">${spec.flip ? '우향 ▶' : '◀ 좌향'}</button>
            <button type="button" id="officeAnimToggleBtn" class="btn small" style="min-height:26px;padding:0 8px;font-size:10.5px;background:${spec.mapleAnimated ? '#dcfce7' : '#f8fafc'};color:${spec.mapleAnimated ? '#15803d' : '#475569'}" title="실시간 GIF 모션 재생/정지">${spec.mapleAnimated ? '⏸ 모션' : '▶ 정지'}</button>
          </strong>
        </div>
        <div style="padding:6px 0;border-top:1px solid #f0f3f6">
          <div style="font-size:10.5px;color:#475569;margin-bottom:4px;display:flex;justify-content:space-between"><span>장착 스킬 (${skills.length}개)</span><a href="agents.html#characters" style="color:#c2410c;font-weight:700">+ 스킬/페르소나 편집</a></div>
          <div style="display:flex;flex-wrap:wrap;gap:4px">${skillsHtml}</div>
        </div>
        <div class="side-ask-box">
          <div style="display:flex;justify-content:space-between;align-items:center;gap:6px">
            <strong style="font-size:10.5px;color:#1e293b">${spec.name}에게 말풍선 질문하기</strong>
            <button type="button" class="vinco-tts-btn compact" id="sideSpeakReplyBtn" style="height:24px;padding:0 7px;font-size:10px" title="이 직원의 목소리로 답변 듣기"><svg viewBox="0 0 24 24" aria-hidden="true"><polygon points="11 5 6 9 2 9 2 15 6 15 11 19 11 5"/><path d="M15.54 8.46a5 5 0 0 1 0 7.07"/></svg><span>듣기</span></button>
          </div>
          <div class="side-ask-reply" id="sideAskReply">${currentReply}</div>
          <form class="bubble-form" id="sideAgentAskForm">
            <input type="text" class="bubble-input" id="sideAskInput" placeholder="${spec.name}에게 질문 입력..." required>
            <button type="button" class="vinco-mic-btn compact" id="sideMicBtn" title="마이크로 음성 질문 입력" aria-label="사이드 패널 음성 질문 입력"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M12 2a3 3 0 0 0-3 3v7a3 3 0 0 0 6 0V5a3 3 0 0 0-3-3Z"/><path d="M19 10v2a7 7 0 0 1-14 0v-2"/><line x1="12" y1="19" x2="12" y2="22"/><line x1="8" y1="22" x2="16" y2="22"/></svg><span>음성</span></button>
            <button type="submit" class="bubble-send" id="sideAskSendBtn">질문 ↗</button>
          </form>
        </div>
        <div style="display:flex;gap:6px;margin-top:10px">
          <a class="btn small primary" href="agents.html#characterSimulatorSection" style="flex:1;justify-content:center;background:#c2410c;border-color:#c2410c">${officeIco('palette', 12)}<span>캐릭터 시뮬레이터 코디 ↗</span></a>
          <a class="btn small mint" href="agents.html#characters" style="flex:1;justify-content:center">${officeIco('sliders', 12)}<span>AI CLI 설정 ↗</span></a>
        </div>
      `;

      document.getElementById('officeAgentCliSelect')?.addEventListener('change', (e) => {
        const newCli = e.target.value;
        if (newCli === '__add_new_cli__') {
          window.location.href = 'settings.html#cliAuthSection';
          return;
        }
        if (spec.studioAgent) {
          spec.studioAgent.cliProvider = newCli;
          try {
            const saved = JSON.parse(localStorage.getItem('nexus-character-ai-configs-v1') || '{}') || {};
            saved[spec.charId] = { ...(saved[spec.charId] || {}), cliProvider: newCli };
            localStorage.setItem('nexus-character-ai-configs-v1', JSON.stringify(saved));
          } catch (_) { }
        }
        agentSpecs = buildAgentSpecsFromStudio();
        buildOffice();
        renderFloorAgents();
      });

      document.getElementById('officeSeatSelect')?.addEventListener('change', (e) => {
        const newSeatIdx = Number(e.target.value);
        const prevSeatIdx = spec.seatIndex;
        const occupant = Object.entries(charPlacements).find(
          ([otherCid, pos]) => otherCid !== spec.charId && pos.floorId === spec.floorId && pos.seatIndex === newSeatIdx
        );
        charPlacements[spec.charId] = { floorId: spec.floorId, seatIndex: newSeatIdx };
        if (occupant) {
          charPlacements[occupant[0]] = { floorId: spec.floorId, seatIndex: prevSeatIdx };
        }
        rebalanceOverflowCharacters(spec.charId);
        agentSpecs = buildAgentSpecsFromStudio();
        buildOffice();
        renderFloorAgents();
        selectAgent(id, false);
      });

      document.getElementById('officeStanceSelect')?.addEventListener('change', async (e) => {
        const newStance = e.target.value || 'sit';
        if (spec.studioAgent) {
          spec.studioAgent.officeStance = newStance;
          spec.studioAgent.mapleAnim = newStance;
          await persistOfficeCharAppearance(spec.studioAgent);
        }
        agentSpecs = buildAgentSpecsFromStudio();
        buildOffice();
        renderFloorAgents();
        selectAgent(id, false);
      });

      document.getElementById('officeFlipToggleBtn')?.addEventListener('click', async () => {
        if (spec.studioAgent) {
          spec.studioAgent.hasOfficeFlipOverride = true;
          spec.studioAgent.mapleFlipped = !spec.flip;
          await persistOfficeCharAppearance(spec.studioAgent);
        }
        agentSpecs = buildAgentSpecsFromStudio();
        buildOffice();
        renderFloorAgents();
        selectAgent(id, false);
      });

      document.getElementById('officeAnimToggleBtn')?.addEventListener('click', async () => {
        if (spec.studioAgent) {
          spec.studioAgent.mapleAnimated = !spec.mapleAnimated;
          await persistOfficeCharAppearance(spec.studioAgent);
        }
        agentSpecs = buildAgentSpecsFromStudio();
        buildOffice();
        renderFloorAgents();
        selectAgent(id, false);
      });

      document.getElementById('sideAgentAskForm')?.addEventListener('submit', async (e) => {
        e.preventDefault();
        const inp = document.getElementById('sideAskInput');
        const q = inp?.value || '';
        if (!q.trim()) return;
        inp.value = '';
        await askOfficeAgentQuestion(id, q);
      });

      document.getElementById('sideMicBtn')?.addEventListener('click', (e) => {
        const inp = document.getElementById('sideAskInput');
        if (inp && window.VincoVoice) {
          window.VincoVoice.toggleMic(inp, e.currentTarget);
        }
      });

      document.getElementById('sideSpeakReplyBtn')?.addEventListener('click', (e) => {
        const txt = document.getElementById('sideAskReply')?.textContent || '';
        if (txt && window.VincoVoice) {
          window.VincoVoice.speak(txt, {
            agentId: spec.charId,
            btnEl: e.currentTarget,
            forcePlay: true
          });
        }
      });
    }

    if (openBubble && bubbleAskInputEl) {
      setTimeout(() => bubbleAskInputEl.focus({ preventScroll: true }), 60);
    }
  }

  function applyZoom() {
    towerStackEl.style.transform = `scale(${currentZoom.toFixed(2)})`;
    updateViewportVerticalPadding();
    setTimeout(() => {
      centerSelectedFloorInView(true);
      updateSpeechBubblePosition();
    }, 220);
  }
  document.getElementById('zoomIn')?.addEventListener('click', () => {
    currentZoom = Math.min(1.35, currentZoom + 0.1);
    applyZoom();
  });
  document.getElementById('zoomOut')?.addEventListener('click', () => {
    currentZoom = Math.max(0.55, currentZoom - 0.1);
    applyZoom();
  });
  document.getElementById('resetView')?.addEventListener('click', () => {
    currentZoom = 1;
    applyZoom();
  });
  document.getElementById('topView')?.addEventListener('click', () => {
    currentZoom = 0.62;
    applyZoom();
  });

  const toggleBtn = document.getElementById('toggleMotion');
  toggleBtn?.addEventListener('click', () => {
    paused = !paused;
    toggleBtn.textContent = paused ? '▶ 애니메이션 재생' : 'Ⅱ 애니메이션 일시정지';
    buildOffice();
  });

  let officeBackendAvailable = true;
  let lastStreamThinkingAgentId = null;
  function applyOrchestratorActivity(data) {
    if (!data || typeof data !== 'object') return;
    if (data.roles) {
      currentRoles = { ...currentRoles, ...data.roles };
    }
    const phase = data.phase || 'IDLE';
    const ls = data.live_agent_stream || null;
    const latestM = Array.isArray(data.missions) ? data.missions[0] : null;
    const badge = document.getElementById('officePipelineBadge');

    if (ls && ls.active) {
      const paddedId = String(ls.agent_id || '').padStart(2, '0');
      const targetSpec = agentSpecs.find(a => a.charId === paddedId || a.id === ls.agent_id)
        || agentSpecs.find(a => a.triadRole === ls.role)
        || null;
      const parList = Array.isArray(ls.parallel_agents) ? ls.parallel_agents : [];
      const nextParSet = new Set();
      parList.forEach(pa => {
        const pCid = String(pa.agent_id || '').padStart(2, '0');
        const pSpec = agentSpecs.find(a => a.charId === pCid);
        if (pSpec) nextParSet.add(pSpec.id);
      });
      const parChanged = nextParSet.size !== parallelThinkingAgentIds.size
        || Array.from(nextParSet).some(x => !parallelThinkingAgentIds.has(x));
      parallelThinkingAgentIds = nextParSet;

      const streamHeader = parList.length >= 2
        ? `⚡ [${ls.stage || phase}] 사원 ${parList.length}명 동시 병렬수행 중 (${parList.map(p => `#${p.agent_id} ${p.agent_name}`).join(' ∥ ')})`
        : `⚡ [${ls.stage || phase}] ${ls.provider === 'antigravity_sdk' ? '📦 SDK 실시간 스트림 ($0)' : (ls.provider || 'CLI 실행 중')}`;
      const thoughtLine = `💭 ${ls.thought || '실시간 추론 중...'}`;
      const toolLine = ls.tool ? `\n🔧 ${ls.tool}` : '';
      const subs = Array.isArray(ls.subagents) ? ls.subagents : [];
      const subLine = subs.length ? `\n🤝 협업 로스터(${subs.length}명): ${subs.map(s => s.name).slice(0, 3).join(', ')}` : '';
      const bubbleText = `${streamHeader}\n${thoughtLine}${toolLine}${subLine}`;

      if (targetSpec) {
        agentChatState[targetSpec.id] = bubbleText;
        if (!bubbleAskSendEl?.disabled && (thinkingAgentId !== targetSpec.id || parChanged)) {
          thinkingAgentId = targetSpec.id;
          lastStreamThinkingAgentId = targetSpec.id;
          if (document.activeElement !== bubbleAskInputEl) {
            selectedAgentId = targetSpec.id;
            if (targetSpec.floorId && targetSpec.floorId !== activeFloorId) {
              activeFloorId = targetSpec.floorId;
              renderFloorSwitcher();
              centerSelectedFloorInView(true);
            }
          }
          buildOffice();
          renderFloorAgents();
        }
        if (selectedAgentId === targetSpec.id && document.activeElement !== bubbleAskInputEl) {
          speechBubbleEl?.classList.add('thinking');
          syncSpeechBubbleContent(targetSpec.id);
          updateSpeechBubblePosition();
        }
      }
      if (badge) {
        const liveSummary = parList.length >= 2
          ? `⚡ 병렬수행(${parList.length}명): ${parList.map(p => `#${p.agent_id}(${p.model})`).join(' ∥ ')}`
          : (ls.tool ? `🔧 ${ls.tool}` : `💭 ${(ls.thought || '').slice(0, 48)}`);
        badge.textContent = `⌖ ${phase} · #${paddedId} ${ls.agent_name || ls.role} (${ls.provider === 'antigravity_sdk' ? 'AGY SDK $0' : ls.provider}) — ${liveSummary}`;
      }
    } else if (phase === 'AWAITING_APPROVAL' || (latestM && latestM.status === 'AWAITING_APPROVAL')) {
      parallelThinkingAgentIds = new Set();
      const leadCid = String(latestM?.lead_agent_id || '01').padStart(2, '0');
      const leadSpec = agentSpecs.find(a => a.charId === leadCid) || agentSpecs.find(a => a.triadRole === 'LEAD' || a.triadRole === 'HEAD') || agentSpecs[0];
      if (leadSpec) {
        agentChatState[leadSpec.id] = `📋 [총괄팀장 통합보고 · 최종 결재 대기 (${latestM?.mission_id || ''})]\n전 파트 수행 및 파트 담당 상호검토가 완료되었습니다!\n'AI 설정 & 질문' 탭에서 통합보고서를 검토하시고 [✅ 최종 승인] 또는 [🔄 보완 재지시]를 내려주세요.`;
        if (selectedAgentId === leadSpec.id && document.activeElement !== bubbleAskInputEl) {
          syncSpeechBubbleContent(leadSpec.id);
        }
      }
      if (lastStreamThinkingAgentId && !bubbleAskSendEl?.disabled) {
        thinkingAgentId = null;
        lastStreamThinkingAgentId = null;
        speechBubbleEl?.classList.remove('thinking');
        buildOffice();
      }
      if (badge) {
        badge.textContent = `⌖ 📋 총괄팀장 통합보고 도착 (${latestM?.mission_id || ''}) — 대표님 최종 승인 대기 중`;
      }
    } else {
      parallelThinkingAgentIds = new Set();
      if (lastStreamThinkingAgentId && !bubbleAskSendEl?.disabled) {
        thinkingAgentId = null;
        lastStreamThinkingAgentId = null;
        speechBubbleEl?.classList.remove('thinking');
        buildOffice();
        if (selectedAgentId) syncSpeechBubbleContent(selectedAgentId);
      }
      if (badge) {
        badge.textContent = `⌖ 파이프라인: ${phase === 'IDLE' ? 'STANDBY' : phase} · 총괄팀장 지휘 & 파트별 협업 · 마주보는 6석`;
      }
    }
  }

  window.addEventListener('nexus:activity-polled', (ev) => {
    if (ev && ev.detail) applyOrchestratorActivity(ev.detail);
  });

  async function syncOfficeWithOrchestrator() {
    if (!officeBackendAvailable || (typeof document !== 'undefined' && document.hidden) || window.__NEXUS_ACTIVITY_POLLER_ACTIVE) return;
    try {
      const res = await officeApiFetch('/ops/activity', { cache: 'no-store' });
      if (res.status === 404) {
        officeBackendAvailable = false;
        return;
      }
      if (!res.ok) return;
      const data = await res.json();
      applyOrchestratorActivity(data);
    } catch (_) { }
  }

  window.addEventListener('nexus:teams-updated', () => {
    let plaqueChanged = false;
    floors.forEach(fl => {
      if (!fl.customPlaqueSet) {
        const nextPlaque = getDefaultTeamPlaque(fl.id);
        if (fl.teamPlaque !== nextPlaque || fl.name !== nextPlaque) {
          fl.teamPlaque = nextPlaque;
          fl.name = nextPlaque;
          plaqueChanged = true;
        }
      }
    });
    if (!plaqueChanged) return;
    saveFloors();
    renderFloorSwitcher();
    buildOffice();
    renderFloorAgents();
    centerSelectedFloorInView(false);
  });

  window.addEventListener('nexus:character-configs-updated', (ev) => {
    const srvCfgMap = (ev && ev.detail && ev.detail.configs) || loadSavedCharAiMap();
    const activeIds = getActiveCharIds();
    const nextPlacements = {};
    const maxSeatByFloor = {};

    activeIds.forEach((cid, idx) => {
      const cfg = srvCfgMap[cid] || {};
      const fNum = Math.max(1, Math.min(10, parseInt(String(cfg.floor || '1F'), 10) || 1));
      if (!floors.some(fl => fl.id === fNum)) {
        const isExec = fNum === 6;
        const plaque = isExec ? '경영지원팀' : getDefaultTeamPlaque(fNum);
        floors.push({
          id: fNum,
          name: plaque,
          teamPlaque: plaque,
          customPlaqueSet: isExec,
          isExecutive: isExec,
          description: isExec ? '최상위 경영지원팀 · 입체 착석 3석' : `${plaque} 전담 구역 · 입체 착석 5석`,
          seatCount: isExec ? 3 : DEFAULT_SEATS_PER_FLOOR
        });
      }
      const sIdx = typeof cfg.seatIndex === 'number'
        ? Math.max(0, Math.min(MAX_SEATS_PER_FLOOR - 1, cfg.seatIndex))
        : (idx % DEFAULT_SEATS_PER_FLOOR);
      nextPlacements[cid] = { floorId: fNum, seatIndex: sIdx };
      maxSeatByFloor[fNum] = Math.max(maxSeatByFloor[fNum] ?? -1, sIdx);
    });

    floors.forEach(fl => {
      if (!fl.customPlaqueSet) {
        fl.teamPlaque = getDefaultTeamPlaque(fl.id);
        fl.name = fl.teamPlaque;
      }
      if (Object.prototype.hasOwnProperty.call(maxSeatByFloor, fl.id)) {
        const minNeeded = maxSeatByFloor[fl.id] + 1;
        if (minNeeded > (fl.seatCount || 0)) {
          fl.seatCount = Math.min(MAX_SEATS_PER_FLOOR, minNeeded);
        }
      }
    });
    charPlacements = nextPlacements;
    rebalanceOverflowCharacters();
    agentSpecs = buildAgentSpecsFromStudio();
    if (typeof populateSummonDropdown === 'function') populateSummonDropdown();
    if (!applyOfficeQueryAgentFocus()) {
      renderFloorSwitcher();
      buildOffice();
      renderFloorAgents();
      centerSelectedFloorInView(false);
    }
  });

  window.addEventListener('storage', (e) => {
    if (e.key === 'nexus-character-ai-configs-v1' && e.newValue) {
      try {
        const updated = JSON.parse(e.newValue) || {};
        if (Array.isArray(window.modularAgents)) {
          window.modularAgents.forEach(a => {
            const sv = updated[a.id];
            if (sv) {
              if (sv.name) a.name = sv.name;
              if (sv.floor) a.floor = sv.floor;
              if (sv.triadRole) a.triadRole = sv.triadRole;
              if (sv.cliProvider) a.cliProvider = sv.cliProvider;
              if (sv.mapleEquipped && Object.keys(sv.mapleEquipped).length) a.mapleEquipped = { ...sv.mapleEquipped };
              if (sv.mapleAnim) a.mapleAnim = sv.mapleAnim;
              a.mapleAnimated = Boolean(sv.mapleAnimated);
              a.mapleFlipped = Boolean(sv.mapleFlipped);
            }
          });
        }
        agentSpecs = buildAgentSpecsFromStudio();
        buildOffice();
        renderFloorAgents();
      } catch (_) { }
    }
  });

  window.addEventListener('vinco:secretary-dispatched', (ev) => {
    const det = ev.detail || {};
    const exchs = Array.isArray(det.exchanges) ? det.exchanges : [];
    const secId = String(det.secretary?.id || '01').padStart(2, '0');
    if (!exchs.length) return;
    const secSpec = agentSpecs.find(a => a.charId === secId);
    if (secSpec) {
      agentChatState[secSpec.id] = `📋 ${exchs.length}개 팀 총괄팀장에게 발주 지시를 전달했습니다.`;
    }
    activeCollabBubbles[secId] = {
      text: `📋 ${exchs.length}개 팀 총괄팀장에게 발주 지시 전달 완료`,
      isSender: true
    };
    exchs.forEach(ex => {
      const toCid = String(ex.to_id || '').padStart(2, '0');
      if (toCid) {
        const toSpec = agentSpecs.find(a => a.charId === toCid);
        if (toSpec) {
          agentChatState[toSpec.id] = String(ex.reply || '프로젝트 착수');
        }
        activeCollabBubbles[toCid] = {
          text: String(ex.reply || '프로젝트 착수').slice(0, 72),
          isSender: false
        };
      }
    });
    buildOffice();
    if (officeBubbleOpen && selectedAgentId) {
      syncSpeechBubbleContent(selectedAgentId);
    }
    setTimeout(() => {
      delete activeCollabBubbles[secId];
      exchs.forEach(ex => {
        const toCid = String(ex.to_id || '').padStart(2, '0');
        delete activeCollabBubbles[toCid];
      });
      buildOffice();
    }, 9000);
  });

  const officeQueryAgentParam = (() => {
    try {
      return (new URLSearchParams(window.location.search).get('agent') || '').trim();
    } catch (_) {
      return '';
    }
  })();
  let officeQueryAgentSyncedOnce = false;

  function applyOfficeQueryAgentFocus(forceOpenBubble = true) {
    if (!officeQueryAgentParam || officeQueryAgentSyncedOnce) return false;
    const normAid = officeQueryAgentParam.padStart(2, '0');
    const spec = agentSpecs.find(a => a.charId === normAid || a.id === officeQueryAgentParam);
    if (!spec) return false;
    officeQueryAgentSyncedOnce = true;
    activeFloorId = spec.floorId || activeFloorId;
    selectedAgentId = spec.id;
    renderFloorSwitcher();
    buildOffice();
    renderFloorAgents();
    selectAgent(spec.id, forceOpenBubble);
    centerSelectedFloorInView(false);
    return true;
  }

  if (!applyOfficeQueryAgentFocus(true)) {
    renderFloorSwitcher();
    buildOffice();
    renderFloorAgents();
    centerSelectedFloorInView(false);
    requestAnimationFrame(() => centerSelectedFloorInView(false));
  }
  window.addEventListener('load', () => centerSelectedFloorInView(false), { once: true });
  syncOfficeWithOrchestrator();
  setInterval(syncOfficeWithOrchestrator, 4000);
})();

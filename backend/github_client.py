"""
GitHub 원격 저장소 및 로컬 Git(Commit / Pull / Push / Branch / Auto-Push) Python 연동 모듈
- 팀별 작업 폴더 및 루트 저장소에 대해 git status / pull --rebase / commit / push 수행
- Personal Access Token(PAT)은 원격 URL이나 커밋 이력에 남기지 않고 임시 GIT_ASKPASS 및 환경변수로만 전달
- .env, 토큰 JSON, 개인키 등 민감 파일은 스테이징 단계에서 자동 제외(unstage)
"""
from __future__ import annotations

import fnmatch
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
import threading
from datetime import datetime, timezone
from pathlib import Path
from typing import Any, Dict, List, Optional, Tuple

import requests

from backend.config_paths import GITHUB_CONFIG_FILE, ROOT

_CFG_LOCK = threading.Lock()
_GITHUB_API_BASE = "https://api.github.com"

_SENSITIVE_PATTERNS = (
    ".env",
    ".env.*",
    "github_config.json",
    "figma_config.json",
    "gdrive_token.json",
    "gdrive_oauth_client.json",
    "blogger_token.json",
    "blogger_oauth_client.json",
    "naver_blog_config.json",
    "sns_channels_config.json",
    "*.pem",
    "*.key",
)

DEFAULT_GITHUB_CONFIG: Dict[str, Any] = {
    "token": "",
    "default_repo_url": "",
    "default_branch": "main",
    "auto_commit_push": True,
    "commit_author_name": "VINCO AI Office",
    "commit_author_email": "vinco-ai@local",
    "connected_user": None,
    "updated_at": "",
}


def _utc_now() -> str:
    return datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def _mask_token(tok: str) -> str:
    s = (tok or "").strip()
    if not s:
        return ""
    if len(s) <= 8:
        return "*" * len(s)
    return f"{s[:4]}****{s[-4:]}"


def load_github_config() -> Dict[str, Any]:
    with _CFG_LOCK:
        cfg = dict(DEFAULT_GITHUB_CONFIG)
        if GITHUB_CONFIG_FILE.is_file():
            try:
                raw = json.loads(GITHUB_CONFIG_FILE.read_text(encoding="utf-8"))
                if isinstance(raw, dict):
                    for k in DEFAULT_GITHUB_CONFIG:
                        if k in raw and raw[k] is not None:
                            cfg[k] = raw[k]
            except Exception:
                pass
        cfg["default_branch"] = str(cfg.get("default_branch") or "main").strip() or "main"
        cfg["auto_commit_push"] = bool(cfg.get("auto_commit_push", True))
        return cfg


def save_github_config(updates: Dict[str, Any]) -> Dict[str, Any]:
    with _CFG_LOCK:
        cfg = dict(DEFAULT_GITHUB_CONFIG)
        if GITHUB_CONFIG_FILE.is_file():
            try:
                raw = json.loads(GITHUB_CONFIG_FILE.read_text(encoding="utf-8"))
                if isinstance(raw, dict):
                    cfg.update({k: v for k, v in raw.items() if k in DEFAULT_GITHUB_CONFIG})
            except Exception:
                pass

        for k in (
            "default_repo_url",
            "default_branch",
            "auto_commit_push",
            "commit_author_name",
            "commit_author_email",
            "connected_user",
        ):
            if k in updates and updates[k] is not None:
                cfg[k] = updates[k]

        if "token" in updates and updates["token"] is not None:
            raw_tok = str(updates["token"]).strip()
            # 빈 문자열이면 기존 유지가 아니라 명시적 clear_token 옵션으로만 제거하거나 새 토큰 반영
            if raw_tok:
                cfg["token"] = raw_tok
            elif updates.get("clear_token"):
                cfg["token"] = ""
                cfg["connected_user"] = None

        cfg["default_repo_url"] = str(cfg.get("default_repo_url") or "").strip()
        cfg["default_branch"] = str(cfg.get("default_branch") or "main").strip() or "main"
        cfg["auto_commit_push"] = bool(cfg.get("auto_commit_push", True))
        cfg["commit_author_name"] = str(cfg.get("commit_author_name") or "VINCO AI Office").strip() or "VINCO AI Office"
        cfg["commit_author_email"] = str(cfg.get("commit_author_email") or "vinco-ai@local").strip() or "vinco-ai@local"
        cfg["updated_at"] = _utc_now()

        GITHUB_CONFIG_FILE.parent.mkdir(parents=True, exist_ok=True)
        tmp = GITHUB_CONFIG_FILE.with_suffix(".tmp")
        tmp.write_text(json.dumps(cfg, ensure_ascii=False, indent=2), encoding="utf-8")
        os.replace(tmp, GITHUB_CONFIG_FILE)
        return cfg


def sanitize_github_config(cfg: Dict[str, Any]) -> Dict[str, Any]:
    tok = str(cfg.get("token") or "").strip()
    return {
        "has_token": bool(tok),
        "token_masked": _mask_token(tok),
        "default_repo_url": str(cfg.get("default_repo_url") or ""),
        "default_branch": str(cfg.get("default_branch") or "main"),
        "auto_commit_push": bool(cfg.get("auto_commit_push", True)),
        "commit_author_name": str(cfg.get("commit_author_name") or "VINCO AI Office"),
        "commit_author_email": str(cfg.get("commit_author_email") or "vinco-ai@local"),
        "connected_user": cfg.get("connected_user"),
        "updated_at": str(cfg.get("updated_at") or ""),
    }


def _git_headers(token: str) -> Dict[str, str]:
    return {
        "Authorization": f"Bearer {token.strip()}",
        "Accept": "application/vnd.github+json",
        "X-GitHub-Api-Version": "2022-11-28",
        "User-Agent": "VINCO-AI-Virtual-Office/1.0",
    }


def verify_github_token(token: str) -> Dict[str, Any]:
    tok = (token or "").strip()
    if not tok:
        return {"ok": False, "error": "GitHub Personal Access Token을 입력해 주세요."}
    try:
        res = requests.get(f"{_GITHUB_API_BASE}/user", headers=_git_headers(tok), timeout=10)
        if res.status_code == 200:
            u = res.json() or {}
            user_info = {
                "login": str(u.get("login") or ""),
                "name": str(u.get("name") or u.get("login") or ""),
                "html_url": str(u.get("html_url") or ""),
                "avatar_url": str(u.get("avatar_url") or ""),
            }
            return {"ok": True, "user": user_info}
        err_msg = ""
        try:
            err_msg = str((res.json() or {}).get("message") or "")
        except Exception:
            err_msg = res.text[:200]
        return {"ok": False, "error": f"GitHub 인증 실패 (HTTP {res.status_code}): {err_msg}"}
    except Exception as exc:
        return {"ok": False, "error": f"GitHub API 연결 오류: {exc}"}


def list_github_repos(token: str = "", per_page: int = 30) -> Dict[str, Any]:
    cfg = load_github_config()
    eff_tok = (token or cfg.get("token") or "").strip()
    if not eff_tok:
        return {"ok": False, "repos": [], "error": "연결된 GitHub 토큰이 없습니다."}
    try:
        res = requests.get(
            f"{_GITHUB_API_BASE}/user/repos",
            params={"sort": "updated", "per_page": max(1, min(100, int(per_page)))},
            headers=_git_headers(eff_tok),
            timeout=12,
        )
        if res.status_code != 200:
            return {"ok": False, "repos": [], "error": f"저장소 목록 조회 실패 (HTTP {res.status_code})"}
        raw_repos = res.json() or []
        repos = [
            {
                "full_name": str(r.get("full_name") or ""),
                "name": str(r.get("name") or ""),
                "clone_url": str(r.get("clone_url") or ""),
                "html_url": str(r.get("html_url") or ""),
                "default_branch": str(r.get("default_branch") or "main"),
                "private": bool(r.get("private", False)),
                "updated_at": str(r.get("updated_at") or ""),
            }
            for r in raw_repos
            if isinstance(r, dict)
        ]
        return {"ok": True, "repos": repos}
    except Exception as exc:
        return {"ok": False, "repos": [], "error": f"GitHub 저장소 목록 요청 오류: {exc}"}


def _run_git(
    args: List[str],
    cwd: Path,
    token: str = "",
    timeout: int = 60,
) -> Tuple[int, str, str]:
    git_bin = shutil.which("git")
    if not git_bin:
        return 127, "", "로컬 시스템에 git CLI가 설치되어 있지 않습니다."

    env = os.environ.copy()
    env["GIT_TERMINAL_PROMPT"] = "0"
    env.setdefault("LC_ALL", "C.UTF-8")

    askpass_dir: Optional[Path] = None
    try:
        eff_tok = (token or "").strip()
        if eff_tok:
            askpass_dir = Path(tempfile.mkdtemp(prefix="vinco_git_ap_"))
            helper_py = askpass_dir / "askpass.py"
            helper_py.write_text(
                "import os, sys\n"
                "prompt = ' '.join(sys.argv[1:]).lower()\n"
                "if 'username' in prompt:\n"
                "    print('x-access-token')\n"
                "else:\n"
                "    print(os.environ.get('_VINCO_GIT_PAT', ''))\n",
                encoding="utf-8",
            )
            helper_cmd = askpass_dir / "askpass.cmd"
            helper_cmd.write_text(
                f'@"{sys.executable}" "{helper_py}" %*\r\n',
                encoding="utf-8",
            )
            env["_VINCO_GIT_PAT"] = eff_tok
            env["GIT_ASKPASS"] = str(helper_cmd)

        proc = subprocess.run(
            [git_bin, *args],
            cwd=str(cwd),
            env=env,
            capture_output=True,
            text=True,
            encoding="utf-8",
            errors="replace",
            timeout=timeout,
            shell=False,
        )
        return proc.returncode, (proc.stdout or "").strip(), (proc.stderr or "").strip()
    except subprocess.TimeoutExpired:
        return 124, "", f"git 명령 제한시간 초과 ({timeout}초): git {' '.join(args[:2])}"
    except Exception as exc:
        return 1, "", f"git 실행 예외: {exc}"
    finally:
        if askpass_dir and askpass_dir.exists():
            shutil.rmtree(askpass_dir, ignore_errors=True)


def _is_sensitive_relpath(rel_path: str) -> bool:
    norm = rel_path.replace("\\", "/").strip()
    name = norm.split("/")[-1]
    for pat in _SENSITIVE_PATTERNS:
        if fnmatch.fnmatch(name, pat) or fnmatch.fnmatch(norm, pat):
            return True
    return False


def _unstage_sensitive_files(repo_dir: Path) -> List[str]:
    rc, out, _ = _run_git(["diff", "--cached", "--name-only"], repo_dir)
    if rc != 0 or not out:
        return []
    removed: List[str] = []
    for line in out.splitlines():
        p = line.strip()
        if p and _is_sensitive_relpath(p):
            _run_git(["reset", "-q", "HEAD", "--", p], repo_dir)
            removed.append(p)
    return removed


def get_git_repo_status(repo_dir: Path) -> Dict[str, Any]:
    git_bin = shutil.which("git")
    git_version = ""
    if git_bin:
        rc_v, out_v, _ = _run_git(["--version"], ROOT if ROOT.exists() else repo_dir)
        if rc_v == 0:
            git_version = out_v

    target = Path(repo_dir)
    if not target.exists():
        return {
            "git_available": bool(git_bin),
            "git_version": git_version,
            "is_git_repo": False,
            "repo_dir": str(target),
            "branch": "",
            "remote_url": "",
            "changed_count": 0,
            "changed_files": [],
            "last_commit": "",
            "ahead": 0,
            "behind": 0,
        }

    rc_top, top_out, _ = _run_git(["rev-parse", "--show-toplevel"], target)
    if rc_top != 0 or not top_out:
        return {
            "git_available": bool(git_bin),
            "git_version": git_version,
            "is_git_repo": False,
            "repo_dir": str(target),
            "branch": "",
            "remote_url": "",
            "changed_count": 0,
            "changed_files": [],
            "last_commit": "",
            "ahead": 0,
            "behind": 0,
        }

    rc_br, br_out, _ = _run_git(["symbolic-ref", "--short", "HEAD"], target)
    if rc_br != 0 or not br_out:
        _, br_out, _ = _run_git(["rev-parse", "--abbrev-ref", "HEAD"], target)
    _, rem_out, _ = _run_git(["remote", "get-url", "origin"], target)
    _, st_out, _ = _run_git(["status", "--porcelain"], target)
    _, log_out, _ = _run_git(["log", "-1", "--pretty=format:%h · %s (%cr)"], target)

    changed_lines = [ln for ln in st_out.splitlines() if ln.strip()]
    ahead, behind = 0, 0
    rc_ab, ab_out, _ = _run_git(["rev-list", "--left-right", "--count", "HEAD...@{upstream}"], target)
    if rc_ab == 0 and ab_out:
        parts = ab_out.split()
        if len(parts) == 2 and parts[0].isdigit() and parts[1].isdigit():
            ahead, behind = int(parts[0]), int(parts[1])

    return {
        "git_available": bool(git_bin),
        "git_version": git_version,
        "is_git_repo": True,
        "repo_root": top_out,
        "repo_dir": str(target),
        "branch": br_out or "main",
        "remote_url": rem_out,
        "changed_count": len(changed_lines),
        "changed_files": changed_lines[:25],
        "last_commit": log_out,
        "ahead": ahead,
        "behind": behind,
    }


def ensure_git_repo(repo_dir: Path, remote_url: str = "", branch: str = "main") -> Dict[str, Any]:
    target = Path(repo_dir)
    target.mkdir(parents=True, exist_ok=True)
    eff_branch = (branch or "main").strip() or "main"
    eff_remote = (remote_url or "").strip()

    rc_top, _, _ = _run_git(["rev-parse", "--show-toplevel"], target)
    initialized_new = False
    if rc_top != 0:
        rc_i, out_i, err_i = _run_git(["init", "-b", eff_branch], target)
        if rc_i != 0:
            # 구형 git 폴백
            rc_i2, _, err_i2 = _run_git(["init"], target)
            if rc_i2 != 0:
                return {"ok": False, "error": f"git init 실패: {err_i2 or err_i}"}
            _run_git(["checkout", "-B", eff_branch], target)
        initialized_new = True

    if eff_remote:
        rc_rem, cur_rem, _ = _run_git(["remote", "get-url", "origin"], target)
        is_main_workspace_root = target.resolve() == ROOT.resolve()
        if rc_rem != 0 or not cur_rem:
            rc_a, _, err_a = _run_git(["remote", "add", "origin", eff_remote], target)
            if rc_a != 0:
                return {"ok": False, "error": f"origin 원격 추가 실패: {err_a}"}
        elif not is_main_workspace_root and cur_rem.strip() != eff_remote:
            rc_s, _, err_s = _run_git(["remote", "set-url", "origin", eff_remote], target)
            if rc_s != 0:
                return {"ok": False, "error": f"origin 원격 변경 실패: {err_s}"}

    return {"ok": True, "initialized_new": initialized_new, "status": get_git_repo_status(target)}


def git_pull_repo(
    repo_dir: Path,
    branch: str = "",
    remote_url: str = "",
    token: str = "",
) -> Dict[str, Any]:
    cfg = load_github_config()
    eff_tok = (token or cfg.get("token") or "").strip()
    eff_branch = (branch or cfg.get("default_branch") or "main").strip() or "main"
    target = Path(repo_dir)

    ensured = ensure_git_repo(target, remote_url=remote_url, branch=eff_branch)
    if not ensured.get("ok"):
        return ensured
    st = ensured["status"]
    if not st.get("remote_url"):
        return {"ok": False, "error": "원격 저장소(origin)가 연결되어 있지 않습니다.", "status": st}

    use_branch = (branch or st.get("branch") or eff_branch).strip()
    rc_f, out_f, err_f = _run_git(["fetch", "origin"], target, token=eff_tok, timeout=60)
    if rc_f != 0:
        return {"ok": False, "error": f"git fetch 실패: {err_f or out_f}", "status": get_git_repo_status(target)}

    # 원격 브랜치가 존재하는지 확인 (빈 bare/초기 원격 저장소 대응)
    rc_ls, ls_out, _ = _run_git(["ls-remote", "--heads", "origin", use_branch], target, token=eff_tok, timeout=20)
    if rc_ls == 0 and not ls_out.strip():
        return {
            "ok": True,
            "pulled": False,
            "message": f"원격 저장소에 '{use_branch}' 브랜치가 아직 없습니다(첫 푸시 대기).",
            "status": get_git_repo_status(target),
        }

    rc_p, out_p, err_p = _run_git(
        ["pull", "--rebase", "--autostash", "origin", use_branch],
        target,
        token=eff_tok,
        timeout=90,
    )
    if rc_p != 0:
        _run_git(["rebase", "--abort"], target)
        return {
            "ok": False,
            "pulled": False,
            "error": f"git pull --rebase 충돌/실패(원복 완료): {err_p or out_p}",
            "status": get_git_repo_status(target),
        }

    return {
        "ok": True,
        "pulled": True,
        "message": out_p or "원격 저장소 최신 변경사항을 반영했습니다.",
        "status": get_git_repo_status(target),
    }


def git_commit_and_push(
    repo_dir: Path,
    message: str,
    branch: str = "",
    remote_url: str = "",
    push: bool = True,
    auto_pull_first: bool = False,
    stage_paths: Optional[List[str]] = None,
    force_add_paths: bool = False,
    token: str = "",
) -> Dict[str, Any]:
    cfg = load_github_config()
    eff_tok = (token or cfg.get("token") or "").strip()
    eff_branch = (branch or cfg.get("default_branch") or "main").strip() or "main"
    commit_msg = (message or "").strip() or f"chore(vinco): update deliverables ({_utc_now()})"
    target = Path(repo_dir)

    ensured = ensure_git_repo(target, remote_url=remote_url, branch=eff_branch)
    if not ensured.get("ok"):
        return ensured
    st = ensured["status"]
    use_branch = (branch or st.get("branch") or eff_branch).strip()

    # 기존 커밋이 있고 auto_pull_first가 켜져 있으면 pull 먼저 시도
    _, has_head_out, _ = _run_git(["rev-parse", "--verify", "HEAD"], target)
    if auto_pull_first and has_head_out and st.get("remote_url"):
        pull_res = git_pull_repo(target, branch=use_branch, remote_url=remote_url, token=eff_tok)
        if not pull_res.get("ok"):
            return pull_res

    if stage_paths:
        clean_paths = [str(p) for p in stage_paths if str(p).strip()]
        add_cmd = ["add"] + (["-f"] if force_add_paths else []) + ["--"] + clean_paths
    else:
        add_cmd = ["add", "-A"]

    rc_add, out_add, err_add = _run_git(add_cmd, target, timeout=60)
    if rc_add != 0:
        return {"ok": False, "error": f"git add 실패: {err_add or out_add}", "status": get_git_repo_status(target)}

    blocked_sensitive = _unstage_sensitive_files(target)

    rc_diff, diff_out, _ = _run_git(["diff", "--cached", "--name-only"], target)
    staged_files = [ln.strip() for ln in (diff_out or "").splitlines() if ln.strip()]
    committed = False
    commit_hash = ""
    commit_out = ""

    if staged_files:
        author_name = str(cfg.get("commit_author_name") or "VINCO AI Office")
        author_email = str(cfg.get("commit_author_email") or "vinco-ai@local")
        rc_c, out_c, err_c = _run_git(
            ["-c", f"user.name={author_name}", "-c", f"user.email={author_email}", "commit", "-m", commit_msg],
            target,
            timeout=60,
        )
        if rc_c != 0:
            return {"ok": False, "error": f"git commit 실패: {err_c or out_c}", "status": get_git_repo_status(target)}
        committed = True
        commit_out = out_c
        _, commit_hash, _ = _run_git(["rev-parse", "--short", "HEAD"], target)

    st_after_commit = get_git_repo_status(target)
    if not committed and (not push or not st_after_commit.get("remote_url")):
        return {
            "ok": True,
            "committed": False,
            "pushed": False,
            "blocked_sensitive": blocked_sensitive,
            "message": "커밋할 변경 사항이 없습니다.",
            "status": st_after_commit,
        }

    # push 요청이 없으면 commit까지만 수행하고 반환
    if not push:
        return {
            "ok": True,
            "committed": committed,
            "pushed": False,
            "commit_hash": commit_hash,
            "staged_count": len(staged_files),
            "blocked_sensitive": blocked_sensitive,
            "message": f"커밋 완료 ({commit_hash})" if committed else "커밋 완료",
            "status": st_after_commit,
        }

    if not st_after_commit.get("remote_url"):
        return {
            "ok": False,
            "committed": committed,
            "pushed": False,
            "commit_hash": commit_hash,
            "error": "원격 저장소(origin)가 설정되어 있지 않아 푸시할 수 없습니다.",
            "status": st_after_commit,
        }

    # 커밋 자체가 없을 때도 미푸시 상태(ahead > 0)면 push 시도
    _, has_head_now, _ = _run_git(["rev-parse", "--verify", "HEAD"], target)
    if not has_head_now:
        return {
            "ok": True,
            "committed": False,
            "pushed": False,
            "message": "커밋이 없어 푸시를 건너뛰었습니다.",
            "status": st_after_commit,
        }

    rc_p, out_p, err_p = _run_git(["push", "-u", "origin", use_branch], target, token=eff_tok, timeout=90)
    if rc_p != 0:
        combined_err = f"{err_p}\n{out_p}".lower()
        # non-fast-forward 거절 시 1회 pull --rebase 후 재푸시
        if any(tok in combined_err for tok in ("non-fast-forward", "fetch first", "rejected", "updates were rejected")):
            pull_retry = git_pull_repo(target, branch=use_branch, remote_url=remote_url, token=eff_tok)
            if not pull_retry.get("ok"):
                return {
                    "ok": False,
                    "committed": committed,
                    "pushed": False,
                    "commit_hash": commit_hash,
                    "error": f"푸시 전 자동 병합 실패: {pull_retry.get('error')}",
                    "status": get_git_repo_status(target),
                }
            rc_p2, out_p2, err_p2 = _run_git(["push", "-u", "origin", use_branch], target, token=eff_tok, timeout=90)
            if rc_p2 != 0:
                return {
                    "ok": False,
                    "committed": committed,
                    "pushed": False,
                    "commit_hash": commit_hash,
                    "error": f"git push 재시도 실패: {err_p2 or out_p2}",
                    "status": get_git_repo_status(target),
                }
            out_p, err_p = out_p2, err_p2
        else:
            return {
                "ok": False,
                "committed": committed,
                "pushed": False,
                "commit_hash": commit_hash,
                "error": f"git push 실패: {err_p or out_p}",
                "status": get_git_repo_status(target),
            }

    return {
        "ok": True,
        "committed": committed,
        "pushed": True,
        "commit_hash": commit_hash,
        "branch": use_branch,
        "remote_url": st_after_commit.get("remote_url"),
        "staged_count": len(staged_files),
        "blocked_sensitive": blocked_sensitive,
        "message": f"커밋({commit_hash or 'HEAD'}) 및 {use_branch} 원격 푸시 완료",
        "detail": (err_p or out_p or commit_out)[:400],
        "status": get_git_repo_status(target),
    }


def get_github_status(repo_dir: Optional[Path] = None) -> Dict[str, Any]:
    cfg = load_github_config()
    target = Path(repo_dir) if repo_dir else ROOT
    return {
        "ok": True,
        "config": sanitize_github_config(cfg),
        "repo_status": get_git_repo_status(target),
    }

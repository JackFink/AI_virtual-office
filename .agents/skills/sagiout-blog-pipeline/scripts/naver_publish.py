#!/usr/bin/env python3
"""네이버 블로그 스마트에디터 ONE 자동/반자동 발행 CLI (CDP 제어 · 기본 임시저장 / --publish 자동발행)."""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path


def _ensure_workspace_on_path() -> Path:
    here = Path(__file__).resolve()
    for parent in here.parents:
        if (parent / "backend" / "naver_blog_client.py").is_file():
            if str(parent) not in sys.path:
                sys.path.insert(0, str(parent))
            return parent
    raise RuntimeError("워크스페이스 루트(backend/naver_blog_client.py)를 찾을 수 없습니다.")


_ensure_workspace_on_path()

from backend.naver_blog_client import (  # noqa: E402
    get_naver_status,
    launch_naver_browser,
    post_markdown_to_naver,
    prepare_naver_html,
    save_naver_config,
    stop_naver_browser,
    wait_naver_browser_exit,
)


def _configure_stdio() -> None:
    for stream in (sys.stdout, sys.stderr):
        if hasattr(stream, "reconfigure"):
            stream.reconfigure(encoding="utf-8", errors="replace")


def _parse_tags(raw: str | None) -> list[str] | None:
    if raw is None:
        return None
    return [s.strip() for s in raw.split(",") if s.strip()]


def main(argv: list[str] | None = None) -> int:
    _configure_stdio()
    parser = argparse.ArgumentParser(
        description="네이버 블로그 스마트에디터 ONE CDP 자동화 CLI (기본 임시저장 / --publish 자동발행)"
    )
    sub = parser.add_subparsers(dest="cmd", required=True)

    sub.add_parser("status", help="네이버 블로그 설정 및 CDP 브라우저 상태 확인")

    p_cfg = sub.add_parser("configure", help="기본 네이버 블로그 ID, CDP 포트, 브라우저, 기본 태그 설정")
    p_cfg.add_argument("--blog-id", required=True, help="네이버 블로그 아이디 (blog.naver.com/<ID>)")
    p_cfg.add_argument("--cdp-port", type=int, default=19288, help="전용 브라우저 CDP 포트 (기본값: 19288)")
    p_cfg.add_argument("--browser", choices=["whale", "chrome", "edge"], default=None, help="사용할 브라우저 (기본: whale)")
    p_cfg.add_argument("--tags", default=None, help="기본 태그 쉼표 구분 (예: 날씨,일기)")

    p_login = sub.add_parser("login", help="전용 브라우저 프로필을 열어 수동 로그인(세션 저장)")
    p_login.add_argument("--blog-id", default=None, help="네이버 블로그 아이디")
    p_login.add_argument("--cdp-port", type=int, default=None, help="CDP 포트")
    p_login.add_argument("--browser", choices=["whale", "chrome", "edge"], default=None, help="사용할 브라우저 (whale/chrome/edge)")
    p_login.add_argument("--keep-alive", action="store_true", help="브라우저가 닫힐 때까지 대기해 창 유지")

    sub.add_parser("stop", help="실행 중인 네이버 블로그 전용 브라우저 종료")

    p_prep = sub.add_parser("prepare", help="수동 복사용 naver_ready.html 및 경량화 이미지 생성")
    p_prep.add_argument("md_path", type=Path, help="대상 마크다운(.md) 경로")
    p_prep.add_argument("--tags", default=None, help="쉼표 구분 태그")
    p_prep.add_argument("--raw-images", action="store_true", help="이미지 자동 리사이즈 생략")

    p_post = sub.add_parser("post", help="스마트에디터 ONE에 글·사진 입력 후 임시저장(기본) 또는 자동발행(--publish)")
    p_post.add_argument("md_path", type=Path, help="작성된 블로그 마크다운(.md) 경로")
    p_post.add_argument("--blog-id", default=None, help="대상 네이버 블로그 아이디")
    p_post.add_argument("--tags", default=None, help="쉼표 구분 태그")
    p_post.add_argument("--publish", action="store_true", help="임시저장 후 발행 버튼 클릭까지 자동 실행")
    p_post.add_argument("--private", action="store_true", help="(--publish 시) 비공개 글로 발행")
    p_post.add_argument("--raw-images", action="store_true", help="이미지 자동 리사이즈/압축 생략")
    p_post.add_argument("--dry-run", action="store_true", help="브라우저를 열지 않고 파싱·실행 계획만 점검")
    p_post.add_argument("--cdp-port", type=int, default=None, help="CDP 포트")

    args = parser.parse_args(argv)

    try:
        if args.cmd == "status":
            out = get_naver_status()
        elif args.cmd == "configure":
            cfg = save_naver_config(
                blog_id=args.blog_id,
                cdp_port=args.cdp_port,
                default_tags=_parse_tags(args.tags),
                browser_type=args.browser,
            )
            out = {"ok": True, "config": cfg}
        elif args.cmd == "login":
            out = launch_naver_browser(
                blog_id=args.blog_id,
                open_login=True,
                cdp_port=args.cdp_port,
                browser_type=args.browser,
            )
            if args.keep_alive and out.get("ok"):
                print(json.dumps(out, ensure_ascii=False, indent=2), flush=True)
                wait_naver_browser_exit(cdp_port=out.get("cdp_port"))
                return 0
        elif args.cmd == "stop":
            out = stop_naver_browser()
        elif args.cmd == "prepare":
            out = prepare_naver_html(
                md_path=args.md_path,
                tags=_parse_tags(args.tags),
                optimize_images=not args.raw_images,
            )
        elif args.cmd == "post":
            out = post_markdown_to_naver(
                md_path=args.md_path,
                blog_id=args.blog_id,
                tags=_parse_tags(args.tags),
                auto_publish=bool(args.publish),
                is_private=bool(args.private),
                optimize_images=not args.raw_images,
                dry_run=bool(args.dry_run),
                cdp_port=args.cdp_port,
            )
        else:
            raise ValueError(f"알 수 없는 명령: {args.cmd}")

        print(json.dumps(out, ensure_ascii=False, indent=2))
        return 0 if out.get("ok", True) else 1
    except Exception as exc:
        print(json.dumps({"ok": False, "error": str(exc) or repr(exc)}, ensure_ascii=False, indent=2), file=sys.stderr)
        return 1


if __name__ == "__main__":
    raise SystemExit(main())

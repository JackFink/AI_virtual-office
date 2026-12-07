#!/usr/bin/env python3
"""Google Blogger API v3 작성·배포·수정 CLI (OAuth 2.0 PKCE + Google Drive 이미지 자동 업로드)."""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path


def _ensure_workspace_on_path() -> Path:
    here = Path(__file__).resolve()
    for parent in here.parents:
        if (parent / "backend" / "blogger_client.py").is_file():
            if str(parent) not in sys.path:
                sys.path.insert(0, str(parent))
            return parent
    raise RuntimeError("워크스페이스 루트(backend/blogger_client.py)를 찾을 수 없습니다.")


_ensure_workspace_on_path()

from backend.blogger_client import (  # noqa: E402
    delete_post,
    disconnect_blogger,
    get_blogger_status,
    list_blogs,
    list_posts,
    publish_markdown_file,
    publish_post,
    revert_post,
    run_local_loopback_oauth,
    save_blogger_oauth_client_json,
    set_default_blog_id,
)


def _configure_stdio() -> None:
    for stream in (sys.stdout, sys.stderr):
        if hasattr(stream, "reconfigure"):
            stream.reconfigure(encoding="utf-8", errors="replace")


def _parse_labels(raw: str | None) -> list[str] | None:
    if raw is None:
        return None
    items = [s.strip() for s in raw.split(",") if s.strip()]
    return items


def main(argv: list[str] | None = None) -> int:
    _configure_stdio()
    parser = argparse.ArgumentParser(
        description="Google Blogger API v3 글 작성·배포·수정·임시저장 CLI"
    )
    sub = parser.add_subparsers(dest="cmd", required=True)

    sub.add_parser("status", help="Blogger OAuth 연결 및 기본 블로그 상태 확인")

    p_set_client = sub.add_parser("set-client", help="Google OAuth client_secret.json 파일 등록")
    p_set_client.add_argument("json_path", type=Path, help="다운로드한 OAuth client_secret JSON 경로")

    p_auth = sub.add_parser("auth", help="브라우저 OAuth 2.0 로그인 (blogger + drive.file 권한)")
    p_auth.add_argument("--port", type=int, default=8765, help="로컬 콜백 포트 (기본값: 8765)")
    p_auth.add_argument("--no-browser", action="store_true", help="브라우저 자동 실행 안 함")

    sub.add_parser("disconnect", help="저장된 Blogger OAuth 토큰 삭제")
    sub.add_parser("blogs", help="연결된 계정의 Blogger 블로그 목록 조회")

    p_set_blog = sub.add_parser("set-blog", help="기본 blog_id 설정")
    p_set_blog.add_argument("blog_id", help="기본으로 사용할 Blogger 블로그 ID")

    p_list = sub.add_parser("list", help="블로그 게시물 목록 조회")
    p_list.add_argument("--blog-id", default=None, help="대상 blog_id (생략 시 기본 블로그)")
    p_list.add_argument("--status", default="all", choices=["all", "live", "draft", "scheduled"], help="게시 상태 필터")
    p_list.add_argument("--max-results", type=int, default=20, help="최대 조회 개수")

    p_create = sub.add_parser("create", help="마크다운 파일로 새 Blogger 글 작성 (기본: 임시저장)")
    p_create.add_argument("md_path", type=Path, help="작성된 블로그 마크다운(.md) 경로")
    p_create.add_argument("--blog-id", default=None, help="대상 blog_id")
    p_create.add_argument("--labels", default=None, help="쉼표로 구분한 라벨 (예: 날씨,일기)")
    p_create.add_argument("--publish", action="store_true", help="임시저장이 아니라 즉시 공개 발행")
    p_create.add_argument("--no-upload-images", action="store_true", help="로컬 이미지 Drive 자동 업로드 건너뛰기")
    p_create.add_argument("--raw-images", action="store_true", help="이미지 자동 리사이즈/압축 없이 원본 업로드")

    p_update = sub.add_parser("update", help="마크다운 파일로 기존 Blogger 글 전체 수정 (PUT)")
    p_update.add_argument("md_path", type=Path, help="수정된 블로그 마크다운(.md) 경로")
    p_update.add_argument("--post-id", default=None, help="수정할 post_id (생략 시 .blogger_state.json 사용)")
    p_update.add_argument("--blog-id", default=None, help="대상 blog_id")
    p_update.add_argument("--labels", default=None, help="쉼표로 구분한 라벨")
    p_update.add_argument("--no-upload-images", action="store_true", help="로컬 이미지 Drive 자동 업로드 건너뛰기")
    p_update.add_argument("--raw-images", action="store_true", help="이미지 자동 리사이즈/압축 없이 원본 업로드")

    p_pub = sub.add_parser("publish", help="초안(draft) 상태 글을 공개 발행")
    p_pub.add_argument("post_id", help="발행할 post_id")
    p_pub.add_argument("--blog-id", default=None, help="대상 blog_id")
    p_pub.add_argument("--publish-date", default=None, help="예약 발행 ISO 시각 (선택)")

    p_rev = sub.add_parser("revert", help="공개된 글을 초안(draft) 상태로 되돌리기")
    p_rev.add_argument("post_id", help="되돌릴 post_id")
    p_rev.add_argument("--blog-id", default=None, help="대상 blog_id")

    p_del = sub.add_parser("delete", help="Blogger 글 삭제 (기본: 휴지통 이동)")
    p_del.add_argument("post_id", help="삭제할 post_id")
    p_del.add_argument("--blog-id", default=None, help="대상 blog_id")
    p_del.add_argument("--permanent", action="store_true", help="휴지통 거치지 않고 영구 삭제")

    args = parser.parse_args(argv)

    try:
        if args.cmd == "status":
            out = get_blogger_status()
        elif args.cmd == "set-client":
            if not args.json_path.is_file():
                raise FileNotFoundError(f"JSON 파일을 찾을 수 없습니다: {args.json_path}")
            out = save_blogger_oauth_client_json(args.json_path.read_text(encoding="utf-8"))
        elif args.cmd == "auth":
            tok = run_local_loopback_oauth(port=args.port, open_browser=not args.no_browser)
            out = {"ok": True, "email": tok.get("email"), "scope": tok.get("scope")}
        elif args.cmd == "disconnect":
            out = disconnect_blogger()
        elif args.cmd == "blogs":
            out = {"ok": True, "items": list_blogs()}
        elif args.cmd == "set-blog":
            out = set_default_blog_id(args.blog_id)
        elif args.cmd == "list":
            out = {"ok": True, "items": list_posts(blog_id=args.blog_id, status=args.status, max_results=args.max_results)}
        elif args.cmd == "create":
            out = publish_markdown_file(
                md_path=args.md_path,
                blog_id=args.blog_id,
                labels=_parse_labels(args.labels),
                is_draft=not args.publish,
                upload_images=not args.no_upload_images,
                mode="create",
                optimize_images=not args.raw_images,
            )
        elif args.cmd == "update":
            out = publish_markdown_file(
                md_path=args.md_path,
                blog_id=args.blog_id,
                post_id=args.post_id,
                labels=_parse_labels(args.labels),
                upload_images=not args.no_upload_images,
                mode="update",
                optimize_images=not args.raw_images,
            )
        elif args.cmd == "publish":
            out = {"ok": True, "post": publish_post(args.post_id, publish_date=args.publish_date, blog_id=args.blog_id)}
        elif args.cmd == "revert":
            out = {"ok": True, "post": revert_post(args.post_id, blog_id=args.blog_id)}
        elif args.cmd == "delete":
            out = {"ok": True, "result": delete_post(args.post_id, use_trash=not args.permanent, blog_id=args.blog_id)}
        else:
            raise ValueError(f"알 수 없는 명령: {args.cmd}")

        print(json.dumps(out, ensure_ascii=False, indent=2))
        return 0
    except Exception as exc:
        print(json.dumps({"ok": False, "error": str(exc)}, ensure_ascii=False, indent=2), file=sys.stderr)
        return 1


if __name__ == "__main__":
    raise SystemExit(main())

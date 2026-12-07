#!/usr/bin/env python3
"""사기아웃(sagiout) 블로그 포스팅 자동 검수 스크립트."""

from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path

FORBIDDEN_FIRST_PERSON_RE = re.compile(
    r"(?<![가-힣])(저는|제가|저를|저도|저의|저에게|나는|내가|나를|나도|나의|나에게)(?![가-힣])"
)
HONORIFIC_ENDING_RE = re.compile(
    r"(습니다|합니다|됩니다|입니다|해요|예요|이에요|어요|아요|세요|죠)[.!?…\"'”’\)\]]*$"
)
COMIC_HONORIFIC_EXCEPTION_RE = re.compile(
    r"(해드리겠다|드리겠다|아실\s*것이다|보실\s*것이다|알\s*것이다|있으실\s*것이다)"
)
PHOTO_TAG_RE = re.compile(r"\[사진\]|!\[[^\]]*\]\([^\)]+\)")
LIST_LINE_RE = re.compile(r"^\s*(?:[-*+]|\d+[.)])\s+")
HR_LINE_RE = re.compile(r"^\s*(?:-{3,}|\*{3,}|_{3,})\s*$")

MANUAL_CHECKS = [
    "도입부 엉뚱한 선언 + 2~3줄 말장난 후 본론 전환 여부",
    "마무리 선전포고 / 다짐 / 다음 편 예고 여부",
    "말장난·단어 비틀기·인물 갖다붙이기 최소 2회 이상 여부",
    "[사진] 직전 또는 직후 1줄 감탄·서술 존재 여부",
    "심한 욕설/성적 표현/타인 비방 미포함 여부",
]


def _configure_stdio() -> None:
    for stream in (sys.stdout, sys.stderr):
        if hasattr(stream, "reconfigure"):
            stream.reconfigure(encoding="utf-8", errors="replace")


def _strip_code_fence_lines(lines: list[str]) -> list[tuple[int, str, bool]]:
    """각 줄에 대해 (1-based line_no, text, is_code) 튜플 리스트를 반환한다."""
    result: list[tuple[int, str, bool]] = []
    in_code = False
    for idx, line in enumerate(lines, start=1):
        stripped = line.strip()
        if stripped.startswith("```") or stripped.startswith("~~~"):
            in_code = not in_code
            result.append((idx, line, True))
            continue
        result.append((idx, line, in_code))
    return result


def _is_special_markdown_line(stripped: str) -> bool:
    if not stripped:
        return True
    if stripped.startswith("#"):
        return True
    if stripped.startswith(">"):
        return True
    if LIST_LINE_RE.match(stripped):
        return True
    if HR_LINE_RE.match(stripped):
        return True
    if PHOTO_TAG_RE.search(stripped):
        return True
    if stripped.startswith("<!--") and stripped.endswith("-->"):
        return True
    return False


def validate_markdown(text: str, min_chars: int = 1500) -> dict:
    lines = text.splitlines()
    annotated = _strip_code_fence_lines(lines)

    # 1. min_length
    char_count = len(text)
    min_length_passed = char_count >= min_chars

    # 2. heading_structure
    h1_lines = [
        idx
        for idx, line, is_code in annotated
        if not is_code and re.match(r"^#\s+\S", line.lstrip())
    ]
    h2_lines = [
        (idx, line.strip())
        for idx, line, is_code in annotated
        if not is_code and re.match(r"^##\s+\S", line.lstrip())
    ]
    heading_passed = len(h1_lines) >= 1

    # 3. first_person
    bonin_count = 0
    forbidden_hits: list[dict] = []
    for idx, line, is_code in annotated:
        if is_code:
            continue
        bonin_count += len(re.findall(r"본인", line))
        for match in FORBIDDEN_FIRST_PERSON_RE.finditer(line):
            forbidden_hits.append(
                {
                    "line": idx,
                    "token": match.group(1),
                    "excerpt": line.strip()[:80],
                }
            )
    first_person_passed = bonin_count >= 1 and len(forbidden_hits) == 0

    # 4. sentence_endings
    honorific_hits: list[dict] = []
    for idx, line, is_code in annotated:
        if is_code:
            continue
        stripped = line.strip()
        if _is_special_markdown_line(stripped):
            continue
        if COMIC_HONORIFIC_EXCEPTION_RE.search(stripped):
            continue
        if HONORIFIC_ENDING_RE.search(stripped):
            honorific_hits.append({"line": idx, "excerpt": stripped[:80]})
    sentence_endings_passed = len(honorific_hits) == 0

    # 5. short_pacing
    long_paragraphs: list[dict] = []
    two_line_paragraphs: list[dict] = []
    current_block: list[tuple[int, str]] = []

    def _flush_block() -> None:
        if not current_block:
            return
        if len(current_block) >= 3:
            long_paragraphs.append(
                {
                    "start_line": current_block[0][0],
                    "end_line": current_block[-1][0],
                    "line_count": len(current_block),
                    "excerpt": current_block[0][1][:80],
                }
            )
        elif len(current_block) == 2:
            two_line_paragraphs.append(
                {
                    "start_line": current_block[0][0],
                    "end_line": current_block[-1][0],
                    "line_count": 2,
                    "excerpt": current_block[0][1][:80],
                }
            )
        current_block.clear()

    for idx, line, is_code in annotated:
        stripped = line.strip()
        if is_code or _is_special_markdown_line(stripped):
            _flush_block()
            continue
        current_block.append((idx, stripped))
    _flush_block()
    short_pacing_passed = len(long_paragraphs) == 0

    # 6. photo_tags
    photo_tag_total = sum(
        len(PHOTO_TAG_RE.findall(line))
        for _, line, is_code in annotated
        if not is_code
    )
    missing_photo_sections: list[dict] = []
    if h2_lines:
        h2_line_numbers = {idx for idx, _ in h2_lines}
        for h2_idx, h2_text in h2_lines:
            non_blank_seen = 0
            found_photo = False
            for next_idx, next_line, next_is_code in annotated[h2_idx:]:
                if next_is_code:
                    continue
                if next_idx in h2_line_numbers:
                    break
                next_stripped = next_line.strip()
                if not next_stripped:
                    continue
                non_blank_seen += 1
                if PHOTO_TAG_RE.search(next_stripped):
                    found_photo = True
                    break
                if non_blank_seen >= 3:
                    break
            if not found_photo:
                missing_photo_sections.append({"line": h2_idx, "heading": h2_text})
        photo_tags_passed = len(missing_photo_sections) == 0
    else:
        photo_tags_passed = photo_tag_total >= 1

    checks = {
        "min_length": {
            "passed": min_length_passed,
            "char_count": char_count,
            "min_chars": min_chars,
        },
        "heading_structure": {
            "passed": heading_passed,
            "h1_count": len(h1_lines),
            "h2_count": len(h2_lines),
        },
        "first_person": {
            "passed": first_person_passed,
            "bonin_count": bonin_count,
            "forbidden_hits": forbidden_hits,
        },
        "sentence_endings": {
            "passed": sentence_endings_passed,
            "honorific_hits": honorific_hits,
        },
        "short_pacing": {
            "passed": short_pacing_passed,
            "long_paragraphs_3plus": long_paragraphs,
            "two_line_paragraphs_warning": two_line_paragraphs,
        },
        "photo_tags": {
            "passed": photo_tags_passed,
            "total_photo_tags": photo_tag_total,
            "h2_count": len(h2_lines),
            "missing_h2_sections": missing_photo_sections,
        },
    }
    all_passed = all(item["passed"] for item in checks.values())

    return {
        "passed": all_passed,
        "checks": checks,
        "manual_checks": MANUAL_CHECKS,
    }


def _print_human_report(file_path: Path, report: dict) -> None:
    checks = report["checks"]
    status_word = "PASS" if report["passed"] else "FAIL"
    print(f"[{status_word}] 사기아웃 문체 검수 결과: {file_path}")
    print("-" * 60)

    c1 = checks["min_length"]
    print(
        f"1. min_length: {'PASS' if c1['passed'] else 'FAIL'} "
        f"({c1['char_count']}자 / 최소 {c1['min_chars']}자)"
    )

    c2 = checks["heading_structure"]
    print(
        f"2. heading_structure: {'PASS' if c2['passed'] else 'FAIL'} "
        f"(H1 {c2['h1_count']}개, H2 {c2['h2_count']}개)"
    )

    c3 = checks["first_person"]
    print(
        f"3. first_person: {'PASS' if c3['passed'] else 'FAIL'} "
        f"('본인' {c3['bonin_count']}회, 금지 1인칭 {len(c3['forbidden_hits'])}건)"
    )
    for hit in c3["forbidden_hits"]:
        print(f"   - L{hit['line']} [{hit['token']}]: {hit['excerpt']}")

    c4 = checks["sentence_endings"]
    print(
        f"4. sentence_endings: {'PASS' if c4['passed'] else 'FAIL'} "
        f"(경어체 종결 {len(c4['honorific_hits'])}건)"
    )
    for hit in c4["honorific_hits"]:
        print(f"   - L{hit['line']}: {hit['excerpt']}")

    c5 = checks["short_pacing"]
    print(
        f"5. short_pacing: {'PASS' if c5['passed'] else 'FAIL'} "
        f"(3줄 이상 연속 단락 {len(c5['long_paragraphs_3plus'])}건, "
        f"2줄 경고 {len(c5['two_line_paragraphs_warning'])}건)"
    )
    for p in c5["long_paragraphs_3plus"]:
        print(
            f"   - [FAIL] L{p['start_line']}-L{p['end_line']} ({p['line_count']}줄): {p['excerpt']}"
        )
    for p in c5["two_line_paragraphs_warning"]:
        print(
            f"   - [WARN] L{p['start_line']}-L{p['end_line']} (2줄): {p['excerpt']}"
        )

    c6 = checks["photo_tags"]
    print(
        f"6. photo_tags: {'PASS' if c6['passed'] else 'FAIL'} "
        f"(총 태그 {c6['total_photo_tags']}개, 누락 H2 {len(c6['missing_h2_sections'])}건)"
    )
    for sec in c6["missing_h2_sections"]:
        print(f"   - L{sec['line']} {sec['heading']} (직후 3 비공백 줄 내 [사진] 없음)")

    print("-" * 60)
    print("수동 점검 항목 (에이전트 직접 확인):")
    for idx, item in enumerate(report["manual_checks"], start=1):
        print(f"  {idx}. [ ] {item}")


def main(argv: list[str] | None = None) -> int:
    _configure_stdio()
    parser = argparse.ArgumentParser(
        description="사기아웃(sagiout) 블로그 마크다운 포스팅 6대 자동 검수 스크립트"
    )
    parser.add_argument("markdown_path", type=Path, help="검수할 마크다운 파일 경로")
    parser.add_argument(
        "--min-chars",
        type=int,
        default=1500,
        help="최소 글자 수 기준 (공백 포함, 기본값: 1500)",
    )
    parser.add_argument(
        "--json",
        action="store_true",
        help="검수 결과를 JSON으로 출력",
    )
    args = parser.parse_args(argv)

    if not args.markdown_path.exists():
        err = {"error": f"파일을 찾을 수 없습니다: {args.markdown_path}"}
        if args.json:
            print(json.dumps(err, ensure_ascii=False, indent=2))
        else:
            print(err["error"], file=sys.stderr)
        return 1

    text = args.markdown_path.read_text(encoding="utf-8")
    report = validate_markdown(text, min_chars=args.min_chars)
    report["file"] = str(args.markdown_path)

    if args.json:
        print(json.dumps(report, ensure_ascii=False, indent=2))
    else:
        _print_human_report(args.markdown_path, report)

    return 0 if report["passed"] else 1


if __name__ == "__main__":
    raise SystemExit(main())

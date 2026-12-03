# -*- coding: utf-8 -*-
"""웹 화면 자동 점검 (AI 디자인 검수용)

사용:
    python check_page.py <index.html 경로 또는 http 주소> [캡처 저장 폴더]

하는 일:
    - 1440x900(데스크톱), 390x844(휴대폰) 두 폭으로 엽니다
    - 5초 기다린 뒤 첫 화면을 캡처합니다 (shot_desktop_top.png / shot_mobile_top.png)
    - 화면 단위로 내려가며 캡처합니다 (shot_scroll_01.png ..., 휴대폰은 _m)
    - 옆으로 밀리는 폭(overflow), 콘솔·페이지 오류 수(errors),
      글자와 바탕의 대비가 모자란 곳(lowContrast)을 출력합니다

준비:
    pip install playwright pillow
    python -m playwright install chromium   (크롬이 깔려 있으면 생략 가능)

숫자가 전부 0이어도 "예쁘다"는 뜻은 아닙니다. 캡처를 반드시 직접 열어 보세요.
"""
import os
import sys

from PIL import Image
from playwright.sync_api import sync_playwright

SEL = "p, h1, h2, h3, dd, dt, li, span, a, time, figcaption, small, label, button, th, td"
WAIT_MS = 5000      # 첫 화면이 완성될 때까지 기다리는 시간
MAX_SCREENS = 18    # 내려가며 찍는 최대 장수


def lin(c):
    c = c / 255
    return c / 12.92 if c <= 0.04045 else ((c + 0.055) / 1.055) ** 2.4


def lum(rgb):
    r, g, b = rgb[:3]
    return 0.2126 * lin(r) + 0.7152 * lin(g) + 0.0722 * lin(b)


def contrast(pg, tmp, worst):
    """보이는 글자마다 글자색과 그 자리 바탕의 대비를 잽니다.
    글자를 잠깐 투명하게 만들고 찍어서, 사진·그라데이션 위 글자도 실제 바탕으로 잽니다."""
    boxes = pg.evaluate(
        """sel => [...document.querySelectorAll(sel)].filter(e => {
        if (e.closest('[aria-hidden="true"]')) return false;
        if (e.children.length && ![...e.childNodes].some(n => n.nodeType === 3 && n.textContent.trim())) return false;
        const cs = getComputedStyle(e); if (cs.opacity === '0' || cs.visibility === 'hidden') return false;
        return true; }).map(e => { const r = e.getBoundingClientRect();
        const cs = getComputedStyle(e); const c = (cs.color.match(/[\\d.]+/g) || [0,0,0]).map(Number);
        return {t: (e.textContent || '').trim().slice(0, 18), x: r.left, y: r.top, w: r.width, h: r.height, c,
                big: parseFloat(cs.fontSize) >= 24 || (parseFloat(cs.fontSize) >= 18.66 && parseInt(cs.fontWeight) >= 700)}; })
        .filter(b => b.w > 4 && b.h > 4 && b.y >= 0 && b.y + b.h <= innerHeight)""",
        SEL,
    )
    pg.add_style_tag(content="*{color:transparent!important;text-shadow:none!important;-webkit-text-fill-color:transparent!important}")
    pg.screenshot(path=tmp)
    pg.evaluate("document.head.lastElementChild.remove()")
    im = Image.open(tmp).convert("RGB")
    for b in boxes:
        x0, y0 = int(b["x"]) + 2, int(b["y"]) + 2
        x1, y1 = int(b["x"] + b["w"]) - 2, int(b["y"] + b["h"]) - 2
        if x1 <= x0 or y1 <= y0 or y1 > im.height or x1 > im.width:
            continue
        ls = sorted(lum(p) for p in im.crop((x0, y0, x1, y1)).getdata())
        bg = ls[int(len(ls) * 0.95) - 1]
        fg = lum(b["c"])
        cr = (max(fg, bg) + 0.05) / (min(fg, bg) + 0.05)
        need = 3.0 if b["big"] else 4.5
        if cr < need:
            worst.append(f"{cr:.2f}<{need} '{b['t']}'")
    im.close()
    os.remove(tmp)


def launch(p):
    try:
        return p.chromium.launch(channel="chrome", headless=True)
    except Exception:
        return p.chromium.launch(headless=True)


def run(target, out_dir=None):
    try:
        sys.stdout.reconfigure(encoding="utf-8")
    except Exception:
        pass
    if target.startswith("http://") or target.startswith("https://"):
        url = target
        out_dir = out_dir or os.path.join(os.getcwd(), "review_shots")
    else:
        path = os.path.abspath(target)
        if os.path.isdir(path):
            path = os.path.join(path, "index.html")
        if not os.path.isfile(path):
            print("파일을 찾지 못했습니다:", path)
            return 2
        url = "file:///" + path.replace("\\", "/")
        out_dir = out_dir or os.path.join(os.path.dirname(path), "review_shots")
    os.makedirs(out_dir, exist_ok=True)
    for f in os.listdir(out_dir):
        if f.startswith("shot_") and f.endswith(".png"):
            os.remove(os.path.join(out_dir, f))

    problems = 0
    with sync_playwright() as p:
        br = launch(p)
        for w, h, name in [(1440, 900, "desktop"), (390, 844, "mobile")]:
            mob = name == "mobile"
            pg = br.new_page(viewport={"width": w, "height": h}, device_scale_factor=1, is_mobile=mob, has_touch=mob)
            errs = []
            pg.on("console", lambda m: errs.append(m.type + ": " + m.text) if m.type == "error" else None)
            pg.on("pageerror", lambda e: errs.append("pageerror: " + str(e)))
            pg.goto(url)
            pg.wait_for_timeout(WAIT_MS)
            over = pg.evaluate("document.documentElement.scrollWidth - innerWidth")
            pg.screenshot(path=os.path.join(out_dir, f"shot_{name}_top.png"))
            worst = []
            tmp = os.path.join(out_dir, "_c.png")
            contrast(pg, tmp, worst)
            pg.mouse.move(w / 2, h / 2)
            total = pg.evaluate("document.documentElement.scrollHeight")
            i, y = 1, 0
            while y < total - h and i <= MAX_SCREENS:
                pg.mouse.wheel(0, h * 0.95)
                pg.wait_for_timeout(900)
                y = pg.evaluate("scrollY")
                pg.screenshot(path=os.path.join(out_dir, f"shot_scroll_{i:02d}{'_m' if mob else ''}.png"))
                contrast(pg, tmp, worst)
                over = max(over, pg.evaluate("document.documentElement.scrollWidth - innerWidth"))
                i += 1
            low = sorted(set(worst))
            print(f"{name}: overflow={over} errors={len(errs)} shots={i - 1} height={total} lowContrast={len(low)}")
            for e in errs[:5]:
                print("   ", e)
            for c in low[:14]:
                print("    contrast", c)
            problems += (1 if over > 0 else 0) + len(errs) + len(low)
            pg.close()
        br.close()
    print("캡처 폴더:", out_dir)
    print("자동 점검:", "걸린 곳 없음 (이제 캡처를 직접 열어 보세요)" if problems == 0 else f"걸린 곳 {problems}건")
    return 0 if problems == 0 else 1


if __name__ == "__main__":
    if len(sys.argv) < 2:
        print(__doc__)
        sys.exit(2)
    sys.exit(run(sys.argv[1], sys.argv[2] if len(sys.argv) > 2 else None))

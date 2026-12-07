"""
블로그 업로드용 로컬 이미지 경량화 유틸리티
- PIL(Pillow)이 있으면 Pillow 사용, 없으면 Windows 내장 .NET System.Drawing(PowerShell) 사용
- 가로 최대 1600px, JPEG 품질 82%로 자동 축소하여 용량/로딩 속도 최적화 (캐시 기반 중복 인코딩 방지)
"""
from __future__ import annotations

import base64
import hashlib
import os
import struct
import subprocess
from pathlib import Path
from typing import Any, Dict, Optional, Tuple


def get_image_dimensions(path: Path) -> Tuple[int, int]:
    """Reads PNG/JPEG width & height using Python stdlib when possible."""
    try:
        data = path.read_bytes()
        if data.startswith(b"\x89PNG\r\n\x1a\n") and len(data) >= 24:
            w, h = struct.unpack(">II", data[16:24])
            return int(w), int(h)
        if data[:2] == b"\xff\xd8":
            idx = 2
            n = len(data)
            while idx + 4 < n:
                if data[idx] != 0xFF:
                    idx += 1
                    continue
                while idx < n and data[idx] == 0xFF:
                    idx += 1
                if idx >= n:
                    break
                marker = data[idx]
                idx += 1
                if marker in (0xD8, 0xD9, 0x01) or (0xD0 <= marker <= 0xD7):
                    continue
                if idx + 2 > n:
                    break
                seg_len = struct.unpack(">H", data[idx : idx + 2])[0]
                if marker in (0xC0, 0xC1, 0xC2, 0xC3, 0xC5, 0xC6, 0xC7, 0xC9, 0xCA, 0xCB, 0xCD, 0xCE, 0xCF):
                    if idx + 7 <= n:
                        h, w = struct.unpack(">HH", data[idx + 3 : idx + 7])
                        return int(w), int(h)
                    break
                idx += seg_len
    except Exception:
        pass
    return 0, 0


def _file_sha256_short(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as fh:
        for chunk in iter(lambda: fh.read(65536), b""):
            h.update(chunk)
    return h.hexdigest()[:12]


def _optimize_with_pil(src: Path, dst: Path, max_width: int, jpeg_quality: int) -> Tuple[int, int]:
    from PIL import Image, ImageOps  # type: ignore

    with Image.open(src) as im:
        im = ImageOps.exif_transpose(im)
        if im.mode not in ("RGB", "L"):
            if im.mode in ("RGBA", "LA") or ("transparency" in im.info):
                bg = Image.new("RGB", im.size, (255, 255, 255))
                rgba = im.convert("RGBA")
                bg.paste(rgba, mask=rgba.split()[3])
                im = bg
            else:
                im = im.convert("RGB")
        elif im.mode == "L":
            im = im.convert("RGB")

        w, h = im.size
        if w > max_width > 0:
            new_h = max(1, int(round(h * (max_width / float(w)))))
            im = im.resize((max_width, new_h), Image.Resampling.LANCZOS)
            w, h = im.size
        dst.parent.mkdir(parents=True, exist_ok=True)
        im.save(dst, format="JPEG", quality=jpeg_quality, optimize=True)
        return w, h


def _optimize_with_dotnet(src: Path, dst: Path, max_width: int, jpeg_quality: int) -> Tuple[int, int]:
    if os.name != "nt":
        raise RuntimeError("Windows 환경이 아니므로 .NET System.Drawing을 사용할 수 없습니다.")
    dst.parent.mkdir(parents=True, exist_ok=True)
    ps_script = r"""
$ErrorActionPreference = 'Stop'
Add-Type -AssemblyName System.Drawing
$SrcPath = $env:IMG_OPT_SRC
$DstPath = $env:IMG_OPT_DST
$MaxWidth = [int]$env:IMG_OPT_MAXW
$Quality = [long]$env:IMG_OPT_QUAL
$img = [System.Drawing.Image]::FromFile($SrcPath)
try {
    if ($img.PropertyIdList -contains 274) {
        $prop = $img.GetPropertyItem(274)
        $orient = [BitConverter]::ToUInt16($prop.Value, 0)
        if ($orient -eq 3) { $img.RotateFlip([System.Drawing.RotateFlipType]::Rotate180FlipNone) }
        elseif ($orient -eq 6) { $img.RotateFlip([System.Drawing.RotateFlipType]::Rotate90FlipNone) }
        elseif ($orient -eq 8) { $img.RotateFlip([System.Drawing.RotateFlipType]::Rotate270FlipNone) }
    }
    $w = [int]$img.Width
    $h = [int]$img.Height
    $newW = $w
    $newH = $h
    if ($MaxWidth -gt 0 -and $w -gt $MaxWidth) {
        $newW = $MaxWidth
        $newH = [Math]::Max(1, [int][Math]::Round($h * ($MaxWidth / [double]$w)))
    }
    $bmp = New-Object System.Drawing.Bitmap($newW, $newH)
    $g = [System.Drawing.Graphics]::FromImage($bmp)
    try {
        $g.Clear([System.Drawing.Color]::White)
        $g.InterpolationMode = [System.Drawing.Drawing2D.InterpolationMode]::HighQualityBicubic
        $g.SmoothingMode = [System.Drawing.Drawing2D.SmoothingMode]::HighQuality
        $g.PixelOffsetMode = [System.Drawing.Drawing2D.PixelOffsetMode]::HighQuality
        $g.DrawImage($img, 0, 0, $newW, $newH)
    } finally {
        $g.Dispose()
    }
    try {
        $codec = [System.Drawing.Imaging.ImageCodecInfo]::GetImageEncoders() | Where-Object { $_.MimeType -eq 'image/jpeg' } | Select-Object -First 1
        $encParams = New-Object System.Drawing.Imaging.EncoderParameters(1)
        $encParams.Param[0] = New-Object System.Drawing.Imaging.EncoderParameter([System.Drawing.Imaging.Encoder]::Quality, $Quality)
        $bmp.Save($DstPath, $codec, $encParams)
        Write-Output ("OK|" + $newW + "|" + $newH)
    } finally {
        $bmp.Dispose()
    }
} finally {
    $img.Dispose()
}
"""
    env = dict(os.environ)
    env["IMG_OPT_SRC"] = str(src.resolve())
    env["IMG_OPT_DST"] = str(dst.resolve())
    env["IMG_OPT_MAXW"] = str(int(max_width))
    env["IMG_OPT_QUAL"] = str(int(jpeg_quality))

    encoded = base64.b64encode(ps_script.encode("utf-16le")).decode("ascii")
    proc = subprocess.run(
        ["powershell", "-NoProfile", "-NonInteractive", "-ExecutionPolicy", "Bypass", "-EncodedCommand", encoded],
        env=env,
        capture_output=True,
        text=True,
        encoding="utf-8",
        errors="replace",
        timeout=35,
    )
    if proc.returncode != 0:
        raise RuntimeError((proc.stderr or proc.stdout or "PowerShell resize failed").strip()[:300])
    if not dst.is_file() or dst.stat().st_size == 0:
        raise RuntimeError((proc.stderr or proc.stdout or "Resized image file was not created").strip()[:300])
    for line in (proc.stdout or "").splitlines():
        if line.startswith("OK|"):
            parts = line.strip().split("|")
            if len(parts) == 3:
                return int(parts[1]), int(parts[2])
    return get_image_dimensions(dst)


def optimize_image_for_blog(
    src_path: Path | str,
    max_width: int = 1600,
    jpeg_quality: int = 82,
    cache_dir: Optional[Path] = None,
) -> Dict[str, Any]:
    """
    로컬 이미지를 블로그 업로드용으로 경량화한다.
    - 이미 .jpg/.jpeg 이고 450KB 이하이며 max_width 이하이면 원본 그대로 사용.
    - 변환 결과가 원본보다 크면 원본으로 폴백.
    """
    src = Path(src_path).resolve()
    if not src.is_file():
        raise FileNotFoundError(f"이미지 파일을 찾을 수 없습니다: {src}")

    orig_bytes = src.stat().st_size
    orig_w, orig_h = get_image_dimensions(src)
    is_jpeg = src.suffix.lower() in (".jpg", ".jpeg")

    if is_jpeg and orig_bytes <= 450 * 1024 and (orig_w == 0 or max_width <= 0 or orig_w <= max_width):
        return {
            "path": src,
            "optimized": False,
            "reason": "already_compact_jpeg",
            "original_bytes": orig_bytes,
            "final_bytes": orig_bytes,
            "width": orig_w,
            "height": orig_h,
        }

    digest_short = _file_sha256_short(src)
    out_dir = Path(cache_dir) if cache_dir else (src.parent / ".optimized_cache")
    out_path = out_dir / f"{src.stem}_{digest_short}_w{max_width}_q{jpeg_quality}.jpg"

    if out_path.is_file() and out_path.stat().st_size > 0:
        cw, ch = get_image_dimensions(out_path)
        return {
            "path": out_path,
            "optimized": True,
            "reason": "cache_hit",
            "original_bytes": orig_bytes,
            "final_bytes": out_path.stat().st_size,
            "width": cw,
            "height": ch,
        }

    new_w, new_h = 0, 0
    try:
        try:
            new_w, new_h = _optimize_with_pil(src, out_path, max_width=max_width, jpeg_quality=jpeg_quality)
        except ImportError:
            new_w, new_h = _optimize_with_dotnet(src, out_path, max_width=max_width, jpeg_quality=jpeg_quality)
    except Exception as exc:
        if out_path.exists():
            try:
                out_path.unlink()
            except OSError:
                pass
        return {
            "path": src,
            "optimized": False,
            "reason": f"fallback_original: {exc}",
            "original_bytes": orig_bytes,
            "final_bytes": orig_bytes,
            "width": orig_w,
            "height": orig_h,
        }

    if not out_path.is_file() or out_path.stat().st_size == 0 or (is_jpeg and out_path.stat().st_size >= orig_bytes and (orig_w == 0 or orig_w <= max_width)):
        try:
            out_path.unlink()
        except OSError:
            pass
        return {
            "path": src,
            "optimized": False,
            "reason": "original_smaller_or_equal",
            "original_bytes": orig_bytes,
            "final_bytes": orig_bytes,
            "width": orig_w,
            "height": orig_h,
        }

    return {
        "path": out_path,
        "optimized": True,
        "reason": "resized_jpeg",
        "original_bytes": orig_bytes,
        "final_bytes": out_path.stat().st_size,
        "width": new_w,
        "height": new_h,
    }

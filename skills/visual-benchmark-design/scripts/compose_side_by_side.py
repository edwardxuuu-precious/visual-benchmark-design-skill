#!/usr/bin/env python3
"""
Compose true-aspect 1:1 Side-by-Side visual comparison boards (Left: Reference | Right: Our Adaptation)
and multi-candidate contact sheets across any visual design surface (web/app UI, social covers,
e-commerce graphics, posters, slides, packaging, or photography).

Examples:
  # Web section (1440x900 HTML adaptation vs reference screenshot)
  python3 compose_side_by_side.py \
    --preset desktop \
    --ref ref_a.png \
    --html option_a.html \
    --ref-label "REF | PAX Plus" \
    --our-label "OUR ADAPTATION | Option A" \
    --out pair_A.png

  # Xiaohongshu 3:4 cover (HTML adaptation or pre-rendered PNG)
  python3 compose_side_by_side.py \
    --preset portrait-3x4 \
    --ref xhs_ref.png \
    --our-png option_a.png \
    --ref-label "REF | Editorial Split" \
    --our-label "OUR ADAPTATION | Option A" \
    --out pair_A.png

  # Combine multiple pair boards into one overview contact sheet
  python3 compose_side_by_side.py \
    --contact-sheet \
    --inputs pair_A.png pair_B.png pair_C.png \
    --title "Visual Benchmark Gallery" \
    --out overview.png
"""

from __future__ import annotations

import argparse
import os
import shutil
import subprocess
import sys
import tempfile
from typing import Optional, Sequence, Tuple

from PIL import Image, ImageDraw, ImageFont

# preset name -> (canvas_width, canvas_height, default_dpr)
PRESETS: dict[str, Tuple[int, int, float]] = {
    "desktop": (1440, 900, 1.0),
    "widescreen": (1920, 1080, 1.0),
    "mobile": (390, 844, 2.0),
    "story": (1080, 1920, 1.0),
    "square": (1080, 1080, 1.0),
    "portrait-3x4": (1080, 1440, 1.0),
    "portrait-4x5": (1080, 1350, 1.0),
    "a4-portrait": (1240, 1754, 1.0),
}

RESAMPLE_LANCZOS = getattr(getattr(Image, "Resampling", Image), "LANCZOS")

FONT_CANDIDATES: Tuple[str, ...] = (
    # macOS CJK + Latin
    "/System/Library/Fonts/PingFang.ttc",
    "/System/Library/Fonts/Hiragino Sans GB.ttc",
    "/System/Library/Fonts/STHeiti Medium.ttc",
    "/System/Library/Fonts/Helvetica.ttc",
    # Linux CJK + Latin
    "/usr/share/fonts/opentype/noto/NotoSansCJK-Regular.ttc",
    "/usr/share/fonts/truetype/noto/NotoSansCJK-Regular.ttc",
    "/usr/share/fonts/truetype/wqy/wqy-zenhei.ttc",
    "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",
    "/usr/share/fonts/truetype/liberation/LiberationSans-Regular.ttf",
    # Windows
    "C:/Windows/Fonts/msyh.ttc",
    "C:/Windows/Fonts/segoeui.ttf",
)

CHROME_CANDIDATES: Tuple[str, ...] = (
    "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome",
    "/Applications/Chromium.app/Contents/MacOS/Chromium",
    "/Applications/Microsoft Edge.app/Contents/MacOS/Microsoft Edge",
    "/Applications/Brave Browser.app/Contents/MacOS/Brave Browser",
)


def find_chrome_bin() -> Optional[str]:
    env_bin = os.environ.get("CHROME_BIN")
    if env_bin and os.path.exists(env_bin):
        return env_bin
    for path in CHROME_CANDIDATES:
        if os.path.exists(path):
            return path
    for name in ("google-chrome", "google-chrome-stable", "chromium", "chromium-browser"):
        found = shutil.which(name)
        if found:
            return found
    return None


def load_font(size: int) -> ImageFont.ImageFont:
    for path in FONT_CANDIDATES:
        if os.path.exists(path):
            try:
                return ImageFont.truetype(path, size)
            except Exception:
                continue
    return ImageFont.load_default()


def parse_hex_color(value: str) -> Tuple[int, int, int]:
    cleaned = value.strip().lstrip("#")
    if len(cleaned) != 6:
        raise ValueError(f"Expected 6-digit hex color (e.g. #e9eeec), got {value!r}")
    return (int(cleaned[0:2], 16), int(cleaned[2:4], 16), int(cleaned[4:6], 16))


def truncate_text(
    draw: ImageDraw.ImageDraw, text: str, font: ImageFont.ImageFont, max_width: int
) -> str:
    if max_width <= 0:
        return ""
    if draw.textlength(text, font=font) <= max_width:
        return text
    ellipsis = "..."
    ell_w = draw.textlength(ellipsis, font=font)
    if ell_w >= max_width:
        return ""
    lo, hi = 0, len(text)
    while lo < hi:
        mid = (lo + hi + 1) // 2
        if draw.textlength(text[:mid], font=font) + ell_w <= max_width:
            lo = mid
        else:
            hi = mid - 1
    return text[:lo].rstrip() + ellipsis


def render_html(
    html_path: str,
    png_out: str,
    width: int,
    height: int,
    dpr: float = 1.0,
    wait_ms: int = 1500,
) -> None:
    chrome_bin = find_chrome_bin()
    if not chrome_bin:
        raise FileNotFoundError(
            "Headless Chrome or Chromium not found. Install Chrome/Chromium or set CHROME_BIN."
        )
    if not os.path.exists(html_path):
        raise FileNotFoundError(f"HTML file not found: {html_path}")

    cmd = [
        chrome_bin,
        "--headless=new",
        "--disable-gpu",
        "--hide-scrollbars",
        f"--window-size={width},{height}",
        f"--virtual-time-budget={wait_ms}",
        f"--screenshot={png_out}",
    ]
    if dpr and dpr != 1.0:
        cmd.append(f"--force-device-scale-factor={dpr:g}")
    if os.environ.get("CI") or (hasattr(os, "geteuid") and os.geteuid() == 0):
        cmd.append("--no-sandbox")
    cmd.append(f"file://{os.path.abspath(html_path)}")

    res = subprocess.run(cmd, stdout=subprocess.PIPE, stderr=subprocess.PIPE, timeout=60)
    if res.returncode != 0 or not os.path.exists(png_out):
        stderr = res.stderr.decode("utf-8", "ignore").strip()
        raise RuntimeError(f"Headless browser render failed (exit {res.returncode}): {stderr}")


def fit_image(
    im: Image.Image,
    panel_w: int,
    panel_h: int,
    fit_mode: str,
    matte_rgb: Tuple[int, int, int],
) -> Image.Image:
    src = im.convert("RGB")
    src_w, src_h = src.size
    if fit_mode == "stretch":
        return src.resize((panel_w, panel_h), RESAMPLE_LANCZOS)

    if fit_mode == "cover":
        scale = max(panel_w / src_w, panel_h / src_h)
        scaled_w = max(1, int(round(src_w * scale)))
        scaled_h = max(1, int(round(src_h * scale)))
        resized = src.resize((scaled_w, scaled_h), RESAMPLE_LANCZOS)
        left = max(0, (scaled_w - panel_w) // 2)
        top = max(0, (scaled_h - panel_h) // 2)
        return resized.crop((left, top, left + panel_w, top + panel_h))

    # Default: contain (preserve aspect ratio without distorting or cropping)
    scale = min(panel_w / src_w, panel_h / src_h)
    scaled_w = max(1, int(round(src_w * scale)))
    scaled_h = max(1, int(round(src_h * scale)))
    resized = src.resize((scaled_w, scaled_h), RESAMPLE_LANCZOS)
    canvas = Image.new("RGB", (panel_w, panel_h), matte_rgb)
    offset_x = (panel_w - scaled_w) // 2
    offset_y = (panel_h - scaled_h) // 2
    canvas.paste(resized, (offset_x, offset_y))
    return canvas


def warn_if_aspect_mismatch(label: str, img_size: Tuple[int, int], target_size: Tuple[int, int]) -> None:
    iw, ih = img_size
    tw, th = target_size
    img_ratio = iw / ih
    target_ratio = tw / th
    delta = abs(img_ratio - target_ratio) / max(img_ratio, target_ratio)
    if delta > 0.08:
        print(
            f"WARNING: Aspect-ratio mismatch for {label}: "
            f"input is {iw}x{ih} ({img_ratio:.2f}:1) vs panel {tw}x{th} ({target_ratio:.2f}:1, diff {delta * 100:.1f}%).",
            file=sys.stderr,
        )


def compute_panel_size(
    target_w: int, target_h: int, max_panel_w: int, max_panel_h: int
) -> Tuple[int, int]:
    scale = min(max_panel_w / target_w, max_panel_h / target_h)
    panel_w = max(240, int(round(target_w * scale)))
    panel_h = max(240, int(round(target_h * scale)))
    return panel_w, panel_h


def compose_pair(
    ref_png: str,
    our_png: str,
    ref_label: str,
    our_label: str,
    out_png: str,
    target_size: Optional[Tuple[int, int]] = None,
    max_panel_w: int = 960,
    max_panel_h: int = 960,
    fit_mode: str = "contain",
    matte_rgb: Tuple[int, int, int] = (233, 238, 236),
) -> Tuple[int, int]:
    if not os.path.exists(ref_png):
        raise FileNotFoundError(f"Reference image not found: {ref_png}")
    if not os.path.exists(our_png):
        raise FileNotFoundError(f"Adaptation image not found: {our_png}")

    with Image.open(ref_png) as ref_raw, Image.open(our_png) as our_raw:
        ref_raw.load()
        our_raw.load()

        if target_size is None:
            target_size = our_raw.size

        panel_w, panel_h = compute_panel_size(
            target_size[0], target_size[1], max_panel_w, max_panel_h
        )
        warn_if_aspect_mismatch("REF", ref_raw.size, (panel_w, panel_h))
        warn_if_aspect_mismatch("OUR ADAPTATION", our_raw.size, (panel_w, panel_h))

        ref_im = fit_image(ref_raw, panel_w, panel_h, fit_mode, matte_rgb)
        our_im = fit_image(our_raw, panel_w, panel_h, fit_mode, matte_rgb)

    pad = 24
    hdr_h = 52
    total_w = panel_w * 2 + pad * 3
    total_h = panel_h + hdr_h + pad * 2

    font_size = 20 if panel_w >= 540 else 16
    font = load_font(font_size)

    canvas = Image.new("RGB", (total_w, total_h), (242, 245, 244))
    draw = ImageDraw.Draw(canvas)

    # Left panel: Reference
    left_text = truncate_text(draw, ref_label, font, panel_w - 32)
    draw.rectangle([pad, pad, pad + panel_w, pad + hdr_h], fill=(228, 233, 231))
    draw.text((pad + 16, pad + (hdr_h - font_size) // 2 - 1), left_text, fill=(35, 45, 42), font=font)
    draw.rectangle(
        [pad - 1, pad + hdr_h - 1, pad + panel_w, pad + hdr_h + panel_h],
        outline=(198, 206, 203),
        width=1,
    )
    canvas.paste(ref_im, (pad, pad + hdr_h))

    # Right panel: Our adaptation
    rx = pad * 2 + panel_w
    right_text = truncate_text(draw, our_label, font, panel_w - 32)
    draw.rectangle([rx, pad, rx + panel_w, pad + hdr_h], fill=(36, 54, 49))
    draw.text((rx + 16, pad + (hdr_h - font_size) // 2 - 1), right_text, fill=(255, 255, 255), font=font)
    draw.rectangle(
        [rx - 1, pad + hdr_h - 1, rx + panel_w, pad + hdr_h + panel_h],
        outline=(36, 54, 49),
        width=2,
    )
    canvas.paste(our_im, (rx, pad + hdr_h))

    out_dir = os.path.dirname(os.path.abspath(out_png))
    if out_dir:
        os.makedirs(out_dir, exist_ok=True)
    canvas.save(out_png, "PNG", optimize=True)
    return (total_w, total_h)


def compose_contact_sheet(
    inputs: Sequence[str],
    out_png: str,
    cols: int = 1,
    title: Optional[str] = None,
    cell_width: Optional[int] = None,
) -> Tuple[int, int]:
    if not inputs:
        raise ValueError("Contact sheet requires at least one input image via --inputs.")
    if cols < 1:
        raise ValueError("--cols must be >= 1.")

    loaded: list[Image.Image] = []
    for path in inputs:
        if not os.path.exists(path):
            raise FileNotFoundError(f"Contact sheet input not found: {path}")
        with Image.open(path) as im:
            loaded.append(im.convert("RGB"))

    target_cell_w = cell_width if cell_width else (1600 if cols == 1 else 960)
    resized_cells: list[Image.Image] = []
    for im in loaded:
        scale = target_cell_w / im.width
        cell_h = max(1, int(round(im.height * scale)))
        resized_cells.append(im.resize((target_cell_w, cell_h), RESAMPLE_LANCZOS))

    pad = 24
    title_h = 64 if title else 0
    rows = (len(resized_cells) + cols - 1) // cols

    row_heights: list[int] = []
    for r in range(rows):
        row_slice = resized_cells[r * cols : (r + 1) * cols]
        row_heights.append(max(cell.height for cell in row_slice))

    total_w = cols * target_cell_w + (cols + 1) * pad
    total_h = title_h + sum(row_heights) + (rows + 1) * pad

    canvas = Image.new("RGB", (total_w, total_h), (235, 239, 237))
    draw = ImageDraw.Draw(canvas)

    if title:
        title_font = load_font(28)
        safe_title = truncate_text(draw, title, title_font, total_w - pad * 2)
        draw.rectangle([0, 0, total_w, title_h], fill=(28, 42, 38))
        draw.text((pad, 16), safe_title, fill=(255, 255, 255), font=title_font)

    y = title_h + pad
    for r in range(rows):
        row_h = row_heights[r]
        for c in range(cols):
            idx = r * cols + c
            if idx >= len(resized_cells):
                break
            cell = resized_cells[idx]
            x = pad + c * (target_cell_w + pad)
            y_offset = (row_h - cell.height) // 2
            canvas.paste(cell, (x, y + y_offset))
        y += row_h + pad

    out_dir = os.path.dirname(os.path.abspath(out_png))
    if out_dir:
        os.makedirs(out_dir, exist_ok=True)
    canvas.save(out_png, "PNG", optimize=True)
    return (total_w, total_h)


def resolve_canvas_config(args: argparse.Namespace) -> Tuple[Optional[Tuple[int, int]], float]:
    has_w = args.width is not None
    has_h = args.height is not None
    if has_w != has_h:
        raise SystemExit("Provide both --width and --height together.")

    default_dpr = 1.0
    target_size: Optional[Tuple[int, int]] = None

    if args.preset and args.preset != "auto":
        pw, ph, default_dpr = PRESETS[args.preset]
        target_size = (pw, ph)

    if has_w and has_h:
        if args.width <= 0 or args.height <= 0:
            raise SystemExit("--width and --height must be positive integers.")
        target_size = (args.width, args.height)

    if args.html and target_size is None:
        # Backward-compatible default when rendering HTML without preset/dimensions
        target_size = (1440, 900)

    dpr = args.dpr if args.dpr is not None else default_dpr
    return target_size, dpr


def build_parser() -> argparse.ArgumentParser:
    ap = argparse.ArgumentParser(
        description="Render and compose true-aspect 1:1 side-by-side visual benchmark boards."
    )
    ap.add_argument("--list-presets", action="store_true", help="Print built-in canvas presets and exit")
    ap.add_argument("--contact-sheet", action="store_true", help="Combine multiple boards into one overview PNG")
    ap.add_argument("--inputs", nargs="+", help="Input PNG paths for --contact-sheet mode")
    ap.add_argument("--cols", type=int, default=1, help="Column count for --contact-sheet mode (default: 1)")
    ap.add_argument("--title", help="Optional header title for --contact-sheet mode")
    ap.add_argument("--cell-width", type=int, help="Cell width in px for --contact-sheet mode")

    ap.add_argument("--ref", help="Path to reference benchmark image")
    ap.add_argument("--html", help="Path to local HTML adaptation to render via headless Chrome")
    ap.add_argument("--our-png", help="Pre-rendered image of our adaptation (alternative to --html)")
    ap.add_argument("--ref-label", default="REF", help="Header label for left panel")
    ap.add_argument("--our-label", default="OUR ADAPTATION", help="Header label for right panel")
    ap.add_argument("--out", help="Output PNG path")

    ap.add_argument(
        "--preset",
        choices=["auto", *PRESETS.keys()],
        default="auto",
        help="Canvas aspect preset (default: auto for --our-png, desktop for --html)",
    )
    ap.add_argument("--width", type=int, help="Explicit canvas width in px (pair with --height)")
    ap.add_argument("--height", type=int, help="Explicit canvas height in px (pair with --width)")
    ap.add_argument("--dpr", type=float, help="Device scale factor for HTML rendering (default: preset DPR or 1.0)")
    ap.add_argument("--wait-ms", type=int, default=1500, help="Headless Chrome virtual time budget in ms")
    ap.add_argument(
        "--fit",
        choices=["contain", "cover", "stretch"],
        default="contain",
        help="Image fitting mode inside each panel (default: contain, never distorts)",
    )
    ap.add_argument("--max-panel-width", type=int, default=960, help="Max width per panel in px (default: 960)")
    ap.add_argument("--max-panel-height", type=int, default=960, help="Max height per panel in px (default: 960)")
    ap.add_argument("--matte", default="#e9eeec", help="Hex matte fill used by --fit contain (default: #e9eeec)")
    return ap


def main(argv: Optional[Sequence[str]] = None) -> int:
    ap = build_parser()
    args = ap.parse_args(argv)

    if args.list_presets:
        for name, (w, h, dpr) in PRESETS.items():
            print(f"{name:14s} {w:4d}x{h:<4d} (default dpr={dpr:g})")
        return 0

    if not args.out:
        ap.error("--out is required.")

    if args.contact_sheet:
        if not args.inputs:
            ap.error("--inputs is required with --contact-sheet.")
        size = compose_contact_sheet(
            inputs=args.inputs,
            out_png=args.out,
            cols=args.cols,
            title=args.title,
            cell_width=args.cell_width,
        )
        print(f"Saved {args.out} ({size[0]}x{size[1]})")
        return 0

    if not args.ref:
        ap.error("--ref is required in pair comparison mode.")
    if bool(args.html) == bool(args.our_png):
        ap.error("Provide exactly one of --html or --our-png.")

    target_size, dpr = resolve_canvas_config(args)
    matte_rgb = parse_hex_color(args.matte)

    if args.html:
        assert target_size is not None
        with tempfile.NamedTemporaryFile(suffix=".png", delete=False) as tf:
            tmp_png = tf.name
        try:
            render_html(
                args.html,
                tmp_png,
                width=target_size[0],
                height=target_size[1],
                dpr=dpr,
                wait_ms=args.wait_ms,
            )
            size = compose_pair(
                ref_png=args.ref,
                our_png=tmp_png,
                ref_label=args.ref_label,
                our_label=args.our_label,
                out_png=args.out,
                target_size=target_size,
                max_panel_w=args.max_panel_width,
                max_panel_h=args.max_panel_height,
                fit_mode=args.fit,
                matte_rgb=matte_rgb,
            )
        finally:
            if os.path.exists(tmp_png):
                os.remove(tmp_png)
    else:
        size = compose_pair(
            ref_png=args.ref,
            our_png=args.our_png,
            ref_label=args.ref_label,
            our_label=args.our_label,
            out_png=args.out,
            target_size=target_size,
            max_panel_w=args.max_panel_width,
            max_panel_h=args.max_panel_height,
            fit_mode=args.fit,
            matte_rgb=matte_rgb,
        )

    print(f"Saved {args.out} ({size[0]}x{size[1]})")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

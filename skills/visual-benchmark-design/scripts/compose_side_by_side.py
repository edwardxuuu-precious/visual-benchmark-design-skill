#!/usr/bin/env python3
"""
Compose true-aspect 1:1 side-by-side visual benchmark boards, compact diagnostic proof
strips (squint blur, luminance grayscale, real-scale feed thumbnails), multi-frame
series strips, vertical stitches, and contact sheets across all visual design surfaces.

Zero external dependencies beyond Pillow (and local Chrome/Chromium only for --html).
"""

from __future__ import annotations

import argparse
import http.server
import json
import os
import shutil
import socketserver
import subprocess
import sys
import tempfile
import threading
from pathlib import Path
from typing import Any, Optional, Sequence, Tuple

from PIL import Image, ImageDraw, ImageFilter, ImageFont, ImageOps, ImageStat

# preset name -> (canvas_width, canvas_height, default_dpr)
PRESETS: dict[str, Tuple[int, int, float]] = {
    "desktop": (1440, 900, 1.0),
    "widescreen": (1920, 1080, 1.0),
    "slide-16x9": (1920, 1080, 1.0),
    "youtube-thumb": (1280, 720, 1.0),
    "mobile": (390, 844, 2.0),
    "story": (1080, 1920, 1.0),
    "square": (1080, 1080, 1.0),
    "amazon-main": (1080, 1080, 1.0),
    "portrait-3x4": (1080, 1440, 1.0),
    "portrait-4x5": (1080, 1350, 1.0),
    "aplus-hero": (1464, 600, 1.0),
    "aplus-banner": (1464, 300, 1.0),
    "aplus-std": (970, 600, 1.0),
    "a4-print-300dpi": (2480, 3508, 1.0),
    "a4-preview": (1240, 1754, 1.0),
}

RESAMPLE_LANCZOS = getattr(getattr(Image, "Resampling", Image), "LANCZOS")

FONT_CANDIDATES: Tuple[str, ...] = (
    "/System/Library/Fonts/PingFang.ttc",
    "/System/Library/Fonts/Hiragino Sans GB.ttc",
    "/System/Library/Fonts/STHeiti Medium.ttc",
    "/System/Library/Fonts/Helvetica.ttc",
    "/usr/share/fonts/opentype/noto/NotoSansCJK-Regular.ttc",
    "/usr/share/fonts/truetype/noto/NotoSansCJK-Regular.ttc",
    "/usr/share/fonts/truetype/wqy/wqy-zenhei.ttc",
    "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",
    "/usr/share/fonts/truetype/liberation/LiberationSans-Regular.ttf",
    "C:/Windows/Fonts/msyh.ttc",
    "C:/Windows/Fonts/segoeui.ttf",
)

CHROME_CANDIDATES: Tuple[str, ...] = (
    "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome",
    "/Applications/Chromium.app/Contents/MacOS/Chromium",
    "/Applications/Microsoft Edge.app/Contents/MacOS/Microsoft Edge",
    "/Applications/Brave Browser.app/Contents/MacOS/Brave Browser",
)

HTML_AUDIT_SNIPPET = r"""
<script>
(async () => {
  try {
    await new Promise((resolve) => {
      if (document.readyState === "complete") resolve();
      else window.addEventListener("load", resolve, { once: true });
    });
    if (document.fonts && document.fonts.ready) {
      await document.fonts.ready;
    }
    const brokenImgs = Array.from(document.images)
      .filter((img) => !img.complete || img.naturalWidth === 0)
      .map((img) => img.getAttribute("src") || "<empty>");

    const failedFonts = document.fonts
      ? Array.from(new Set(
          Array.from(document.fonts)
            .filter((f) => f.status === "error")
            .map((f) => f.family.replace(/^['"]|['"]$/g, ""))
        ))
      : [];

    const loadedFonts = document.fonts
      ? Array.from(new Set(
          Array.from(document.fonts)
            .filter((f) => f.status === "loaded")
            .map((f) => f.family.replace(/^['"]|['"]$/g, ""))
        ))
      : [];

    const genericFamilies = new Set([
      "sans-serif", "serif", "monospace", "cursive", "fantasy",
      "system-ui", "ui-sans-serif", "ui-serif", "ui-monospace",
      "-apple-system", "blinkmacsystemfont", "segoe ui", "roboto",
      "helvetica", "helvetica neue", "arial", "georgia", "times", "times new roman"
    ]);
    const canvasCtx = document.createElement("canvas").getContext("2d");
    const fontSample = "mmmmmmmmmmlli1234567890中文测试";
    function isFontAvailable(family) {
      if (!canvasCtx) return true;
      canvasCtx.font = "48px monospace";
      const baseM = canvasCtx.measureText(fontSample).width;
      canvasCtx.font = "48px serif";
      const baseS = canvasCtx.measureText(fontSample).width;
      canvasCtx.font = `48px "${family}", monospace`;
      const testM = canvasCtx.measureText(fontSample).width;
      canvasCtx.font = `48px "${family}", serif`;
      const testS = canvasCtx.measureText(fontSample).width;
      return testM !== baseM || testS !== baseS;
    }

    const declaredPrimaries = new Set();
    const nodes = document.querySelectorAll("body, h1, h2, h3, p, span, a, button");
    for (let i = 0; i < Math.min(nodes.length, 60); i++) {
      const ff = getComputedStyle(nodes[i]).fontFamily || "";
      const first = ff.split(",")[0].trim().replace(/^['"]|['"]$/g, "");
      if (first && !genericFamilies.has(first.toLowerCase())) {
        declaredPrimaries.add(first);
      }
    }
    const missingDeclaredFonts = [];
    for (const fam of declaredPrimaries) {
      if (!loadedFonts.includes(fam) && !isFontAvailable(fam)) {
        missingDeclaredFonts.push(fam);
      }
    }

    const report = {
      scrollWidth: document.documentElement.scrollWidth,
      scrollHeight: document.documentElement.scrollHeight,
      clientWidth: document.documentElement.clientWidth,
      clientHeight: document.documentElement.clientHeight,
      brokenImgs,
      failedFonts,
      loadedFonts,
      missingDeclaredFonts
    };
    await fetch("/__vbd_audit", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify(report),
      keepalive: true
    });
  } catch (err) {}
})();
</script>
"""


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
        raise ValueError(f"Expected 6-digit hex color (e.g. #e6e6e8), got {value!r}")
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


def open_image_rgb(path: str, matte_rgb: Tuple[int, int, int]) -> Image.Image:
    """Open an image, apply EXIF orientation, and composite alpha over matte_rgb."""
    if not os.path.exists(path):
        raise FileNotFoundError(f"Image not found: {path}")
    with Image.open(path) as raw:
        oriented = ImageOps.exif_transpose(raw)
        has_alpha = oriented.mode in ("RGBA", "LA") or (
            oriented.mode == "P" and "transparency" in oriented.info
        )
        if has_alpha:
            rgba = oriented.convert("RGBA")
            bg = Image.new("RGB", rgba.size, matte_rgb)
            bg.paste(rgba, mask=rgba.split()[-1])
            return bg
        return oriented.convert("RGB")


def compute_image_telemetry(im: Image.Image) -> dict[str, Any]:
    """Compute lightweight pure-Pillow visual telemetry (luminance median & border RGB)."""
    small = im.resize((min(160, im.width), min(160, im.height)), RESAMPLE_LANCZOS)
    gray = small.convert("L")
    luma_p50 = round(float(ImageStat.Stat(gray).median[0]), 1)
    w, h = small.size
    border_pixels = []
    px = small.load()
    for x in range(w):
        border_pixels.append(px[x, 0])
        border_pixels.append(px[x, h - 1])
    for y in range(h):
        border_pixels.append(px[0, y])
        border_pixels.append(px[w - 1, y])
    avg_border = [
        round(sum(p[c] for p in border_pixels) / max(1, len(border_pixels)))
        for c in range(3)
    ]
    return {
        "width": im.width,
        "height": im.height,
        "aspect": round(im.width / im.height, 4),
        "luma_p50": luma_p50,
        "border_rgb": avg_border,
    }


def render_html(
    html_path: str,
    png_out: str,
    width: int,
    height: int,
    dpr: float = 1.0,
    wait_ms: int = 2000,
    strict_html: bool = True,
    allow_scroll: bool = False,
) -> dict[str, Any]:
    chrome_bin = find_chrome_bin()
    if not chrome_bin:
        raise FileNotFoundError(
            "Headless Chrome or Chromium not found. Install Chrome/Chromium or set CHROME_BIN."
        )
    resolved_html = Path(html_path).resolve()
    if not resolved_html.is_file():
        raise FileNotFoundError(f"HTML file not found: {html_path}")

    serve_dir = str(resolved_html.parent)
    audit_box: dict[str, Any] = {}

    class AuditHandler(http.server.SimpleHTTPRequestHandler):
        def __init__(self, *a: Any, **kw: Any) -> None:
            super().__init__(*a, directory=serve_dir, **kw)

        def log_message(self, format: str, *args: Any) -> None:
            return

        def do_GET(self) -> None:
            if self.path.split("?", 1)[0] == "/__vbd_entry.html":
                raw = resolved_html.read_text(encoding="utf-8")
                if "</body>" in raw:
                    injected = raw.replace("</body>", HTML_AUDIT_SNIPPET + "</body>", 1)
                else:
                    injected = raw + HTML_AUDIT_SNIPPET
                data = injected.encode("utf-8")
                self.send_response(200)
                self.send_header("Content-Type", "text/html; charset=utf-8")
                self.send_header("Content-Length", str(len(data)))
                self.end_headers()
                self.wfile.write(data)
                return
            super().do_GET()

        def do_POST(self) -> None:
            if self.path == "/__vbd_audit":
                length = int(self.headers.get("Content-Length", "0"))
                body = self.rfile.read(length).decode("utf-8", "ignore")
                try:
                    audit_box["report"] = json.loads(body)
                except Exception:
                    audit_box["report"] = {}
                self.send_response(204)
                self.end_headers()
                return
            self.send_response(404)
            self.end_headers()

    class ReusableTCPServer(socketserver.ThreadingTCPServer):
        allow_reuse_address = True

    httpd = ReusableTCPServer(("127.0.0.1", 0), AuditHandler)
    port = httpd.server_address[1]
    thread = threading.Thread(target=httpd.serve_forever, daemon=True)
    thread.start()

    try:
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
        cmd.append(f"http://127.0.0.1:{port}/__vbd_entry.html")

        res = subprocess.run(cmd, stdout=subprocess.PIPE, stderr=subprocess.PIPE, timeout=60)
        if res.returncode != 0 or not os.path.exists(png_out):
            stderr = res.stderr.decode("utf-8", "ignore").strip()
            raise RuntimeError(f"Headless browser render failed (exit {res.returncode}): {stderr}")
    finally:
        httpd.shutdown()
        httpd.server_close()

    report = audit_box.get("report", {})
    issues: list[str] = []
    if report:
        broken_imgs = report.get("brokenImgs") or []
        if broken_imgs:
            issues.append(f"Broken <img> elements: {broken_imgs}")
        failed_fonts = report.get("failedFonts") or []
        if failed_fonts:
            issues.append(f"Failed @font-face loads: {failed_fonts}")
        missing_fonts = report.get("missingDeclaredFonts") or []
        if missing_fonts:
            issues.append(f"Missing/unloaded declared primary fonts: {missing_fonts}")
        if not allow_scroll:
            max_w = max(width, int(report.get("clientWidth") or width))
            max_h = max(height, int(report.get("clientHeight") or height))
            sw = int(report.get("scrollWidth") or 0)
            sh = int(report.get("scrollHeight") or 0)
            if sw > max_w + 4:
                issues.append(f"Horizontal overflow: scrollWidth={sw}px > viewport {max_w}px")
            if sh > max_h + 4:
                issues.append(f"Vertical overflow: scrollHeight={sh}px > viewport {max_h}px")

    report["issues"] = issues
    if issues:
        for msg in issues:
            print(f"HTML AUDIT ISSUE: {msg}", file=sys.stderr)
        if strict_html:
            raise RuntimeError("HTML preflight audit failed:\n- " + "\n- ".join(issues))
    return report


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

    scale = min(panel_w / src_w, panel_h / src_h)
    scaled_w = max(1, int(round(src_w * scale)))
    scaled_h = max(1, int(round(src_h * scale)))
    resized = src.resize((scaled_w, scaled_h), RESAMPLE_LANCZOS)
    canvas = Image.new("RGB", (panel_w, panel_h), matte_rgb)
    offset_x = (panel_w - scaled_w) // 2
    offset_y = (panel_h - scaled_h) // 2
    canvas.paste(resized, (offset_x, offset_y))
    return canvas


def compute_panel_size(
    target_w: int, target_h: int, max_panel_w: int, max_panel_h: int
) -> Tuple[int, int]:
    """Scale (target_w, target_h) strictly proportionally into (max_panel_w, max_panel_h)."""
    scale = min(max_panel_w / target_w, max_panel_h / target_h)
    panel_w = max(1, int(round(target_w * scale)))
    panel_h = max(1, int(round(target_h * scale)))
    return panel_w, panel_h


def check_aspect_and_upscale(
    label: str,
    img_size: Tuple[int, int],
    panel_size: Tuple[int, int],
    strict_aspect: bool,
    aspect_tol: float = 0.03,
) -> dict[str, Any]:
    iw, ih = img_size
    pw, ph = panel_size
    img_ratio = iw / ih
    panel_ratio = pw / ph
    delta = abs(img_ratio - panel_ratio) / max(img_ratio, panel_ratio)
    upscale = max(pw / iw, ph / ih)

    if delta > aspect_tol:
        msg = (
            f"WARNING: Aspect-ratio mismatch for {label}: "
            f"input is {iw}x{ih} ({img_ratio:.2f}:1) vs panel {pw}x{ph} "
            f"({panel_ratio:.2f}:1, diff {delta * 100:.1f}%)."
        )
        print(msg, file=sys.stderr)
        if strict_aspect:
            raise ValueError(msg)

    if upscale > 1.5:
        print(
            f"WARNING: Low-resolution upscale for {label}: "
            f"input {iw}x{ih} upscaled {upscale:.2f}x to {pw}x{ph}.",
            file=sys.stderr,
        )

    return {"aspect_delta": round(delta, 4), "upscale_factor": round(upscale, 2)}


def apply_safe_zone_overlay(im: Image.Image, zone: str) -> Image.Image:
    """Draw translucent platform UI occlusion or print bleed overlays onto an RGB panel."""
    base = im.convert("RGBA")
    overlay = Image.new("RGBA", base.size, (0, 0, 0, 0))
    draw = ImageDraw.Draw(overlay)
    w, h = base.size
    red_fill = (220, 38, 38, 95)
    red_line = (239, 68, 68, 220)
    amber_line = (245, 158, 11, 210)
    label_font = load_font(max(12, min(18, w // 36)))

    def badge(box: Tuple[int, int, int, int], text: str) -> None:
        draw.rectangle(box, fill=red_fill, outline=red_line, width=2)
        draw.text((box[0] + 6, box[1] + 4), text, fill=(255, 255, 255, 240), font=label_font)

    if zone == "youtube":
        # Bottom-right timestamp pill, top-right hover queue, bottom watch bar
        badge((int(w * 0.80), int(h * 0.83), int(w * 0.985), int(h * 0.965)), "DURATION")
        badge((int(w * 0.86), int(h * 0.03), int(w * 0.985), int(h * 0.20)), "QUEUE")
        draw.rectangle((0, int(h * 0.975), w, h), fill=(220, 38, 38, 150))
    elif zone == "xhs":
        # Top-right carousel counter pill, bottom avatar/title overlap, 1:1 center profile crop
        badge((int(w * 0.78), int(h * 0.025), int(w * 0.97), int(h * 0.09)), "1/N PILL")
        fy0 = int(h * 0.86)
        draw.rectangle((0, fy0, w, h), fill=red_fill, outline=red_line, width=2)
        draw.text((10, fy0 + 24), "FEED TITLE / AVATAR ZONE", fill=(255, 255, 255, 240), font=label_font)
        sq_margin = max(0, (h - w) // 2)
        if sq_margin > 0:
            draw.rectangle((2, sq_margin, w - 3, h - sq_margin), outline=amber_line, width=2)
            draw.text((10, sq_margin + 6), "1:1 PROFILE CROP", fill=amber_line, font=label_font)
    elif zone == "story":
        badge((0, 0, w, int(h * 0.14)), "TOP 14% PLATFORM UI")
        badge((0, int(h * 0.80), w, h), "BOTTOM 20% CAPTION / CTA UI")
    elif zone == "print-bleed":
        bleed = max(4, int(round(w * 0.014)))  # ~3mm on A4
        safe = max(10, int(round(w * 0.038)))  # ~8mm combined bleed + safe margin
        draw.rectangle((bleed, bleed, w - bleed, h - bleed), outline=red_line, width=2)
        draw.rectangle((safe, safe, w - safe, h - safe), outline=amber_line, width=2)
        draw.text((safe + 6, safe + 4), "SAFE MARGIN (INNER) / TRIM (RED)", fill=amber_line, font=label_font)

    return Image.alpha_composite(base, overlay).convert("RGB")


def select_neutral_chrome(ref_luma: float, our_luma: float) -> dict[str, Tuple[int, int, int]]:
    """Select symmetric, color-neutral achromatic chrome based on pair luminance."""
    avg_luma = (ref_luma + our_luma) / 2.0
    if avg_luma < 95:
        return {
            "bg": (24, 24, 26),
            "hdr_bg": (38, 38, 42),
            "hdr_fg": (236, 236, 240),
            "border": (64, 64, 70),
        }
    return {
        "bg": (230, 230, 232),
        "hdr_bg": (214, 214, 218),
        "hdr_fg": (28, 28, 30),
        "border": (184, 184, 190),
    }


def draw_centered_header(
    draw: ImageDraw.ImageDraw,
    x: int,
    y: int,
    w: int,
    h: int,
    text: str,
    font: ImageFont.ImageFont,
    bg: Tuple[int, int, int],
    fg: Tuple[int, int, int],
) -> None:
    draw.rectangle([x, y, x + w, y + h], fill=bg)
    safe = truncate_text(draw, text, font, w - 32)
    bbox = draw.textbbox((0, 0), safe or "A", font=font)
    text_h = bbox[3] - bbox[1]
    ty = y + (h - text_h) // 2 - bbox[1]
    draw.text((x + 16, ty), safe, fill=fg, font=font)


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
    matte_rgb: Tuple[int, int, int] = (230, 230, 232),
    strict_aspect: bool = False,
    safe_zone: Optional[str] = None,
) -> Tuple[Tuple[int, int], dict[str, Any], Image.Image, Image.Image]:
    ref_raw = open_image_rgb(ref_png, matte_rgb)
    our_raw = open_image_rgb(our_png, matte_rgb)

    if target_size is None:
        target_size = our_raw.size

    panel_w, panel_h = compute_panel_size(
        target_size[0], target_size[1], max_panel_w, max_panel_h
    )
    ref_checks = check_aspect_and_upscale("REF", ref_raw.size, (panel_w, panel_h), strict_aspect)
    our_checks = check_aspect_and_upscale(
        "OUR ADAPTATION", our_raw.size, (panel_w, panel_h), strict_aspect
    )

    ref_tel = {**compute_image_telemetry(ref_raw), **ref_checks}
    our_tel = {**compute_image_telemetry(our_raw), **our_checks}

    ref_clean = fit_image(ref_raw, panel_w, panel_h, fit_mode, matte_rgb)
    our_clean = fit_image(our_raw, panel_w, panel_h, fit_mode, matte_rgb)

    ref_im = apply_safe_zone_overlay(ref_clean, safe_zone) if safe_zone else ref_clean
    our_im = apply_safe_zone_overlay(our_clean, safe_zone) if safe_zone else our_clean

    chrome = select_neutral_chrome(ref_tel["luma_p50"], our_tel["luma_p50"])
    pad = 24
    hdr_h = 52
    total_w = panel_w * 2 + pad * 3
    total_h = panel_h + hdr_h + pad * 2

    font_size = 20 if panel_w >= 540 else 16
    font = load_font(font_size)

    canvas = Image.new("RGB", (total_w, total_h), chrome["bg"])
    draw = ImageDraw.Draw(canvas)

    # Left panel: Reference (symmetric chrome)
    draw_centered_header(draw, pad, pad, panel_w, hdr_h, ref_label, font, chrome["hdr_bg"], chrome["hdr_fg"])
    draw.rectangle(
        [pad - 1, pad + hdr_h - 1, pad + panel_w, pad + hdr_h + panel_h],
        outline=chrome["border"],
        width=1,
    )
    canvas.paste(ref_im, (pad, pad + hdr_h))

    # Right panel: Our adaptation (symmetric chrome — zero visual bias)
    rx = pad * 2 + panel_w
    draw_centered_header(draw, rx, pad, panel_w, hdr_h, our_label, font, chrome["hdr_bg"], chrome["hdr_fg"])
    draw.rectangle(
        [rx - 1, pad + hdr_h - 1, rx + panel_w, pad + hdr_h + panel_h],
        outline=chrome["border"],
        width=1,
    )
    canvas.paste(our_im, (rx, pad + hdr_h))

    out_dir = os.path.dirname(os.path.abspath(out_png))
    if out_dir:
        os.makedirs(out_dir, exist_ok=True)
    canvas.save(out_png, "PNG", optimize=True)

    telemetry = {
        "out": os.path.abspath(out_png),
        "board_size": [total_w, total_h],
        "panel_size": [panel_w, panel_h],
        "safe_zone": safe_zone,
        "luma_delta": round(abs(ref_tel["luma_p50"] - our_tel["luma_p50"]), 1),
        "ref": ref_tel,
        "our": our_tel,
    }
    return (total_w, total_h), telemetry, ref_clean, our_clean


def compose_diagnostic_strip(
    ref_im: Image.Image,
    our_im: Image.Image,
    out_png: str,
    telemetry: dict[str, Any],
) -> Tuple[int, int]:
    """Create 1 compact diagnostic board: Squint Blur, Luminance Grayscale, and 180/240px Feed Previews."""
    pad = 20
    row_hdr = 34
    cell_w = 420
    scale = cell_w / ref_im.width
    cell_h = max(80, min(420, int(round(ref_im.height * scale))))

    ref_s = fit_image(ref_im, cell_w, cell_h, "contain", (220, 220, 224))
    our_s = fit_image(our_im, cell_w, cell_h, "contain", (220, 220, 224))

    blur_r = max(6, int(round(min(cell_w, cell_h) * 0.035)))
    ref_squint = ref_s.filter(ImageFilter.GaussianBlur(radius=blur_r))
    our_squint = our_s.filter(ImageFilter.GaussianBlur(radius=blur_r))

    ref_gray = ref_s.convert("L").convert("RGB")
    our_gray = our_s.convert("L").convert("RGB")

    # Row 3: Real-scale 180px (feed) and 240px (YouTube) thumbnails on dark and light surrounds
    t180_h = max(40, int(round(180 * (ref_im.height / ref_im.width))))
    t240_h = max(40, int(round(240 * (ref_im.height / ref_im.width))))
    thumb_row_h = max(t180_h, t240_h) + 56

    total_w = cell_w * 2 + pad * 3
    footer_h = 44
    total_h = (row_hdr + cell_h + pad) * 2 + (row_hdr + thumb_row_h + pad) + footer_h + pad

    canvas = Image.new("RGB", (total_w, total_h), (236, 236, 240))
    draw = ImageDraw.Draw(canvas)
    hdr_font = load_font(16)
    small_font = load_font(14)

    y = pad
    # Row 1: Squint blur
    draw.text((pad, y + 6), "1. SQUINT BLUR (Focal Mass & Polarity Check)", fill=(30, 30, 34), font=hdr_font)
    y += row_hdr
    canvas.paste(ref_squint, (pad, y))
    canvas.paste(our_squint, (pad * 2 + cell_w, y))
    y += cell_h + pad

    # Row 2: Luminance grayscale
    draw.text((pad, y + 6), "2. LUMINANCE GRAYSCALE (Pure Value Hierarchy)", fill=(30, 30, 34), font=hdr_font)
    y += row_hdr
    canvas.paste(ref_gray, (pad, y))
    canvas.paste(our_gray, (pad * 2 + cell_w, y))
    y += cell_h + pad

    # Row 3: Real-scale thumbnails on Dark (#0F0F0F) and Light (#FFFFFF) chrome
    draw.text((pad, y + 6), "3. REAL-SCALE FEED THUMBNAILS (180px Dark / 240px Light)", fill=(30, 30, 34), font=hdr_font)
    y += row_hdr
    half_w = cell_w
    # Left box: Dark mode 180px pair
    draw.rectangle([pad, y, pad + half_w, y + thumb_row_h], fill=(15, 15, 15))
    r180 = ref_im.resize((180, t180_h), RESAMPLE_LANCZOS)
    o180 = our_im.resize((180, t180_h), RESAMPLE_LANCZOS)
    canvas.paste(r180, (pad + 18, y + 28))
    canvas.paste(o180, (pad + 222, y + 28))
    draw.text((pad + 18, y + 6), "REF 180px", fill=(210, 210, 215), font=small_font)
    draw.text((pad + 222, y + 6), "OUR 180px", fill=(210, 210, 215), font=small_font)

    # Right box: Light mode 240px (OUR + scaled REF)
    rx = pad * 2 + half_w
    draw.rectangle([rx, y, rx + half_w, y + thumb_row_h], fill=(255, 255, 255), outline=(200, 200, 205))
    o240 = our_im.resize((240, t240_h), RESAMPLE_LANCZOS)
    canvas.paste(o240, (rx + (half_w - 240) // 2, y + 28))
    draw.text((rx + 16, y + 6), "OUR 240px ON #FFFFFF", fill=(40, 40, 44), font=small_font)
    y += thumb_row_h + pad

    # Footer telemetry summary
    ref_t = telemetry["ref"]
    our_t = telemetry["our"]
    summary = (
        f"REF L50={ref_t['luma_p50']} ({ref_t['width']}x{ref_t['height']})  |  "
        f"OUR L50={our_t['luma_p50']} ({our_t['width']}x{our_t['height']})  |  "
        f"Luma Delta={telemetry['luma_delta']}"
    )
    draw.rectangle([0, total_h - footer_h, total_w, total_h], fill=(32, 32, 36))
    draw.text((pad, total_h - footer_h + 13), truncate_text(draw, summary, small_font, total_w - pad * 2), fill=(235, 235, 240), font=small_font)

    out_dir = os.path.dirname(os.path.abspath(out_png))
    if out_dir:
        os.makedirs(out_dir, exist_ok=True)
    canvas.save(out_png, "PNG", optimize=True)
    return (total_w, total_h)


def compose_series_strip(
    ref_inputs: Sequence[str],
    our_inputs: Sequence[str],
    ref_label: str,
    our_label: str,
    out_png: str,
    matte_rgb: Tuple[int, int, int] = (230, 230, 232),
    frame_width: int = 480,
) -> Tuple[int, int]:
    """Compare a multi-frame reference sequence (top row) against our series anchor strip (bottom row)."""
    if not ref_inputs or not our_inputs:
        raise ValueError("--series-strip requires non-empty --ref-inputs and --our-inputs.")

    ref_ims = [open_image_rgb(p, matte_rgb) for p in ref_inputs]
    our_ims = [open_image_rgb(p, matte_rgb) for p in our_inputs]

    def scale_row(ims: list[Image.Image]) -> Tuple[list[Image.Image], int]:
        scaled = []
        max_h = 0
        for im in ims:
            s = frame_width / im.width
            nh = max(1, int(round(im.height * s)))
            scaled.append(im.resize((frame_width, nh), RESAMPLE_LANCZOS))
            max_h = max(max_h, nh)
        return scaled, max_h

    ref_row, ref_h = scale_row(ref_ims)
    our_row, our_h = scale_row(our_ims)

    cols = max(len(ref_row), len(our_row))
    pad = 20
    hdr_h = 44
    total_w = cols * frame_width + (cols + 1) * pad
    total_h = (hdr_h + pad) * 2 + ref_h + our_h + pad * 2

    canvas = Image.new("RGB", (total_w, total_h), (232, 232, 236))
    draw = ImageDraw.Draw(canvas)
    font = load_font(18)

    y = pad
    draw_centered_header(draw, pad, y, total_w - pad * 2, hdr_h, ref_label, font, (214, 214, 218), (28, 28, 30))
    y += hdr_h + pad // 2
    for idx, im in enumerate(ref_row):
        canvas.paste(im, (pad + idx * (frame_width + pad), y))
    y += ref_h + pad

    draw_centered_header(draw, pad, y, total_w - pad * 2, hdr_h, our_label, font, (214, 214, 218), (28, 28, 30))
    y += hdr_h + pad // 2
    for idx, im in enumerate(our_row):
        canvas.paste(im, (pad + idx * (frame_width + pad), y))

    out_dir = os.path.dirname(os.path.abspath(out_png))
    if out_dir:
        os.makedirs(out_dir, exist_ok=True)
    canvas.save(out_png, "PNG", optimize=True)
    return (total_w, total_h)


def compose_vertical_stitch(
    inputs: Sequence[str],
    out_png: str,
    target_width: Optional[int] = None,
    matte_rgb: Tuple[int, int, int] = (255, 255, 255),
) -> Tuple[int, int]:
    """Stitch images edge-to-edge vertically with zero gap (Amazon A+ and long-scroll seam check)."""
    if not inputs:
        raise ValueError("--vertical-stitch requires at least one image in --inputs.")
    loaded = [open_image_rgb(p, matte_rgb) for p in inputs]
    w = target_width if target_width else loaded[0].width
    resized: list[Image.Image] = []
    for im in loaded:
        if im.width != w:
            nh = max(1, int(round(im.height * (w / im.width))))
            resized.append(im.resize((w, nh), RESAMPLE_LANCZOS))
        else:
            resized.append(im)
    total_h = sum(im.height for im in resized)
    canvas = Image.new("RGB", (w, total_h), matte_rgb)
    y = 0
    for im in resized:
        canvas.paste(im, (0, y))
        y += im.height
    out_dir = os.path.dirname(os.path.abspath(out_png))
    if out_dir:
        os.makedirs(out_dir, exist_ok=True)
    canvas.save(out_png, "PNG", optimize=True)
    return (w, total_h)


def compose_ref_board(
    inputs: Sequence[str],
    out_png: str,
    labels: Optional[Sequence[str]] = None,
    cols_spec: str = "auto",
    title: Optional[str] = None,
    cell_width: Optional[int] = None,
    matte_rgb: Tuple[int, int, int] = (230, 230, 232),
) -> Tuple[int, int]:
    """Compose a compact Stage 2.5 Reference Direction Board (3-5 varied refs) for fast user selection."""
    if not inputs:
        raise ValueError("--ref-board requires at least one image in --inputs.")
    loaded = [open_image_rgb(p, matte_rgb) for p in inputs]
    n = len(loaded)

    if cols_spec == "auto":
        if n <= 3:
            cols = n
        elif n == 4:
            cols = 2
        else:
            cols = 3
    else:
        cols = int(cols_spec)
        if cols < 1:
            raise ValueError("--cols must be >= 1 or 'auto'.")

    cw = cell_width if cell_width else (560 if cols >= 3 else 720)
    # Match cell height to median aspect ratio of inputs so cards align neatly without distortion
    aspects = sorted(im.height / im.width for im in loaded)
    med_aspect = aspects[len(aspects) // 2]
    ch = max(240, min(840, int(round(cw * med_aspect))))

    pad = 22
    hdr_h = 44
    title_h = 60 if title else 0
    rows = (n + cols - 1) // cols

    total_w = cols * cw + (cols + 1) * pad
    total_h = title_h + rows * (hdr_h + ch) + (rows + 1) * pad

    canvas = Image.new("RGB", (total_w, total_h), (232, 232, 236))
    draw = ImageDraw.Draw(canvas)
    hdr_font = load_font(18)

    if title:
        title_font = load_font(24)
        draw_centered_header(draw, 0, 0, total_w, title_h, title, title_font, (34, 34, 38), (240, 240, 244))

    for idx, im in enumerate(loaded):
        r = idx // cols
        c = idx % cols
        x = pad + c * (cw + pad)
        y = title_h + pad + r * (hdr_h + ch + pad)
        default_lbl = f"REF {chr(65 + idx)}" if idx < 26 else f"REF {idx + 1}"
        lbl = labels[idx] if (labels and idx < len(labels)) else default_lbl
        draw_centered_header(draw, x, y, cw, hdr_h, lbl, hdr_font, (214, 214, 218), (28, 28, 30))
        fitted = fit_image(im, cw, ch, "contain", matte_rgb)
        draw.rectangle([x - 1, y + hdr_h - 1, x + cw, y + hdr_h + ch], outline=(184, 184, 190), width=1)
        canvas.paste(fitted, (x, y + hdr_h))

    out_dir = os.path.dirname(os.path.abspath(out_png))
    if out_dir:
        os.makedirs(out_dir, exist_ok=True)
    canvas.save(out_png, "PNG", optimize=True)
    return (total_w, total_h)


def compose_contact_sheet(
    inputs: Sequence[str],
    out_png: str,
    cols_spec: str = "auto",
    title: Optional[str] = None,
    cell_width: Optional[int] = None,
    matte_rgb: Tuple[int, int, int] = (232, 232, 236),
) -> Tuple[int, int]:
    if not inputs:
        raise ValueError("Contact sheet requires at least one input image via --inputs.")

    loaded = [open_image_rgb(p, matte_rgb) for p in inputs]

    if cols_spec == "auto":
        est_single_h = sum(int(round(im.height * (1600 / im.width))) for im in loaded)
        cols = 2 if (len(loaded) >= 4 and est_single_h > 2400) else 1
    else:
        cols = int(cols_spec)
        if cols < 1:
            raise ValueError("--cols must be >= 1 or 'auto'.")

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

    canvas = Image.new("RGB", (total_w, total_h), (232, 232, 236))
    draw = ImageDraw.Draw(canvas)

    if title:
        title_font = load_font(26)
        draw_centered_header(draw, 0, 0, total_w, title_h, title, title_font, (34, 34, 38), (240, 240, 244))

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
        target_size = (1440, 900)

    dpr = args.dpr if args.dpr is not None else default_dpr
    return target_size, dpr


def build_parser() -> argparse.ArgumentParser:
    ap = argparse.ArgumentParser(
        description="Render and compose true-aspect 1:1 visual benchmark boards and diagnostics."
    )
    ap.add_argument("--list-presets", action="store_true", help="Print built-in canvas presets and exit")
    ap.add_argument("--ref-board", action="store_true", help="Compose a compact Stage 2.5 Reference Direction Board from 3-5 refs")
    ap.add_argument("--contact-sheet", action="store_true", help="Combine multiple boards into one overview PNG")
    ap.add_argument("--series-strip", action="store_true", help="Compare multi-frame REF strip vs OUR strip")
    ap.add_argument("--vertical-stitch", action="store_true", help="Stitch modules vertically with zero gap (Amazon A+ / scroll)")

    ap.add_argument("--inputs", nargs="+", help="Input PNG paths for --ref-board, --contact-sheet, or --vertical-stitch")
    ap.add_argument("--labels", nargs="+", help="Optional per-card header labels for --ref-board")
    ap.add_argument("--ref-inputs", nargs="+", help="Reference sequence frames for --series-strip")
    ap.add_argument("--our-inputs", nargs="+", help="Adaptation sequence frames for --series-strip")
    ap.add_argument("--cols", default="auto", help="Column count for --contact-sheet ('auto' or integer)")
    ap.add_argument("--title", help="Optional header title for --contact-sheet")
    ap.add_argument("--cell-width", type=int, help="Cell or frame width in px for contact-sheet/series-strip/vertical-stitch")

    ap.add_argument("--ref", help="Path to reference benchmark image")
    ap.add_argument("--html", help="Path to local HTML adaptation to render via headless Chrome")
    ap.add_argument("--our-png", help="Pre-rendered image of our adaptation (alternative to --html)")
    ap.add_argument("--save-our-png", help="Save full-resolution rendered HTML PNG to this path")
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
    ap.add_argument("--dpr", type=float, help="Device scale factor for HTML rendering")
    ap.add_argument("--wait-ms", type=int, default=2000, help="Headless Chrome virtual time budget in ms")
    ap.add_argument("--allow-html-issues", action="store_true", help="Warn instead of failing on broken <img>/missing fonts/overflow")
    ap.add_argument("--allow-scroll", action="store_true", help="Allow HTML scroll overflow without failing audit")
    ap.add_argument(
        "--fit",
        choices=["contain", "cover", "stretch"],
        default="contain",
        help="Image fitting mode inside each panel (default: contain)",
    )
    ap.add_argument("--strict-aspect", action="store_true", help="Exit non-zero if aspect ratio differs by >3%%")
    ap.add_argument("--safe-zone", choices=["xhs", "youtube", "story", "print-bleed"], help="Draw platform UI occlusion or print bleed guide overlay")
    ap.add_argument("--diagnostic", help="Optional output PNG path for compact squint/grayscale/thumbnail diagnostic board")
    ap.add_argument("--json-report", help="Optional output JSON path for visual telemetry and HTML audit report")
    ap.add_argument("--max-panel-width", type=int, default=960, help="Max width per panel in px (default: 960)")
    ap.add_argument("--max-panel-height", type=int, default=960, help="Max height per panel in px (default: 960)")
    ap.add_argument("--matte", default="#e6e6e8", help="Hex matte fill used by --fit contain and RGBA alpha compositing")
    return ap


def main(argv: Optional[Sequence[str]] = None) -> int:
    ap = build_parser()
    args = ap.parse_args(argv)

    if args.list_presets:
        for name, (w, h, dpr) in PRESETS.items():
            print(f"{name:16s} {w:4d}x{h:<4d} (default dpr={dpr:g})")
        return 0

    if not args.out:
        ap.error("--out is required.")

    matte_rgb = parse_hex_color(args.matte)

    if args.ref_board:
        if not args.inputs:
            ap.error("--inputs is required with --ref-board.")
        size = compose_ref_board(
            inputs=args.inputs,
            out_png=args.out,
            labels=args.labels,
            cols_spec=str(args.cols),
            title=args.title,
            cell_width=args.cell_width,
            matte_rgb=matte_rgb,
        )
        print(f"Saved {args.out} ({size[0]}x{size[1]})")
        return 0

    if args.contact_sheet:
        if not args.inputs:
            ap.error("--inputs is required with --contact-sheet.")
        size = compose_contact_sheet(
            inputs=args.inputs,
            out_png=args.out,
            cols_spec=str(args.cols),
            title=args.title,
            cell_width=args.cell_width,
            matte_rgb=matte_rgb,
        )
        print(f"Saved {args.out} ({size[0]}x{size[1]})")
        return 0

    if args.series_strip:
        if not args.ref_inputs or not args.our_inputs:
            ap.error("--ref-inputs and --our-inputs are required with --series-strip.")
        size = compose_series_strip(
            ref_inputs=args.ref_inputs,
            our_inputs=args.our_inputs,
            ref_label=args.ref_label,
            our_label=args.our_label,
            out_png=args.out,
            matte_rgb=matte_rgb,
            frame_width=args.cell_width or 480,
        )
        print(f"Saved {args.out} ({size[0]}x{size[1]})")
        return 0

    if args.vertical_stitch:
        if not args.inputs:
            ap.error("--inputs is required with --vertical-stitch.")
        size = compose_vertical_stitch(
            inputs=args.inputs,
            out_png=args.out,
            target_width=args.cell_width,
            matte_rgb=matte_rgb,
        )
        print(f"Saved {args.out} ({size[0]}x{size[1]})")
        return 0

    if not args.ref:
        ap.error("--ref is required in pair comparison mode.")
    if bool(args.html) == bool(args.our_png):
        ap.error("Provide exactly one of --html or --our-png.")

    target_size, dpr = resolve_canvas_config(args)
    html_report: Optional[dict[str, Any]] = None

    if args.html:
        assert target_size is not None
        if args.save_our_png:
            saved_dir = os.path.dirname(os.path.abspath(args.save_our_png))
            if saved_dir:
                os.makedirs(saved_dir, exist_ok=True)
            render_path = args.save_our_png
            cleanup_tmp = False
        else:
            tf = tempfile.NamedTemporaryFile(suffix=".png", delete=False)
            render_path = tf.name
            tf.close()
            cleanup_tmp = True

        try:
            html_report = render_html(
                args.html,
                render_path,
                width=target_size[0],
                height=target_size[1],
                dpr=dpr,
                wait_ms=args.wait_ms,
                strict_html=not args.allow_html_issues,
                allow_scroll=args.allow_scroll,
            )
            size, telemetry, ref_im, our_im = compose_pair(
                ref_png=args.ref,
                our_png=render_path,
                ref_label=args.ref_label,
                our_label=args.our_label,
                out_png=args.out,
                target_size=target_size,
                max_panel_w=args.max_panel_width,
                max_panel_h=args.max_panel_height,
                fit_mode=args.fit,
                matte_rgb=matte_rgb,
                strict_aspect=args.strict_aspect,
                safe_zone=args.safe_zone,
            )
        finally:
            if cleanup_tmp and os.path.exists(render_path):
                os.remove(render_path)
    else:
        size, telemetry, ref_im, our_im = compose_pair(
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
            strict_aspect=args.strict_aspect,
            safe_zone=args.safe_zone,
        )

    if html_report is not None:
        telemetry["html_audit"] = html_report

    if args.diagnostic:
        diag_size = compose_diagnostic_strip(ref_im, our_im, args.diagnostic, telemetry)
        telemetry["diagnostic_out"] = os.path.abspath(args.diagnostic)
        telemetry["diagnostic_size"] = [diag_size[0], diag_size[1]]
        print(f"Saved diagnostic {args.diagnostic} ({diag_size[0]}x{diag_size[1]})")

    if args.json_report:
        rep_dir = os.path.dirname(os.path.abspath(args.json_report))
        if rep_dir:
            os.makedirs(rep_dir, exist_ok=True)
        Path(args.json_report).write_text(
            json.dumps(telemetry, indent=2, ensure_ascii=False) + "\n",
            encoding="utf-8",
        )

    print(f"Saved {args.out} ({size[0]}x{size[1]})")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

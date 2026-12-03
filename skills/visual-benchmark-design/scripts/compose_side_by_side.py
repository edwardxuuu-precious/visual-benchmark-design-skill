#!/usr/bin/env python3
"""
Compose true-aspect 1:1 side-by-side visual benchmark boards, compact diagnostic proof
strips (squint blur, luminance grayscale, real-scale feed thumbnails), multi-frame
series strips, vertical stitches, and contact sheets across all visual design surfaces.

Zero external dependencies beyond Pillow (and local Chrome/Chromium only for --html).
"""

from __future__ import annotations

import argparse
import hashlib
import http.server
import json
import math
import mimetypes
import os
import re
import secrets
import shutil
import socketserver
import subprocess
import sys
import tempfile
import threading
import urllib.parse
from pathlib import Path
from typing import Any, Optional, Sequence, Tuple

from PIL import Image, ImageChops, ImageDraw, ImageFilter, ImageFont, ImageOps, ImageStat, UnidentifiedImageError

# preset name -> (canvas_width, canvas_height, default_dpr)
PRESETS: dict[str, Tuple[int, int, float]] = {
    "desktop": (1440, 900, 1.0),
    "tablet": (900, 900, 1.0),
    "widescreen": (1920, 1080, 1.0),
    "slide-16x9": (1920, 1080, 1.0),
    "youtube-thumb": (1280, 720, 1.0),
    "og-card": (1200, 630, 1.0),
    "email-header": (600, 300, 2.0),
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
    "C:/Program Files/Google/Chrome/Application/chrome.exe",
    "C:/Program Files (x86)/Google/Chrome/Application/chrome.exe",
    "C:/Program Files/Microsoft/Edge/Application/msedge.exe",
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
      "-apple-system", "blinkmacsystemfont", "sf pro", "sf pro display", "sf pro text",
      "segoe ui", "roboto", "helvetica", "helvetica neue", "arial", "georgia", "times", "times new roman"
    ]);
    const canvasCtx = document.createElement("canvas").getContext("2d");
    const latinSample = "mmmmmmmmmmlli1234567890WWWW";
    const cjkSample = "永和九年岁在癸丑视觉设计排版对比测试";
    function isFontAvailableForScript(family, sample) {
      if (!canvasCtx) return true;
      const safeFam = String(family).replace(/["\\]/g, "\\$&");
      canvasCtx.font = "48px monospace";
      const baseM = canvasCtx.measureText(sample).width;
      canvasCtx.font = "48px serif";
      const baseS = canvasCtx.measureText(sample).width;
      canvasCtx.font = `48px "${safeFam}", monospace`;
      const testM = canvasCtx.measureText(sample).width;
      canvasCtx.font = `48px "${safeFam}", serif`;
      const testS = canvasCtx.measureText(sample).width;
      return testM !== baseM || testS !== baseS;
    }

    const cjkRe = /[\u3400-\u9fff\uf900-\ufaff]/;
    const latinRe = /[A-Za-z0-9]/;
    const nonRenderedTags = new Set(["SCRIPT", "STYLE", "NOSCRIPT", "TEMPLATE", "TITLE", "DESC", "METADATA"]);
    // Map unique font-family stack -> {hasLatin, hasCjk} across visible text nodes
    const stackScripts = new Map();
    const walker = document.createTreeWalker(document.body || document.documentElement, NodeFilter.SHOW_TEXT);
    let inspected = 0;
    let node;
    while ((node = walker.nextNode()) && inspected < 2000) {
      const text = node.nodeValue || "";
      if (!text.trim()) continue;
      const el = node.parentElement;
      if (!el) continue;
      const tag = (el.tagName || "").toUpperCase();
      if (nonRenderedTags.has(tag)) continue;
      if (el.closest && el.closest("svg style, svg title, svg desc, svg metadata, template")) continue;
      const cs = getComputedStyle(el);
      if (cs.display === "none" || cs.visibility === "hidden") continue;
      inspected++;
      const ff = cs.fontFamily || "";
      let info = stackScripts.get(ff);
      if (!info) {
        info = { hasLatin: false, hasCjk: false };
        stackScripts.set(ff, info);
      }
      if (cjkRe.test(text)) info.hasCjk = true;
      if (latinRe.test(text)) info.hasLatin = true;
    }

    const missingDeclaredFonts = [];
    for (const [ff, info] of stackScripts.entries()) {
      const nonGeneric = [];
      for (const part of ff.split(",")) {
        const fam = part.trim().replace(/^['"]|['"]$/g, "");
        if (fam && !genericFamilies.has(fam.toLowerCase())) {
          nonGeneric.push(fam);
        }
      }
      if (nonGeneric.length === 0) continue;

      if (info.hasCjk) {
        const anyCjk = nonGeneric.some((f) => isFontAvailableForScript(f, cjkSample));
        if (!anyCjk) {
          for (const f of nonGeneric) {
            if (!missingDeclaredFonts.includes(f)) missingDeclaredFonts.push(f);
          }
        }
      }
      if (info.hasLatin) {
        const anyLatin = nonGeneric.some((f) => loadedFonts.includes(f) || isFontAvailableForScript(f, latinSample));
        if (!anyLatin) {
          for (const f of nonGeneric) {
            if (!missingDeclaredFonts.includes(f)) missingDeclaredFonts.push(f);
          }
        }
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
    await fetch("__VBD_AUDIT_URL__", {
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


def sanitize_single_line(text: str) -> str:
    return " ".join(str(text).replace("\t", " ").splitlines()).strip()


def truncate_text(
    draw: ImageDraw.ImageDraw, text: str, font: ImageFont.ImageFont, max_width: int
) -> str:
    clean = sanitize_single_line(text)
    if max_width <= 0 or not clean:
        return ""
    if draw.textlength(clean, font=font) <= max_width:
        return clean
    ellipsis = "..."
    ell_w = draw.textlength(ellipsis, font=font)
    if ell_w >= max_width:
        return ""
    lo, hi = 0, len(clean)
    while lo < hi:
        mid = (lo + hi + 1) // 2
        if draw.textlength(clean[:mid], font=font) + ell_w <= max_width:
            lo = mid
        else:
            hi = mid - 1
    return clean[:lo].rstrip() + ellipsis


def open_image_rgb(path: str, matte_rgb: Tuple[int, int, int]) -> Image.Image:
    """Open an image, normalize EXIF orientation, 16-bit depth, and alpha compositing."""
    if not os.path.exists(path):
        raise FileNotFoundError(f"Image not found: {path}")
    try:
        with Image.open(path) as raw:
            oriented = ImageOps.exif_transpose(raw)
            if oriented.mode == "CMYK":
                icc = oriented.info.get("icc_profile")
                if icc:
                    try:
                        from io import BytesIO
                        from PIL import ImageCms
                        src_prof = ImageCms.ImageCmsProfile(BytesIO(icc))
                        srgb_prof = ImageCms.createProfile("sRGB")
                        return ImageCms.profileToProfile(oriented, src_prof, srgb_prof, outputMode="RGB")
                    except Exception:
                        pass
                print(
                    f"WARNING: CMYK image without convertible ICC profile ({path}); naive RGB preview may shift colors.",
                    file=sys.stderr,
                )
            if oriented.mode in ("I;16", "I;16B", "I;16L", "I"):
                oriented = oriented.point(lambda v: v * (1.0 / 256.0)).convert("L")
            has_alpha = oriented.mode in ("RGBA", "LA") or (
                oriented.mode == "P" and "transparency" in oriented.info
            )
            if has_alpha:
                rgba = oriented.convert("RGBA")
                bg = Image.new("RGB", rgba.size, matte_rgb)
                bg.paste(rgba, mask=rgba.split()[-1])
                return bg
            return oriented.convert("RGB")
    except UnidentifiedImageError as exc:
        raise ValueError(f"Corrupt or unsupported image file: {path}") from exc


def compute_image_telemetry(im: Image.Image) -> dict[str, Any]:
    """Compute lightweight pure-Pillow visual telemetry (0-100 luminance median & border RGB)."""
    small = im.resize((min(160, im.width), min(160, im.height)), RESAMPLE_LANCZOS)
    gray = small.convert("L")
    luma_p50 = round(float(ImageStat.Stat(gray).median[0]) / 255.0 * 100.0, 1)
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


def inject_audit_and_rewrite_uris(
    raw_html: str, fs_prefix: str, audit_url: str
) -> Tuple[str, set[Path]]:
    """Rewrite local file:/// URIs into token-scoped fs_prefix paths and inject audit before the LAST </body>."""
    explicit_files: set[Path] = set()

    def _rewrite(m: re.Match[str]) -> str:
        raw_p = m.group(1)
        unq = urllib.parse.unquote(raw_p)
        if os.name == "nt" and len(unq) >= 2 and unq[1] == ":":
            cand = Path(unq)
        else:
            cand = Path("/" + unq.lstrip("/"))
        try:
            explicit_files.add(cand.resolve())
        except Exception:
            pass
        return f"{fs_prefix}/{raw_p.lstrip('/')}"

    rewritten = re.sub(r"file:///([^\"'()\s<>]+)", _rewrite, raw_html)
    snippet = HTML_AUDIT_SNIPPET.replace("__VBD_AUDIT_URL__", audit_url)
    matches = list(re.finditer(r"</body\s*>", rewritten, flags=re.IGNORECASE))
    if matches:
        last = matches[-1]
        injected = rewritten[: last.start()] + snippet + rewritten[last.start() :]
    else:
        injected = rewritten + snippet
    return injected, explicit_files


_FORBIDDEN_ANCESTORS = frozenset({
    "/", "\\", "/private", "/tmp", "/private/tmp", "/var", "/private/var",
    "/var/folders", "/private/var/folders", "/etc", "/private/etc",
    "/usr", "/users", "/home", "/root", "/opt", "/volumes", "/mnt",
})


def compute_allowed_root(html_dir: Path) -> Path:
    """Climb at most 2 levels above html_dir for ../assets without ever exposing
    OS roots, Windows drive roots, shared user/temp directories, or /private."""
    try:
        sys_tmp = Path(tempfile.gettempdir()).resolve()
    except Exception:
        sys_tmp = None

    def _is_unsafe_root(p: Path) -> bool:
        if p.parent == p:
            return True
        norm = p.as_posix().rstrip("/").lower()
        if re.fullmatch(r"[a-z]:(/(users|windows|program files|program files \(x86\)|temp))?", norm):
            return True
        if norm in _FORBIDDEN_ANCESTORS:
            return True
        if sys_tmp is not None:
            try:
                if p.resolve() == sys_tmp:
                    return True
            except Exception:
                pass
        if re.fullmatch(r"(/private)?/var/folders/[^/]+/[^/]+(/t)?", norm):
            return True
        return False

    cur = html_dir
    for _ in range(2):
        nxt = cur.parent
        if nxt == cur or _is_unsafe_root(nxt):
            break
        cur = nxt
    return cur


def _is_within(path: Path, root: Path) -> bool:
    try:
        path.relative_to(root)
        return True
    except ValueError:
        return False


def render_html(
    html_path: str,
    png_out: str,
    width: int,
    height: int,
    dpr: float = 1.0,
    wait_ms: int = 3000,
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

    try:
        raw_html = resolved_html.read_text(encoding="utf-8")
    except UnicodeDecodeError:
        raw_html = resolved_html.read_text(encoding="utf-8", errors="replace")

    token = secrets.token_urlsafe(12)
    fs_prefix = f"/__vbd_{token}_fs"
    audit_path = f"/__vbd_{token}_audit"
    wrap_path = f"/__vbd_{token}_wrap"
    use_narrow_iframe = width < 520
    norm_posix = "/" + resolved_html.as_posix().lstrip("/")
    entry_url_path = fs_prefix + urllib.parse.quote(norm_posix, safe="/")

    # Confine local reads to html parent (safely up to 2 levels for ../assets, never OS/temp/user roots)
    # plus any explicit file:/// paths written inside resolved_html itself.
    allowed_root = compute_allowed_root(resolved_html.parent)
    audit_box: dict[str, Any] = {"http_404s": []}
    lock = threading.Lock()
    state: dict[str, Any] = {"port": 0, "explicit_files": set()}

    def _is_allowed_file(cand: Path) -> bool:
        try:
            res_p = cand.resolve()
        except Exception:
            return False
        if not res_p.is_file():
            return False
        return res_p in state["explicit_files"] or _is_within(res_p, allowed_root)

    class AuditHandler(http.server.BaseHTTPRequestHandler):
        def log_message(self, format: str, *args: Any) -> None:
            return

        def _record_404(self, req_path: str) -> None:
            if req_path.endswith("/favicon.ico") or req_path == "/favicon.ico":
                return
            with lock:
                if req_path not in audit_box["http_404s"]:
                    audit_box["http_404s"].append(req_path)

        def do_GET(self) -> None:
            clean_path = self.path.split("?", 1)[0].split("#", 1)[0]
            if use_narrow_iframe and clean_path == wrap_path:
                # macOS Chrome --headless=new clamps top-level window layout to >=500px;
                # wrapping narrow mobile viewports inside an exact-sized iframe guarantees true CSS viewport & @media fidelity.
                wrap_html = (
                    "<!doctype html><html><body style='margin:0;padding:0;overflow:hidden;background:#fff;'>"
                    f"<iframe src='{entry_url_path}' scrolling='no' "
                    f"style='border:0;display:block;width:{width}px;height:{height}px;'></iframe>"
                    "</body></html>"
                ).encode("utf-8")
                self.send_response(200)
                self.send_header("Content-Type", "text/html; charset=utf-8")
                self.send_header("Content-Length", str(len(wrap_html)))
                self.end_headers()
                self.wfile.write(wrap_html)
                return

            if clean_path == entry_url_path:
                audit_url = f"http://127.0.0.1:{state['port']}{audit_path}"
                injected, explicit = inject_audit_and_rewrite_uris(raw_html, fs_prefix, audit_url)
                state["explicit_files"] = explicit
                data = injected.encode("utf-8")
                self.send_response(200)
                self.send_header("Content-Type", "text/html; charset=utf-8")
                self.send_header("Content-Length", str(len(data)))
                self.end_headers()
                self.wfile.write(data)
                return

            disk_path: Optional[Path] = None
            if clean_path.startswith(fs_prefix + "/"):
                rel_abs = urllib.parse.unquote(clean_path[len(fs_prefix):])
                if os.name == "nt" and len(rel_abs) >= 3 and rel_abs[0] == "/" and rel_abs[2] == ":":
                    cand = Path(rel_abs[1:])
                else:
                    cand = Path(rel_abs)
                if _is_allowed_file(cand):
                    disk_path = cand
            else:
                # Project-relative path checked FIRST (prevents host OS /etc/... from shadowing project files)
                unquoted = urllib.parse.unquote(clean_path)
                cand_rel = resolved_html.parent / unquoted.lstrip("/")
                if _is_allowed_file(cand_rel):
                    disk_path = cand_rel

            if disk_path is None:
                self._record_404(clean_path)
                self.send_response(404)
                self.end_headers()
                return

            data = disk_path.read_bytes()
            ctype, _ = mimetypes.guess_type(str(disk_path))
            self.send_response(200)
            self.send_header("Content-Type", ctype or "application/octet-stream")
            self.send_header("Content-Length", str(len(data)))
            self.end_headers()
            self.wfile.write(data)

        def do_POST(self) -> None:
            if self.path == audit_path:
                length = int(self.headers.get("Content-Length", "0"))
                body = self.rfile.read(length).decode("utf-8", "ignore")
                try:
                    with lock:
                        audit_box["report"] = json.loads(body)
                except Exception:
                    with lock:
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
    state["port"] = port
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
        target_url_path = wrap_path if use_narrow_iframe else entry_url_path
        cmd.append(f"http://127.0.0.1:{port}{target_url_path}")

        try:
            res = subprocess.run(cmd, stdout=subprocess.PIPE, stderr=subprocess.PIPE, timeout=60)
        except subprocess.TimeoutExpired as exc:
            raise RuntimeError(f"Headless browser render timed out after 60s for {html_path}") from exc
        if res.returncode != 0 or not os.path.exists(png_out):
            stderr = res.stderr.decode("utf-8", "ignore").strip()
            raise RuntimeError(f"Headless browser render failed (exit {res.returncode}): {stderr}")
    finally:
        httpd.shutdown()
        httpd.server_close()

    report = audit_box.get("report")
    http_404s = audit_box.get("http_404s", [])
    issues: list[str] = []
    if http_404s:
        issues.append(f"Missing local assets (HTTP 404): {http_404s}")
    if report is None:
        report = {}
        issues.append(
            f"HTML preflight audit telemetry missing (page timed out before load/fonts.ready within --wait-ms={wait_ms})."
        )
    else:
        broken_imgs = report.get("brokenImgs") or []
        if broken_imgs:
            issues.append(f"Broken <img> elements: {broken_imgs}")
        failed_fonts = report.get("failedFonts") or []
        if failed_fonts:
            issues.append(f"Failed @font-face loads: {failed_fonts}")
        missing_fonts = report.get("missingDeclaredFonts") or []
        if missing_fonts:
            issues.append(f"Missing/unloaded declared fonts: {missing_fonts}")
        max_w = max(width, int(report.get("clientWidth") or width))
        max_h = max(height, int(report.get("clientHeight") or height))
        sw = int(report.get("scrollWidth") or 0)
        sh = int(report.get("scrollHeight") or 0)
        if sw > max_w + 4:
            issues.append(f"Horizontal overflow: scrollWidth={sw}px > viewport {max_w}px")
        if (not allow_scroll) and sh > max_h + 4:
            issues.append(f"Vertical overflow: scrollHeight={sh}px > viewport {max_h}px")

    report["http404s"] = http_404s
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
    native_target: Optional[Tuple[int, int]] = None,
) -> dict[str, Any]:
    iw, ih = img_size
    pw, ph = panel_size
    img_ratio = iw / ih
    panel_ratio = pw / ph
    delta = abs(img_ratio - panel_ratio) / max(img_ratio, panel_ratio)
    upscale = max(pw / iw, ph / ih)
    native_upscale = (
        max(native_target[0] / iw, native_target[1] / ih) if native_target else upscale
    )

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
    elif native_target and native_upscale > 1.5:
        print(
            f"WARNING: Native resolution shortfall for {label}: "
            f"input {iw}x{ih} is {native_upscale:.2f}x smaller than target {native_target[0]}x{native_target[1]}.",
            file=sys.stderr,
        )

    return {
        "aspect_delta": round(delta, 4),
        "upscale_factor": round(upscale, 2),
        "native_upscale_factor": round(native_upscale, 2),
    }


def audit_amazon_main(
    im: Image.Image, strict: bool = False, src_path: Optional[str] = None
) -> dict[str, Any]:
    """Verify Amazon Main Image rules on native pixels: pure #FFFFFF border and >=85% subject fill."""
    has_unflattened_alpha = False
    if src_path and os.path.exists(src_path):
        try:
            with Image.open(src_path) as raw:
                has_unflattened_alpha = raw.mode in ("RGBA", "LA") or (
                    raw.mode == "P" and "transparency" in raw.info
                )
        except Exception:
            pass

    rgb = im.convert("RGB")
    w, h = rgb.size
    px = rgb.load()
    min_border = 255
    for x in range(w):
        for y in (0, 1, h - 2, h - 1):
            if 0 <= y < h:
                r, g, b = px[x, y]
                min_border = min(min_border, r, g, b)
    for y in range(h):
        for x in (0, 1, w - 2, w - 1):
            if 0 <= x < w:
                r, g, b = px[x, y]
                min_border = min(min_border, r, g, b)
    pure_white_border = (min_border >= 253) and (not has_unflattened_alpha)

    # Max per-channel deviation from #FFFFFF catches pale saturated products (e.g. cream/yellow 255,255,200)
    # while >18 threshold + 3x3 median filter ignores soft drop shadows (rgb ~244) and stray corner specks.
    white = Image.new("RGB", (w, h), (255, 255, 255))
    diff_rgb = ImageChops.difference(white, rgb)
    dr, dg, db = diff_rgb.split()
    max_dev = ImageChops.lighter(ImageChops.lighter(dr, dg), db)
    mask = Image.eval(max_dev, lambda v: 255 if v > 18 else 0).filter(ImageFilter.MedianFilter(size=3))
    bbox = mask.getbbox()
    if bbox:
        bw = bbox[2] - bbox[0]
        bh = bbox[3] - bbox[1]
        fill_ratio = round(max(bw / w, bh / h), 4)
    else:
        fill_ratio = 0.0

    issues = []
    if has_unflattened_alpha:
        issues.append("Amazon Main image has unflattened alpha transparency (flatten onto pure #FFFFFF).")
    elif min_border < 253:
        issues.append(f"Amazon Main outer border is not pure #FFFFFF (min channel={min_border}).")
    if fill_ratio < 0.85:
        issues.append(f"Amazon Main subject fill is {fill_ratio * 100:.1f}% (< 85% requirement).")
    for msg in issues:
        print(f"WARNING: {msg}", file=sys.stderr)
    if strict and issues:
        raise ValueError(" ".join(issues))
    return {
        "pure_white_border": pure_white_border,
        "has_unflattened_alpha": has_unflattened_alpha,
        "min_border_rgb": min_border,
        "subject_fill_ratio": fill_ratio,
    }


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
    elif zone == "xhs-inner":
        badge((int(w * 0.78), int(h * 0.025), int(w * 0.97), int(h * 0.09)), "N/M PILL")
        badge((0, int(h * 0.80), w, h), "INNER SLIDE ACTION BAR (20%)")
    elif zone == "story":
        badge((0, 0, w, int(h * 0.14)), "TOP 14% PLATFORM UI")
        badge((0, int(h * 0.80), w, h), "BOTTOM 20% CAPTION / CTA UI")
    elif zone == "reels":
        badge((0, 0, w, int(h * 0.14)), "TOP 14% PLATFORM UI")
        badge((0, int(h * 0.80), w, h), "BOTTOM 20% CAPTION / CTA UI")
        badge((int(w * 0.82), int(h * 0.40), w, int(h * 0.80)), "ACTIONS")
        crop_34_h = int(round(w * 4 / 3))
        if h > crop_34_h:
            m34 = (h - crop_34_h) // 2
            draw.rectangle((2, m34, w - 3, h - m34), outline=amber_line, width=2)
            draw.text((10, m34 + 6), "3:4 PROFILE GRID CROP", fill=amber_line, font=label_font)
    elif zone == "print-bleed":
        bleed = max(4, int(round(w * 0.014)))
        safe = max(10, int(round(w * 0.038)))
        draw.rectangle((bleed, bleed, w - bleed, h - bleed), outline=red_line, width=2)
        draw.rectangle((safe, safe, w - safe, h - safe), outline=amber_line, width=2)
        draw.text((safe + 6, safe + 4), "~3MM A4 BLEED (RED) / SAFE (AMBER)", fill=amber_line, font=label_font)

    return Image.alpha_composite(base, overlay).convert("RGB")


def select_neutral_chrome(ref_luma: float, our_luma: float) -> dict[str, Tuple[int, int, int]]:
    """Select symmetric, color-neutral achromatic chrome based on 0-100 pair luminance."""
    avg_luma = (ref_luma + our_luma) / 2.0
    if avg_luma < 38.0:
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
    amazon_main_check: bool = False,
) -> Tuple[Tuple[int, int], dict[str, Any], Image.Image, Image.Image]:
    ref_raw = open_image_rgb(ref_png, matte_rgb)
    our_raw = open_image_rgb(our_png, matte_rgb)

    explicit_target = target_size
    if target_size is None:
        target_size = our_raw.size

    panel_w, panel_h = compute_panel_size(
        target_size[0], target_size[1], max_panel_w, max_panel_h
    )
    ref_checks = check_aspect_and_upscale(
        "REF", ref_raw.size, (panel_w, panel_h), strict_aspect, native_target=explicit_target
    )
    our_checks = check_aspect_and_upscale(
        "OUR ADAPTATION", our_raw.size, (panel_w, panel_h), strict_aspect, native_target=explicit_target
    )

    ref_tel = {**compute_image_telemetry(ref_raw), **ref_checks}
    our_tel = {**compute_image_telemetry(our_raw), **our_checks}
    amazon_report = (
        audit_amazon_main(our_raw, strict=strict_aspect, src_path=our_png)
        if amazon_main_check
        else None
    )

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
    if amazon_report is not None:
        telemetry["amazon_main_audit"] = amazon_report
    return (total_w, total_h), telemetry, ref_clean, our_clean


def compose_diagnostic_strip(
    ref_im: Image.Image,
    our_im: Image.Image,
    out_png: str,
    telemetry: dict[str, Any],
) -> Tuple[int, int]:
    """Create 1 compact diagnostic board: Squint Blur, Luminance Grayscale, and 180px Dark/Light Feed Previews."""
    pad = 20
    row_hdr = 34
    cell_w = 420
    scale = cell_w / ref_im.width
    cell_h = max(80, min(560, int(round(ref_im.height * scale))))

    ref_s = fit_image(ref_im, cell_w, cell_h, "contain", (220, 220, 224))
    our_s = fit_image(our_im, cell_w, cell_h, "contain", (220, 220, 224))

    blur_r = max(6, int(round(min(cell_w, cell_h) * 0.035)))
    ref_squint = ref_s.filter(ImageFilter.GaussianBlur(radius=blur_r))
    our_squint = our_s.filter(ImageFilter.GaussianBlur(radius=blur_r))

    ref_gray = ref_s.convert("L").convert("RGB")
    our_gray = our_s.convert("L").convert("RGB")

    # Row 3: Real-scale 180px proportional thumbnails (contain-fitted, zero vertical stretch on ultra-wide/tall)
    t180_h = max(40, min(320, int(round(180 * (ref_im.height / ref_im.width)))))
    thumb_row_h = t180_h + 46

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

    # Row 3: Real-scale 180px REF vs OUR pairs on BOTH Dark (#0F0F0F) and Light (#FFFFFF) chrome
    draw.text((pad, y + 6), "3. REAL-SCALE 180px FEED THUMBNAILS (Dark #0F0F0F vs Light #FFFFFF)", fill=(30, 30, 34), font=hdr_font)
    y += row_hdr
    half_w = cell_w
    r180_dark = fit_image(ref_im, 180, t180_h, "contain", (15, 15, 15))
    o180_dark = fit_image(our_im, 180, t180_h, "contain", (15, 15, 15))
    r180_light = fit_image(ref_im, 180, t180_h, "contain", (255, 255, 255))
    o180_light = fit_image(our_im, 180, t180_h, "contain", (255, 255, 255))
    # Left box: Dark mode 180px pair
    draw.rectangle([pad, y, pad + half_w, y + thumb_row_h], fill=(15, 15, 15))
    canvas.paste(r180_dark, (pad + 18, y + 28))
    canvas.paste(o180_dark, (pad + 222, y + 28))
    draw.text((pad + 18, y + 6), "REF 180px (#0F0F0F)", fill=(210, 210, 215), font=small_font)
    draw.text((pad + 222, y + 6), "OUR 180px (#0F0F0F)", fill=(210, 210, 215), font=small_font)

    # Right box: Light mode 180px pair
    rx = pad * 2 + half_w
    draw.rectangle([rx, y, rx + half_w, y + thumb_row_h], fill=(255, 255, 255), outline=(200, 200, 205))
    canvas.paste(r180_light, (rx + 18, y + 28))
    canvas.paste(o180_light, (rx + 222, y + 28))
    draw.text((rx + 18, y + 6), "REF 180px (#FFFFFF)", fill=(40, 40, 44), font=small_font)
    draw.text((rx + 222, y + 6), "OUR 180px (#FFFFFF)", fill=(40, 40, 44), font=small_font)
    y += thumb_row_h + pad

    # Footer telemetry summary (0-100 perceptual luminance scale matching craft-and-firewall.md)
    ref_t = telemetry["ref"]
    our_t = telemetry["our"]
    fonts_note = ""
    html_audit = telemetry.get("html_audit")
    if isinstance(html_audit, dict):
        loaded_f = html_audit.get("loadedFonts") or []
        fonts_note = f"  |  WebFonts={','.join(loaded_f[:3]) if loaded_f else 'system/local'}"
    summary = (
        f"L50(0-100): REF {ref_t['luma_p50']} ({ref_t['width']}x{ref_t['height']}) vs "
        f"OUR {our_t['luma_p50']} ({our_t['width']}x{our_t['height']}) | ΔL={telemetry['luma_delta']}{fonts_note}"
    )
    draw.rectangle([0, total_h - footer_h, total_w, total_h], fill=(32, 32, 36))
    draw.text((pad, total_h - footer_h + 13), truncate_text(draw, summary, small_font, total_w - pad * 2), fill=(235, 235, 240), font=small_font)

    out_dir = os.path.dirname(os.path.abspath(out_png))
    if out_dir:
        os.makedirs(out_dir, exist_ok=True)
    canvas.save(out_png, "PNG", optimize=True)
    return (total_w, total_h)


def compose_series_strip(
    our_inputs: Sequence[str],
    out_png: str,
    ref_inputs: Optional[Sequence[str]] = None,
    ref_label: str = "REF",
    our_label: str = "OUR ADAPTATION",
    matte_rgb: Tuple[int, int, int] = (230, 230, 232),
    frame_width: int = 480,
    safe_zone: Optional[str] = None,
) -> Tuple[int, int]:
    """Compare a multi-frame reference strip (optional top row) against our series anchor strip (bottom row)."""
    if not our_inputs:
        raise ValueError("--series-strip requires non-empty --our-inputs.")

    our_ims = [open_image_rgb(p, matte_rgb) for p in our_inputs]
    ref_ims = [open_image_rgb(p, matte_rgb) for p in ref_inputs] if ref_inputs else []

    def scale_row(ims: list[Image.Image], prefix: str) -> Tuple[list[Image.Image], int]:
        scaled = []
        max_h = 0
        for idx, im in enumerate(ims):
            s = frame_width / im.width
            nh = max(1, int(round(im.height * s)))
            if s > 1.5:
                print(
                    f"WARNING: Low-resolution upscale for {prefix}[{idx + 1}]: "
                    f"input {im.width}x{im.height} upscaled {s:.2f}x to {frame_width}x{nh}.",
                    file=sys.stderr,
                )
            fr = im.resize((frame_width, nh), RESAMPLE_LANCZOS)
            if safe_zone:
                zone_for_idx = "xhs-inner" if (safe_zone == "xhs" and idx > 0) else safe_zone
                fr = apply_safe_zone_overlay(fr, zone_for_idx)
            scaled.append(fr)
            max_h = max(max_h, nh)
        return scaled, max_h

    our_row, our_h = scale_row(our_ims, "OUR")
    ref_row, ref_h = scale_row(ref_ims, "REF") if ref_ims else ([], 0)

    cols = max(len(ref_row), len(our_row))
    pad = 20
    hdr_h = 44
    total_w = cols * frame_width + (cols + 1) * pad
    if ref_row:
        total_h = (hdr_h + pad) * 2 + ref_h + our_h + pad * 2
    else:
        total_h = hdr_h + our_h + pad * 2 + pad // 2

    canvas = Image.new("RGB", (total_w, total_h), (232, 232, 236))
    draw = ImageDraw.Draw(canvas)
    font = load_font(18)

    y = pad
    if ref_row:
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
    strict_width: bool = False,
) -> Tuple[int, int]:
    """Stitch images edge-to-edge vertically with zero gap (Amazon A+ and long-scroll seam check)."""
    if not inputs:
        raise ValueError("--vertical-stitch requires at least one image in --inputs.")
    loaded = [open_image_rgb(p, matte_rgb) for p in inputs]
    unique_widths = sorted({im.width for im in loaded})
    if len(unique_widths) > 1 and target_width is None:
        msg = (
            f"WARNING: Mixed module widths in --vertical-stitch: {unique_widths}px "
            f"(e.g., never mix 970px Standard A+ with 1464px Premium A+)."
        )
        print(msg, file=sys.stderr)
        if strict_width:
            raise ValueError(msg)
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
        up = min(cw / im.width, ch / im.height)
        if up > 1.5:
            print(
                f"WARNING: Low-resolution upscale for {lbl}: "
                f"input {im.width}x{im.height} upscaled {up:.2f}x on --ref-board.",
                file=sys.stderr,
            )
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
        est_w = cell_width if cell_width else 1600
        est_single_h = sum(int(round(im.height * (est_w / im.width))) for im in loaded)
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


def make_cache_key(value: str, fallback: str = "general") -> str:
    """Build a deterministic filesystem-safe key that preserves ASCII slugs and appends
    a short SHA-1 hash for non-ASCII / CJK inputs so distinct keys never collapse or leak."""
    cleaned = sanitize_single_line(value)
    if not cleaned:
        return fallback
    ascii_slug = re.sub(r"[^a-z0-9_-]+", "-", cleaned.lower()).strip("-_")[:48]
    has_non_ascii = any(ord(ch) > 127 for ch in cleaned)
    if has_non_ascii or not ascii_slug:
        digest = hashlib.sha1(cleaned.encode("utf-8")).hexdigest()[:8]
        return f"{ascii_slug}-{digest}" if ascii_slug else f"{fallback}-{digest}"
    return ascii_slug


def write_json_report(report_path: str, payload: dict[str, Any]) -> None:
    rep_dir = os.path.dirname(os.path.abspath(report_path))
    if rep_dir:
        os.makedirs(rep_dir, exist_ok=True)
    Path(report_path).write_text(
        json.dumps(payload, indent=2, ensure_ascii=False) + "\n",
        encoding="utf-8",
    )


def compose_responsive_sheet(
    html_path: str,
    out_png: str,
    title: Optional[str] = None,
    wait_ms: int = 3000,
    strict_html: bool = True,
    allow_desktop_scroll: bool = False,
    matte_rgb: Tuple[int, int, int] = (230, 230, 232),
) -> Tuple[Tuple[int, int], dict[str, Any]]:
    """Render --html across desktop (1440x900), tablet (900x900), and mobile (390x844 @2x)
    with strict horizontal-overflow checks and stitch them side-by-side at equal height."""
    specs = (
        ("desktop", "DESKTOP · 1440×900", 1440, 900, 1.0, allow_desktop_scroll),
        ("tablet", "TABLET · 900×900", 900, 900, 1.0, True),
        ("mobile", "MOBILE · 390×844 @2x", 390, 844, 2.0, True),
    )
    panel_h = 560
    pad = 24
    hdr_h = 40
    title_h = 56 if title else 0

    rendered_panels: list[Tuple[str, Image.Image]] = []
    vp_reports: dict[str, Any] = {}
    with tempfile.TemporaryDirectory(prefix="vbd_resp_") as td:
        for key, label, vw, vh, dpr, vscroll in specs:
            tmp_png = str(Path(td) / f"{key}.png")
            audit = render_html(
                html_path,
                tmp_png,
                width=vw,
                height=vh,
                dpr=dpr,
                wait_ms=wait_ms,
                strict_html=strict_html,
                allow_scroll=vscroll,
            )
            im = open_image_rgb(tmp_png, matte_rgb)
            vp_reports[key] = {**compute_image_telemetry(im), "html_audit": audit}
            pw = max(160, int(round(panel_h * (im.width / im.height))))
            resized = im.resize((pw, panel_h), RESAMPLE_LANCZOS)
            rendered_panels.append((label, resized))

    total_w = sum(im.width for _, im in rendered_panels) + pad * (len(rendered_panels) + 1)
    total_h = title_h + hdr_h + panel_h + pad * 2
    canvas = Image.new("RGB", (total_w, total_h), (232, 232, 236))
    draw = ImageDraw.Draw(canvas)

    if title:
        draw_centered_header(draw, 0, 0, total_w, title_h, title, load_font(22), (34, 34, 38), (240, 240, 244))

    lbl_font = load_font(16)
    x = pad
    y_top = title_h + pad
    for label, im in rendered_panels:
        draw_centered_header(draw, x, y_top, im.width, hdr_h, label, lbl_font, (214, 214, 218), (28, 28, 30))
        draw.rectangle([x - 1, y_top + hdr_h - 1, x + im.width, y_top + hdr_h + panel_h], outline=(184, 184, 190), width=1)
        canvas.paste(im, (x, y_top + hdr_h))
        x += im.width + pad

    out_dir = os.path.dirname(os.path.abspath(out_png))
    if out_dir:
        os.makedirs(out_dir, exist_ok=True)
    canvas.save(out_png, "PNG", optimize=True)
    return (total_w, total_h), {"out": os.path.abspath(out_png), "sheet_size": [total_w, total_h], "viewports": vp_reports}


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
    ap.add_argument("--init-run", metavar="RUN_DIR", help="Scaffold Stage 1 run directory + benchmark_run.json and print workspace taste_log.jsonl if present")
    ap.add_argument("--mode", choices=["explore", "mimic"], default="explore", help="Workflow mode for --init-run (default: explore)")
    ap.add_argument("--surface", default="desktop", help="Target surface/preset name for --init-run (default: desktop)")
    ap.add_argument("--section-archetype", default="", help="Exact section archetype for --init-run (e.g. transactional-hardware-buy-box-pdp)")
    ap.add_argument("--transfer-contract", choices=["brand-strict", "brand-stretch", "master-study"], default="brand-strict", help="Token transfer contract for --init-run")
    ap.add_argument("--workspace", default=".", help="Workspace root for .visual-benchmark/taste_log.jsonl and ref_cache")
    ap.add_argument("--cache-ref", metavar="PNG_PATH", help="Save a verified reference PNG into workspace .visual-benchmark/ref_cache/<section_archetype>/ for fast reuse")
    ap.add_argument("--ref-url", default="", help="Optional source URL metadata for --cache-ref")
    ap.add_argument("--render-only", action="store_true", help="Render --html with full preflight audit directly to --out (no --ref needed; ideal for Stage 5 multi-frame slides)")
    ap.add_argument("--responsive-sheet", action="store_true", help="Render --html at desktop (1440), tablet (900), and mobile (390) with strict horizontal-overflow checks into 1 stitched sheet")
    ap.add_argument("--ref-board", action="store_true", help="Compose a compact Stage 2.5 Reference Direction Board from 3-5 refs")
    ap.add_argument("--contact-sheet", action="store_true", help="Combine multiple boards into one overview PNG")
    ap.add_argument("--series-strip", action="store_true", help="Compare multi-frame REF strip vs OUR strip")
    ap.add_argument("--vertical-stitch", action="store_true", help="Stitch modules vertically with zero gap (Amazon A+ / scroll)")

    ap.add_argument("--inputs", nargs="+", help="Input PNG paths for --ref-board, --contact-sheet, or --vertical-stitch")
    ap.add_argument("--labels", nargs="+", help="Optional per-card header labels for --ref-board")
    ap.add_argument("--ref-inputs", nargs="+", help="Reference sequence frames for --series-strip")
    ap.add_argument("--our-inputs", nargs="+", help="Adaptation sequence frames for --series-strip")
    ap.add_argument("--cols", default="auto", help="Column count for --contact-sheet or --ref-board ('auto' or integer)")
    ap.add_argument("--title", help="Optional header title for --contact-sheet, --ref-board, or --responsive-sheet")
    ap.add_argument("--cell-width", type=int, help="Cell or frame width in px for contact-sheet/ref-board/series-strip/vertical-stitch")

    ap.add_argument("--ref", help="Path to reference benchmark image")
    ap.add_argument("--html", help="Path to local HTML adaptation to render via headless Chrome")
    ap.add_argument("--our-png", help="Pre-rendered image of our adaptation (alternative to --html)")
    ap.add_argument("--save-our-png", help="Save full-resolution rendered HTML PNG to this path")
    ap.add_argument("--ref-label", default="REF", help="Header label for left panel (or cached entry label for --cache-ref)")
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
    ap.add_argument("--wait-ms", type=int, default=3000, help="Headless Chrome virtual time budget in ms (200-55000, default: 3000)")
    ap.add_argument("--allow-html-issues", action="store_true", help="Warn instead of failing on broken <img>/missing fonts/overflow/404s")
    ap.add_argument("--allow-scroll", action="store_true", help="Allow vertical HTML scroll overflow (horizontal overflow still fails strictly)")
    ap.add_argument(
        "--fit",
        choices=["contain", "cover", "stretch"],
        default="contain",
        help="Image fitting mode inside each panel (default: contain)",
    )
    ap.add_argument("--strict-aspect", action="store_true", help="Exit non-zero on >3%% aspect mismatch, mixed stitch widths, or Amazon Main rule fail")
    ap.add_argument("--safe-zone", choices=["xhs", "xhs-inner", "youtube", "story", "reels", "print-bleed"], help="Draw platform UI occlusion or print bleed guide overlay")
    ap.add_argument("--diagnostic", help="Optional output PNG path for compact squint/grayscale/thumbnail diagnostic board")
    ap.add_argument("--json-report", help="Optional output JSON path for visual telemetry and HTML audit report")
    ap.add_argument("--max-panel-width", type=int, default=960, help="Max width per panel in px (default: 960)")
    ap.add_argument("--max-panel-height", type=int, default=960, help="Max height per panel in px (default: 960)")
    ap.add_argument("--matte", default="#e6e6e8", help="Hex matte fill used by --fit contain and RGBA alpha compositing")
    return ap


def parse_cols_spec(cols_spec: str) -> Optional[int]:
    if cols_spec == "auto":
        return None
    try:
        val = int(cols_spec)
    except ValueError as exc:
        raise ValueError(f"--cols must be 'auto' or a positive integer, got {cols_spec!r}") from exc
    if val < 1:
        raise ValueError(f"--cols must be >= 1 or 'auto', got {val}")
    return val


def validate_positive_args(args: argparse.Namespace) -> None:
    if args.max_panel_width <= 0 or args.max_panel_height <= 0:
        raise ValueError("--max-panel-width and --max-panel-height must be positive integers.")
    if args.dpr is not None and (not math.isfinite(args.dpr) or args.dpr <= 0):
        raise ValueError("--dpr must be a finite number > 0.")
    if args.wait_ms < 200 or args.wait_ms > 55000:
        raise ValueError("--wait-ms must be between 200 and 55000 ms.")
    if args.cell_width is not None and args.cell_width <= 0:
        raise ValueError("--cell-width must be a positive integer.")
    parse_cols_spec(str(args.cols))
    active_modes = [
        flag
        for flag, enabled in (
            ("--cache-ref", bool(args.cache_ref)),
            ("--init-run", bool(args.init_run)),
            ("--responsive-sheet", args.responsive_sheet),
            ("--render-only", args.render_only),
            ("--ref-board", args.ref_board),
            ("--contact-sheet", args.contact_sheet),
            ("--series-strip", args.series_strip),
            ("--vertical-stitch", args.vertical_stitch),
        )
        if enabled
    ]
    if len(active_modes) > 1:
        raise ValueError(f"Specify at most one mode flag at a time, got: {', '.join(active_modes)}")


def main(argv: Optional[Sequence[str]] = None) -> int:
    ap = build_parser()
    args = ap.parse_args(argv)

    if args.list_presets:
        for name, (w, h, dpr) in PRESETS.items():
            print(f"{name:16s} {w:4d}x{h:<4d} (default dpr={dpr:g})")
        return 0

    try:
        validate_positive_args(args)
        matte_rgb = parse_hex_color(args.matte)
        if args.cache_ref:
            return _run_cache_ref(args, matte_rgb)
        if args.init_run:
            return _run_init_run(args)
        if not args.out:
            ap.error("--out is required.")
        return _run_main(ap, args, matte_rgb)
    except (ValueError, FileNotFoundError, RuntimeError) as exc:
        print(f"Error: {exc}", file=sys.stderr)
        return 2


def _run_cache_ref(args: argparse.Namespace, matte_rgb: Tuple[int, int, int]) -> int:
    src_ref = Path(args.cache_ref).resolve()
    ref_im = open_image_rgb(str(src_ref), matte_rgb)
    arch_raw = args.section_archetype or args.surface
    arch_slug = make_cache_key(arch_raw, "general")
    raw_label = sanitize_single_line(args.ref_label if args.ref_label != "REF" else src_ref.stem)
    unique_id = hashlib.sha1(f"{raw_label}|{args.ref_url or src_ref.as_posix()}".encode("utf-8")).hexdigest()[:8]
    base_slug = re.sub(r"[^a-z0-9_-]+", "-", raw_label.lower()).strip("-_")[:40] or "ref"
    file_stem = f"{base_slug}-{unique_id}"

    vb_root = Path(args.workspace).resolve() / ".visual-benchmark"
    cache_dir = vb_root / "ref_cache" / arch_slug
    cache_dir.mkdir(parents=True, exist_ok=True)
    gi = vb_root / ".gitignore"
    if not gi.exists():
        gi.write_text("ref_cache/\n", encoding="utf-8")
    dst_png = cache_dir / f"{file_stem}.png"
    ref_im.save(dst_png, "PNG", optimize=True)

    idx_path = vb_root / "ref_index.jsonl"
    rel_cached = dst_png.relative_to(vb_root).as_posix()
    entry = {
        "section_archetype": arch_slug,
        "section_archetype_raw": sanitize_single_line(arch_raw),
        "label": raw_label,
        "url": args.ref_url,
        "path": rel_cached,
        "width": ref_im.width,
        "height": ref_im.height,
    }
    existing: list[str] = []
    if idx_path.is_file():
        for ln in idx_path.read_text(encoding="utf-8").splitlines():
            if not ln.strip():
                continue
            try:
                if json.loads(ln).get("path") == rel_cached:
                    continue
            except Exception:
                pass
            existing.append(ln.strip())
    existing.append(json.dumps(entry, ensure_ascii=False))
    idx_path.write_text("\n".join(existing) + "\n", encoding="utf-8")
    print(f"Cached ref: {dst_png} ({ref_im.width}x{ref_im.height}) -> {idx_path}")
    return 0


def _run_init_run(args: argparse.Namespace) -> int:
    run_root = Path(args.init_run).resolve()
    for sub in ("refs", "renders", "boards", "reports", "html"):
        (run_root / sub).mkdir(parents=True, exist_ok=True)
    ws_root = Path(args.workspace).resolve()
    vb_root = ws_root / ".visual-benchmark"
    taste_path = vb_root / "taste_log.jsonl"
    taste_lines: list[str] = []
    if taste_path.is_file():
        taste_lines = [ln.strip() for ln in taste_path.read_text(encoding="utf-8").splitlines() if ln.strip()]

    arch_filter = make_cache_key(args.section_archetype, "general") if args.section_archetype else None
    cached_refs: list[dict[str, Any]] = []
    idx_path = vb_root / "ref_index.jsonl"
    if idx_path.is_file():
        for ln in idx_path.read_text(encoding="utf-8").splitlines():
            if not ln.strip():
                continue
            try:
                obj = json.loads(ln)
            except Exception:
                continue
            if not isinstance(obj, dict):
                continue
            if arch_filter is not None and obj.get("section_archetype") != arch_filter:
                continue
            rel_p = str(obj.get("path", "")).strip()
            if not rel_p:
                continue
            abs_p = (vb_root / rel_p).resolve()
            if _is_within(abs_p, vb_root.resolve()) and abs_p.is_file():
                cached_refs.append({**obj, "abs_path": str(abs_p)})

    manifest = {
        "run_id": run_root.name,
        "mode": args.mode,
        "scope": "single-frame",
        "surface": args.surface,
        "section_archetype": args.section_archetype or "declare-in-stage-1",
        "transfer_contract": args.transfer_contract,
        "persuasion_core": {"audience_state": "", "belief_shift": "", "visual_proof": ""},
        "available_sku_angles": [],
        "taste_memory_loaded": bool(taste_lines),
        "cached_refs_available": len(cached_refs),
        "benchmarks": [],
        "selected_recipes": [],
        "candidates": [],
        "decision": {"winner": "", "locked_elements": [], "mutated_elements": []},
        "retro": {"critic_missed_issues": [], "human_revision_cause": ""},
    }
    manifest_path = run_root / "benchmark_run.json"
    if not manifest_path.exists():
        manifest_path.write_text(json.dumps(manifest, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
        print(f"Initialized run workspace: {manifest_path}")
    else:
        print(f"Reusing existing run manifest (preserved unchanged): {manifest_path}")
    if taste_lines:
        print(f"Loaded {len(taste_lines)} taste_log precedent(s) from {taste_path}:")
        for ln in taste_lines[-5:]:
            print(ln)
    else:
        print(f"No taste_log.jsonl found at {taste_path} (optional; create at Stage 5).")
    if cached_refs:
        print(f"Found {len(cached_refs)} cached same-section ref(s) in {idx_path}:")
        for cr in cached_refs[-5:]:
            print(
                f"  - [{cr.get('section_archetype', '?')}] {cr.get('label', 'ref')} "
                f"({cr.get('width', '?')}x{cr.get('height', '?')}): {cr['abs_path']}"
            )
    return 0


def _run_main(
    ap: argparse.ArgumentParser,
    args: argparse.Namespace,
    matte_rgb: Tuple[int, int, int],
) -> int:
    if args.responsive_sheet:
        if not args.html:
            ap.error("--html is required with --responsive-sheet.")
        size, telemetry = compose_responsive_sheet(
            html_path=args.html,
            out_png=args.out,
            title=args.title,
            wait_ms=args.wait_ms,
            strict_html=not args.allow_html_issues,
            allow_desktop_scroll=args.allow_scroll,
            matte_rgb=matte_rgb,
        )
        if args.json_report:
            write_json_report(args.json_report, telemetry)
        print(f"Saved responsive sheet {args.out} ({size[0]}x{size[1]})")
        return 0

    if args.render_only:
        if not args.html:
            ap.error("--html is required with --render-only.")
        target_size, dpr = resolve_canvas_config(args)
        assert target_size is not None
        out_dir = os.path.dirname(os.path.abspath(args.out))
        if out_dir:
            os.makedirs(out_dir, exist_ok=True)
        html_report = render_html(
            args.html,
            args.out,
            width=target_size[0],
            height=target_size[1],
            dpr=dpr,
            wait_ms=args.wait_ms,
            strict_html=not args.allow_html_issues,
            allow_scroll=args.allow_scroll,
        )
        rendered = open_image_rgb(args.out, matte_rgb)
        if args.safe_zone:
            apply_safe_zone_overlay(rendered, args.safe_zone).save(args.out, "PNG", optimize=True)
        telemetry: dict[str, Any] = {
            "out": os.path.abspath(args.out),
            "safe_zone": args.safe_zone,
            "our": compute_image_telemetry(rendered),
            "html_audit": html_report,
        }
        if args.preset == "amazon-main":
            telemetry["amazon_main_audit"] = audit_amazon_main(
                rendered, strict=args.strict_aspect, src_path=args.out
            )
        if args.json_report:
            write_json_report(args.json_report, telemetry)
        print(f"Rendered {args.out} ({rendered.width}x{rendered.height})")
        return 0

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
        if not args.our_inputs:
            ap.error("--our-inputs is required with --series-strip (--ref-inputs is optional).")
        size = compose_series_strip(
            our_inputs=args.our_inputs,
            out_png=args.out,
            ref_inputs=args.ref_inputs,
            ref_label=args.ref_label,
            our_label=args.our_label,
            matte_rgb=matte_rgb,
            frame_width=args.cell_width or 480,
            safe_zone=args.safe_zone,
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
            strict_width=args.strict_aspect,
        )
        print(f"Saved {args.out} ({size[0]}x{size[1]})")
        return 0

    if not args.ref:
        ap.error("--ref is required in pair comparison mode.")
    if bool(args.html) == bool(args.our_png):
        ap.error("Provide exactly one of --html or --our-png.")

    target_size, dpr = resolve_canvas_config(args)
    amazon_main_check = args.preset == "amazon-main"
    html_report: Optional[dict[str, Any]] = None

    if args.html:
        assert target_size is not None
        if args.save_our_png:
            saved_dir = os.path.dirname(os.path.abspath(args.save_our_png))
            if saved_dir:
                os.makedirs(saved_dir, exist_ok=True)
            our_source = args.save_our_png
            cleanup_tmp = False
        else:
            tf = tempfile.NamedTemporaryFile(suffix=".png", delete=False)
            our_source = tf.name
            tf.close()
            cleanup_tmp = True
    else:
        our_source = args.our_png
        cleanup_tmp = False

    try:
        if args.html:
            assert target_size is not None
            html_report = render_html(
                args.html,
                our_source,
                width=target_size[0],
                height=target_size[1],
                dpr=dpr,
                wait_ms=args.wait_ms,
                strict_html=not args.allow_html_issues,
                allow_scroll=args.allow_scroll,
            )
        size, telemetry, ref_im, our_im = compose_pair(
            ref_png=args.ref,
            our_png=our_source,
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
            amazon_main_check=amazon_main_check,
        )
    finally:
        if cleanup_tmp and os.path.exists(our_source):
            os.remove(our_source)

    if html_report is not None:
        telemetry["html_audit"] = html_report

    if args.diagnostic:
        diag_size = compose_diagnostic_strip(ref_im, our_im, args.diagnostic, telemetry)
        telemetry["diagnostic_out"] = os.path.abspath(args.diagnostic)
        telemetry["diagnostic_size"] = [diag_size[0], diag_size[1]]
        print(f"Saved diagnostic {args.diagnostic} ({diag_size[0]}x{diag_size[1]})")

    if args.json_report:
        write_json_report(args.json_report, telemetry)

    print(f"Saved {args.out} ({size[0]}x{size[1]})")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

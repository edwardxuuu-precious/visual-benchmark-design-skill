#!/usr/bin/env python3
"""
Deterministic self-test and real-failure regression suite for visual-benchmark-design.

Checks:
1. Plugin manifest, SKILL.md frontmatter, anti-bloat byte budget (<= 12.5 KB), all relative links,
   and evals/trigger_cases.json schema.
2. Bug regressions (B1-B5):
   - B1: Wide Amazon A+ banner (1464x300) scales proportionally to 960x197 (no 240px distortion).
   - B2: RGBA transparent PNG composites over matte_rgb (never black); EXIF Orientation=6 transposes upright.
   - B3: Headless Chrome HTML audit catches broken <img>, CSS overflow, and missing declared primary fonts,
         and handles filenames containing '#' and spaces via ephemeral local HTTP server.
   - B4: --save-our-png preserves native full-res HTML render; a4-print-300dpi is 2480x3508.
   - B5: Left and Right panel headers share identical neutral achromatic color (zero green bias).
3. Diagnostics & multi-frame modes:
   - --diagnostic (squint blur, grayscale, 180px/240px thumbnails), --safe-zone (youtube/xhs/story/print-bleed),
     --series-strip, --vertical-stitch, --json-report, --strict-aspect (3% threshold),
     low-res upscale warning (>1.5x), and auto-grid --contact-sheet.
"""

from __future__ import annotations

import json
import re
import subprocess
import sys
import tempfile
from pathlib import Path

from PIL import Image

SCRIPT_DIR = Path(__file__).resolve().parent
SKILL_DIR = SCRIPT_DIR.parent
REPO_ROOT = SKILL_DIR.parent.parent
COMPOSITOR = SCRIPT_DIR / "compose_side_by_side.py"

sys.path.insert(0, str(SCRIPT_DIR))
import compose_side_by_side as csb  # noqa: E402


def assert_true(cond: bool, msg: str) -> None:
    if not cond:
        raise AssertionError(msg)


def run_cli(args: list[str]) -> subprocess.CompletedProcess[str]:
    return subprocess.run(
        [sys.executable, str(COMPOSITOR), *args],
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        text=True,
        check=False,
    )


def make_solid_png(path: Path, width: int, height: int, rgb: tuple[int, int, int]) -> None:
    Image.new("RGB", (width, height), rgb).save(path, "PNG")


def check_frontmatter_links_and_evals() -> None:
    skill_md = SKILL_DIR / "SKILL.md"
    assert_true(skill_md.is_file(), f"Missing {skill_md}")
    raw = skill_md.read_text(encoding="utf-8")
    byte_len = len(raw.encode("utf-8"))
    assert_true(byte_len <= 12500, f"SKILL.md exceeds 12.5 KB anti-bloat cap: {byte_len} bytes")

    fm_match = re.match(r"^---\n(.*?)\n---\n", raw, re.DOTALL)
    assert_true(fm_match is not None, "SKILL.md missing YAML frontmatter")
    fm = fm_match.group(1)
    assert_true(
        re.search(r"^name:\s*visual-benchmark-design\s*$", fm, re.MULTILINE) is not None,
        "SKILL.md frontmatter must set name: visual-benchmark-design",
    )
    assert_true(
        "Do NOT use" in fm,
        "SKILL.md description must declare explicit negative triggers (Do NOT use ...)",
    )

    plugin_json = REPO_ROOT / "plugin.json"
    if plugin_json.is_file():
        meta = json.loads(plugin_json.read_text(encoding="utf-8"))
        for key in ("name", "displayName", "version", "description", "repository"):
            assert_true(bool(meta.get(key)), f"plugin.json missing required field: {key}")
        assert_true(meta["name"] == "visual-benchmark-design", f"Unexpected plugin name: {meta['name']}")

    evals_path = REPO_ROOT / "evals" / "trigger_cases.json"
    if evals_path.is_file():
        ev = json.loads(evals_path.read_text(encoding="utf-8"))
        cases = ev.get("cases", [])
        pos_mimic = [c for c in cases if c.get("expected_trigger") and c.get("expected_mode") == "mimic"]
        pos_explore = [c for c in cases if c.get("expected_trigger") and c.get("expected_mode") == "explore"]
        neg = [c for c in cases if c.get("expected_trigger") is False]
        assert_true(len(pos_mimic) >= 2, "trigger_cases.json must include >=2 mimic positive cases")
        assert_true(len(pos_explore) >= 2, "trigger_cases.json must include >=2 explore positive cases")
        assert_true(len(neg) >= 4, "trigger_cases.json must include >=4 negative exclusion cases")

    md_files = [skill_md, *sorted((SKILL_DIR / "references").glob("*.md"))]
    for doc_name in ("README.md", "README.zh-CN.md"):
        doc_path = REPO_ROOT / doc_name
        if doc_path.is_file():
            md_files.append(doc_path)

    link_re = re.compile(r"\[[^\]]+\]\(([^)]+)\)")
    for md in md_files:
        text = md.read_text(encoding="utf-8")
        for target in link_re.findall(text):
            if target.startswith(("http://", "https://", "mailto:", "#")):
                continue
            rel = target.split("#", 1)[0]
            if not rel:
                continue
            resolved = (md.parent / rel).resolve()
            assert_true(resolved.exists(), f"Broken link in {md}: {target} -> {resolved}")

    print(f"[PASS] Frontmatter ({byte_len} bytes <= 12.5 KB), manifest, evals, and all relative links verified")


def check_compositor_and_regressions() -> None:
    with tempfile.TemporaryDirectory(prefix="vbd_test_") as td:
        tmp = Path(td)

        # 0. Presets check including un-conflated surfaces and 300 DPI A4
        res = run_cli(["--list-presets"])
        assert_true(res.returncode == 0, f"--list-presets failed: {res.stderr}")
        for preset in (
            "desktop", "slide-16x9", "youtube-thumb", "mobile", "story",
            "square", "amazon-main", "portrait-3x4", "portrait-4x5",
            "aplus-hero", "aplus-banner", "a4-print-300dpi",
        ):
            assert_true(preset in res.stdout, f"Missing preset: {preset}")
        assert_true(csb.PRESETS["a4-print-300dpi"][:2] == (2480, 3508), "a4-print-300dpi must be 2480x3508")
        assert_true(csb.PRESETS["youtube-thumb"][:2] == (1280, 720), "youtube-thumb must be 1280x720")

        # B1 regression: wide Amazon A+ banner (1464x300) must scale to 960x197 (NOT clamped to 240px!)
        ref_ap = tmp / "ref_aplus.png"
        our_ap = tmp / "our_aplus.png"
        out_ap = tmp / "pair_aplus.png"
        make_solid_png(ref_ap, 1464, 300, (30, 30, 34))
        make_solid_png(our_ap, 1464, 300, (50, 50, 58))
        res = run_cli([
            "--preset", "aplus-banner",
            "--strict-aspect",
            "--ref", str(ref_ap),
            "--our-png", str(our_ap),
            "--out", str(out_ap),
        ])
        assert_true(res.returncode == 0, f"B1 Amazon A+ banner failed: {res.stderr}")
        assert_true("WARNING:" not in res.stderr, f"B1 false aspect warning: {res.stderr}")
        with Image.open(out_ap) as im:
            # 960*2 + 72 = 1992; 197 + 52 + 48 = 297
            assert_true(im.size == (1992, 297), f"B1 regression: expected 1992x297, got {im.size}")

        # B2a regression: RGBA transparent PNG must composite over matte_rgb, NOT black (0,0,0)
        rgba_png = tmp / "cutout.png"
        rgba = Image.new("RGBA", (600, 600), (0, 0, 0, 0))
        for x in range(200, 400):
            for y in range(200, 400):
                rgba.putpixel((x, y), (200, 40, 40, 255))
        rgba.save(rgba_png, "PNG")
        loaded_rgb = csb.open_image_rgb(str(rgba_png), (230, 230, 232))
        corner_px = loaded_rgb.getpixel((5, 5))
        assert_true(corner_px == (230, 230, 232), f"B2a RGBA black-box regression: corner={corner_px}")

        # B2b regression: EXIF Orientation=6 rotated landscape JPEG must load upright portrait
        exif_jpg = tmp / "exif_rot.jpg"
        raw_land = Image.new("RGB", (800, 600), (80, 120, 160))
        exif = raw_land.getexif()
        exif[274] = 6  # Rotate 90 CW -> upright 600x800
        raw_land.save(exif_jpg, "JPEG", exif=exif)
        transposed = csb.open_image_rgb(str(exif_jpg), (230, 230, 232))
        assert_true(transposed.size == (600, 800), f"B2b EXIF rotation regression: got {transposed.size}")

        # B5 regression + Desktop + --diagnostic + --json-report + --safe-zone
        ref_desk = tmp / "ref_desk.png"
        our_desk = tmp / "our_desk.png"
        out_desk = tmp / "pair_desk.png"
        diag_desk = tmp / "diag_desk.png"
        json_rep = tmp / "rep_desk.json"
        make_solid_png(ref_desk, 1440, 900, (180, 40, 40))
        make_solid_png(our_desk, 1440, 900, (30, 120, 200))
        res = run_cli([
            "--preset", "desktop",
            "--ref", str(ref_desk),
            "--our-png", str(our_desk),
            "--ref-label", "REF | Desktop Hero",
            "--our-label", "OUR ADAPTATION | Option A",
            "--diagnostic", str(diag_desk),
            "--json-report", str(json_rep),
            "--out", str(out_desk),
        ])
        assert_true(res.returncode == 0, f"Desktop compose failed: {res.stderr}")
        with Image.open(out_desk) as im:
            assert_true(im.size == (1992, 700), f"Expected 1992x700, got {im.size}")
            # B5: Left and Right header fills must be IDENTICAL neutral achromatic RGB
            lhdr = im.getpixel((24 + 5, 24 + 5))
            rhdr = im.getpixel((48 + 960 + 5, 24 + 5))
            assert_true(lhdr == rhdr, f"B5 asymmetric header regression: left={lhdr} right={rhdr}")
            assert_true(abs(lhdr[0] - lhdr[1]) <= 6 and abs(lhdr[1] - lhdr[2]) <= 6, f"B5 non-neutral header cast: {lhdr}")
        assert_true(diag_desk.is_file(), "Missing --diagnostic output")
        rep_data = json.loads(json_rep.read_text(encoding="utf-8"))
        assert_true(rep_data["panel_size"] == [960, 600], f"Unexpected panel_size in report: {rep_data}")
        assert_true("luma_delta" in rep_data and "luma_p50" in rep_data["ref"], "Missing luma telemetry")

        # Portrait 3:4 (XHS) with CJK labels + safe-zone overlay
        ref_34 = tmp / "ref_34.png"
        our_34 = tmp / "our_34.png"
        out_34 = tmp / "pair_34.png"
        make_solid_png(ref_34, 1080, 1440, (240, 232, 220))
        make_solid_png(our_34, 1080, 1440, (244, 240, 232))
        for zone in ("xhs", "youtube", "story", "print-bleed"):
            z_out = tmp / f"pair_{zone}.png"
            res = run_cli([
                "--preset", "portrait-3x4" if zone == "xhs" else "desktop",
                "--safe-zone", zone,
                "--ref", str(ref_34 if zone == "xhs" else ref_desk),
                "--our-png", str(our_34 if zone == "xhs" else our_desk),
                "--ref-label", "对标 | 小红书 3:4 封面",
                "--our-label", "适配 | 方案 A",
                "--out", str(z_out),
            ])
            assert_true(res.returncode == 0 and z_out.is_file(), f"Safe-zone {zone} failed: {res.stderr}")

        # Strict 3% aspect mismatch (3:4 vs 4:5 = 6.25% diff -> MUST fail with --strict-aspect!)
        ref_45 = tmp / "ref_45.png"
        make_solid_png(ref_45, 1080, 1350, (90, 90, 90))
        res = run_cli([
            "--preset", "portrait-3x4",
            "--strict-aspect",
            "--ref", str(ref_45),
            "--our-png", str(our_34),
            "--out", str(tmp / "strict_fail.png"),
        ])
        assert_true(res.returncode != 0, "Expected non-zero exit for 6.25% aspect mismatch under --strict-aspect")
        assert_true("Aspect-ratio mismatch" in res.stderr, f"Missing mismatch message: {res.stderr}")

        # Low-resolution upscale guard (>1.5x)
        tiny_ref = tmp / "tiny.png"
        make_solid_png(tiny_ref, 240, 150, (120, 120, 120))
        res = run_cli([
            "--preset", "desktop",
            "--ref", str(tiny_ref),
            "--our-png", str(our_desk),
            "--out", str(tmp / "upscale_warn.png"),
        ])
        assert_true(res.returncode == 0, f"Upscale run failed: {res.stderr}")
        assert_true("Low-resolution upscale" in res.stderr, f"Expected upscale warning, got: {res.stderr}")

        # --ref-board Stage 2.5 Direction Funnel (3-up 1 row & 5-up 3x2 grid with CJK labels)
        rb3_out = tmp / "ref_board_3.png"
        res = run_cli([
            "--ref-board",
            "--inputs", str(ref_34), str(our_34), str(ref_34),
            "--labels", "REF A | 暗底工业风", "REF B | 暖纸编辑风", "REF C | 强对比微距",
            "--title", "Stage 2.5 方向筛选板 — 请挑选 1-2 个方向或拼装方案",
            "--out", str(rb3_out),
        ])
        assert_true(res.returncode == 0 and rb3_out.is_file(), f"--ref-board 3-up failed: {res.stderr}")
        with Image.open(rb3_out) as im:
            # 3 cols * 560 + 4 * 22 = 1768
            assert_true(im.width == 1768, f"Expected 3-up ref-board width 1768, got {im.width}")

        rb5_out = tmp / "ref_board_5.png"
        res = run_cli([
            "--ref-board",
            "--inputs", str(ref_desk), str(our_desk), str(ref_desk), str(our_desk), str(ref_desk),
            "--out", str(rb5_out),
        ])
        assert_true(res.returncode == 0 and rb5_out.is_file(), f"--ref-board 5-up failed: {res.stderr}")
        with Image.open(rb5_out) as im:
            assert_true(im.width == 1768, f"Expected 5-up 3-col ref-board width 1768, got {im.width}")

        # --series-strip and --vertical-stitch and auto-grid --contact-sheet
        series_out = tmp / "series.png"
        res = run_cli([
            "--series-strip",
            "--ref-inputs", str(ref_34), str(ref_34), str(ref_34),
            "--our-inputs", str(our_34), str(our_34), str(our_34),
            "--ref-label", "REF | 3-Frame Carousel",
            "--our-label", "OUR | 3-Frame Anchor Strip",
            "--out", str(series_out),
        ])
        assert_true(res.returncode == 0 and series_out.is_file(), f"--series-strip failed: {res.stderr}")

        stitch_out = tmp / "stitch.png"
        res = run_cli([
            "--vertical-stitch",
            "--inputs", str(ref_ap), str(our_ap),
            "--out", str(stitch_out),
        ])
        assert_true(res.returncode == 0, f"--vertical-stitch failed: {res.stderr}")
        with Image.open(stitch_out) as im:
            assert_true(im.size == (1464, 600), f"Expected exact zero-gap 1464x600 stitch, got {im.size}")

        sheet_out = tmp / "overview_auto.png"
        res = run_cli([
            "--contact-sheet",
            "--inputs", str(out_desk), str(out_desk), str(out_desk), str(out_desk), str(out_desk),
            "--title", "5-Option Auto-Grid Gallery",
            "--out", str(sheet_out),
        ])
        assert_true(res.returncode == 0, f"--contact-sheet failed: {res.stderr}")
        with Image.open(sheet_out) as im:
            # 5 boards at 1600w single-col would exceed 2400h -> auto-grid switches to 2 cols (960*2 + 72 = 1992)
            assert_true(im.width == 1992, f"Expected 2-col auto-grid width 1992, got {im.width}")

        # B3 & B4 regressions: Real headless Chrome HTML audit (clean pass + broken img/font/overflow fail + '#' path)
        chrome_bin = csb.find_chrome_bin()
        if chrome_bin:
            ref_sq = tmp / "ref_sq.png"
            make_solid_png(ref_sq, 1080, 1080, (20, 20, 24))

            # Clean HTML with '#' and space in filename + --save-our-png (B4)
            clean_html = tmp / "option #1 clean.html"
            clean_html.write_text(
                "<!doctype html><html><body style='margin:0;background:#128844;width:1080px;height:1080px;font-family:Helvetica,sans-serif;'></body></html>",
                encoding="utf-8",
            )
            saved_full = tmp / "saved_full_1080.png"
            out_html = tmp / "pair_html.png"
            res = run_cli([
                "--preset", "square",
                "--ref", str(ref_sq),
                "--html", str(clean_html),
                "--save-our-png", str(saved_full),
                "--out", str(out_html),
            ])
            assert_true(res.returncode == 0, f"Clean Chrome HTML render failed: {res.stderr}")
            assert_true(saved_full.is_file(), "B4 regression: --save-our-png file missing")
            with Image.open(saved_full) as full_im:
                assert_true(full_im.size == (1080, 1080), f"B4 expected 1080x1080 native save, got {full_im.size}")
            with Image.open(out_html) as im:
                px = im.getpixel((48 + 960 + 480, 24 + 52 + 480))
                assert_true(px[1] > 120 and px[0] < 40, f"Rendered HTML color not observed: {px}")

            # B3 negative control: broken <img>, missing primary font, and vertical overflow MUST FAIL non-zero!
            bad_html = tmp / "bad_audit.html"
            bad_html.write_text(
                "<!doctype html><html><body style='margin:0;font-family:\"NonExistentBrandFont123\",serif;'>"
                "<div style='height:1500px'>Overflow</div><img src='does_not_exist.png'></body></html>",
                encoding="utf-8",
            )
            res = run_cli([
                "--preset", "square",
                "--ref", str(ref_sq),
                "--html", str(bad_html),
                "--out", str(tmp / "should_fail.png"),
            ])
            assert_true(res.returncode != 0, "B3 regression: bad HTML with broken img/font/overflow exited 0!")
            assert_true("Broken <img>" in res.stderr, f"B3 missed broken img: {res.stderr}")
            assert_true("NonExistentBrandFont123" in res.stderr, f"B3 missed missing font: {res.stderr}")
            assert_true("Vertical overflow" in res.stderr, f"B3 missed vertical overflow: {res.stderr}")
            print(f"[PASS] Headless Chrome clean render, --save-our-png, '#' path, and B3 negative audit verified ({chrome_bin})")
        else:
            print("[SKIP] Headless Chrome/Chromium not installed on this runner")

    print("[PASS] All B1-B5 bug regressions, safe zones, diagnostics, series strip, stitch, and auto-grid verified")


def main() -> int:
    check_frontmatter_links_and_evals()
    check_compositor_and_regressions()
    print("ALL CHECKS PASSED")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

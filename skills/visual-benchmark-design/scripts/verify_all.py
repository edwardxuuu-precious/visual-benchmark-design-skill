#!/usr/bin/env python3
"""
Deterministic self-test suite for visual-benchmark-design.

Checks:
1. Plugin manifest, SKILL.md frontmatter, size budget (<24 KB), and relative link integrity.
2. Side-by-side compositor across desktop, portrait 3:4 (with CJK labels), square, mobile,
   widescreen auto-aspect, aspect-ratio mismatch warnings, missing-input refusal, and contact sheets.
3. Real headless Chrome HTML rendering when Chrome or Chromium is installed on the host.
"""

from __future__ import annotations

import json
import os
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


def check_frontmatter_and_links() -> None:
    skill_md = SKILL_DIR / "SKILL.md"
    assert_true(skill_md.is_file(), f"Missing {skill_md}")
    raw = skill_md.read_text(encoding="utf-8")
    byte_len = len(raw.encode("utf-8"))
    assert_true(byte_len < 24000, f"SKILL.md exceeds 24 KB native loader limit: {byte_len} bytes")

    fm_match = re.match(r"^---\n(.*?)\n---\n", raw, re.DOTALL)
    assert_true(fm_match is not None, "SKILL.md missing YAML frontmatter")
    fm = fm_match.group(1)
    assert_true(re.search(r"^name:\s*visual-benchmark-design\s*$", fm, re.MULTILINE) is not None,
                "SKILL.md frontmatter must set name: visual-benchmark-design")
    assert_true(re.search(r"^description:\s*", fm, re.MULTILINE) is not None,
                "SKILL.md frontmatter missing description")

    # Verify plugin.json when running inside the full plugin repository
    plugin_json = REPO_ROOT / "plugin.json"
    if plugin_json.is_file():
        meta = json.loads(plugin_json.read_text(encoding="utf-8"))
        for key in ("name", "displayName", "version", "description", "repository"):
            assert_true(bool(meta.get(key)), f"plugin.json missing required field: {key}")
        assert_true(meta["name"] == "visual-benchmark-design", f"Unexpected plugin name: {meta['name']}")

    # Verify all local markdown links in skill and top-level docs resolve to existing files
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

    print("[PASS] Frontmatter, manifest, byte budget, and relative links verified")


def check_compositor_modes() -> None:
    with tempfile.TemporaryDirectory(prefix="vbd_test_") as td:
        tmp = Path(td)

        # 1. --list-presets
        res = run_cli(["--list-presets"])
        assert_true(res.returncode == 0, f"--list-presets failed: {res.stderr}")
        for preset in ("desktop", "widescreen", "mobile", "story", "square", "portrait-3x4", "portrait-4x5"):
            assert_true(preset in res.stdout, f"Preset missing from --list-presets: {preset}")

        # 2. Desktop 1440x900 backward-compatible panel size (960x600 each -> 1992x700)
        ref_desk = tmp / "ref_desk.png"
        our_desk = tmp / "our_desk.png"
        out_desk = tmp / "pair_desk.png"
        make_solid_png(ref_desk, 1440, 900, (180, 40, 40))
        make_solid_png(our_desk, 1440, 900, (30, 120, 200))
        res = run_cli([
            "--preset", "desktop",
            "--ref", str(ref_desk),
            "--our-png", str(our_desk),
            "--ref-label", "REF | Desktop Hero",
            "--our-label", "OUR ADAPTATION | Option A",
            "--out", str(out_desk),
        ])
        assert_true(res.returncode == 0, f"Desktop compose failed: {res.stderr}")
        assert_true("WARNING:" not in res.stderr, f"Unexpected mismatch warning: {res.stderr}")
        with Image.open(out_desk) as im:
            assert_true(im.size == (1992, 700), f"Expected 1992x700, got {im.size}")
            # Left panel pixel should be red-ish, right panel pixel should be blue-ish
            left_px = im.getpixel((24 + 480, 24 + 52 + 300))
            right_px = im.getpixel((48 + 960 + 480, 24 + 52 + 300))
            assert_true(left_px[0] > 160 and left_px[2] < 60, f"Left panel pixel unexpected: {left_px}")
            assert_true(right_px[2] > 180 and right_px[0] < 60, f"Right panel pixel unexpected: {right_px}")

        # 3. Portrait 3:4 (Xiaohongshu) with CJK labels -> 720x960 per panel -> 1512x1060
        ref_34 = tmp / "ref_34.png"
        our_34 = tmp / "our_34.png"
        out_34 = tmp / "pair_34.png"
        make_solid_png(ref_34, 1080, 1440, (240, 220, 180))
        make_solid_png(our_34, 1080, 1440, (40, 90, 70))
        res = run_cli([
            "--preset", "portrait-3x4",
            "--ref", str(ref_34),
            "--our-png", str(our_34),
            "--ref-label", "对标 | 小红书高点击封面",
            "--our-label", "适配方案 | 方案 B（极简编辑风）",
            "--out", str(out_34),
        ])
        assert_true(res.returncode == 0, f"Portrait 3:4 compose failed: {res.stderr}")
        with Image.open(out_34) as im:
            assert_true(im.size == (1512, 1060), f"Expected 1512x1060, got {im.size}")

        # 4. Square 1:1 -> 960x960 per panel -> 1992x1060
        ref_sq = tmp / "ref_sq.png"
        our_sq = tmp / "our_sq.png"
        out_sq = tmp / "pair_sq.png"
        make_solid_png(ref_sq, 1080, 1080, (20, 20, 20))
        make_solid_png(our_sq, 1080, 1080, (245, 245, 245))
        res = run_cli([
            "--preset", "square",
            "--ref", str(ref_sq),
            "--our-png", str(our_sq),
            "--out", str(out_sq),
        ])
        assert_true(res.returncode == 0, f"Square compose failed: {res.stderr}")
        with Image.open(out_sq) as im:
            assert_true(im.size == (1992, 1060), f"Expected 1992x1060, got {im.size}")

        # 5. Auto aspect ratio from 16:9 PNGs -> 960x540 per panel -> 1992x640
        ref_169 = tmp / "ref_169.png"
        our_169 = tmp / "our_169.png"
        out_169 = tmp / "pair_169.png"
        make_solid_png(ref_169, 1920, 1080, (50, 50, 80))
        make_solid_png(our_169, 1920, 1080, (80, 50, 50))
        res = run_cli([
            "--ref", str(ref_169),
            "--our-png", str(our_169),
            "--out", str(out_169),
        ])
        assert_true(res.returncode == 0, f"Auto 16:9 compose failed: {res.stderr}")
        with Image.open(out_169) as im:
            assert_true(im.size == (1992, 640), f"Expected 1992x640, got {im.size}")

        # 6. Negative control: mismatched aspect ratio must warn on stderr (never silently stretch)
        out_mismatch = tmp / "pair_mismatch.png"
        res = run_cli([
            "--preset", "portrait-3x4",
            "--ref", str(ref_169),  # 16:9 ref vs 3:4 target
            "--our-png", str(our_34),
            "--out", str(out_mismatch),
        ])
        assert_true(res.returncode == 0, f"Mismatch run errored unexpectedly: {res.stderr}")
        assert_true("WARNING: Aspect-ratio mismatch for REF" in res.stderr,
                    f"Expected aspect mismatch warning, got stderr={res.stderr!r}")

        # 7. Negative control: missing required inputs must exit non-zero
        res = run_cli(["--ref", str(ref_desk), "--out", str(tmp / "bad.png")])
        assert_true(res.returncode != 0, "Expected non-zero exit when neither --html nor --our-png provided")

        res = run_cli([
            "--ref", str(tmp / "does_not_exist.png"),
            "--our-png", str(our_desk),
            "--out", str(tmp / "bad2.png"),
        ])
        assert_true(res.returncode != 0, "Expected non-zero exit for missing --ref file")

        # 8. Contact sheet combining 3 boards
        sheet_out = tmp / "overview.png"
        res = run_cli([
            "--contact-sheet",
            "--inputs", str(out_desk), str(out_34), str(out_sq),
            "--title", "All 3 Visual Benchmark Options",
            "--cols", "1",
            "--out", str(sheet_out),
        ])
        assert_true(res.returncode == 0, f"Contact sheet failed: {res.stderr}")
        with Image.open(sheet_out) as im:
            assert_true(im.width == 1648, f"Expected contact sheet width 1648, got {im.width}")
            assert_true(im.height > 1500, f"Expected tall stacked contact sheet, got {im.height}")

        # 9. Real headless Chrome HTML render test (when available)
        chrome_bin = csb.find_chrome_bin()
        if chrome_bin:
            html_file = tmp / "option_square.html"
            html_file.write_text(
                "<!doctype html><html><body style='margin:0;background:#128844;width:1080px;height:1080px;'></body></html>",
                encoding="utf-8",
            )
            out_html = tmp / "pair_html.png"
            res = run_cli([
                "--preset", "square",
                "--ref", str(ref_sq),
                "--html", str(html_file),
                "--ref-label", "REF | Square",
                "--our-label", "OUR | Rendered HTML",
                "--out", str(out_html),
            ])
            assert_true(res.returncode == 0, f"Headless Chrome HTML render failed: {res.stderr}")
            with Image.open(out_html) as im:
                assert_true(im.size == (1992, 1060), f"Expected 1992x1060, got {im.size}")
                px = im.getpixel((48 + 960 + 480, 24 + 52 + 480))
                assert_true(px[1] > 120 and px[0] < 40, f"Rendered HTML color not observed: {px}")
            print(f"[PASS] Headless browser HTML render verified ({chrome_bin})")
        else:
            print("[SKIP] Headless Chrome/Chromium not installed on this runner")

    print("[PASS] Compositor presets, CJK labels, mismatch guard, negative controls, and contact sheet verified")


def main() -> int:
    check_frontmatter_and_links()
    check_compositor_modes()
    print("ALL CHECKS PASSED")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

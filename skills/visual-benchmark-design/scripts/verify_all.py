#!/usr/bin/env python3
"""
Deterministic self-test and real-failure regression suite for visual-benchmark-design.

Checks:
1. Plugin manifest, SKILL.md frontmatter, progressive-disclosure byte caps (SKILL.md <= 6.5 KB + per-module caps),
   all relative links, --init-run manifest/taste-log scaffold, and evals/trigger_cases.json schema.
2. Bug regressions (B1-B5):
   - B1: Wide Amazon A+ banner (1464x300) scales proportionally to 960x197 (no 240px distortion).
   - B2: RGBA transparent PNG composites over matte_rgb (never black); EXIF Orientation=6 transposes upright.
   - B3: Headless Chrome HTML audit catches broken <img>, CSS overflow, and missing declared primary fonts,
         and handles filenames containing '#' and spaces via ephemeral local HTTP server.
   - B4: --save-our-png preserves native full-res HTML render; a4-print-300dpi is 2480x3508.
   - B5: Left and Right panel headers share identical neutral achromatic color (zero green bias).
3. Diagnostics & multi-frame modes:
   - --diagnostic (squint blur, grayscale, 180px dark/light thumbnails), --safe-zone (youtube/xhs/xhs-inner/story/reels/print-bleed),
     --render-only, --series-strip, --vertical-stitch, --json-report, --strict-aspect (3% threshold),
     amazon-main #FFFFFF/fill/alpha audit, low-res upscale warning (>1.5x), and auto-grid --contact-sheet.
"""

from __future__ import annotations

import json
import re
import subprocess
import sys
import tempfile
from pathlib import Path, PurePosixPath, PureWindowsPath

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
    assert_true(byte_len <= 6656, f"SKILL.md exceeds 6.5 KB progressive-disclosure cap: {byte_len} bytes")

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
    assert_true(
        "section_archetype" in raw,
        "SKILL.md must enforce explicit section_archetype functional parity",
    )
    assert_true(
        "Never preload all reference files" in raw,
        "SKILL.md must declare strict progressive-loading rule",
    )

    # Verify progressive-disclosure module inventory and per-file anti-bloat byte caps
    refs_dir = SKILL_DIR / "references"
    expected_caps = {
        "domains/web-and-app.md": 5500,
        "domains/social-and-video.md": 5500,
        "domains/ecommerce-and-photo.md": 5500,
        "domains/decks-and-print.md": 5500,
        "critic-checklist.md": 5500,
        "craft-and-firewall.md": 8500,
        "asset-compositing.md": 8500,
        "steering-and-revision.md": 8000,
    }
    for rel_mod, cap in expected_caps.items():
        mod_path = refs_dir / rel_mod
        assert_true(mod_path.is_file(), f"Missing progressive-disclosure module: {rel_mod}")
        mod_len = len(mod_path.read_bytes())
        assert_true(mod_len <= cap, f"Module {rel_mod} exceeds cap ({mod_len} > {cap} bytes)")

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

    md_files = [skill_md, *sorted(refs_dir.rglob("*.md"))]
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

    # Validate embedded JSON blocks in steering-and-revision.md parse cleanly (benchmark_run.json & taste_log.jsonl)
    sr_md = refs_dir / "steering-and-revision.md"
    if sr_md.is_file():
        json_blocks = re.findall(r"```json\n(.*?)\n```", sr_md.read_text(encoding="utf-8"), re.DOTALL)
        assert_true(len(json_blocks) >= 2, "Expected >=2 JSON schema examples in steering-and-revision.md")
        for idx, blk in enumerate(json_blocks):
            json.loads(blk)

    print(f"[PASS] Progressive disclosure (SKILL.md {byte_len} bytes <= 6.5 KB + 8 capped modules), manifest, evals, JSON examples, and all relative links verified")


def check_compositor_and_regressions() -> None:
    with tempfile.TemporaryDirectory(prefix="vbd_test_") as td:
        tmp = Path(td)

        # 0. Presets check including un-conflated surfaces, 300 DPI A4, and v3.0 --init-run
        res = run_cli(["--list-presets"])
        assert_true(res.returncode == 0, f"--list-presets failed: {res.stderr}")
        for preset in (
            "desktop", "tablet", "slide-16x9", "youtube-thumb", "og-card", "email-header",
            "mobile", "story", "square", "amazon-main", "portrait-3x4", "portrait-4x5",
            "aplus-hero", "aplus-banner", "a4-print-300dpi",
        ):
            assert_true(preset in res.stdout, f"Missing preset: {preset}")
        assert_true(csb.PRESETS["a4-print-300dpi"][:2] == (2480, 3508), "a4-print-300dpi must be 2480x3508")
        assert_true(csb.PRESETS["youtube-thumb"][:2] == (1280, 720), "youtube-thumb must be 1280x720")

        # v3.0 & v3.1 --cache-ref + --init-run test (CJK parity, collision safety, --matte honor, .gitignore, taste_log)
        ws_dir = tmp / "fake_ws"
        (ws_dir / ".visual-benchmark").mkdir(parents=True)
        (ws_dir / ".visual-benchmark" / "taste_log.jsonl").write_text(
            '{"date":"2026-12-03","surface":"desktop","proven_archetype":"3-angle-bento"}\n',
            encoding="utf-8",
        )
        # Cache 1 desktop-hero ref + 2 distinct CJK "小红书封面" refs (with RGBA transparency + --matte #ffffff)
        ref_dh = tmp / "dh.png"
        make_solid_png(ref_dh, 600, 400, (30, 40, 50))
        ref_xhs_a = tmp / "xhs_a.png"
        Image.new("RGBA", (400, 533), (0, 0, 0, 0)).save(ref_xhs_a)
        ref_xhs_b = tmp / "xhs_b.png"
        make_solid_png(ref_xhs_b, 400, 533, (240, 235, 228))
        for c_args in (
            ["--cache-ref", str(ref_dh), "--section-archetype", "desktop-hero", "--ref-label", "Linear Hero", "--workspace", str(ws_dir)],
            ["--cache-ref", str(ref_xhs_a), "--section-archetype", "小红书封面", "--ref-label", "对标封面A", "--matte", "#ffffff", "--workspace", str(ws_dir)],
            ["--cache-ref", str(ref_xhs_b), "--section-archetype", "小红书封面", "--ref-label", "另一张封面A", "--workspace", str(ws_dir)],
        ):
            r_c = run_cli(c_args)
            assert_true(r_c.returncode == 0, f"--cache-ref failed: {r_c.stderr}")
        assert_true("ref_cache/" in (ws_dir / ".visual-benchmark" / ".gitignore").read_text(encoding="utf-8"),
                    "--cache-ref must create .visual-benchmark/.gitignore ignoring ref_cache/")
        idx_lines = [json.loads(l) for l in (ws_dir / ".visual-benchmark" / "ref_index.jsonl").read_text(encoding="utf-8").splitlines() if l.strip()]
        assert_true(len(idx_lines) == 3, f"Expected 3 non-colliding cached ref entries, got {len(idx_lines)}: {idx_lines}")
        xhs_a_entry = [e for e in idx_lines if e["label"] == "对标封面A"][0]
        with Image.open(ws_dir / ".visual-benchmark" / xhs_a_entry["path"]) as xim:
            assert_true(xim.getpixel((5, 5)) == (255, 255, 255), f"--cache-ref ignored --matte #ffffff: {xim.getpixel((5, 5))}")

        init_dir = tmp / "run_init_test"
        res_init = run_cli([
            "--init-run", str(init_dir),
            "--mode", "explore",
            "--surface", "portrait-3x4",
            "--section-archetype", "小红书封面",
            "--workspace", str(ws_dir),
        ])
        assert_true(res_init.returncode == 0, f"--init-run failed: {res_init.stderr}")
        assert_true("3-angle-bento" in res_init.stdout, f"--init-run missed taste_log precedent: {res_init.stdout}")
        assert_true("Found 2 cached same-section ref(s)" in res_init.stdout, f"CJK archetype cache filter broken: {res_init.stdout}")
        assert_true("Linear Hero" not in res_init.stdout, f"Unrelated desktop-hero leaked into CJK archetype filter: {res_init.stdout}")
        m_json = json.loads((init_dir / "benchmark_run.json").read_text(encoding="utf-8"))
        assert_true(m_json["section_archetype"] == "小红书封面", f"Bad manifest: {m_json}")
        assert_true(m_json["taste_memory_loaded"] is True and m_json["cached_refs_available"] == 2, f"Bad manifest flags: {m_json}")
        assert_true((init_dir / "boards").is_dir() and (init_dir / "renders").is_dir(), "Missing scaffolded run subdirs")

        # v3.1 security unit checks on compute_allowed_root (POSIX /tmp, /Users, /home & Windows C:\)
        assert_true(csb.compute_allowed_root(PurePosixPath("/private/tmp/sub")) == PurePosixPath("/private/tmp/sub"),
                    "compute_allowed_root climbed into /private/tmp or /private!")
        assert_true(csb.compute_allowed_root(PurePosixPath("/tmp/sub")) == PurePosixPath("/tmp/sub"),
                    "compute_allowed_root climbed into /tmp!")
        assert_true(csb.compute_allowed_root(PurePosixPath("/Users/alice/proj")) == PurePosixPath("/Users/alice"),
                    "compute_allowed_root climbed into /Users!")
        assert_true(csb.compute_allowed_root(PurePosixPath("/home/alice/proj")) == PurePosixPath("/home/alice"),
                    "compute_allowed_root climbed into /home!")
        assert_true(csb.compute_allowed_root(PureWindowsPath("C:/Users/edward/proj")) == PureWindowsPath("C:/Users/edward"),
                    "compute_allowed_root climbed into C:\\Users or C:\\!")
        assert_true(csb.compute_allowed_root(PureWindowsPath("C:/work")) == PureWindowsPath("C:/work"),
                    "compute_allowed_root climbed into C:\\!")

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
        # W3-1: luma_p50 MUST be normalized on 0-100 scale (never 0-255!)
        assert_true(0.0 <= rep_data["ref"]["luma_p50"] <= 100.0, f"W3-1 luma_p50 out of 0-100 range: {rep_data['ref']['luma_p50']}")
        assert_true(0.0 <= rep_data["our"]["luma_p50"] <= 100.0, f"W3-1 luma_p50 out of 0-100 range: {rep_data['our']['luma_p50']}")

        # Portrait 3:4 (XHS) with CJK labels + safe-zone overlay
        ref_34 = tmp / "ref_34.png"
        our_34 = tmp / "our_34.png"
        out_34 = tmp / "pair_34.png"
        make_solid_png(ref_34, 1080, 1440, (240, 232, 220))
        make_solid_png(our_34, 1080, 1440, (244, 240, 232))
        for zone in ("xhs", "xhs-inner", "youtube", "story", "reels", "print-bleed"):
            z_out = tmp / f"pair_{zone}.png"
            res = run_cli([
                "--preset", "portrait-3x4" if zone.startswith("xhs") else ("story" if zone == "reels" else "desktop"),
                "--safe-zone", zone,
                "--ref", str(ref_34 if zone.startswith("xhs") else ref_desk),
                "--our-png", str(our_34 if zone.startswith("xhs") else our_desk),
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

        # R6-H6: --ref-board MUST emit Low-resolution upscale warning on tiny 240px ref
        res = run_cli([
            "--ref-board",
            "--inputs", str(tiny_ref), str(ref_desk), str(our_desk),
            "--out", str(tmp / "rb_lowres.png"),
        ])
        assert_true(res.returncode == 0 and "Low-resolution upscale" in res.stderr,
                    f"R6-H6 missed --ref-board low-res warning: {res.stderr}")

        # R6-H5: --series-strip works with --our-inputs ONLY (3-Layer Remix) + --safe-zone xhs
        series_our_only = tmp / "series_our_only.png"
        res = run_cli([
            "--series-strip",
            "--our-inputs", str(our_34), str(our_34), str(our_34),
            "--safe-zone", "xhs",
            "--our-label", "OUR | 3-Frame Remix Anchor Strip",
            "--out", str(series_our_only),
        ])
        assert_true(res.returncode == 0 and series_our_only.is_file(), f"R6-H5 OUR-only --series-strip failed: {res.stderr}")

        # R5-6.3: --vertical-stitch --strict-aspect MUST reject mixed 970px + 1464px widths
        std_ap = tmp / "std_970.png"
        make_solid_png(std_ap, 970, 600, (40, 40, 40))
        res = run_cli([
            "--vertical-stitch",
            "--strict-aspect",
            "--inputs", str(ref_ap), str(std_ap),
            "--out", str(tmp / "mixed_stitch_fail.png"),
        ])
        assert_true(res.returncode != 0 and "Mixed module widths" in res.stderr,
                    f"R5-6.3 mixed A+ stitch failed to abort: {res.stderr}")

        # R5-6.4 & R9-H4: Amazon Main Image audit
        # (fails non-white, soft-shadow/dust inflation, unflattened RGBA alpha; passes #FFFFFF + pale-yellow 90% SKU)
        bad_amz = tmp / "bad_amz.png"
        make_solid_png(bad_amz, 1080, 1080, (240, 240, 240))
        good_amz = tmp / "good_amz.png"
        amz_im = Image.new("RGB", (1080, 1080), (255, 255, 255))
        for x in range(54, 1026):
            for y in range(54, 1026):
                amz_im.putpixel((x, y), (30, 34, 38))
        amz_im.save(good_amz)
        res_bad_amz = run_cli([
            "--preset", "amazon-main", "--strict-aspect",
            "--ref", str(good_amz), "--our-png", str(bad_amz), "--out", str(tmp / "amz_fail.png"),
        ])
        assert_true(res_bad_amz.returncode != 0 and "not pure #FFFFFF" in res_bad_amz.stderr,
                    f"R5-6.4 Amazon Main border check failed: {res_bad_amz.stderr}")
        amz_rep = tmp / "amz_ok.json"
        res_ok_amz = run_cli([
            "--preset", "amazon-main", "--strict-aspect",
            "--ref", str(good_amz), "--our-png", str(good_amz),
            "--json-report", str(amz_rep), "--out", str(tmp / "amz_ok.png"),
        ])
        assert_true(res_ok_amz.returncode == 0, f"R5-6.4 valid Amazon Main failed: {res_ok_amz.stderr}")
        amz_data = json.loads(amz_rep.read_text(encoding="utf-8"))
        assert_true(amz_data["amazon_main_audit"]["pure_white_border"] is True, f"Unexpected amz audit: {amz_data}")
        assert_true(amz_data["amazon_main_audit"]["subject_fill_ratio"] >= 0.85, f"Unexpected amz fill: {amz_data}")

        # R9-H4a: Pale cream/yellow rgb(255,255,200) 90%-fill SKU MUST pass (not erased by grayscale!)
        pale_amz = tmp / "pale_yellow_amz.png"
        pale_im = Image.new("RGB", (1080, 1080), (255, 255, 255))
        pale_im.paste(Image.new("RGB", (972, 972), (255, 255, 200)), (54, 54))
        pale_im.save(pale_amz)
        pale_rep = tmp / "pale_amz.json"
        res_pale = run_cli([
            "--preset", "amazon-main", "--strict-aspect",
            "--ref", str(good_amz), "--our-png", str(pale_amz),
            "--json-report", str(pale_rep), "--out", str(tmp / "amz_pale_ok.png"),
        ])
        assert_true(res_pale.returncode == 0, f"R9-H4a pale yellow SKU falsely failed: {res_pale.stderr}")
        assert_true(json.loads(pale_rep.read_text(encoding="utf-8"))["amazon_main_audit"]["subject_fill_ratio"] >= 0.85,
                    "R9-H4a pale yellow SKU fill ratio under-detected")

        # R9-H4b: Small 40% SKU + faint rgb(244,244,244) shadow spanning 88% + 2 stray corner dust pixels MUST FAIL!
        shadow_amz = tmp / "shadow_cheat_amz.png"
        sh_im = Image.new("RGB", (1080, 1080), (255, 255, 255))
        sh_im.paste(Image.new("RGB", (950, 950), (244, 244, 244)), (65, 65))
        sh_im.paste(Image.new("RGB", (432, 432), (40, 40, 44)), (324, 324))
        sh_im.putpixel((20, 20), (10, 10, 10))
        sh_im.putpixel((1060, 1060), (10, 10, 10))
        sh_im.save(shadow_amz)
        res_sh = run_cli([
            "--preset", "amazon-main", "--strict-aspect",
            "--ref", str(good_amz), "--our-png", str(shadow_amz), "--out", str(tmp / "amz_shadow_fail.png"),
        ])
        assert_true(res_sh.returncode != 0 and "< 85%" in res_sh.stderr,
                    f"R9-H4b soft shadow/dust cheated 85% fill check: {res_sh.stderr}")

        # R9-H4c: Unflattened RGBA transparent PNG MUST FAIL amazon-main strict audit!
        alpha_amz = tmp / "alpha_amz.png"
        al_im = Image.new("RGBA", (1080, 1080), (255, 255, 255, 0))
        al_im.paste(Image.new("RGBA", (972, 972), (30, 34, 38, 255)), (54, 54))
        al_im.save(alpha_amz)
        res_al = run_cli([
            "--preset", "amazon-main", "--strict-aspect",
            "--ref", str(good_amz), "--our-png", str(alpha_amz), "--out", str(tmp / "amz_alpha_fail.png"),
        ])
        assert_true(res_al.returncode != 0 and "unflattened alpha" in res_al.stderr,
                    f"R9-H4c unflattened RGBA passed amazon-main: {res_al.stderr}")

        # R9-M1: Ultra-wide (2000x100) and tall (400x2400) --diagnostic stay proportional and height-bounded
        uw_png = tmp / "ultrawide.png"
        tall_png = tmp / "tall_scroll.png"
        make_solid_png(uw_png, 2000, 100, (32, 36, 42))
        make_solid_png(tall_png, 400, 2400, (42, 46, 52))
        uw_diag = tmp / "uw_diag.png"
        tall_diag = tmp / "tall_diag.png"
        res_uw = run_cli([
            "--ref", str(uw_png), "--our-png", str(uw_png), "--fit", "cover",
            "--diagnostic", str(uw_diag), "--out", str(tmp / "uw_pair.png"),
        ])
        assert_true(res_uw.returncode == 0 and uw_diag.is_file(), f"R9-M1 ultrawide --diagnostic/--fit cover failed: {res_uw.stderr}")
        with Image.open(uw_diag) as im:
            assert_true(im.height <= 600, f"R9-M1 ultrawide diagnostic height bloated: {im.size}")
        res_tall = run_cli([
            "--ref", str(tall_png), "--our-png", str(tall_png),
            "--diagnostic", str(tall_diag), "--out", str(tmp / "tall_pair.png"),
        ])
        assert_true(res_tall.returncode == 0 and tall_diag.is_file(), f"R9-M1 tall diagnostic failed: {res_tall.stderr}")
        with Image.open(tall_diag) as im:
            assert_true(im.height <= 1750, f"R9-M1 tall scroll diagnostic height bloated: {im.size}")

        # R5-X3: Native resolution shortfall check (794x1123 96-DPI A4 inside a4-print-300dpi 2480x3508)
        low_a4 = tmp / "low_a4.png"
        make_solid_png(low_a4, 794, 1123, (230, 230, 230))
        res_a4 = run_cli([
            "--preset", "a4-print-300dpi",
            "--ref", str(low_a4), "--our-png", str(low_a4), "--out", str(tmp / "a4_low.png"),
        ])
        assert_true(res_a4.returncode == 0 and "Native resolution shortfall" in res_a4.stderr,
                    f"R5-X3 missed native resolution shortfall warning: {res_a4.stderr}")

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

        # R1 regressions: 16-bit PNG mid-gray brightness, multiline/emoji label, corrupt image & invalid CLI clean exit
        i16_png = tmp / "mid_i16.png"
        Image.new("I;16", (400, 300), 32768).save(i16_png)
        i16_rgb = csb.open_image_rgb(str(i16_png), (230, 230, 232))
        mid_px = i16_rgb.getpixel((200, 150))
        assert_true(120 <= mid_px[0] <= 136, f"R1 16-bit PNG whited-out regression: got {mid_px}")

        res = run_cli([
            "--ref", str(ref_desk),
            "--our-png", str(our_desk),
            "--ref-label", "Line1\nLine2\tTab",
            "--our-label", "🔥" * 40,
            "--out", str(tmp / "multiline_ok.png"),
        ])
        assert_true(res.returncode == 0, f"R1 multiline/emoji label crash: {res.stderr}")

        corrupt = tmp / "corrupt.png"
        corrupt.write_bytes(b"NOT_A_VALID_PNG")
        for bad_args in (
            ["--ref", str(corrupt), "--our-png", str(our_desk), "--out", str(tmp / "c1.png")],
            ["--ref", str(ref_desk), "--our-png", str(our_desk), "--max-panel-width", "-10", "--out", str(tmp / "c2.png")],
            ["--ref", str(ref_desk), "--our-png", str(our_desk), "--matte", "badhex", "--out", str(tmp / "c3.png")],
            ["--contact-sheet", "--inputs", str(ref_desk), "--cols", "abc", "--out", str(tmp / "c4.png")],
            ["--ref", str(ref_desk), "--our-png", str(our_desk), "--dpr", "0", "--out", str(tmp / "c5.png")],
            ["--ref", str(ref_desk), "--our-png", str(our_desk), "--wait-ms", "0", "--out", str(tmp / "c6.png")],
            ["--ref", str(ref_desk), "--our-png", str(our_desk), "--wait-ms", "90000", "--out", str(tmp / "c7.png")],
            ["--ref", str(ref_desk), "--our-png", str(our_desk), "--dpr", "nan", "--out", str(tmp / "c8.png")],
            ["--ref", str(ref_desk), "--our-png", str(our_desk), "--dpr", "inf", "--out", str(tmp / "c9.png")],
            ["--render-only", "--responsive-sheet", "--html", str(corrupt), "--out", str(tmp / "c10.png")],
        ):
            r_bad = run_cli(bad_args)
            assert_true(r_bad.returncode != 0, f"Expected non-zero for invalid CLI: {bad_args}")
            assert_true("Traceback" not in r_bad.stderr, f"Unhandled traceback for {bad_args}: {r_bad.stderr}")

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

            # R2 regressions: ../relative parent asset + file:/// abs asset MUST SUCCEED;
            # missing CSS background-image 404, missing <link> CSS 404, and <div> missing font MUST FAIL!
            work_html = tmp / "work" / "html"
            work_assets = tmp / "work" / "assets"
            work_html.mkdir(parents=True)
            work_assets.mkdir(parents=True)
            pic = work_assets / "sku.png"
            make_solid_png(pic, 120, 120, (220, 60, 60))
            rel_html = work_html / "rel_and_file.html"
            rel_html.write_text(
                f"<!doctype html><html><BODY style='margin:0;width:1080px;height:1080px;background:#111;'>"
                f"<img src='../assets/sku.png'><img src='file://{pic.as_posix()}'></BODY></html>",
                encoding="utf-8",
            )
            res = run_cli([
                "--preset", "square",
                "--ref", str(ref_sq),
                "--html", str(rel_html),
                "--out", str(tmp / "rel_ok.png"),
            ])
            assert_true(res.returncode == 0, f"R2 ../relative or file:/// asset failed: {res.stderr}")

            bg404_html = tmp / "bg404.html"
            bg404_html.write_text(
                "<!doctype html><html><head><link rel='stylesheet' href='missing_theme.css'></head>"
                "<body style='margin:0;width:1080px;height:1080px;background:url(missing_bg.png);'>"
                "<div style=\"font-family:'GhostDivFont999',serif;\">Hero</div></body></html>",
                encoding="utf-8",
            )
            res = run_cli([
                "--preset", "square",
                "--ref", str(ref_sq),
                "--html", str(bg404_html),
                "--out", str(tmp / "bg404_fail.png"),
            ])
            assert_true(res.returncode != 0, "R2 regression: CSS 404 + div missing font exited 0!")
            assert_true("HTTP 404" in res.stderr and "missing_theme.css" in res.stderr, f"R2 missed CSS 404: {res.stderr}")
            assert_true("GhostDivFont999" in res.stderr, f"R2 missed <div> font check: {res.stderr}")

            # R5-X2 regression: Bilingual stack ("Helvetica", "GhostCJKFont999", sans-serif) MUST catch missing secondary CJK font!
            cjk_stack_html = tmp / "cjk_stack.html"
            cjk_stack_html.write_text(
                "<!doctype html><html><body style='margin:0;width:1080px;height:1080px;'>"
                "<p style=\"font-family:Helvetica, 'GhostCJKFont999', sans-serif;\">中文视觉排版测试</p></body></html>",
                encoding="utf-8",
            )
            res = run_cli([
                "--preset", "square",
                "--ref", str(ref_sq),
                "--html", str(cjk_stack_html),
                "--out", str(tmp / "cjk_fail.png"),
            ])
            assert_true(res.returncode != 0 and "GhostCJKFont999" in res.stderr,
                        f"R5-X2 missed secondary CJK font in bilingual stack: {res.stderr}")

            # R9-H1 + R9-M2: Cross-OS CSS fallback chains PASS via --render-only (without requiring --ref!)
            cross_os_html = tmp / "cross_os_fonts.html"
            cjk_line = (
                "<p style=\"font-family:'Noto Sans SC','PingFang SC','Microsoft YaHei',sans-serif;\">中文排版回退测试</p>"
                if sys.platform == "darwin"
                else ""
            )
            cross_os_html.write_text(
                "<!doctype html><html><body style='margin:0;width:1080px;height:1440px;background:#faf8f4;overflow:hidden;'>"
                "<h1 style=\"margin:0;font-family:'SF Pro Display',-apple-system,sans-serif;\">Apple Stack</h1>"
                "<p style=\"margin:0;font-family:'GhostFallback1','PingFang SC','Avenir Next','DejaVu Sans','Liberation Sans',sans-serif;\">Cross-OS Stack</p>"
                f"{cjk_line}</body></html>",
                encoding="utf-8",
            )
            ro_out = tmp / "render_only_3x4.png"
            ro_rep = tmp / "render_only_3x4.json"
            res = run_cli([
                "--render-only", "--preset", "portrait-3x4",
                "--html", str(cross_os_html), "--json-report", str(ro_rep), "--out", str(ro_out),
            ])
            assert_true(res.returncode == 0 and ro_out.is_file(), f"R9-H1/M2 cross-OS stack or --render-only failed: {res.stderr}")
            with Image.open(ro_out) as ro_im:
                assert_true(ro_im.size == (1080, 1440), f"R9-M2 --render-only wrong size: {ro_im.size}")

            # R9-H3a: <base href>, early </body> in comment/script, and non-UTF8 bytes still deliver audit telemetry cleanly
            proj_dir = tmp / "confined_proj"
            (proj_dir / "etc").mkdir(parents=True)
            make_solid_png(proj_dir / "etc" / "hosts", 64, 64, (20, 180, 90))
            tricky_html = proj_dir / "tricky_base_body.html"
            tricky_bytes = (
                b"<!doctype html><html><head><base href='https://example.com/'></head>"
                b"<body style='margin:0;width:400px;height:400px;background:#111;'>"
                b"<!-- </body> --><script>var trap = '</body>';</script>"
                b"\xff\xfe</body></html>"
            )
            tricky_html.write_bytes(tricky_bytes)
            res = run_cli([
                "--render-only", "--width", "400", "--height", "400",
                "--html", str(tricky_html), "--out", str(tmp / "tricky_ok.png"),
            ])
            assert_true(res.returncode == 0, f"R9-H3a <base>/comment </body>/non-UTF8 failed: {res.stderr}")

            # R9-H3b: Project-relative root path /etc/hosts serves project PNG (NOT host OS /etc/hosts)
            proj_hosts_html = proj_dir / "proj_hosts.html"
            proj_hosts_html.write_text(
                "<!doctype html><html><body style='margin:0;width:400px;height:400px;background:#111;'>"
                "<img src='/etc/hosts'></body></html>",
                encoding="utf-8",
            )
            res = run_cli([
                "--render-only", "--width", "400", "--height", "400",
                "--html", str(proj_hosts_html), "--out", str(tmp / "proj_hosts_ok.png"),
            ])
            assert_true(res.returncode == 0, f"R9-H3b project-relative /etc/hosts shadowed by host OS: {res.stderr}")

            # R9-H3 negative confinement: requesting host /etc/passwd MUST return HTTP 404 (never serve OS file!)
            escape_html = proj_dir / "escape_host.html"
            escape_html.write_text(
                "<!doctype html><html><body style='margin:0;width:400px;height:400px;'>"
                "<link rel='stylesheet' href='/etc/passwd'></body></html>",
                encoding="utf-8",
            )
            res = run_cli([
                "--render-only", "--width", "400", "--height", "400",
                "--html", str(escape_html), "--out", str(tmp / "escape_fail.png"),
            ])
            assert_true(res.returncode != 0 and "/etc/passwd" in res.stderr,
                        f"R9-H3 host filesystem confinement failed: {res.stderr}")

            # --allow-scroll and --allow-html-issues escape hatches
            scroll_html = tmp / "scroll_ok.html"
            scroll_html.write_text(
                "<!doctype html><html><body style='margin:0;width:1080px;height:1600px;background:#222;'></body></html>",
                encoding="utf-8",
            )
            res_sc = run_cli([
                "--render-only", "--preset", "square", "--allow-scroll",
                "--html", str(scroll_html), "--out", str(tmp / "scroll_ok.png"),
            ])
            assert_true(res_sc.returncode == 0, f"--allow-scroll failed: {res_sc.stderr}")

            allow_rep = tmp / "allow_issues.json"
            res_ai = run_cli([
                "--render-only", "--preset", "square", "--allow-html-issues",
                "--html", str(bad_html), "--json-report", str(allow_rep), "--out", str(tmp / "allow_issues.png"),
            ])
            assert_true(res_ai.returncode == 0, f"--allow-html-issues failed: {res_ai.stderr}")
            assert_true(len(json.loads(allow_rep.read_text(encoding="utf-8"))["html_audit"]["issues"]) >= 3,
                        "--allow-html-issues must still record issues in json report")

            # v2.2.0 regression: narrow mobile 390x844 viewport MUST layout at true 390px (never macOS 500px clamp)
            mob_html = tmp / "mobile_390.html"
            mob_html.write_text(
                "<!doctype html><html><head><style>"
                "html,body{margin:0;width:100%;height:844px;background:#cc2222;overflow:hidden;}"
                "@media (max-width: 400px){html,body{background:#188844;}}"
                "</style></head><body><div style='width:390px;height:40px;'>Mobile 390</div></body></html>",
                encoding="utf-8",
            )
            mob_out = tmp / "mobile_390.png"
            mob_rep = tmp / "mobile_390.json"
            res_mob = run_cli([
                "--render-only", "--preset", "mobile",
                "--html", str(mob_html), "--json-report", str(mob_rep), "--out", str(mob_out),
            ])
            assert_true(res_mob.returncode == 0 and mob_out.is_file(), f"Mobile 390px render failed: {res_mob.stderr}")
            mob_data = json.loads(mob_rep.read_text(encoding="utf-8"))
            assert_true(mob_data["html_audit"]["clientWidth"] == 390,
                        f"Mobile 390px clamped to wrong clientWidth: {mob_data['html_audit']}")
            with Image.open(mob_out) as mim:
                assert_true(mim.size == (780, 1688), f"Expected 780x1688 @2x mobile render, got {mim.size}")
                mpx = mim.getpixel((700, 400))
                assert_true(mpx[1] > 110 and mpx[0] < 50, f"Mobile @media (max-width:400px) did not apply: {mpx}")

            # v3.1 regression: --allow-scroll allows vertical scroll while STILL strictly failing horizontal overflow!
            h_ovf_html = tmp / "horiz_overflow_scroll.html"
            h_ovf_html.write_text(
                "<!doctype html><html><body style='margin:0;width:1800px;height:2000px;background:#222;'>Wide</body></html>",
                encoding="utf-8",
            )
            res_hovf = run_cli([
                "--render-only", "--preset", "desktop", "--allow-scroll",
                "--html", str(h_ovf_html), "--out", str(tmp / "hovf_fail.png"),
            ])
            assert_true(res_hovf.returncode != 0 and "Horizontal overflow" in res_hovf.stderr,
                        f"v3.1 --allow-scroll failed to catch horizontal overflow: {res_hovf.stderr}")

            # v3.1 regression: inline <svg><style>/<title> MUST NOT trigger false missing font failure
            svg_html = tmp / "inline_svg_style.html"
            svg_html.write_text(
                "<!doctype html><html><body style='margin:0;width:400px;height:400px;background:#111;'>"
                "<svg width='40' height='40' style=\"font-family:'NonRenderedSvgFont',serif;\">"
                "<style>.st0{fill:#fff;}</style><title>Check</title><rect class='st0' width='20' height='20'/></svg>"
                "</body></html>",
                encoding="utf-8",
            )
            res_svg = run_cli([
                "--render-only", "--width", "400", "--height", "400", "--safe-zone", "xhs",
                "--html", str(svg_html), "--out", str(tmp / "svg_ok.png"),
            ])
            assert_true(res_svg.returncode == 0, f"v3.1 inline <svg><style> caused false font error: {res_svg.stderr}")

            # v3.1 regression: --responsive-sheet renders 1440 / 900 / 390 cleanly AND fails mobile horizontal overflow
            resp_ok_html = tmp / "resp_ok.html"
            resp_ok_html.write_text(
                "<!doctype html><html><head><style>"
                "html,body{margin:0;width:100%;background:#fff;font-family:Helvetica,sans-serif;}"
                ".box{width:100%;height:700px;background:#0e3b2e;color:#fff;}"
                "@media (max-width:960px){.box{height:1100px;}}"
                "</style></head><body><div class='box'>Responsive</div></body></html>",
                encoding="utf-8",
            )
            resp_out = tmp / "resp_3vp.png"
            resp_rep = tmp / "resp_3vp.json"
            res_resp = run_cli([
                "--responsive-sheet", "--html", str(resp_ok_html),
                "--title", "Responsive Proof", "--json-report", str(resp_rep), "--out", str(resp_out),
            ])
            assert_true(res_resp.returncode == 0 and resp_out.is_file(), f"v3.1 --responsive-sheet failed: {res_resp.stderr}")
            r_data = json.loads(resp_rep.read_text(encoding="utf-8"))
            assert_true(
                r_data["viewports"]["desktop"]["html_audit"]["clientWidth"] == 1440
                and r_data["viewports"]["tablet"]["html_audit"]["clientWidth"] == 900
                and r_data["viewports"]["mobile"]["html_audit"]["clientWidth"] == 390,
                f"v3.1 --responsive-sheet wrong viewport widths: {r_data}",
            )

            resp_bad_mob = tmp / "resp_bad_mob.html"
            resp_bad_mob.write_text(
                "<!doctype html><html><body style='margin:0;background:#fff;'><div style='width:500px;height:400px;'>Too wide for 390</div></body></html>",
                encoding="utf-8",
            )
            res_rbm = run_cli([
                "--responsive-sheet", "--html", str(resp_bad_mob), "--out", str(tmp / "resp_fail.png"),
            ])
            assert_true(res_rbm.returncode != 0 and "Horizontal overflow" in res_rbm.stderr,
                        f"v3.1 --responsive-sheet missed mobile 390px horizontal overflow: {res_rbm.stderr}")

            # v3.1 security regression: /tmp/<dir>/escape.html MUST NOT read ../../etc/passwd via /private climb
            if Path("/tmp").is_dir() and Path("/etc/passwd").is_file():
                with tempfile.TemporaryDirectory(prefix="vbd_tmp_sec_", dir="/tmp") as tmp_sec:
                    sec_html = Path(tmp_sec) / "escape.html"
                    sec_html.write_text(
                        "<!doctype html><html><body style='margin:0;width:400px;height:400px;'>"
                        "<link rel='stylesheet' href='../../etc/passwd'></body></html>",
                        encoding="utf-8",
                    )
                    res_sec = run_cli([
                        "--render-only", "--width", "400", "--height", "400",
                        "--html", str(sec_html), "--out", str(tmp / "tmp_sec_fail.png"),
                    ])
                    assert_true(res_sec.returncode != 0 and "HTTP 404" in res_sec.stderr,
                                f"v3.1 /tmp -> /private/etc/passwd confinement escape regression: {res_sec.stderr}")

            print(f"[PASS] Headless Chrome clean render, mobile 390px, --responsive-sheet, --render-only, --save-our-png, '#' path, ../assets, file:///, and B3/R2/X2/R9/v3.1 audits verified ({chrome_bin})")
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

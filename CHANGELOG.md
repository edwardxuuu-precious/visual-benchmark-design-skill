# Changelog

All notable changes to `visual-benchmark-design` are documented in this file.

## [1.1.1] - 2026-12-03

### Added
- Added `references/sourcing-playbook.md` (linked from `SKILL.md` Stage 2 and `references/surfaces.md`): concrete per-platform benchmark sources, tool routing (live web directories, `xiaohongshu` MCP, official YouTube CDN, Meta Ad Library / TikTok Creative Center, DTC / Amazon, `apps.apple.com`, Deck archives, `The Dieline` / `BP&O` / `Fonts In Use`), winner-selection filters, anti-bot fallbacks, and the 3 universal sourcing laws.

## [1.1.0] - 2026-12-03

### Added
- **2-Mode Router + Scope Exclusion Gate** in `SKILL.md` (`<= 12 KB` anti-bloat cap): explicit negative triggers for micro-edits, `mimic` mode for 1–3 user-supplied references, `explore` mode for 3–5 cross-category archetypes, and the 3-Frame System Anchor Strip rule for multi-frame series.
- **Four new progressive-disclosure reference playbooks:**
  - `references/calibration-examples.md`: 3-layer positive/negative examples (trigger boundaries, Stage 3 quantified DNA vs. vague prose, and 8 named Stage 4 uncanny-valley anti-patterns).
  - `references/originality-firewall.md`: `brand-strict | brand-stretch | master-study` Token Transfer Contract, cross-category reference quota, clean-room prompting, and the 2-Second Brand Blindfold Test.
  - `references/asset-compositing.md`: Stage 1 SKU angle-coverage audit, Track A pixel-locked composite vs. Track B grounded relight, visible-fact prompt formula, anti-negative-space trap, vector/chart rules, and commercial CJK font/orphan rules.
  - `references/steering-and-revision.md`: 10-phrase human steering dictionary, `LOCKED`/`MUTATED` surgical revision protocol with Before/After delta boards, Stage 4.5 hybrid gate, and `benchmark_run.json` run manifest schema.
- **Golden trigger evaluation fixture:** `evals/trigger_cases.json` covering positive `mimic`, positive `explore`, and negative exclusion prompts.
- **New `compose_side_by_side.py` capabilities:**
  - Un-conflated presets: `youtube-thumb` (`1280×720`), `slide-16x9` (`1920×1080`), `amazon-main` (`1080×1080`), `aplus-hero` (`1464×600`), `aplus-banner` (`1464×300`), `aplus-std` (`970×600`), `a4-print-300dpi` (`2480×3508`), and `a4-preview` (`1240×1754`).
  - `--save-our-png`, `--json-report`, `--strict-aspect` (3% threshold), low-res upscale warning (`>1.5x`), `--safe-zone {xhs,youtube,story,print-bleed}`, `--diagnostic` (squint blur + luminance grayscale + 180px dark / 240px light real-scale thumbnails), `--series-strip`, `--vertical-stitch`, and `--cols auto` smart contact sheets.

### Fixed
- **B1 (`compose_side_by_side.py`):** Removed independent `max(240, ...)` panel clamping that distorted wide banners (such as `1464×300` Amazon A+ strips).
- **B2 (`compose_side_by_side.py`):** Added `ImageOps.exif_transpose()` and `RGBA`/`LA` matte pre-compositing so transparent cutouts never turn into solid black boxes and rotated smartphone photos orient upright.
- **B3 (`compose_side_by_side.py`):** Replaced bare `file://` headless Chrome screenshots with an ephemeral local `127.0.0.1` HTTP server plus deterministic DOM preflight audit catching broken `<img>` tags, failed `@font-face` loads, missing primary fonts (via dual-baseline Canvas measurement), and viewport overflow, while cleanly supporting `#` and spaces in filenames.
- **B4 (`compose_side_by_side.py` & `surfaces.md`):** Preserved full-resolution HTML renders via `--save-our-png` and fixed print preset resolution to `300 DPI` (`2480×3508`).
- **B5 (`compose_side_by_side.py`):** Replaced asymmetric hardcoded green board headers with symmetric, luminance-matched achromatic neutral chrome.
- **Regression tests (`verify_all.py`):** Added deterministic regression tests covering B1–B5, strict 3% aspect mismatch, low-res upscale warnings, all safe zones, diagnostics, series strip, vertical stitch, auto-grid contact sheets, `SKILL.md <= 12.5 KB` budget, and `evals/trigger_cases.json`.

## [1.0.0] - 2026-12-03

### Added
- Initial release generalizing `section-benchmark-design` into `visual-benchmark-design` with 5-stage workflow, `compose_side_by_side.py`, `verify_all.py`, `plugin.json`, `install.sh`, bilingual READMEs, MIT license, and GitHub Actions CI.

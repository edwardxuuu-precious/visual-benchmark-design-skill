# Visual Benchmark Design (`visual-benchmark-design`)

English | [简体中文](./README.zh-CN.md)

[![CI](https://github.com/edwardxuuu-precious/visual-benchmark-design-skill/actions/workflows/ci.yml/badge.svg)](https://github.com/edwardxuuu-precious/visual-benchmark-design-skill/actions/workflows/ci.yml)
![Version](https://img.shields.io/badge/version-1.1.1-blue)
![Python](https://img.shields.io/badge/python-%3E%3D3.9-brightgreen)
![License](https://img.shields.io/badge/license-MIT-lightgrey)

A visual-first agent skill for high-craft visual design benchmarking and imitation across any deliverable: website sections, landing pages, mobile and web app UI, product photography, e-commerce main and A+ images, ad creatives, posters, social covers and carousels (Xiaohongshu, YouTube thumbnails, Instagram), pitch decks, packaging, and brand visuals.

Works across **Google Antigravity**, **OpenAI Codex**, and **Claude Code**.

## Two clear modes plus an exclusion gate

- **Skip (Exclusion Gate):** Minor CSS/color/spacing tweaks, copy/date swaps, batch crops/WebP conversions, technical Mermaid diagrams, or items strictly inside an already locked template.
- **Mode 1 — Targeted Mimic (`mimic`):** You supply 1 to 3 specific references or name an exact target style. Skips broad scouting, builds 2 to 3 calibrated variants, and pauses once at the Stage 4 comparison board.
- **Mode 2 — Benchmark Explore (`explore`, default):** You want net-new visual directions or a redesign without fixed references. Scouts 3 to 5 distinct cross-category archetypes, runs deterministic HTML/image checks plus a bounded isolated Visual Critic (`<= 2` rounds), and pauses at Stage 4 with a compact contact sheet and decision table.
- **Multi-frame series rule:** For carousels, decks, multi-section pages, and Amazon A+ stacks, both modes lock a **3-Frame System Anchor Strip** before rolling out remaining frames on approved rails.

## Five-stage workflow

```text
Stage 1: Lock baseline   -> Visual job, mode (mimic/explore), surface preset, SKU angle audit, Token Transfer Contract
Stage 2: Acquire refs    -> 1-3 user refs (mimic) or 3-5 cross-category archetypes (explore) + admission gate + optional 2.5 strip
Stage 3: 7-axis DNA      -> Mechanistic extraction (color budget, typography micro-craft, grid, framing, lighting, restraint, resilience)
Stage 4: Adapt & QA gate -> Track A/B assets -> true-format/native render -> Chrome/Pillow checks + critic (<=2 rounds) -> HARD STOP
Stage 4.5: Surgery       -> 10-phrase human steering dictionary + LOCKED/MUTATED surgical delta board or hybrid reconciliation
Stage 5: Native delivery -> Ship approved direction in native format (.pptx, 300 DPI print PDF, staging web) + real-context proof
```

## Built-in guardrails and progressive references

- [SKILL.md](./skills/visual-benchmark-design/SKILL.md): Lean `<12 KB` 2-mode router, 7 hard rules, and 5-stage gate index.
- [references/surfaces.md](./skills/visual-benchmark-design/references/surfaces.md): Un-conflated format matrix (`desktop`, `mobile`, `youtube-thumb`, `slide-16x9` native `.pptx`, `portrait-3x4`, `amazon-main`, `aplus-hero`/`aplus-banner`, `a4-print-300dpi`), closed-platform acquisition fallback, and Master-Rail Blueprint.
- [references/sourcing-playbook.md](./skills/visual-benchmark-design/references/sourcing-playbook.md): Per-platform benchmark sourcing directory, tool routing (live web, `xiaohongshu` MCP, YouTube CDN, Meta Ad Library, DTC/Amazon, App Store, Deck archives, `The Dieline` / `Fonts In Use`), winner filters, and 3 universal sourcing laws.
- [references/soul-rubric.md](./skills/visual-benchmark-design/references/soul-rubric.md): 7-axis visual DNA rubric, domain craft modules, and 7-gate QA with isolated critic cap.
- [references/calibration-examples.md](./skills/visual-benchmark-design/references/calibration-examples.md): 3-layer positive/negative examples (trigger boundaries, Stage 3 quantified vs. vague exemplars, and 8 named Stage 4 uncanny-valley anti-patterns).
- [references/originality-firewall.md](./skills/visual-benchmark-design/references/originality-firewall.md): `brand-strict | brand-stretch | master-study` Token Transfer Contract, cross-category reference quota, clean-room prompting, and the **2-Second Brand Blindfold Test**.
- [references/asset-compositing.md](./skills/visual-benchmark-design/references/asset-compositing.md): SKU angle-coverage audit, Track A cutout composite vs. Track B grounded relight, visible-fact prompt formula, anti-negative-space trap, vector/chart rules, and commercial CJK typography rules.
- [references/steering-and-revision.md](./skills/visual-benchmark-design/references/steering-and-revision.md): 10-phrase human steering dictionary, `LOCKED`/`MUTATED` surgical revision protocol, and `benchmark_run.json` manifest schema.

## Quick start

### 1. Clone and install

Clone directly into `~/.gemini/config/plugins/visual-benchmark-design` so `git pull` updates Antigravity in place, then symlink Codex and Claude Code to the same checkout:

```bash
git clone https://github.com/edwardxuuu-precious/visual-benchmark-design-skill.git \
  ~/.gemini/config/plugins/visual-benchmark-design
cd ~/.gemini/config/plugins/visual-benchmark-design

# Install across Antigravity, Codex, and Claude Code
./install.sh --all

# Preview without modifying files
./install.sh --dry-run --all

# Upgrade from legacy section-benchmark-design
./install.sh --all --migrate-legacy

# Uninstall cleanly
./install.sh --uninstall --all
```

### 2. Run the regression and self-test suite

Requires Python 3.9+ and `Pillow` (`pip install pillow`). Local Chrome or Chromium is required only for `--html` rendering and preflight DOM audits.

```bash
python3 skills/visual-benchmark-design/scripts/verify_all.py
```

### 3. Compose comparison boards, diagnostics, and series strips

```bash
# List all built-in canvas presets
python3 skills/visual-benchmark-design/scripts/compose_side_by_side.py --list-presets

# Web section: render HTML via ephemeral local HTTP server with broken-img/font/overflow audit,
# preserve full-res PNG, and save telemetry JSON
python3 skills/visual-benchmark-design/scripts/compose_side_by_side.py \
  --preset desktop \
  --ref ref_a.png \
  --html option_a.html \
  --save-our-png renders/option_a_1440.png \
  --json-report reports/option_a.json \
  --ref-label "REF | Dark Monolith" \
  --our-label "OUR ADAPTATION | Option A" \
  --out boards/pair_A.png

# Xiaohongshu 3:4 cover with safe-zone mask + squint/grayscale/180px diagnostic strip
python3 skills/visual-benchmark-design/scripts/compose_side_by_side.py \
  --preset portrait-3x4 \
  --safe-zone xhs \
  --ref xhs_ref.png \
  --our-png option_a.png \
  --diagnostic boards/diag_A.png \
  --ref-label "对标 | 编辑风封面" \
  --our-label "适配 | 方案 A" \
  --out boards/pair_A.png

# Multi-frame 3-card anchor strip comparison
python3 skills/visual-benchmark-design/scripts/compose_side_by_side.py \
  --series-strip \
  --ref-inputs ref_1.png ref_2.png ref_3.png \
  --our-inputs our_1.png our_2.png our_3.png \
  --ref-label "REF | 3-Frame Carousel" \
  --our-label "OUR | 3-Frame Anchor Strip" \
  --out boards/series_A.png

# Amazon A+ zero-gap vertical seam stitch
python3 skills/visual-benchmark-design/scripts/compose_side_by_side.py \
  --vertical-stitch \
  --inputs module_1.png module_2.png module_3.png \
  --out boards/aplus_stack.png

# Auto-grid contact sheet across all pair boards
python3 skills/visual-benchmark-design/scripts/compose_side_by_side.py \
  --contact-sheet \
  --inputs boards/pair_A.png boards/pair_B.png boards/pair_C.png \
  --title "Benchmark Comparison Overview" \
  --out boards/overview.png
```

## License

[MIT](./LICENSE)

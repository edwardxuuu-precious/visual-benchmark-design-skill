# Visual Benchmark Design (`visual-benchmark-design`)

English | [简体中文](./README.zh-CN.md)

[![CI](https://github.com/edwardxuuu-precious/visual-benchmark-design-skill/actions/workflows/ci.yml/badge.svg)](https://github.com/edwardxuuu-precious/visual-benchmark-design-skill/actions/workflows/ci.yml)
![Version](https://img.shields.io/badge/version-1.0.0-blue)
![Python](https://img.shields.io/badge/python-%3E%3D3.9-brightgreen)
![License](https://img.shields.io/badge/license-MIT-lightgrey)

A visual-first 5-stage agent skill for designing, redesigning, or benchmarking any visual deliverable, including website sections, landing pages, mobile and web app UI, product photography, e-commerce images, ad creatives, posters, social covers, slides, and packaging.

Works across **Google Antigravity**, **OpenAI Codex**, and **Claude Code**.

## Why this skill exists

AI visual design work usually breaks in four predictable ways:

1. **Blind production before alignment.** The agent edits live templates or exports final assets before the user has seen a concrete visual direction.
2. **Lazy photo recycling.** The agent pastes one old product photo into 5 layouts even when each benchmark depends on different lighting polarity, framing scale, or camera angle.
3. **Unverified renders.** Text clips, fonts fall back silently, or aspect ratios stretch because nobody inspected the rendered pixels.
4. **Placeholder slop.** Wireframes and lorem ipsum hide layout flaws until real copy and real product geometry arrive.

`visual-benchmark-design` enforces a 5-stage visual-first workflow with a hard approval gate on 1:1 side-by-side comparison boards.

## Five-stage workflow

```text
Stage 1: Lock visual job   -> Define single viewer takeaway, surface preset/ratio, brand baseline, and red lines
Stage 2: Scout 5+ refs     -> Collect >=5 top-tier benchmarks solving the same job across distinct visual archetypes
Stage 3: Extract soul      -> Deconstruct backdrop polarity, subject scale/angle, lighting/0.3s hierarchy, restraint, resilience
Stage 4: 1:1 board gate    -> Prepare soul-matched visuals -> render true-aspect candidates -> compose side-by-side PNGs -> HARD STOP
Stage 5: Produce & verify  -> Build/export approved option (or hybrid) -> verify live in browser or real viewing scale
```

## Supported visual surfaces

See [skills/visual-benchmark-design/references/surfaces.md](./skills/visual-benchmark-design/references/surfaces.md) for the full format matrix.

| Surface | Built-in preset | Canvas (`W×H`) |
| :--- | :--- | :--- |
| Website section / landing fold | `desktop` | `1440×900` |
| Widescreen hero / slide / YouTube thumbnail | `widescreen` | `1920×1080` |
| Mobile app UI | `mobile` | `390×844` (`@2x` DPR) |
| Vertical 9:16 cover / story ad | `story` | `1080×1920` |
| Square product / e-commerce main image | `square` | `1080×1080` |
| Xiaohongshu cover / 3:4 poster | `portrait-3x4` | `1080×1440` |
| Instagram feed / 4:5 portrait ad | `portrait-4x5` | `1080×1350` |
| Print poster / flyer | `a4-portrait` | `1240×1754` |
| Pure photography / custom dieline | `auto` or `--width`/`--height` | Matches input or spec |

## Quick start

### 1. Clone and install

Clone directly into `~/.gemini/config/plugins/visual-benchmark-design` so `git pull` updates Antigravity in place, then symlink Codex and Claude Code to the same checkout:

```bash
git clone https://github.com/edwardxuuu-precious/visual-benchmark-design-skill.git \
  ~/.gemini/config/plugins/visual-benchmark-design
cd ~/.gemini/config/plugins/visual-benchmark-design

# Install across Antigravity, Codex, and Claude Code
./install.sh --all

# Preview changes without modifying files
./install.sh --dry-run --all

# Remove legacy section-benchmark-design symlinks if upgrading
./install.sh --all --migrate-legacy

# Uninstall cleanly
./install.sh --uninstall --all
```

### 2. Run the self-test suite

Requires Python 3.9+ and `Pillow` (`pip install pillow`). Headless Chrome or Chromium is required only for `--html` rendering.

```bash
python3 skills/visual-benchmark-design/scripts/verify_all.py
```

### 3. Compose 1:1 comparison boards

```bash
# List built-in canvas presets
python3 skills/visual-benchmark-design/scripts/compose_side_by_side.py --list-presets

# Render a 1440x900 HTML adaptation side-by-side against a live desktop benchmark
python3 skills/visual-benchmark-design/scripts/compose_side_by_side.py \
  --preset desktop \
  --ref ref_a.png \
  --html option_a.html \
  --ref-label "REF | Industrial Monolith" \
  --our-label "OUR ADAPTATION | Option A" \
  --out pair_A.png

# Pair a 3:4 social cover PNG with CJK labels (never stretches aspect ratio)
python3 skills/visual-benchmark-design/scripts/compose_side_by_side.py \
  --preset portrait-3x4 \
  --ref xhs_ref.png \
  --our-png option_a.png \
  --ref-label "对标 | 编辑感封面" \
  --our-label "适配 | 方案 A" \
  --out pair_A.png

# Stack all pair boards into one overview contact sheet
python3 skills/visual-benchmark-design/scripts/compose_side_by_side.py \
  --contact-sheet \
  --inputs pair_A.png pair_B.png pair_C.png \
  --title "Benchmark Comparison Overview" \
  --out overview.png
```

## Repository layout

```text
.
├── .github/workflows/ci.yml
├── CHANGELOG.md
├── LICENSE
├── README.md
├── README.zh-CN.md
├── install.sh
├── plugin.json
└── skills/
    └── visual-benchmark-design/
        ├── SKILL.md
        ├── references/
        │   ├── soul-rubric.md
        │   └── surfaces.md
        └── scripts/
            ├── compose_side_by_side.py
            └── verify_all.py
```

## License

[MIT](./LICENSE)

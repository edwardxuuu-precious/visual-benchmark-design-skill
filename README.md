# Visual Benchmark Design (`visual-benchmark-design`)

English | [简体中文](./README.zh-CN.md)

[![CI](https://github.com/edwardxuuu-precious/visual-benchmark-design-skill/actions/workflows/ci.yml/badge.svg)](https://github.com/edwardxuuu-precious/visual-benchmark-design-skill/actions/workflows/ci.yml)
![Version](https://img.shields.io/badge/version-2.0.0-blue)
![Python](https://img.shields.io/badge/python-%3E%3D3.9-brightgreen)
![License](https://img.shields.io/badge/license-MIT-lightgrey)

A visual-first benchmarking, structural imitation, and creative synthesis skill for AI agents across **Google Antigravity**, **OpenAI Codex**, and **Claude Code**. Works across website sections, landing pages, mobile/web app UI, product photography, e-commerce main and A+ images, ad creatives, posters, social covers and carousels (Xiaohongshu, YouTube thumbnails, Instagram), editable pitch decks, packaging, and brand systems.

## Core design philosophy (v2.0)

1. **Persuasion before aesthetics:** Lock audience skepticism, belief shift, and the concrete visual proof object *before* hunting references.
2. **Minimum 3 stylistically varied references:** Even in `mimic` mode when you bring 1–2 favorites, top up to `>= 3` strong same-job references with stylistic variation so systematic grammar separates from one-off quirks.
3. **Low-cost Direction Funnel (`--ref-board`):** Cut `3–5` varied references down to `1–2` winning directions (or **3-layer remix recipes** combining Skeleton, Lighting/Material, and Typography from different winners) *before* spending heavy craft budget.
4. **Critique and beat the benchmark:** Every adaptation explicitly names one weakness or compromise in the benchmark and beats it for our product truth and channel.
5. **Two-step lossless build:** Reconstruct clean structural skeleton proportions first, then transmute 100% into real brand assets, licensed fonts, verified copy, and originality safeguards.
6. **Optional taste and outcome memory:** Read/append lightweight precedents in `.visual-benchmark/taste_log.jsonl` so the workflow learns your likes, allergies, and real CTR/conversion winners over time.

## Two clear modes plus an exclusion gate

- **Skip (Exclusion Gate):** Minor CSS/color/spacing tweaks, copy/date edits, batch crops/WebP conversions, internal Mermaid diagrams, or items strictly inside a locked template.
- **Mode 1 — Targeted Mimic (`mimic`):** Start from user-supplied references (automatically topping up 1–2 refs to `>= 3` varied same-job anchors unless one template is explicitly locked), build 2 calibrated variants, and pause at Stage 4.
- **Mode 2 — Benchmark Explore (`explore`, default):** Scout `3–5` distinct cross-category benchmarks -> **Stage 2.5 `--ref-board` Direction Funnel** (`3–5 -> 1–2` directions or 3-layer remix recipes) -> deep two-step craft + deterministic Chrome/Pillow audit + isolated fresh Visual Critic (`<= 2` rounds) -> Stage 4 approval gate.
- **Multi-frame series rule:** Carousels, pitch decks, multi-section pages, and Amazon A+ stacks lock a **3-Frame System Anchor Strip** first before rolling out remaining frames on approved rails.

## Five-stage workflow

```text
Stage 1: Persuasion & contract -> Audience belief shift, visual proof, mode (mimic/explore), SKU angle audit, Token Transfer Contract, taste_log
Stage 2: >=3 Refs + Funnel     -> Source >=3 varied refs -> Stage 2.5 --ref-board Direction Funnel (pick 1-2 directions or 3-layer remix recipes)
Stage 3: 3-Layer DNA & Beat-It -> Dissect Skeleton / Lighting-Material / Typography-Voice + name 1 benchmark flaw we will beat
Stage 4: Lossless Build & QA   -> Track A/B assets -> Step 4A skeleton -> Step 4B brand transmutation -> Chrome/Pillow audit + isolated critic -> HARD STOP
Stage 4.5: Surgical Steering   -> 10-phrase human steering dictionary + LOCKED/MUTATED delta board or reconciled hybrid
Stage 5: Native Delivery & Log -> Ship native format (.pptx, 300 DPI print PDF, staging web) + real-context proof + append taste_log
```

## Reference architecture (`SKILL.md <= 12.5 KB`)

- [SKILL.md](./skills/visual-benchmark-design/SKILL.md): Lean 2-mode router, 7 hard rules, and 5-stage gate index.
- [references/sourcing-playbook.md](./skills/visual-benchmark-design/references/sourcing-playbook.md): Per-platform sourcing matrix (live web, `xiaohongshu` MCP, YouTube CDN, Meta Ad Library, DTC/Amazon, App Store, Deck archives, `The Dieline` / `Fonts In Use`) and winner filters.
- [references/surfaces.md](./skills/visual-benchmark-design/references/surfaces.md): Un-conflated format contracts (`desktop`, `mobile`, `youtube-thumb`, native `.pptx`, `portrait-3x4`, `amazon-main`, `aplus-hero`/`aplus-banner`, `a4-print-300dpi`) and Master-Rail Blueprint.
- [references/soul-rubric.md](./skills/visual-benchmark-design/references/soul-rubric.md): 3 orthogonal layers mapped to 7 DNA axes, domain craft modules, and 7-gate QA with Beat-It and bounded critic protocol.
- [references/calibration-examples.md](./skills/visual-benchmark-design/references/calibration-examples.md): Trigger boundaries, quantified Stage 3 exemplars, 3-layer remix + Beat-It examples, and 8 named Stage 4 anti-patterns.
- [references/originality-firewall.md](./skills/visual-benchmark-design/references/originality-firewall.md): `brand-strict | brand-stretch | master-study` arbitration, cross-category quota, multi-source remix advantage, and the **2-Second Brand Blindfold Test**.
- [references/asset-compositing.md](./skills/visual-benchmark-design/references/asset-compositing.md): SKU angle audit, Track A cutout composite vs. Track B grounded relight, visible-fact prompt formula, vector/chart rules, and commercial CJK typography rules.
- [references/steering-and-revision.md](./skills/visual-benchmark-design/references/steering-and-revision.md): 10-phrase steering dictionary, `LOCKED`/`MUTATED` surgical delta boards, `benchmark_run.json`, and `.visual-benchmark/taste_log.jsonl`.

## Quick start

```bash
git clone https://github.com/edwardxuuu-precious/visual-benchmark-design-skill.git \
  ~/.gemini/config/plugins/visual-benchmark-design
cd ~/.gemini/config/plugins/visual-benchmark-design

# Install across Antigravity, Codex, and Claude Code
./install.sh --all

# Run the full regression and self-test suite (Python 3.9+ and Pillow)
python3 skills/visual-benchmark-design/scripts/verify_all.py
```

### Core CLI commands (`compose_side_by_side.py`)

```bash
# Stage 2.5: Fast Reference Direction Board (cut 3-5 varied refs down to 1-2 winners/remixes)
python3 skills/visual-benchmark-design/scripts/compose_side_by_side.py \
  --ref-board \
  --inputs refs/ref_a.png refs/ref_b.png refs/ref_c.png \
  --labels "REF A | Dark Monolith" "REF B | Warm Editorial" "REF C | Technical Macro" \
  --title "Stage 2.5 Direction Funnel — Pick 1-2 Directions or Mix Layers" \
  --out boards/direction_board.png

# Stage 4: Render HTML via ephemeral local HTTP server with broken-img/font/overflow audit,
# preserve full-res PNG, save telemetry JSON, and output compact squint/grayscale/180px diagnostic strip
python3 skills/visual-benchmark-design/scripts/compose_side_by_side.py \
  --preset portrait-3x4 \
  --safe-zone xhs \
  --ref refs/ref_a.png \
  --html option_a.html \
  --save-our-png renders/option_a_full.png \
  --diagnostic boards/diag_A.png \
  --json-report reports/option_a.json \
  --ref-label "REF | Editorial Anchor" \
  --our-label "OUR | Remix A (Beat-It Typography)" \
  --out boards/pair_A.png

# Multi-frame 3-card anchor strip & Amazon A+ zero-gap vertical stitch
python3 skills/visual-benchmark-design/scripts/compose_side_by_side.py \
  --series-strip --ref-inputs r1.png r2.png r3.png --our-inputs o1.png o2.png o3.png --out boards/series.png

python3 skills/visual-benchmark-design/scripts/compose_side_by_side.py \
  --vertical-stitch --inputs m1.png m2.png m3.png --out boards/aplus_stack.png
```

## License

[MIT](./LICENSE)

# Visual Benchmark Design (`visual-benchmark-design`)

English | [简体中文](./README.zh-CN.md)

[![CI](https://github.com/edwardxuuu-precious/visual-benchmark-design-skill/actions/workflows/ci.yml/badge.svg)](https://github.com/edwardxuuu-precious/visual-benchmark-design-skill/actions/workflows/ci.yml)
![Version](https://img.shields.io/badge/version-2.2.0-blue)
![Python](https://img.shields.io/badge/python-%3E%3D3.9-brightgreen)
![License](https://img.shields.io/badge/license-MIT-lightgrey)

A visual-first benchmarking, structural imitation, and creative synthesis skill for AI agents across **Google Antigravity**, **OpenAI Codex**, and **Claude Code**. Works across website sections, landing pages, mobile/web app UI, product photography, e-commerce main and A+ images, ad creatives, posters, social covers and carousels (Xiaohongshu, YouTube thumbnails, Instagram), editable pitch decks, packaging, and brand systems.

## Core design philosophy (v2.2)

1. **Persuasion before aesthetics:** Lock audience skepticism, belief shift, and the concrete visual proof object *before* hunting references.
2. **Minimum 3 stylistically varied, strictly same-section references:** Every reference in the `>= 3` set must share the exact same `section_archetype` and functional UI slots (e.g., Buy-Box PDP vs. Brand Editorial Hero — never mix categories). Even in `mimic` mode when you bring 1–2 favorites, top up with cross-category same-section refs to `>= 3`.
3. **Direct-to-render Stage 4 gallery (one high-value human gate):** Instead of pausing on raw screenshots of other brands and asking you to imagine how your section might look, the agent internally synthesizes `2–3` distinct directions / **3-layer remix recipes**, builds and audits **actual rendered candidates of your own section**, runs an isolated blind Visual Critic, and presents your finished options side-by-side at Stage 4. (Raw `--ref-board` preview pause is opt-in only.)
4. **Critique and beat the benchmark:** Every adaptation explicitly names one weakness or compromise in the benchmark and beats it for our product truth and channel.
5. **Two-step lossless build:** Reconstruct clean structural skeleton proportions first, then transmute 100% into real brand assets, licensed fonts, verified copy, and originality safeguards.
6. **Optional taste and outcome memory:** Read/append lightweight precedents in `.visual-benchmark/taste_log.jsonl` so the workflow learns your likes, allergies, and real CTR/conversion winners over time.

## Two clear modes plus an exclusion gate

- **Skip (Exclusion Gate):** Mechanically specified CSS/px/hex/copy/date edits, batch crops/WebP conversions, finalized pixel-exact Figma handoffs, adding identical items inside a repeating grid, internal admin CRUD UI, internal analytical/technical diagrams, CLI/ASCII banners, or standalone micro-icon packs.
- **Mode 1 — Targeted Mimic (`mimic`):** Start from user-supplied positive non-competitor references (always topping up 1–2 refs with cross-category same-section non-competitor refs to `>= 3`), build 2 calibrated variants, and pause at Stage 4.
- **Mode 2 — Benchmark Explore (`explore`, default):** Scout `3–5` strictly same-section cross-category benchmarks -> internally synthesize `2–3` distinct directions or 3-layer remix recipes -> directly render actual section candidates + Chrome/Pillow audit + isolated blind Visual Critic (`<= 2` rounds) -> single Stage 4 approval gate.
- **Multi-frame series rule:** Carousels, pitch decks, and multi-section pages lock a **Representative Archetype Anchor Strip** covering every distinct slot before rolling out remaining frames (audited via `--render-only` + `--series-strip`); Amazon A+ stacks validate every real adjacent seam (`1->2->...->N`) via `--vertical-stitch --strict-aspect`.

## Five-stage workflow

```text
Stage 1: Persuasion & contract -> Audience belief shift, visual proof, exact section_archetype + slots, SKU angle audit, Token Transfer Contract, taste_log
Stage 2: Same-Section Refs     -> Source >=3 varied refs passing exact section_archetype parity -> internal 3-layer remix synthesis (no forced raw-ref pause)
Stage 3: 3-Layer DNA & Beat-It -> Dissect Skeleton / Lighting-Material / Typography-Voice + name 1 benchmark flaw we will beat
Stage 4: Lossless Build & QA   -> Track A/B assets -> Step 4A skeleton -> Step 4B brand transmutation -> Chrome/Pillow audit + blind critic -> HARD STOP (our rendered options first)
Stage 4.5: Surgical Steering   -> 10-phrase human steering dictionary + LOCKED/MUTATED delta board or reconciled hybrid
Stage 5: Native Delivery & Log -> Ship native format (.pptx, 300 DPI print PDF, responsive staging web) + real-context proof + append taste_log
```

## Reference architecture (`SKILL.md <= 12.5 KB`)

- [SKILL.md](./skills/visual-benchmark-design/SKILL.md): Lean 2-mode router, 7 hard rules, and 5-stage gate index.
- [references/sourcing-playbook.md](./skills/visual-benchmark-design/references/sourcing-playbook.md): Per-platform sourcing matrix (live web, `xiaohongshu` MCP, YouTube CDN, Meta Ad Library, DTC/Amazon, App Store, Deck archives, `The Dieline` / `Fonts In Use`) and winner filters.
- [references/surfaces.md](./skills/visual-benchmark-design/references/surfaces.md): Un-conflated format contracts (`desktop`, `tablet`, `mobile`, `youtube-thumb`, `og-card`, `email-header`, native `.pptx`, `portrait-3x4`, `story`/`reels`, `amazon-main`, `aplus-hero`/`aplus-banner`/`aplus-std`, `a4-print-300dpi`) and Master-Rail Blueprint.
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

# Stage 5: Standalone audited HTML->PNG render for remaining series slides (no dummy --ref needed)
python3 skills/visual-benchmark-design/scripts/compose_side_by_side.py \
  --render-only --preset portrait-3x4 --html slide_04.html --out renders/slide_04.png --json-report reports/slide_04.json

# Multi-frame anchor strip (--ref-inputs optional for 3-layer remixes) & Amazon A+ zero-gap vertical stitch
python3 skills/visual-benchmark-design/scripts/compose_side_by_side.py \
  --series-strip --safe-zone xhs --our-inputs o1.png o2.png o3.png --out boards/series.png

python3 skills/visual-benchmark-design/scripts/compose_side_by_side.py \
  --vertical-stitch --strict-aspect --inputs m1.png m2.png m3.png --out boards/aplus_stack.png
```

## License

[MIT](./LICENSE)

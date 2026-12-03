# Visual Benchmark Design (`visual-benchmark-design`)

English | [简体中文](./README.zh-CN.md)

[![CI](https://github.com/edwardxuuu-precious/visual-benchmark-design-skill/actions/workflows/ci.yml/badge.svg)](https://github.com/edwardxuuu-precious/visual-benchmark-design-skill/actions/workflows/ci.yml)
![Version](https://img.shields.io/badge/version-3.1.0-blue)
![Python](https://img.shields.io/badge/python-%3E%3D3.9-brightgreen)
![License](https://img.shields.io/badge/license-MIT-lightgrey)

A visual-first benchmarking, structural imitation, and creative synthesis skill for AI agents across **Google Antigravity**, **OpenAI Codex**, and **Claude Code**. Works across website sections, PDPs, landing pages, customer-facing app UI, product photography, Amazon main/A+, ad creatives, posters, social covers and carousels (Xiaohongshu, YouTube thumbnails, Instagram, Reels), editable pitch decks, packaging, and brand systems.

## Core design philosophy (v3.0 — 4-Level Progressive Disclosure)

1. **Token-lean progressive disclosure (`SKILL.md <= 6.5 KB`):** Instead of dumping 14 surfaces and every QA/revision playbook into context upfront, `SKILL.md` acts as a lean `~1,600-token` router with an explicit **Lazy-Load Routing Table**. Each run loads **only 1 of 4 Domain Packs**, loads `craft-and-firewall.md` only at Stage 3, keeps `critic-checklist.md` strictly inside the disposable Stage 4 Blind Critic subagent (`0` main-thread tokens), and skips `asset-compositing.md` / `steering-and-revision.md` whenever unused (**~75–80% text-token savings**).
2. **Persuasion & exact section archetype first:** Lock audience skepticism, belief shift, visual proof, and exact `section_archetype` + functional UI slots before scouting; scaffold `benchmark_run.json` and read `.visual-benchmark/taste_log.jsonl` directly via `--init-run`.
3. **Minimum 3 stylistically varied, strictly same-section references:** Every reference in the `>= 3` set must share the exact same `section_archetype` (e.g., Buy-Box PDP vs. Brand Editorial Hero — never mix categories).
4. **Direct-to-render Stage 4 gallery:** Internally synthesize `2–3` distinct directions / **3-layer remix recipes**, build and audit **actual rendered candidates of your own section**, run an isolated blind Visual Critic, and present your finished options side-by-side at Stage 4 (raw `--ref-board` preview pause is opt-in only).
5. **Two-step lossless build + Beat-It transcendence:** Reconstruct clean structural proportions first, transmute 100% into real brand assets, licensed fonts, verified copy, and originality safeguards, and explicitly beat 1 flaw in each benchmark.
6. **Optional taste and outcome memory:** Persist lightweight precedents in `.visual-benchmark/taste_log.jsonl` so future runs remember approved traits, allergies, and real-world conversion outcomes.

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

## Progressive-disclosure architecture (`SKILL.md <= 6.5 KB`)

- [SKILL.md](./skills/visual-benchmark-design/SKILL.md): Lean 2-mode router, 6 hard rules, 5-stage gate spine, and strict Lazy-Load Routing Table (`<= 6.5 KB`).
- **4 Self-Contained Domain Packs (load ONLY 1 matching target surface):**
  - [references/domains/web-and-app.md](./skills/visual-benchmark-design/references/domains/web-and-app.md): Web sections, PDPs, landing pages, dense SaaS dashboards, mobile app UI, OG cards & email headers.
  - [references/domains/social-and-video.md](./skills/visual-benchmark-design/references/domains/social-and-video.md): Xiaohongshu (`xiaohongshu` MCP), YouTube thumbnails, Instagram 4:5, Reels/TikTok/Remotion 9:16, digital posters & paid ads.
  - [references/domains/ecommerce-and-photo.md](./skills/visual-benchmark-design/references/domains/ecommerce-and-photo.md): Amazon Main (`#FFFFFF` + `>=85%`), Amazon A+ (`970px` / `1464px` `--vertical-stitch`), Shopify tiles & product photography.
  - [references/domains/decks-and-print.md](./skills/visual-benchmark-design/references/domains/decks-and-print.md): Editable `.pptx` pitch decks (`Render-Native-Early`), 300 DPI print posters, packaging dielines (`0` competitors) & brand systems.
- **4 Role / Trigger-Scoped Specialist Modules (0 tokens until triggered):**
  - [references/craft-and-firewall.md](./skills/visual-benchmark-design/references/craft-and-firewall.md): Stage 3 — 3-layer visual DNA, 7 quantified axes, Beat-It rules, Token Transfer Contract & Originality Firewall.
  - [references/critic-checklist.md](./skills/visual-benchmark-design/references/critic-checklist.md): Stage 4 **Blind Critic Subagent ONLY** — 7 QA gates, 2-Second Brand Blindfold Test & 8 anti-patterns (`0` main-thread tokens).
  - [references/asset-compositing.md](./skills/visual-benchmark-design/references/asset-compositing.md): Loaded ONLY when generating/relighting/compositing new photos or CJK/vector charts.
  - [references/steering-and-revision.md](./skills/visual-benchmark-design/references/steering-and-revision.md): Loaded ONLY at Stage 4.5 when the user requests surgical revisions or hybrid splices.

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
# Stage 1: Cache a verified ref locally for instant reuse, then initialize run + check taste_log/ref_cache
python3 skills/visual-benchmark-design/scripts/compose_side_by_side.py \
  --cache-ref refs/bo_pdp.png --section-archetype transactional-hardware-buy-box-pdp \
  --ref-label "B&O Split PDP" --ref-url "https://www.bang-olufsen.com/en/us/speakers/beosound-a1"

python3 skills/visual-benchmark-design/scripts/compose_side_by_side.py \
  --init-run scratch/my_pdp_run --mode explore --surface desktop \
  --section-archetype transactional-hardware-buy-box-pdp --transfer-contract brand-strict

# Stage 5: Single-command 3-viewport responsive proof sheet (1440 / 900 / 390px with strict horizontal-overflow checks)
python3 skills/visual-benchmark-design/scripts/compose_side_by_side.py \
  --responsive-sheet --html deliverable/section.html \
  --title "Responsive Proof (1440 / 900 / 390)" --out boards/responsive_3vp.png

# Stage 4: Showcase our rendered options side-by-side (or opt-in ref board)
python3 skills/visual-benchmark-design/scripts/compose_side_by_side.py \
  --ref-board \
  --inputs renders/option_a.png renders/option_b.png renders/option_c.png \
  --labels "OPTION A | Calm Split" "OPTION B | 3-Angle Bento" "OPTION C | Warm Travertine" \
  --title "Rendered Candidates — Pick Winner or Request Hybrid" \
  --out boards/our_options_showcase.png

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

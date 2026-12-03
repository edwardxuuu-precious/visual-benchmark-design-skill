---
name: visual-benchmark-design
description: >-
  Visual-first benchmarking, structural imitation, and creative synthesis for high-impact visuals:
  web sections/PDPs, landing pages, app UI, product photos, Amazon main/A+, ads, social covers/carousels
  (Xiaohongshu, YouTube, IG, Reels), posters, pitch decks, and packaging. Use when designing,
  redesigning, imitating a style, flipping light/dark polarity, or lifting subjective craft. Do NOT use
  for exact px/hex/copy/date edits, batch resize/WebP, 1:1 Figma handoffs, identical grid additions,
  internal admin CRUD/diagrams, CLI ASCII, or micro-icon packs.
---

# Visual Benchmark Design

## Strict progressive loading (Token Hygiene)

**Never preload all reference files and never read `scripts/*.py` source code** (run `--help` / `--list-presets`). Load **ONLY** what the active task/stage requires:

| Stage / Trigger | Load ONLY This File | Skip When |
| :--- | :--- | :--- |
| **Stage 1–2 (Pick 1 Domain Pack)** | • Web/PDP/SaaS/App/OG/Email -> [web-and-app.md](./references/domains/web-and-app.md)<br>• XHS/YouTube/IG/Reels/Poster/Ads -> [social-and-video.md](./references/domains/social-and-video.md)<br>• Amazon Main/A+/Shopify/Photo -> [ecommerce-and-photo.md](./references/domains/ecommerce-and-photo.md)<br>• `.pptx`/Print/Packaging/Brand -> [decks-and-print.md](./references/domains/decks-and-print.md) | Never load the other 3 packs |
| **Stage 3 (DNA & Firewall)** | [craft-and-firewall.md](./references/craft-and-firewall.md) | Until Stage 3 (or clone refusal) |
| **Stage 4 (Photo/CJK/Chart)** | [asset-compositing.md](./references/asset-compositing.md) | **Skip** for pure UI or ready photos |
| **Stage 4 (Critic ONLY)** | [critic-checklist.md](./references/critic-checklist.md) | **Main thread NEVER reads** — Critic only |
| **Stage 4.5 (Revisions ONLY)** | [steering-and-revision.md](./references/steering-and-revision.md) | **Skip** on happy path (`--init-run` handles Stage 1) |

## Scope exclusion and 2-mode router

- **Skip:** Frontmatter exclusions (mechanical edits, approved template fills, 1:1 Figma handoffs, internal CRUD/diagrams). **Trigger** on subjective uplift, polarity flips (`light <-> dark`), column reflows, customer-facing charts, and digital posters.
- **Mode 1 (`mimic`):** User gives `>= 1` positive non-competitor ref (or 1 named layout). Top up with cross-category **same-section** refs to `>= 3` varied refs; never copy a competitor skeleton in Step 4A. Builds 2 variants -> Stage 4 gate.
- **Mode 2 (`explore`, default):** 0-to-1, redesigns, own "before" shots, "beat this competitor", wireframes (Layer 1), mood mashups, or anti-references (log hated links as allergies; never count toward `>= 3`). Scout `3–5` same-section cross-category refs -> synthesize `2–3` directions internally -> render candidates -> Stage 4 gate.
- **Multi-frame series:** Lock a **Representative Archetype Anchor Strip** covering every slot (`--series-strip`) before Stage 5 (`--render-only` + `--series-strip`). Amazon A+ validates real seams via `--vertical-stitch --strict-aspect`.

## Hard rules

1. **No live writes before approval.** Never overwrite live templates or ship final packs unapproved. **Autonomous (`/goal`, "don't ask", "1 quick draft"):** skip pauses, let the Blind Critic pick, write **only to staging**, leave gallery for review.
2. **Same-section parity & `>= 3` floor.** All `>= 3` refs MUST match the exact `section_archetype` & slots (never mix editorial heroes into a Buy-Box PDP set).
3. **Asset, font & fact truth.** Match lighting polarity & real SKU geometry; licensed fonts, verified copy, real tokens only.
4. **Inspect visuals & guard vision tokens.** Never show uninspected outputs. Prefer composite boards (`--ref-board`/`--contact-sheet`) in main thread; delegate per-option `pair`/`diag`/SKU pixel checks to the Blind Critic.
5. **No bypassing walls.** Dismiss cookie/age modals only; never solve CAPTCHAs, Turnstile, or login paywalls.
6. **Originality firewall & native formats.** Refuse competitor pixel-cloning; redirect to cross-category synthesis (`<= 1` competitor for IA; `0` packaging/identity). Ship native editable formats (`.pptx`, Remotion, 300 DPI vector print).

## 5-stage workflow

1. **Stage 1 — Persuasion, section contract & init:** Lock audience state, belief shift, visual proof, `mode`, `scope`, **`section_archetype` + slots**, Token Contract (`brand-strict | brand-stretch | master-study`), SKU angles, and red lines. Load **1 Domain Pack**; run `compose_side_by_side.py --init-run <dir>` to scaffold `benchmark_run.json`, read `taste_log.jsonl`, and check cached same-section refs (`--cache-ref`).
2. **Stage 2 — Same-section scouting & internal synthesis:** Source `>= 3` varied refs passing `section_archetype` parity, copy-load (`±50%`), silhouette fit, and competitor cap (reuse verified cached refs when available); inspect via `read_file`. **Do NOT pause on raw other-brand screenshots by default** — synthesize `2–3` directions / 3-layer remixes + Beat-It targets internally and enter Stage 3–4 *(pause on raw `--ref-board` ONLY if asked or before costly custom shoots)*.
3. **Stage 3 — 3-layer DNA & Beat-It:** Load `craft-and-firewall.md`. Quantify Skeleton/IA, Lighting/Material, Typography/Voice, and 1 Beat-It upgrade inside Layer-1 budget.
4. **Stage 4 — Build, audit, blind critic & HARD STOP:** Load `asset-compositing.md` *only if* creating/relighting photos or CJK/charts. Build **Step 4A** skeleton -> **Step 4B** brand transmutation & Beat-It *(skip HTML 4A for `.pptx`/print)*. Run `compose_side_by_side.py` (`--preset`, `--save-our-png`, `--json-report`, `--safe-zone`, `--diagnostic`, `--ref-board` of our options, `--contact-sheet` of `REF | OUR`); fix broken images, missing fonts, 404s, overflows, or aspect/Amazon errors. Dispatch **isolated Blind Critic** (`<= 2` rounds, reading `critic-checklist.md` + images + facts; zero author history). **HARD STOP** *(unless autonomous)*: show **our rendered options first**, then `REF | OUR` overview + decision table.
   - **Stage 4.5 (Revisions/hybrids only):** Load `steering-and-revision.md`, declare `LOCKED`/`MUTATED`, verify `Before vs. After` delta board via `read_file`.
5. **Stage 5 — Native delivery, proof & taste log:** Finish responsive (`--responsive-sheet` for `1440/900/390px`) or remaining frames (`--render-only` + `--series-strip`/`--vertical-stitch`), ship staging files, run compliance checks, inspect proofs via `read_file`, update `benchmark_run.json`, append 1 line to `.visual-benchmark/taste_log.jsonl`.

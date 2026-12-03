---
name: visual-benchmark-design
description: >-
  Visual-first benchmarking, structural imitation, and creative synthesis workflow for high-impact visual deliverables:
  website sections, landing pages, customer-facing app UI, product photography, e-commerce main and A+ images,
  ad creatives, email headers, OG cards, comparison visuals, posters (print and digital), social covers and carousels
  (Xiaohongshu, YouTube thumbnails, Instagram, Reels), pitch decks, packaging, and brand visuals.
  Use when designing, redesigning, benchmarking, imitating a style, flipping luminance polarity (light/dark),
  or lifting subjective visual craft. Do NOT use for mechanically specified CSS/px/hex/copy/date edits,
  batch resizing/WebP conversion, finalized pixel-exact Figma handoffs, adding identical items to a repeating grid,
  internal admin CRUD UI, internal analytical plots/technical diagrams, CLI/ASCII banners, or standalone micro-icon packs.
---

# Visual Benchmark Design

Never jump straight into production code, final asset export, or blind image generation for a high-impact visual deliverable. Think from persuasion first, ground every decision in at least 3 stylistically varied **same-section-type** references, synthesize directions internally and render actual candidates of our own section before asking the user to pick, transfer structure without losing tension, and beat each benchmark's weak spot for our brand.

## Scope exclusion and 2-mode router

First check whether this skill applies, then pick **one of two modes**:

- **Skip (do not invoke):** Mechanically specified edits (exact px/hex/copy/date/bugfix/format conversion), adding an identical card inside an unchanged repeating grid, filling an already-approved user-owned/internal template, finalized pixel-exact Figma handoffs (zero open visual decisions), internal admin CRUD UI, internal technical/analytical diagrams, CLI/ASCII banners, or standalone micro-icon packs. **Trigger** on subjective aesthetic/hierarchy uplift ("prettier", "less cramped"), polarity flips (`light <-> dark`), column/hierarchy reflow (`3-tier -> 4-tier`), and customer-facing charts or digital posters.
- **Mode 1 — Targeted Mimic (`mimic`):** Use ONLY when the user supplies `>= 1` **positive** target style/layout reference or names 1 specific layout (e.g., "Linear Bento"). Always enforce the **`>= 3` varied same-section references floor**: keep positive non-competitor anchor(s) and top up with **cross-category non-competitor** refs of the exact same section archetype. Never run Step 4A visual-skeleton copying on a direct competitor. Directly builds 2 calibrated variants and stops at Stage 4.
- **Mode 2 — Benchmark Explore (`explore`, default):** Use for 0-to-1 design, redesigns, own "before" screenshots, "beat this competitor" baselines, low-fi wireframes (locks Layer 1 skeleton only), multi-brand mood mashups ("Apple meets Aesop"), or anti-references (log hated links as Stage 1 allergies; never count them toward `>= 3` positive refs). Scout `3–5` strictly same-section cross-category benchmarks -> internally synthesize `2–3` distinct directions / 3-layer remix recipes -> **directly render actual candidates of our section** -> Stage 4 approval gate.

**Multi-frame series rule (both modes):** For carousels, decks, and multi-section pages, lock a **Representative Archetype Anchor Strip** covering every distinct slot (e.g., Cover + Core Content + Primary Data/Diagram + Closer) via `--series-strip` before rolling out remaining frames; verify ALL Stage 5 remaining frames via `--series-strip` + HTML audit. For Amazon A+ vertical stacks, verify real adjacent seams (`1->2->...->N`) with `--vertical-stitch`.

## Hard rules

1. **No live production writes before visual approval.** Never overwrite live production templates or ship final campaign packs before the user approves a rendered candidate or reconciled hybrid. **Autonomous / single-draft exception:** In explicit autonomous/no-pause or single-draft runs (e.g., `/goal`, "don't ask", "1 quick draft"), skip human pauses, let the isolated Visual Critic pick the winner (or 1 requested draft) and lock the Anchor Strip, write **only to an isolated staging/draft path**, and leave the comparison gallery for post-run review.
2. **No single-reference myopia & no section-category mixing.** Always ground open visual decisions in `>= 3` stylistically varied references that share the **exact same `section_archetype` and functional slots** (never mix editorial marketing heroes into a transactional Buy-Box PDP set).
3. **No lazy asset recycling.** Never paste one generic photo across mismatched lighting polarities. Follow [references/asset-compositing.md](./references/asset-compositing.md).
4. **No uninspected visuals.** Inspect every benchmark, generated asset, direction board, and comparison board via `read_file` before presenting.
5. **No placeholder slop.** Use the real SKU/subject, licensed brand fonts, verified copy, and real tokens.
6. **No bypassing access walls.** Dismiss normal cookie/age modals only. Never solve CAPTCHAs, Turnstile, or login paywalls; follow [references/sourcing-playbook.md](./references/sourcing-playbook.md).
7. **Originality firewall, SKU lock, and native formats.** If asked to pixel-clone a competitor's trade dress, **refuse direct cloning**, note trade-dress risk, and offer cross-category structural synthesis (`>= 3` refs, max 1 competitor for IA only; 0 for packaging/identity) + brand transmutation ([references/originality-firewall.md](./references/originality-firewall.md)). Lock physical SKU geometry, and deliver native editable formats (`.pptx`, Remotion/video, 300 DPI vector print masters) instead of HTML/PNG dead ends ([references/surfaces.md](./references/surfaces.md)).

## Stage 1. Persuasion core, surface contract, and taste memory

1. **Persuasion core:** Lock audience state, belief shift (`Old Doubt -> New Belief`), and concrete visual proof before scouting. When copy/proof are locked (pure lighting/format `mimic` or `master-study`), preserve copy verbatim.
2. **Mode, section archetype & surface contract:** Declare `mimic`/`explore`, `single-frame`/`multi-frame-series`, exact **`section_archetype` + required functional slots** (e.g., Buy-Box PDP = gallery + selector + price + CTA + specs), and preset/safe-zone/native format from [references/surfaces.md](./references/surfaces.md) (never route digital posters to `a4-print-300dpi` CMYK).
3. **Brand baseline & SKU angle audit:** Ground-truth images (observed angles only), licensed fonts, tokens, verified facts, and compliance red lines.
4. **Token transfer contract:** Choose `brand-strict`, `brand-stretch`, or `master-study` ([references/originality-firewall.md](./references/originality-firewall.md)); under `brand-strict`, filter refs for compatibility.
5. **Taste memory:** Read `.visual-benchmark/taste_log.jsonl` if present, and initialize `benchmark_run.json` ([references/steering-and-revision.md](./references/steering-and-revision.md)).

## Stage 2. Acquire >=3 same-section varied references and synthesize directions

1. **Same-section admission gate:** Source `>= 3` stylistically varied refs via [references/sourcing-playbook.md](./references/sourcing-playbook.md). Every ref MUST pass: **exact `section_archetype` & functional-slot parity** (reject category mixing like editorial heroes in a Buy-Box PDP set), shipped pedigree, copy-load fit (`±50%`), silhouette/angle fit, and global competitor cap (`<= 1` direct competitor for IA only; `0` for packaging/identity). Inspect all refs via `read_file`.
2. **Stage 2.5 — Internal synthesis (default) vs. opt-in ref preview:** Do **NOT** pause on raw other-brand screenshots by default — users judge rendered designs of their own section. Internally map each ref's borrowable layer + Beat-It flaw, pick `2–3` distinct directions / 3-layer remix recipes, and proceed straight to Stage 3–4. Pause on a raw `--ref-board` **only** if explicitly requested or before costly custom photo/3D shoots with ambiguous art direction.

## Stage 3. Three-layer DNA deconstruction and Beat-It target

Dissect each selected direction across **3 orthogonal layers** ([references/soul-rubric.md](./references/soul-rubric.md), [references/calibration-examples.md](./references/calibration-examples.md)):

1. **Skeleton & IA:** Grid rails, reading order, whitespace `%`, subject footprint `%`, region/text budget, omissions.
2. **Lighting, backdrop & material:** Luminance polarity, studio light direction, shadow grounding, depth grammar, neutral temperature.
3. **Typography & brand voice:** Typeface pairing, scale jump, tracking/leading, accent `%` cap, role-to-role brand mapping.
4. **Beat-It target:** Name 1 benchmark flaw we deliberately improve within the Stage 3 Layer-1 budget (never bolt clutter on ad hoc in Stage 4). Extract live CSS tokens for web refs; write a Master-Rail Blueprint for multi-frame series.

## Stage 4. Two-step lossless build, deep craft polish, and approval gate

1. **Soul-matched assets:** Follow [references/asset-compositing.md](./references/asset-compositing.md) (Track A pixel-locked composite vs. Track B grounded relight + 100% geometry check; sparse-SKU/tutorial protocols when raw photos are limited).
2. **Two-step lossless build:**
   - **Step 4A (Skeleton Fidelity Pass):** For HTML/UI/poster layouts using a non-competitor skeleton ref, build exact parameterized grid/type/contrast geometry first. *(Skip HTML Step 4A for `Render-Native-Early` `.pptx` and vector print masters — build master rails natively.)*
   - **Step 4B (Brand Transmutation & Beat-It):** Swap 100% into real SKU assets, licensed fonts, verified copy, translated brand tokens, Beat-It upgrade, and originality differentiators. (For `.pptx`, convert via `soffice --headless --convert-to pdf` + `pdftoppm -png -scale-to-x 1920` -> `--our-png`.)
3. **Compose boards & run deterministic audits:** Run [scripts/compose_side_by_side.py](./scripts/compose_side_by_side.py) with matching `--preset`, `--save-our-png` (or `--render-only` for standalone audited HTML slides), `--json-report`, `--safe-zone`, `--allow-scroll` (scrollable dashboards), `--diagnostic` (covers/thumbnails/ads/main images), `--series-strip` (`--our-inputs` alone allowed for remixes), `--vertical-stitch` (Amazon A+), and `--contact-sheet`. Fix all broken images, missing fonts, HTTP 404s, overflows, or aspect/Amazon-main errors.
4. **Bounded isolated Visual Critic (`<= 2` rounds):** Dispatch an isolated fresh Visual Critic subagent (images + rubric only, zero author history) on Stage 4 candidates against the 7 gates in [references/soul-rubric.md](./references/soul-rubric.md) (including 2-Second Brand Blindfold Test and 8 Anti-Patterns).
5. **Present concise gallery and HARD STOP** *(unless autonomous per Hard Rule #1)*: Show **our actual rendered candidates side-by-side FIRST** (`--ref-board` of our `2–3` options), plus 1 `--contact-sheet` of `REF | OUR` pair boards (and `--series-strip`/`--vertical-stitch`), a compact decision table (`Option | Matched Ref Archetype | Beat-It Upgrade | Trade-off`), and individual full-res PNGs.

### Stage 4.5. Surgical steering and hybrid gate

Translate user feedback via [references/steering-and-revision.md](./references/steering-and-revision.md), declare `LOCKED` vs. `MUTATED`, render a `Before vs. After` delta board (or reconciled hybrid PNG), inspect via `read_file`, and confirm before Stage 5.

## Stage 5. Native delivery, real-context proof, and taste memory capture

1. Complete interactive states, remaining series frames (audited via `--render-only` + `--series-strip`/`--vertical-stitch`), or responsive variants, and optimize media weight.
2. Ship native deliverables (staging web code, editable `.pptx`, Remotion `.tsx`/`.mp4`, 300 DPI vector print masters + pre-press spec) and run compliance checks.
3. Verify in real viewing context via `read_file`, update `benchmark_run.json` (`decision.winner`, `selected_recipes[].visual_hypothesis`, `retro.human_revision_cause`), and append 1 precedent line to `.visual-benchmark/taste_log.jsonl` when in a persistent workspace.

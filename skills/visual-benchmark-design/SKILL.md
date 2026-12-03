---
name: visual-benchmark-design
description: >-
  Visual-first benchmarking, structural imitation, and creative synthesis workflow for high-impact visual deliverables:
  website sections, landing pages, web or mobile app UI, product photography, e-commerce main and A+ images,
  ad creatives, posters, social covers and carousels (Xiaohongshu, YouTube thumbnails, Instagram),
  pitch decks, packaging, and brand visuals. Use when designing, redesigning, benchmarking, or imitating
  a visual reference or style. Do NOT use for minor CSS/color/spacing tweaks, copy or date edits,
  batch resizing or format conversion, internal technical diagrams, or items strictly following a locked template.
---

# Visual Benchmark Design

Never jump straight into production code, final asset export, or blind image generation for a high-impact visual deliverable. Think from persuasion first, collect at least 3 stylistically varied benchmarks, cut directions cheaply before deep craft polish, transfer visual structure cleanly without losing tension, and beat each benchmark's weak spot for our own brand.

## Scope exclusion and 2-mode router

First check whether this skill applies, then pick **one of two modes**:

- **Skip (do not invoke):** Minor CSS/spacing fixes, single color swaps, copy/date updates, batch crop/WebP conversions, technical flowcharts, or adding an item inside an already locked template.
- **Mode 1 — Targeted Mimic (`mimic`):** Use when the user supplies target references or names an exact style. **Minimum 3 references floor:** if the user brings only 1–2 images (and did not explicitly ask to pixel-match one locked template), keep them as anchors and top up to **at least 3 same-job references with slight stylistic variation** so systematic grammar separates from one-off quirks. Produce 2 calibrated variants (for example, Strict Structural Transfer vs. Brand-Balanced Remix).
- **Mode 2 — Benchmark Explore (`explore`, default):** Use when designing 0-to-1 or redesigning without fixed references. Scout **3 to 5 top-tier references** solving the same persuasion job with genuinely distinct styles (following the cross-category quota). Run a fast **Stage 2.5 Direction Funnel** (`3–5 -> 1–2` surviving directions or 3-layer remix recipes) *before* expensive asset synthesis and polish.

**Multi-frame series rule (both modes):** For carousels, pitch decks, multi-section pages, and Amazon A+ stacks, lock a **3-Frame System Anchor Strip** (Cover/Hero + Core Content + Closer) before rolling out remaining frames on approved rails with zero extra scouting.

## Hard rules

1. **No production work before visual approval.** Do not edit production UI templates, overwrite live assets, or export final campaign packs until the user approves a rendered visual candidate or reconciled hybrid.
2. **No single-reference myopia.** Always ground visual decisions on `>= 3` strong same-job references with stylistic variation (unless the user explicitly locks 1 exact template).
3. **No lazy asset recycling.** Never paste one generic photo across mismatched lighting polarities. Follow [references/asset-compositing.md](./references/asset-compositing.md).
4. **No uninspected visuals.** Inspect every benchmark, generated asset, direction board, and final comparison board via `read_file` before presenting.
5. **No placeholder slop.** Candidate builds use the real SKU/subject, licensed brand fonts, verified copy, and real tokens.
6. **No bypassing access walls.** Dismiss normal cookie/age modals only. Never solve CAPTCHAs, Turnstile, or login paywalls; follow [references/sourcing-playbook.md](./references/sourcing-playbook.md).
7. **Originality firewall, SKU lock, and native formats.** Decompose and remix mechanics rather than cloning one competitor's trade dress ([references/originality-firewall.md](./references/originality-firewall.md)). Lock physical SKU geometry, and deliver native editable formats (`.pptx`, 300 DPI CMYK/vector print) rather than HTML/PNG dead ends ([references/surfaces.md](./references/surfaces.md)).

## Stage 1. Persuasion core, surface contract, and taste memory

Before scouting any visual form, lock five brief items:

1. **Persuasion core (rhetoric before aesthetics):**
   - **Audience state & belief shift:** Who is looking (cold feed scroller, skeptical B2B buyer, warm customer) and what exact shift must occur (`Old Doubt -> New Belief`)?
   - **Concrete visual proof:** What visible evidence carries that shift (hardware cutaway, macro material craft, scale-in-hand, before/after contrast, single data spike)? Scout references that match this **proof mechanism**, not merely the same section name.
2. **Mode, scope & surface contract:** Choose `mimic` or `explore`, `single-frame` or `multi-frame-series`, and the exact preset, safe zones, and native format from [references/surfaces.md](./references/surfaces.md).
3. **Brand baseline & SKU angle audit:** Ground-truth product images (listing observed camera angles so Stage 2 never scouts unshootable views), licensed fonts, color/radius tokens, verified facts, and compliance red lines.
4. **Token transfer contract:** Choose `brand-strict`, `brand-stretch`, or `master-study` from [references/originality-firewall.md](./references/originality-firewall.md).
5. **Taste memory check:** If `.visual-benchmark/taste_log.jsonl` exists in the workspace, read past approved traits, rejected allergies, and winning archetypes before designing. Initialize `benchmark_run.json` ([references/steering-and-revision.md](./references/steering-and-revision.md)).

## Stage 2. Acquire >=3 varied references and run the Direction Funnel

1. **Source `>= 3` strong, stylistically varied references** solving the Stage 1 persuasion job using [references/sourcing-playbook.md](./references/sourcing-playbook.md). Pass four admission checks: shipped pedigree, copy-load fit (`±50%`), silhouette/angle fit, and cross-category originality quota (max 1 direct competitor; 0 for packaging/brand identity). Inspect every reference via `read_file`.
2. **Stage 2.5 — Low-Cost Direction Funnel (Diamond 1: cut before deep polish):**
   - Compose 1 compact **Reference Direction Board** via `compose_side_by_side.py --ref-board` showing all `3–5` references side by side.
   - Present a crisp table naming for each reference: (a) what single layer to steal (Skeleton, Lighting/Material, or Typography), (b) **one weakness we will beat**, and (c) **2–3 proposed 3-Layer Remix Recipes** combining the strongest layers across references (each framed as a clear visual hypothesis).
   - **Fast user cut (~15s, zero image-gen burned):** Ask the user to pick **1–2 winning directions or remix recipes** to take into deep Stage 4 craft (skip this pause only if the user already specified exact targets or asked to run autonomously).

## Stage 3. Three-layer DNA deconstruction and Beat-It target

For each selected direction or remix recipe, dissect across **three orthogonal layers** (detailed metrics in [references/soul-rubric.md](./references/soul-rubric.md) and Bad-vs-Good exemplars in [references/calibration-examples.md](./references/calibration-examples.md)):

1. **Skeleton & information architecture:** Grid rails, reading order, whitespace `%`, subject footprint `%`, text-node count, and deliberate omissions.
2. **Lighting, backdrop & material physics:** Luminance polarity, studio light direction, shadow grounding, surface grain, depth grammar, and neutral temperature.
3. **Typography & brand voice:** Typeface pairing, `H1:Body` scale jump, tracking/leading tension, accent `%` cap, and role-to-role brand token mapping.
4. **Mandatory Transcendence ("Beat-It") target:** State the concrete flaw or outdated compromise in the reference(s) and exactly how our version beats it for our product truth and channel. For live web refs, extract actual computed styles; for multi-frame series, write a short Master-Rail Blueprint.

## Stage 4. Two-step lossless build, deep craft polish, and approval gate

Pour 100% of deep craft budget into the **1–2 surviving directions** from Stage 2.5:

1. **Prepare soul-matched assets.** Follow [references/asset-compositing.md](./references/asset-compositing.md): Track A (pixel-locked cutout + matched contact/cast shadow composite) for strict SKU geometry, or Track B (grounded relight/environment synthesis with request-layer reference locks and 100% geometry check).
2. **Two-step lossless build (eliminate prose-compression slop):**
   - **Step 4A (Skeleton Fidelity Pass):** For HTML/UI/poster/slide layouts, first build the clean parameterized layout skeleton (exact grid proportions, `H1:Body` scale ratios, tracking/leading, and luminance contrast) so structural tension matches the chosen skeleton reference before stylistic drift creeps in.
   - **Step 4B (Brand Transmutation & Beat-It Injection):** Replace 100% of content with our real SKU assets, licensed brand fonts, verified copy, translated brand tokens, the Stage 3 Beat-It upgrade, and originality differentiators. (For `.pptx` decks, build native `.pptx` and render via LibreOffice headless -> PNG.)
3. **Compose boards and run deterministic audits.** Run [scripts/compose_side_by_side.py](./scripts/compose_side_by_side.py) with matching `--preset`, `--save-our-png`, `--json-report`, `--safe-zone` (where applicable), and `--diagnostic` (for covers, thumbnails, and ads). Use `--series-strip` for multi-frame series and `--vertical-stitch` for Amazon A+. Fix all script-flagged broken images, missing fonts, overflow, low-res upscales, or aspect mismatches.
4. **Bounded isolated Visual Critic (`<= 2` rounds).** Audit against the 7 gates in [references/soul-rubric.md](./references/soul-rubric.md) (including the 2-Second Brand Blindfold Test, the 8 Uncanny-Valley Anti-Patterns, and Beat-It verification). Dispatch an isolated fresh Visual Critic subagent receiving only images + rubric (zero author history) to eliminate confirmation bias.
5. **Present concise gallery and HARD STOP.** Show 1 overview contact sheet (plus `--series-strip` if multi-frame), a scannable decision table (`Option | 3-Layer Remix Source | Beat-It Upgrade | Trade-off`), and individual pair boards. Stop for user approval.

### Stage 4.5. Surgical steering and hybrid gate

Translate subjective user feedback via the 10-phrase dictionary in [references/steering-and-revision.md](./references/steering-and-revision.md), declare `LOCKED` vs. `MUTATED` scope, render a `Before vs. After` delta board (or reconciled hybrid PNG), inspect via `read_file`, and confirm before Stage 5.

## Stage 5. Native delivery, real-context proof, and taste memory capture

1. Complete interactive states, remaining series frames (on locked rails), or responsive/platform variants, and optimize asset size.
2. Ship native production/staging deliverables (web code, editable `.pptx`, 300 DPI CMYK/vector PDF, WebP/PNG) and run project compliance checks.
3. Verify in real viewing context (staging browser desktop/mobile/states for web; 100% crop + real distribution scale for static/social/deck/print) via `read_file`.
4. Update `benchmark_run.json` (`winner`, `visual_hypothesis`, `human_revision_cause`) and append 1 taste precedent line (`approved_traits`, `rejected_traits`, `proven_archetype`, optional post-launch `real_world_outcome`) to `.visual-benchmark/taste_log.jsonl` when working in a persistent project workspace.

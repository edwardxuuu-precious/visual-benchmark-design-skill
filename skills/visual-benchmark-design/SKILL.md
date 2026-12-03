---
name: visual-benchmark-design
description: >-
  Visual-first benchmarking and visual imitation workflow for high-impact visual deliverables:
  website sections, landing pages, web or mobile app UI, product photography, e-commerce main and A+ images,
  ad creatives, posters, social covers and carousels (Xiaohongshu, YouTube thumbnails, Instagram),
  pitch decks, packaging, and brand visuals. Use when designing, redesigning, benchmarking, or imitating
  a visual reference or style. Do NOT use for minor CSS/color/spacing tweaks, copy or date edits,
  batch resizing or format conversion, internal technical diagrams, or items strictly following a locked template.
---

# Visual Benchmark Design

Never jump straight into production code, final asset export, or blind image generation for a high-impact visual deliverable. Run this visual-first workflow with true-aspect benchmarking, original brand synthesis, and an explicit visual approval gate.

## Scope exclusion and 2-mode router

First check whether this skill applies, then pick **one of two modes**:

- **Skip (do not invoke):** Minor CSS or spacing fixes, single color swaps, copy/date updates, pure crop/WebP conversions, technical flowcharts, or adding a card inside an already locked template.
- **Mode 1 — Targeted Mimic (`mimic`):** Use when the user supplies **1 to 3 specific references** or names an exact target style to imitate. Skip broad scouting (capture 1–2 sibling frames from the same system only if building a multi-frame series). Produce **2 to 3 calibrated variants** (for example, Strict Structural Transfer vs. Brand-Balanced Translation). One human stop gate at Stage 4.
- **Mode 2 — Benchmark Explore (`explore`, default):** Use when designing 0-to-1 or redesigning without fixed references. Scout **3 to 5 distinct visual archetypes** (3 for standard single modules, covers, or carousels; 5+ for flagship heroes, major campaigns, or brand overhauls). Use an optional Stage 2.5 reference-strip check when visual direction is ambiguous. Run deterministic script checks plus an isolated fresh Visual Critic pass (`<= 2` rounds) before the Stage 4 gate.

**Multi-frame series rule (both modes):** For carousels, pitch decks, multi-section landing pages, and Amazon A+ stacks, lock a **3-Frame System Anchor Strip** (Cover/Hero + Core Content + Closer) at Stage 4 before rolling out remaining frames on the approved rails with zero extra scouting.

## Hard rules

1. **No production work before visual approval.** Do not edit production UI templates, overwrite live assets, or export final campaign packs until the user selects one candidate or a named hybrid from the Stage 4 boards.
2. **No lazy asset recycling.** Never paste one generic photo across multiple lighting archetypes. Match each benchmark's lighting polarity, backdrop, framing scale, and angle using [references/asset-compositing.md](./references/asset-compositing.md).
3. **No uninspected visuals.** Inspect every benchmark, generated asset, cropped derivative, and composed board via `read_file` before presenting.
4. **No placeholder slop.** Every right-hand candidate uses the real subject or SKU, licensed brand fonts, verified copy, and real tokens. Never pass wireframes or lorem ipsum off as visual candidates.
5. **No bypassing access walls.** Dismiss normal cookie or age modals only. Never solve CAPTCHAs, Cloudflare Turnstile, or login paywalls; follow the closed-platform fallback in [references/surfaces.md](./references/surfaces.md).
6. **Originality firewall and SKU lock.** Transfer visual mechanics, never competitor trade dress. Enforce the cross-category quota and 2-second Brand Blindfold Test in [references/originality-firewall.md](./references/originality-firewall.md). Lock real physical SKU geometry rather than letting image generation invent ports or logos.
7. **Native master-format parity.** Never trap editable `.pptx`/Keynote decks or 300 DPI CMYK print packaging behind HTML/PNG dead ends. Follow each surface's native renderer in [references/surfaces.md](./references/surfaces.md).

## Stage 1. Lock the visual job, surface contract, and transfer rules

Write down five brief items before scouting or rendering:

1. **Visual job and mode.** The single decision, emotion, or truth the viewer must grasp in 0.3 to 3 seconds, plus mode (`mimic` or `explore`) and scope (`single-frame` or `multi-frame-series`).
2. **Surface and format contract.** Pick the exact preset, dimensions, platform safe zones, and native master format from [references/surfaces.md](./references/surfaces.md).
3. **Brand baseline and angle audit.** Ground-truth SKU/subject images (explicitly listing which camera angles actually exist so Stage 2 never scouts unshootable views), licensed brand fonts, color/radius tokens, verified facts, and compliance red lines.
4. **Token transfer contract.** Declare one authority level from [references/originality-firewall.md](./references/originality-firewall.md): `brand-strict`, `brand-stretch`, or `master-study`.
5. **Current flaw (redesigns only).** Concrete diagnosis of why the existing visual fails.

Initialize a lightweight `benchmark_run.json` manifest (schema in [references/steering-and-revision.md](./references/steering-and-revision.md)) so Stage 1–5 provenance survives context compaction and hybrid revisions.

## Stage 2. Acquire benchmarks and pass admission gate

- **`mimic` mode:** Validate the user-supplied 1 to 3 references via `read_file` and capture exact dimensions (plus live computed CSS tokens when web URLs are supplied).
- **`explore` mode:** Collect 3 to 5 distinct top-tier references solving the same visual job using the per-platform sources and winner filters in [references/sourcing-playbook.md](./references/sourcing-playbook.md) and the fallback rules in [references/surfaces.md](./references/surfaces.md). Every shortlisted benchmark must pass four admission checks:
  1. **Shipped pedigree:** Real published work or verified top creator over fake concept shots.
  2. **Copy-load fit:** Reference copy length within roughly ±50% of our real copy (or log a copy-compression plan).
  3. **Silhouette and angle fit:** Compatible with our subject's geometry and available ground-truth angles (or declare a framing adaptation rule).
  4. **Originality and orthogonality:** At most 1 direct category competitor (0 for packaging/brand identity), at least 3 unrelated industries in a 5-ref set, and every pair differs on `>= 2` structural axes.
- **Optional Stage 2.5 ref-strip check:** In `explore` mode when the visual territory is ambiguous, show a compact reference strip with 1-line archetype labels (~30s, zero image generation) to confirm direction before expensive Stage 4 production.

## Stage 3. Deconstruct visual DNA and role translation

For every admitted benchmark, write a mechanistic 7-axis breakdown using [references/soul-rubric.md](./references/soul-rubric.md) and the Bad-vs-Good exemplars in [references/calibration-examples.md](./references/calibration-examples.md):

1. Backdrop and color architecture (polarity, luminance floor, neutral temperature, accent `%` budget).
2. Typography micro-craft (`H1:body` scale ratio, tracking, leading, weight contrast, CJK-Latin harmony).
3. Spatial grid, outer margin rails, whitespace `%`, and concentric radii.
4. Subject scale, camera elevation, and silhouette occupancy `%`.
5. Lighting physics, material surface, and elevation grammar.
6. Copy count, chrome restraint, narrative POV, and explicit omissions.
7. Context and series resilience (mobile/feed-scale legibility, platform safe zones, multi-frame rail continuity).

Translate reference tokens role-by-role (`Ref Token -> Structural Role -> Brand Translation`) under the Stage 1 Token Transfer Contract. For live web benchmarks, extract real computed styles instead of guessing font sizes or hex values. For multi-frame deliverables, write a short Master-Rail Blueprint before Stage 4.

## Stage 4. Build adaptations, run bounded QA, and stop for approval

1. **Prepare soul-matched assets.** Follow [references/asset-compositing.md](./references/asset-compositing.md): choose Track A (pixel-locked cutout + matched shadow/lighting composite) when SKU geometry is strict, or Track B (grounded relight/environment generation with request-layer reference locks and 50% silhouette verification). Inspect every asset via `read_file`.
2. **Render true-format candidates.**
   - Typography/UI/card/poster surfaces: author standalone HTML/CSS at exact canvas dimensions (inside a lightweight host-token shell for web sections) using licensed fonts and verified copy.
   - Editable `.pptx`/Keynote decks: build native `.pptx` directly and convert via LibreOffice headless to PNG (`--our-png`).
   - Pure photography/3D renders: output full-res PNGs directly (`--our-png`).
3. **Compose 1:1 boards and deterministic telemetry.** Run [scripts/compose_side_by_side.py](./scripts/compose_side_by_side.py) with the matching `--preset`, `--save-our-png`, `--json-report`, and `--safe-zone` (when platform UI/bleed applies). For covers, thumbnails, and ads, also pass `--diagnostic` to verify squint mass, grayscale value, and real `180px`/`240px` feed thumbnails. For multi-frame series, render `--series-strip`; for Amazon A+, render `--vertical-stitch`. Fix any script-flagged broken images, missing fonts, overflow, low-res upscales, or aspect mismatches before visual review.
4. **Bounded visual QA loop (`<= 2` rounds).** Audit against the 7 gates in [references/soul-rubric.md](./references/soul-rubric.md) (including the 2-second Brand Blindfold Test and the 8 Uncanny-Valley Anti-Patterns in [references/calibration-examples.md](./references/calibration-examples.md)). In `explore` mode with `>= 3` candidates, dispatch an **isolated fresh Visual Critic subagent** receiving only the images and rubric (zero author history) to avoid confirmation bias. Cap patch loops at 2 rounds per candidate.
5. **Present concise gallery and HARD STOP.** Avoid PNG flood in chat: present **1 overview contact sheet** (plus `--series-strip` if multi-frame) alongside a compact decision table (`Option | Borrowed Mechanic | Brand Trade-off | Key Risk`) and link/attach individual full pair boards (staged in the conversation artifact directory when required). Stop until the user chooses an option, hybrid, or revision.

### Stage 4.5. Surgical revision and hybrid gate

When the user requests vague aesthetic tweaks or a hybrid splice, apply [references/steering-and-revision.md](./references/steering-and-revision.md): translate feedback into concrete parameter moves, declare `LOCKED` vs `MUTATED` scope, render 1 reconciliation or `Before vs After` regression board (`--ref v1.png --our-png v2.png`), inspect via `read_file`, and confirm before Stage 5.

## Stage 5. Produce approved deliverable and verify in real context

Execute only the user-approved direction following the surface exit checklist in [references/surfaces.md](./references/surfaces.md):

1. Complete interactive states, remaining series frames (on locked rails), or responsive/platform variants, and optimize delivery weight.
2. Implement production/staging code or export native master deliverables (`.pptx`, 300 DPI CMYK/vector PDF, WebP/PNG). Run project compliance and lint checks.
3. Verify in real viewing context (staging browser across desktop, mobile `390px`, and interactive states for web/UI; 100% detail + real distribution scale/safe zones for static, social, deck, and print). Inspect final captures via `read_file`.
4. Report verified paths or preview URLs alongside inspected proof screenshots, and record `winner` + `human_revision_cause` in `benchmark_run.json`.

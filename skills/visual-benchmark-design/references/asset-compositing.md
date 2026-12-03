# Asset Synthesis, Relighting, Vector, and CJK Hygiene

Use this playbook during Stage 1 intake and Stage 4 visual asset preparation so product geometry, lighting integration, charts, and Chinese typography hold up at 100% pixel inspection.

## 1. Stage 1 Source Angle-Coverage Audit & Sparse-Photo Protocols

Before scouting benchmarks in Stage 2, inventory the exact ground-truth photography or CAD renders available:
- **Format preflight:** Convert smartphone `.HEIC`/`.HEIF` raw exports to PNG first (`sips -s format png input.heic --out input.png` on macOS or `heif-convert` on Linux) because Pillow and headless Chrome cannot read `.HEIC` directly.
- List observed views (for example: `front 0°`, `3/4 angled`, `packaging front`, `detail close-up`).
- **Forbid scouting unobservable camera angles** (such as a `90°` underside port macro or rear elevation when only front phone photos exist) unless new photos or 3D CAD renders are captured first.
- **Single-Angle Sparse-SKU Protocol (e.g., 1 front studio photo -> Main Image + 5-module A+):** Distinguish **safe same-face transformations** (Track A studio dust/glare cleanup for Main Image, tight macro crops of visible front hardware details, Track B relit *same `0°` frontal silhouette* placed into stone/studio environments, plus crisp typographic spec/comparison modules) from **hard-blocked unseen faces** (rear ports, underside, exploded cutaways — surface the asset gap upfront in Stage 1 instead of fabricating geometry).
- **Sparse-Photo Tutorial Expansion (e.g., 2 phone photos -> 6 Xiaohongshu carousel cards):** Expand cleanly without recycling identical full shots by combining zoomed detail step crops, split before/after callouts, numbered vector annotation overlays, and clean typographic checklist/summary cards.

## 2. Dual-Track Product Asset Protocol (Stage 4)

Choose the right production track per candidate instead of blindly sending every physical product through freeform image generation:

### Track A — Pixel-Locked Subject Composite (Default for Strict SKU Geometry & Main Images)
Use when silkscreened wordmarks, button layouts, exact hardware proportions, or Amazon `#FFFFFF` compliance cannot drift by even 2%:
1. **Rectify & isolate:** Perspective-correct tilted phone photos, remove background cleanly, and defringe 1–2px bright alpha halos so edges never glow on dark grounds.
2. **Match lighting temperature & grain:** Grade the subject's white balance, shadow floor, and contrast curve to match the target backdrop's color temperature and luminance polarity.
3. **Ground physically:** Build a two-layer shadow under the SKU: a tight, dark **ambient occlusion contact shadow** touching the base plus a softer **directional cast shadow** matching the benchmark's key light angle. Never paste a naked floating cutout.

### Track B — Grounded Relight / Environment Synthesis (When Studio Lighting Polarity Changes Dramatically)
Use when transforming a flat photo into a dramatic dark rim-lit monolith, stone countertop editorial, or in-hand lifestyle scene:
1. **Request-layer Reference Lock:** Actually attach ground-truth SKU reference images to the generation API/tool call (never rely on text descriptions or file paths in metadata alone).
2. **Explicit uploaded-reference role sentence:** Name every attached image's exact role in compact positive wording inside the prompt:
   > `Use the uploaded SKU reference photo as the single exact hardware geometry, proportion, material, and wordmark source.`
3. **Visible-Fact Prompt Formula:** Describe only directly visible physical facts rather than abstract mood words ("luxurious", "premium", "trustworthy"):
   ```text
   REFERENCE ROLES: exact role of each uploaded image
   SUBJECT: physical object, visible surfaces, exact materials and finish
   POSE / STAGING: orientation, contact points on surface, hand position if any
   ENVIRONMENT: concrete physical backdrop, tabletop material, depth of field
   LIGHTING: key light angle, rim highlight edge, shadow direction, color temperature
   COMPOSITION: shot size (macro / medium / wide), frame share %, subject placement
   DETAIL PRIORITY: hardware silhouette, material texture, crisp specular edge
   ```
4. **Anti-Negative-Space Keyword Trap:** Never write `"clean negative space"`, `"empty space for text"`, `"subtitle space"`, or `"CTA band"` inside an image-generation prompt. Diffusion models frequently paint ugly literal blank rectangles or solid bars. Instead, describe the continuous real surface (for example: `"continuous matte dark anodized studio sweep extending smoothly across the upper half with subtle falloff"`).
5. **Text-Free Plate Rule:** Keep headlines, specs, UI buttons, App Store badges, and fine legal text out of image-generation pixels. Render them cleanly in the HTML/CSS, SVG, or native `.pptx` post-production layer.
6. **100% Geometry Verification:** Before compositing, inspect the generated asset at 100% zoom alongside the ground-truth SKU photo (mentally or via 50% overlay) to verify exact button count, aspect ratio, seam lines, and wordmark spelling. If geometry drifts, fix the reference input or drop back to Track A rather than piling on negative prompt adjectives.

## 3. Vector Iconography, Diagrams, and Data-Viz Craft

- **Hard ban on AI raster charts:** Never generate charts, graphs, tables, or labeled architecture diagrams via raster image-generation models.
- **Icons:** Prefer a consistent vetted icon family matching stroke width and corner geometry. If authoring custom inline SVG icons, enforce integer `viewBox="0 0 24 24"` (or `48 48`), consistent `stroke-width` and `stroke-linecap`, and `overflow="visible"` so strokes never clip.
- **Charts and editable `.pptx` diagrams:** Render via deterministic SVG (for web/print) or native editable objects (for `.pptx` decks): (a) standard bar/line/pie -> native `.pptx` chart objects; (b) structural diagrams, timelines, and 2×2 matrices -> native `.pptx` shapes, connectors, and tables (avoid raw SVG blobs inside `.pptx`, which LibreOffice/PowerPoint often mangle); (c) complex bespoke visualizations -> high-res raster/SVG plate paired with native editable `.pptx` titles and callouts. Enforce zero baselines on bar charts, direct end-of-bar value labels instead of noisy external legends, muted neutral hairlines, and max 3 semantic data colors (grey + 1 brand highlight by default).

## 4. Commercial Font Licensing and CJK Typography Craft

- **Cleared fonts only:** Never copy proprietary commercial web fonts scraped from a benchmark DOM into production candidates. Use verified brand-owned fonts, open OFL fonts (for example Inter, Plus Jakarta Sans, Space Grotesk, Source Han Sans / 思源黑体, Source Han Serif / 思源宋体, Noto Sans/Serif CJK), or cross-OS Office stacks for `.pptx` (verify exact installed families on the LibreOffice rendering host via `fc-list` so Impress does not silently reflow with `DejaVu Sans`). For headless HTML CJK renders, prefer locally installed or bundled `.woff2` files over slow external Google Fonts CDNs.
- **Avoid OS-licensed trap in commercial ads:** `PingFang.ttc` and `msyh.ttc` are licensed for OS UI display, not unrestricted commercial ad/packaging redistribution. Prefer OFL CJK fonts (`Source Han` / `Noto CJK`) or paid licensed brand fonts for exported marketing graphics and print.
- **Zero faux-bold & zero trailing orphans (`孤字`):** Load real font weights (never let browsers synthesize `900` weight on a single-weight CJK font). On Xiaohongshu covers, posters, and hero headlines, adjust line breaks so the final line never strands 1–2 lonely Chinese characters.
- **Numeric alignment:** Apply `font-variant-numeric: tabular-nums` to prices, specs, KPIs, and data tables; keep clear optical spacing between CJK characters and inline Latin/numbers.

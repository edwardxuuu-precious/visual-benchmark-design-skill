# 7-Axis Visual DNA Rubric and Stage 4 QA Protocol

Use Part 1 in Stage 3 to extract concrete visual mechanics instead of vague adjectives ("clean", "modern", "premium"). Use Part 2 in Stage 4 to audit every adaptation before presenting to the user.

## Part 1. Three orthogonal layers mapped to seven DNA axes (Stage 3)

Decompose every benchmark into **three remixable layers** (so you can borrow Skeleton from Ref A, Lighting from Ref B, and Typography tension from Ref C) backed by concrete measurable facts:

- **Layer 1 — Skeleton & Information Architecture:** Axes 3, 4, 6, 7 (grid rails, whitespace `%`, subject footprint `%`, copy/chrome budget, context & series resilience).
- **Layer 2 — Lighting, Backdrop & Material Physics:** Axes 1 and 5 (luminance polarity, neutral temperature, studio light direction, shadow grounding, depth grammar).
- **Layer 3 — Typography & Brand Voice:** Axes 1 (accent ratio) and 2 (typeface pairing, `H1:Body` scale jump, tracking/leading, CJK harmony).
- **Plus Mandatory Transcendence ("Beat-It") Critique:** Name 1 real flaw or outdated compromise in the benchmark(s) and specify the exact upgrade our version introduces. **Precedence rule vs. restraint:** default to *upgrading or replacing* existing elements (clarity, contrast, proof visual, data-ink ratio) within the `+1` text-node / `±10pp` whitespace budget; if Stage 1 persuasion proof genuinely requires an extra structured rail (such as 1 compact spec strip), budget it explicitly into Layer 1 Skeleton during Stage 3 rather than bolting clutter on in Stage 4.

Record measurable facts across the seven axes:

### 1. Backdrop and color architecture
- **Polarity and luminance floor:** Exact ground hex and key class (OLED void `#000000`, lifted charcoal `#0C0E11`, warm paper `#F4F0E8`, gallery neutral `#F3F5F4`, pure white `#FFFFFF`, or saturated color block).
- **Neutral temperature:** Consistent warm, cool, or pure achromatic gray ramp (never mix yellow-warm grays with blue-cool grays accidentally).
- **Color proportion budget:** Dominant ground `%`, secondary ink/surface `%`, high-chroma accent `%` (for example `85 / 12 / 3` or `60 / 30 / 10`). Note the accent saturation ceiling so Stage 4 never floods the canvas with brand color.
- **Tonal separation:** How foreground text and subject separate from ground (WCAG contrast ratio, rim glow, directional shadow, hard edge).

### 2. Typography micro-craft
- **Typeface genus and pairing contrast:** Display family vs. body/mono family (Neo-Grotesque, Editorial Serif, Geometric Sans, Technical Mono; Songti vs. Heiti for CJK).
- **Scale tension:** Exact `H1 : H2 : Body` multiplier (for example `4.5x` monumental display jump vs. flat `2.0x` utilitarian scale).
- **Micro-spacing:** Display tracking (`-0.04em` tight headlines vs. `+0.14em` uppercase eyebrows), display line-height (`0.95–1.08`), body line-height (`1.45–1.65`), weight contrast (`300` light display vs. `600` labels), and `tabular-nums` for metrics/specs.
- **CJK-Latin harmony (when bilingual or Chinese):** Optical size balance, baseline alignment, commercial font licensing, and line-break rhythm without trailing 1–2 char orphans.

### 3. Spatial grid, margin rails, and concentric radii
- **Whitespace ratio:** Approximate `%` of quiet breathing room (active tensioned negative space vs. cluttered fill).
- **Grid and rails:** Outer margin `%`, column count, alignment posture (strict left rail, dead-center symmetry, or asymmetric 38/62 editorial split).
- **Corner radius discipline:** Exact radius language (`0px` architectural sharp, `8px` crisp software, `20px+` tactile pill) and concentric nesting (`inner_radius = outer_radius - padding`).

### 4. Subject scale, angle, and silhouette occupancy
- **Canvas footprint:** Approximate `%` of canvas height/area occupied by the primary subject or hero visual block.
- **Camera elevation and framing:** `0°` dead-on monolith, `3/4` hero, `90°` overhead flat-lay, `300–500%` cropped detail macro, in-hand human scale, or UI-as-hero crop.
- **Optical centering and silhouette fit:** Note optical center shifts (asymmetric silhouettes) and whether our real subject's aspect class matches the benchmark slot or requires reframing (such as a staggered multi-unit array or diagonal crop).

### 5. Lighting physics, material surface, and elevation grammar
- **Photographic/3D lighting:** Key light direction, hard rim vs. soft wrap diffusion, specular highlight crispness, shadow-floor tint matching canvas ground, and contact shadow grounding.
- **UI/Graphic depth grammar:** Hairline borders (`1px solid rgba(...)`), multi-layer ambient shadow, tactile noise/paper grain, glass blur, or flat Swiss editorial rules. Never mix conflicting depth languages on one canvas.

### 6. Copy, chrome, narrative framing, and restraint
- **Text and chrome budget:** Exact count of distinct text nodes, badges, buttons, and interactive controls.
- **Explicit omissions:** List what the benchmark deliberately left out to feel authoritative (no badge soup, no boxed card around every bullet, no redundant subtitle, no decorative orbs).
- **Narrative POV and proof mechanism:** Museum pedestal, engineer's bench, human hand, before/after comparison, cutaway diagram, or single-metric callout.

### 7. Context and series resilience
- **Web and app UI:** How the layout collapses cleanly at `~900px` and `390px`, plus hover/active state discipline.
- **Social covers, thumbnails, and ads:** Legibility at real `180px` / `240px` feed width and clearance of platform UI occlusion zones.
- **Multi-frame series:** Visual cadence across slides/cards (variation of layout slots while keeping outer margins, pagination coordinates, and typography locked).
- **Print and packaging:** `300 DPI` sharpness, bleed/safe margins, CMYK gamut survival, and regulatory/barcode clearance.

## Domain-triggered craft modules (apply only the row matching Stage 1)

- **Web Marketing / Landing UI:** Check host-repo token compatibility, sticky header clearance, keyboard/focus ring clarity, `900px` tablet & `390px` mobile reflow (`scrollWidth <= innerWidth`), and interactive state contrast.
- **Dense App / B2B Data Dashboard UI:** Exempt from marketing-hero `4.5x` type-scale jumps and `+1` individual cell text-node caps! Enforce `H1:Body` `1.5x–2.2x` + `KPI:Body` `2.0x–3.0x` `tabular-nums`; count **layout regions, card density, and table column count** rather than individual table cells; separate low-saturation semantic status tints (`green/amber/red`) from decorative brand accent `<5%`; mark Gate 3 as `N/A` for photography when `0` product photos exist (audit realistic domain data & crisp `viewBox` icons instead). Use `--allow-scroll` for tall dashboards and inspect `--diagnostic` grayscale/squint rows for regional clustering only (not `180px` table-cell legibility).
- **Social / Thumbnail / Motion Cover:** Check `--diagnostic` `180px` dark & light pairs, `--safe-zone` occlusion clearance (`youtube`, `xhs`, `xhs-inner`, `story`, `reels`), and zero headline duplication with the post/video title.
- **E-Commerce / Product Photo / Amazon A+:** Check ground-truth SKU geometry lock (buttons, seams, ports, logos), contact shadow realism, Amazon `#FFFFFF` border + `>=85%` fill on main slots, and Amazon A+ copy compliance (no `$price`, `% off`, CTAs like `Buy Now`, review stars, or unverified warranty claims; `ALT text <= 100 chars`).
- **Data-Viz / Pitch Slides:** Enforce zero-baseline bars, direct end-of-bar labels over external legends, grey-plus-one-accent storytelling, max 3 semantic series colors, and native editable `.pptx` objects (charts/shapes/connectors).
- **Print / Packaging:** Enforce `300 DPI`, `3mm` bleed, `5mm` panel-crease safe zone, `100% K` small body text (`>=6pt`), `>=8pt` reversed text, `100% K` barcode (`>=80%` UPC/EAN scale + quiet zone), Prop65 (`>=6pt` + warning triangle), and 3D crease/fold orientation.

## Part 2. Stage 4 seven-gate QA audit and bounded critic loop

Run deterministic `compose_side_by_side.py` checks first (broken images, missing fonts, HTTP 404s, overflow, aspect delta, low-res upscale, Amazon Main border/fill), then inspect every rendered PNG via `read_file` against all 7 gates:

1. **Craft parity & Beat-It gate:** Does our candidate match the chosen layer references' clarity, focal weight, restraint, and typography tension (check `--diagnostic` squint blur and grayscale rows) *and* visibly deliver the declared Stage 3 Beat-It upgrade?
2. **2-second Brand Blindfold Test (Originality Firewall):** Mask logos and brand names on both sides. For a **direct category competitor** (or recognizable signature trade dress), if a hurried viewer would confuse them as the same brand/product line, **FAIL** and enforce `>=3` orthogonal differentiators from [originality-firewall.md](./originality-firewall.md). When `REF` is a **cross-category non-competitor or generic layout archetype**, verify unmistakable brand ownership and product authenticity without falsely rejecting valid structural craft parity.
3. **SKU and asset authenticity gate:** Verify 100% product geometry, accurate proportions, crisp wordmarks, matched lighting polarity, and zero sticker halos or hallucinated hardware details *(for zero-photo software dashboards, audit realistic non-Lorem data and uniform SVG icon geometry instead)*.
4. **Typography and font truth gate:** Confirm declared licensed fonts actually painted across Latin and CJK stacks using `--json-report` / diagnostic footer + pixels (zero silent serif/Times/OS-CJK fallback, zero faux-bold muddiness, zero CJK trailing orphans, zero clipped lines).
5. **Color and restraint gate:** Confirm decorative accent color does not flood the canvas (`<=1.5x` benchmark accent ratio), region/text budget holds within Stage 3 Layer-1 allowance, and negative space holds.
6. **Real-scale and safe-zone gate:** Confirm `--safe-zone` overlays cover zero critical copy/faces/CTAs. For **feed covers, thumbnails, ads, OG cards, and email headers**, confirm `--diagnostic` `180px` dark & light thumbnails read unmistakably in half a second. For **desktop web heroes (`1440×900`)**, use `180px` only for H1 + hero silhouette recognition (verify secondary `12–13px` spec rails at `1440px`/`900px`/`390px`, not `180px`); exempt dense dashboards from `180px` cell legibility.
7. **Compliance and facts gate:** Verify every number, claim, certification, and regulatory/marketplace notice against the project's facts base and red lines.

### Bounded isolated critic loop (Stage 4 — all surviving candidates)
- To eliminate same-context confirmation bias and keep main-thread image tokens lean, spawn an **isolated fresh Visual Critic subagent** on Stage 4 surviving candidates (`1–2` in `explore`, `2` in `mimic`; optional skip only for a trivial single-draft text-free run with 0 script warnings) receiving the complete read packet: `(pair_board_png, diagnostic_png_if_any, ground_truth_sku_png_if_physical, json_report_if_any, Stage 1 compliance/facts summary & Stage 3 Beat-It target, soul-rubric.md, calibration-examples.md, originality-firewall.md)` with zero authoring history.
- The critic outputs terse gate verdicts (`PASS` / `FAIL` + exact defect coordinates/causes).
- Cap patch iterations at **`<= 2` rounds per candidate**. If a subtle defect remains after round 2, stop looping and surface the exact residual trade-off honestly to the user at Stage 4.

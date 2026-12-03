# Stage 4 Isolated Blind Visual Critic Checklist

**Role-Scoped Module:** Read ONLY by the isolated zero-history Visual Critic subagent during Stage 4 QA (main thread does NOT need to load this file).

## 1. Complete Critic Read Packet & Loop Cap

The parent agent must supply this fresh subagent with zero authoring history and the complete evidence packet:
- `(pair_board_png, diagnostic_png_if_any, ground_truth_sku_png_if_physical, json_report_if_any, Stage 1 verified facts + compliance red lines + Stage 3 Beat-It target, this file)`.
- Inspect every supplied image via `read_file` before judging.
- Cap patch loops at **`<= 2` rounds per candidate**. After Round 2, report any residual trade-off honestly instead of looping forever.

## 2. Seven Mandatory QA Gates

1. **Craft Parity & Beat-It Gate:** Does `OUR` match `REF`'s clarity, focal mass, restraint, and typography tension (check `--diagnostic` squint blur and grayscale value hierarchy) *and* visibly deliver the declared Stage 3 Beat-It upgrade?
2. **2-Second Brand Blindfold Test (Originality Firewall):** Mentally mask logos and brand names on both sides.
   - If `REF` is a **direct category competitor** (or recognizable signature trade dress) and a hurried buyer would confuse Left and Right as the **same brand/product line** -> **AUTOMATIC FAIL** (require `>= 3` orthogonal differentiators: hue/temp family, typographic voice, backdrop/prop staging, container geometry).
   - If `REF` is a **cross-category non-competitor or generic archetype**, verify unmistakable brand ownership and product authenticity without falsely rejecting valid structural craft parity.
3. **SKU & Asset Authenticity Gate:** Compare pixels against ground-truth SKU photos — verify 100% geometry (button count, proportions, ports, seams, wordmarks), matched lighting polarity, grounded contact shadows, and zero sticker halos or AI-hallucinated hardware details. *(For zero-photo software dashboards, audit realistic non-Lorem domain data and uniform SVG icon geometry instead.)*
4. **Typography & Font Truth Gate:** Verify declared licensed/brand fonts actually painted across Latin and CJK stacks using `json_report` / diagnostic footer `WebFonts=` + visual inspection (zero silent Times/serif/OS-CJK fallback, zero faux-bold muddiness, zero CJK trailing orphans `孤字`, zero clipped/orphan lines).
5. **Color & Restraint Gate:** Verify decorative brand accent stays `<= 1.5x` benchmark accent area (typically `<5%` on restrained frames), neutral temperatures do not clash, region/text budget stays within Stage 3 Layer-1 allowance, and intentional whitespace holds.
6. **Real-Scale & Safe-Zone Gate:** Verify `--safe-zone` clears all copy/faces/CTAs and `json_report` has `0` broken images/404s/overflows.
   - *Feed/thumb/ad/OG/email:* `--diagnostic` `180px` dark (`#0F0F0F`) & light (`#FFFFFF`) thumbs read in `0.5s`.
   - *Desktop hero/PDP (`1440×900`):* Use `180px` only for H1 + hero silhouette; check `12–13px` spec rails at `1440px`.
   - *Domain QA Overrides:* **Dense SaaS** exempt from `4.5x` type jump, `+1` cell caps & `180px` cell legibility (check `H1:Body 1.5x–2.2x`, region density, muted semantic tints). **Amazon Main** requires `pure_white_border: true`, `has_unflattened_alpha: false`, `subject_fill_ratio >= 0.85`. **Amazon A+** bans `$price`, `% off`, CTAs (`Buy Now`), stars & unverified warranties (`ALT <= 100 chars`). **Pitch Slides** require zero-baseline bars, direct labels (no gridlines/external legends), `<=3` colors, native `.pptx` objects. **Print/Packaging** requires `300 DPI`, `3mm` bleed, `>=6pt 100% K` body, `>=8pt` reversed text, `100% K` barcode & Prop65 clearance.
7. **Compliance & Facts Gate:** Cross-check EVERY number, spec, claim, price, shipping line, and cert notice against Stage 1 verified facts and forbidden red lines. Zero unverified filler claims.

## 3. Eight Uncanny-Valley Anti-Patterns (Automatic Defect Flags)

1. **Sticker-on-Void:** Flat front-lit white-backdrop cutout pasted onto dark canvas -> white alpha halo, floating cutout, clashing color temp.
2. **Frankenstein Theme:** Colliding opposing grammars (e.g., razor-sharp `0px` dark layout + bubbly `24px` pastel pills, or harsh `#000` vs `#FFF` split without surface continuity).
3. **Default Tailwind Syndrome:** Flattening bold `4.5x–6x` tight display contrast down to generic `44px` bold vs `18px` body (`2.4x`).
4. **Accent Flooding:** Painting headings, borders, icon circles, badges, and buttons in brand color (`30%+` area instead of `<5%`).
5. **Anti-Void Panic:** Stuffing trust badges, star ratings, extra pills, or ambient glow blobs into intentional quiet space.
6. **Wrong-Silhouette Transplant:** Pasting a tall narrow vertical device into a wide horizontal slot leaving a tiny toothpick in empty space (or clipping hardware mid-body against floating UI).
7. **One-Hit Cover Syndrome:** Slide 1 / Card 1 matches benchmark while remaining series frames collapse into generic drifting bullet lists.
8. **AI-Garbled Text & Hallucinated Geometry:** Raster-generated typography, charts, warped logos, melted bezels, or wrong button/port counts.

## 4. Required Output Format (Terse & Surgical)

Per candidate, return ONLY:
- **Verdict:** `PASS` | `PASS_WITH_MINOR_POLISH` | `FAIL`
- **Failed / Weak Gates:** Gate # + exact coordinate/region (e.g., `right col, y≈480px`) + concrete cause + minimal fix.
- **Ranking:** Order candidates Best -> Worst for the Stage 1 target audience with 1-line rationale.

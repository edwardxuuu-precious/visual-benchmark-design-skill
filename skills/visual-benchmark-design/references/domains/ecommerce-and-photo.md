# Domain Pack: E-Commerce Main Images, Amazon A+ & Product Photography

Load ONLY this domain pack for Amazon/marketplace `#FFFFFF` main images, Amazon A+ vertical stacks (`970px` / `1464px`), Shopify gallery tiles, and pure product photography or 3D hardware renders.

## 1. Surface & Preset Contracts (`compose_side_by_side.py`)

| Surface | Preset (`W×H`) | Safe-Zone / Platform Rules | Stage 4 Renderer | Stage 5 Exit Check |
| :--- | :--- | :--- | :--- | :--- |
| **Amazon / Marketplace main image** | `amazon-main` (`1080×1080` to `2000×2000`, `1:1`) | **Pure `#FFFFFF` flattened background (no alpha), zero text, zero badges/logos, `>=85%` subject fill** (auto-checked by `--preset amazon-main --strict-aspect`), zero unincluded props | Pixel-locked Track A ground-truth SKU cutout + natural contact shadow (`--our-png` + `--diagnostic`) | `amazon_main_audit` passes (`pure_white_border: true`, `has_unflattened_alpha: false`, `subject_fill_ratio >= 0.85`), 100% SKU geometry lock, crisp on dark/light cards |
| **Amazon A+ stack (Standard vs. Premium)** | **Premium (`1464px`):** `aplus-hero` (`1464×600`), `aplus-banner` (`1464×300`)<br/>**Standard (`970px`):** `aplus-std` (`970×600`) | **Never mix `970px` and `1464px` widths in one stack** (`--vertical-stitch --strict-aspect` aborts on mismatch); obey Amazon A+ copy rules (NO `$price`, `% off`, CTAs like `Buy Now`, review stars, unverified warranty claims; `ALT <= 100 chars`) | Bespoke visual + HTML/CSS overlay -> `--vertical-stitch --strict-aspect` verifying every real adjacent seam (`1->2->...->N`; skip horizontal 1/2/Last strips) | Inspect full `--vertical-stitch` stack via `read_file` (`--max-panel-height 2800`) confirming zero horizontal seams and mobile legibility |
| **Shopify / E-commerce gallery tile** | `square` (`1080×1080`) or `portrait-4x5` | Consistent card padding and studio ground temperature across catalog grid | Bespoke studio photo/render + optional clean HTML/CSS spec callout | `100%` SKU accuracy and multi-tile catalog consistency |
| **Pure product photography / 3D render** | `auto` (matches campaign aspect) | Ground-truth SKU geometry lock (exact buttons, ports, seams, wordmarks) | Direct photography or grounded Track A/B synthesis (`--our-png`) | Inspect at `100%` zoom for zero hallucinated hardware details or warped logos |

## 2. Per-Platform Sourcing & Anti-Bot Fallbacks (Stage 2)

- **Universal Sourcing Laws:** Enforce **strict same-section parity** (Main images only with `#FFFFFF` Main images; A+ vertical stacks only with vertical A+ / DTC storytelling stacks), `<= 1` direct competitor (IA/proof floor only) + `2–4` cross-category craft leaders, and resolution floor (`>1.5x` upscale auto-warns).
- **Primary Sources:** Top DTC hardware storefronts (**Bellroy**, **Fellow**, **Peak Design**, **Aesop**, **Ridge**, **Nothing**, **Bang & Olufsen**) + Amazon category BSR Top 10.
- **Winner Filters:**
  - *Main images:* `#FFFFFF` compliant winners only — study camera elevation, studio edge contrast, contact shadow grounding, and `>=85%` silhouette occupancy.
  - *A+ stacks:* Capture the **entire vertical stack** to study module-to-module visual pacing and seam continuity.
- **Amazon WAF/CAPTCHA Fallback:** Never solve Amazon CAPTCHAs. Fall back immediately to the brand's DTC storefront or press kit (stripping DTC prices/CTAs banned on Amazon A+), or after 2 consecutive blocks ask the user to drop `3–5` clean A+ screenshots.

## 3. Domain Craft & Sparse-SKU Rules (Stage 3–4)

- **Load `references/asset-compositing.md`** whenever creating cutouts, relighting SKUs, or expanding from limited raw photos (contains `.HEIC` conversion, Track A pixel-locked composite, Track B grounded relight, and the Single-Angle Sparse-SKU Protocol).
- **Composite Multi-Surface Briefs:** When asked for `Main Image + A+ Stack` together, declare composite presets (`amazon-main` + `aplus-hero` / `aplus-std`), audit Main Image with `--preset amazon-main --strict-aspect`, and audit ALL A+ modules together with `--vertical-stitch --strict-aspect`.
- **Zero Unseen-Face Fabrication:** If only 1 frontal SKU photo exists, build safe same-face transformations (cleaned Main Image, visible detail macro crops, same-`0°` relit studio scenes, typographic spec/comparison bands) and surface missing rear/underside angles upfront instead of hallucinating hardware ports.

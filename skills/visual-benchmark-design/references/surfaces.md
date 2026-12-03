# Visual Surfaces, Format Contracts, and Native Delivery Rules

Select the exact row matching the deliverable in Stage 1. Use the corresponding `--preset` and `--safe-zone` flags in `scripts/compose_side_by_side.py` so benchmarks and adaptations share identical proportions and platform guardrails.

## Surface matrix

| Surface | Preset (`compose_side_by_side.py`) | Canvas (`W×H`) | Safe-Zone / Platform Rules | Stage 4 Native Renderer | Stage 5 Real-Context Exit Check |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **Web section or landing page** | `desktop` (or `--width 1440 --height H`) | `1440×900` (`16:10`) | Respect sticky header height and adjacent section edge colors | HTML/CSS inside lightweight host-token shell + Chrome (`--save-our-png`) | Staging deploy; verify `1440px`, `~900px`, `390px`, hover/active states, `scrollWidth <= innerWidth`, hero media `<=250 KB` WebP/AVIF |
| **Mobile app UI** | `mobile` | `390×844` (`@2x` DPR) | Status bar & home indicator safe areas; tap targets `>=44px` | HTML/CSS + Chrome (`--dpr 2`) | Verify `390×844` and `430×932` viewports, touch targets, and contrast |
| **YouTube thumbnail** | `youtube-thumb` | `1280×720` (`16:9`) | `--safe-zone youtube` (bottom-right duration pill, top-right queue, bottom red bar); **file `<=2 MB`**; zero text duplication with video title | Bespoke text-free art + HTML/CSS display type (`--diagnostic` required) | Inspect `--diagnostic` at `180px` dark (`#0F0F0F`) & `240px` light (`#FFFFFF`) chrome; verify perimeter edge separation on both modes |
| **Pitch deck or Keynote slides** | `slide-16x9` | `1920×1080` (`16:9`) | Master Slide Grid (locked eyebrow/footer/page coordinates); embeddable or OS/Office-safe fonts | **Render-Native-Early:** author editable `.pptx` (`pptxgenjs`/`python-pptx`, raster ambient plate + native text/charts) -> LibreOffice headless PNG -> `--our-png` | Verify editable text/charts open cleanly in PowerPoint/Keynote, `<25 MB` payload, room-distance legibility, 3-frame `--series-strip` coherence |
| **Xiaohongshu (小红书) 3:4 cover & carousel** | `portrait-3x4` | `1080×1440` (`3:4`) | `--safe-zone xhs` (top-right `1/N` pill, bottom title/avatar fade, dashed `1:1` profile crop); commercial CJK fonts only | Bespoke visual + HTML/CSS CJK overlay (`--diagnostic`, plus `--series-strip` for multi-card) | Inspect `180px` dual-column feed legibility, `1:1` center-crop safety, zero CJK trailing orphans (`孤字`), multi-card pacing |
| **Instagram feed / 4:5 portrait ad** | `portrait-4x5` | `1080×1350` (`4:5`) | Check `1:1` grid crop safety and platform ad-text limits | Bespoke art + HTML/CSS overlay (`--diagnostic`) | Verify 0.3s mobile scroll stop at `180px` width and ad policy compliance |
| **Vertical full-screen (9:16 Reels / Story)** | `story` | `1080×1920` (`9:16`) | `--safe-zone story` (keep top 14% and bottom 20% clear of critical copy) | Bespoke art + HTML/CSS overlay | Verify safe zones clear of account handle, caption, and CTA buttons |
| **Amazon / Marketplace main image** | `amazon-main` | `1080×1080` to `2000×2000` (`1:1`) | **Pure `#FFFFFF` background, zero text, zero badges/logos, `>=85%` frame fill**, zero unincluded props | Pixel-locked ground-truth SKU cutout + natural contact shadow (`--our-png`) | Verify pure `#FFFFFF` outer edge pixels, exact product geometry/wordmark fidelity at `100%`, crispness on light & dark cards |
| **Shopify / E-commerce gallery tile** | `square` | `1080×1080` (`1:1`) | Consistent card padding across catalog grid | Bespoke studio photo/render + optional clean HTML/CSS spec callout | Inspect `100%` SKU accuracy and multi-tile catalog consistency |
| **Amazon A+ / horizontal strip modules** | `aplus-hero` (`1464×600`), `aplus-banner` (`1464×300`), `aplus-std` (`970×600`) | Wide horizontal strips | Seamless edge-to-edge vertical color/gradient transitions across stacked modules | Bespoke visual + HTML/CSS overlay + `--vertical-stitch` | Verify zero jarring horizontal seams in `--vertical-stitch` full stack and mobile readability |
| **Print poster, flyer, or packaging dieline** | `a4-print-300dpi` (`2480×3508`) or custom `--width`/`--height` (`300 DPI`) | Exact physical mm at `300 DPI` + `3mm` bleed | `--safe-zone print-bleed`; CMYK ICC gamut awareness (`TAC <= 300%`), `100% K` small text (`>=6pt`), `>=8pt` reversed type; lock barcode & regulatory zones in Stage 1 | Vector master (SVG / PDF-X / AI / Figma) + raster proof (`--our-png`); never ship `96 DPI` Chrome PNG as print final | Verify 300 DPI effective resolution, 3mm bleed & 5mm safe margin, outlined/embedded vector fonts, 3D fold orientation check for packaging |
| **Pure product photography or 3D render** | `auto` | Matches campaign aspect ratio | Ground-truth SKU geometry lock | Direct photography or grounded Track A/B visual synthesis (`--our-png`) | Inspect `100%` crop for zero hallucinated buttons, ports, seams, or warped logos |
| **Brand visual system (multi-surface)** | Multi-Surface Stress Board | Web Hero + 3:4 Cover + 1:1 Product + Slide/Print | Verify visual grammar survives both `1440px` desktop and `180px` mobile feed + print matte | Parallel mini-renders across `>=3` surfaces before approval | Persist approved palette, licensed font stack, radii, and compliance rules into `DESIGN.md` / `approved_tokens.json` |

## Closed-platform benchmark acquisition hierarchy (Stage 2)

For concrete per-platform benchmark sources, winner filters, and tool routing (web directories, `xiaohongshu` MCP, YouTube CDN, Meta Ad Library, DTC/Amazon, App Store, Deck archives, and `The Dieline` / `Fonts In Use`), see [sourcing-playbook.md](./sourcing-playbook.md).

Many visual platforms (Xiaohongshu web, Pinterest, Instagram, Behance, Dribbble, Amazon) gate headless browsers behind login walls, slider CAPTCHAs, or WAF challenges. Never loop against blocks and never bypass CAPTCHAs. Follow this ordered fallback:

1. **Authorized platform tools/MCP first:** Use an installed, user-authenticated platform tool where available (for example, `xiaohongshu` MCP for Xiaohongshu search/feed images).
2. **Open primary web sources:** Brand press kits, flagship product pages, agency portfolios, design-system showcases, and clean high-resolution public image assets.
3. **Hard stop after 2 consecutive platform blocks:** Stop scouting instead of substituting blurry `240px` search thumbnails or off-surface marketing blogs. Ask the user to drop 3 to 5 clean reference screenshots/images and immediately switch into `mimic` or continue Stage 3 on those files.

**Capture hygiene:**
- Keep web captures at consistent viewports (`1440×900` desktop or `390×844` mobile) and extract live computed CSS tokens (colors, font sizes, line heights, border radii, container widths) alongside the screenshot whenever possible.
- Strip browser chrome and surrounding platform sidebars before passing `--ref` to `compose_side_by_side.py` so left and right compare artwork to artwork.
- Reject any reference upscaled by `>1.5x` (flagged automatically by `compose_side_by_side.py`).

## Multi-frame series Master-Rail Blueprint

Whenever `scope` is `multi-frame-series` (carousels, pitch decks, Amazon A+ stacks, multi-section landing pages), define this short blueprint before Stage 4 rendering:

1. **Locked Master Rails:** Exact outer margins, running header/eyebrow coordinate, pagination indicator position (for example `01/06`), master `H1 / H2 / Body` scale, corner radius, and hairline stroke rule.
2. **3 to 4 Fixed Archetype Slots:** Name the repeating structural templates that prevent swipe fatigue while preserving system coherence (for example: `Cover Hook | Split Spec Proof | Annotated Diagram | Comparison / Closer CTA`).
3. **3-Frame System Anchor Strip:** Build Frames `1`, `2`, and `Last` first and review them with `compose_side_by_side.py --series-strip` before producing remaining frames in Stage 5.

## Choosing between HTML/CSS and direct image rendering

- **Use HTML/CSS + headless Chrome (`--html`)** whenever typography precision, grid math, UI chrome, tables, or badges define quality. Generate or shoot text-free photography first, then composite crisp brand typography in HTML/CSS.
- **Use native editable engines (`--our-png` via render export)** for Pitch Decks (`.pptx` -> LibreOffice PNG) and Print/Packaging (vector SVG/PDF -> 300 DPI raster proof) so Stage 4 approval matches the real Stage 5 file format.
- **Use direct image output (`--our-png`)** for pure photography, 3D renders, or art delivered from Figma/Blender/Photoshop with minimal or zero typography.

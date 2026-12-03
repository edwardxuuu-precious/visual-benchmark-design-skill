# Domain Pack: Editable Pitch Decks (`.pptx`), Print, Packaging & Brand Systems

Load ONLY this domain pack for Pitch Decks / Keynote slides (`16:9`), print posters/flyers (`300 DPI`), packaging dielines, and multi-surface brand visual systems.

## 1. Surface & Preset Contracts (`compose_side_by_side.py`)

| Surface | Preset (`W×H`) | Safe-Zone / Platform Rules | Stage 4 Native Renderer | Stage 5 Exit Check |
| :--- | :--- | :--- | :--- | :--- |
| **Pitch deck / Keynote slides** | `slide-16x9` (`1920×1080`) | Master Slide Grid (locked eyebrow/footer/page coordinates); cross-OS Office-installed fonts verified on host via `fc-list` | **Render-Native-Early (skip HTML Step 4A):** author editable `.pptx` (`pptxgenjs`/`python-pptx`: raster ambient plate + native editable text/shapes/charts) -> `soffice --headless --convert-to pdf deck.pptx && pdftoppm -png -scale-to-x 1920 -scale-to-y 1080 deck.pdf slide` -> `--our-png` | Editable text/charts open cleanly in PowerPoint/Keynote, `<25 MB`, room-distance legibility, full-deck `--series-strip` coherence |
| **Print poster, flyer, or packaging dieline** | `a4-print-300dpi` (`2480×3508`), `a4-preview` (`1240×1754` screen-only), or custom `--width`/`--height` (`mm / 25.4 * 300`) | Flat print: `--safe-zone print-bleed` (`3mm` bleed / safe). Packaging dielines: non-printing vector layers (`Die-Cut`, `Crease`, `3mm-Bleed`, `5mm-Panel-Safe`), `100% K` barcode (`>=80%` UPC/EAN + quiet zone), regulatory marks (`>=6pt` Prop65 + triangle) | **Agent-producible master:** exact-mm vector SVG/PDF + 300 DPI raster proof (Inkscape/Cairo/`pdftoppm -r 300`) + CMYK/Pantone pre-press spec sheet (**never claim Chrome sRGB is true CMYK PDF/X**). For boxes: (1) **Front Panel 1:1 Proof** vs. `The Dieline` refs + (2) **Full Dieline + 3D Fold Check** | Verify 300 DPI pixel dims, bleed/crease clearance, outlined vector fonts, `>=6pt` `100% K` body / `>=8pt` reversed text, barcode/Prop65 clarity, and 3D fold orientation (no upside-down lids) |
| **Multi-surface brand system** | Per-surface presets + `--contact-sheet` | Grammar survives `1440px` desktop, `180px` mobile feed, and print matte | Parallel mini-renders across `>=3` surfaces assembled via `--contact-sheet` | Persist approved palette, licensed font stack, radii, and rules into `benchmark_run.json` + `.visual-benchmark/taste_log.jsonl` (and optional `DESIGN.md`) |

## 2. Per-Platform Sourcing & Firewall Rules (Stage 2)

- **Universal Sourcing Laws:** Enforce **strict same-section parity**, resolution floor (`>1.5x` upscale & native-DPI shortfall auto-warn), and anti-wall stop rule (never bypass Pinterest/Behance login walls — use curated open editorial archives or ask user for `3–5` drops).
- **Pitch Decks (`16:9`):** Scout **3 distinct published decks** (`<= 1` sector peer + `>= 2` cross-category decks) from `Deck.gallery`, `Pitch.com` public gallery, published startup decks (Sequoia, Airbnb, Stripe, Linear), and Apple / Figma Config / Stripe Sessions Keynote frames. Never Frankenstein random slides from 5 unrelated decks; lock 1 system first, then pull `3–4` consecutive archetype slides for `--series-strip`.
- **Print & Packaging:** Use **`The Dieline`** (packaging), **`BP&O`**, **`Brand New`** (UnderConsideration), and **`Fonts In Use`** (real print/packaging typography). **Packaging & core brand identity enforce `0` direct competitors (100% cross-category)**. Verify physical print feasibility (never benchmark hot-foil/emboss stocks for standard CMYK offset budgets). Compare isolated **Front/Hero Panel crops** 1:1 against 3D box photos, and audit the unfolded 2D dieline separately.

## 3. Domain Craft & Series Rules (Stage 3–4)

- **Executive Data-Viz & `.pptx` Native Objects:** Zero-baseline bars, direct end-of-bar value labels (delete external legend boxes and y-axis gridlines), grey-plus-one-accent storytelling, max `3` semantic series colors. Author standard charts as native `.pptx` charts and diagrams/timelines/2×2 matrices as native `.pptx` shapes/connectors/tables (avoid raw SVG blobs inside `.pptx`, which LibreOffice/PowerPoint often mangle).
- **Deck Representative Archetype Anchor Strip:** Lock a `3–4` slide Anchor Strip covering *every distinct slot* — **always include at least 1 primary data/chart slide** (`Title | Narrative Split | Primary Chart/Diagram | Closer`), verify via `--series-strip`, and audit ALL remaining Stage 5 slides via full-deck `--series-strip`.
- **Never Route Digital Posters Here:** Social/WeChat digital posters belong in `domains/social-and-video.md` (sRGB), never `a4-print-300dpi` CMYK.

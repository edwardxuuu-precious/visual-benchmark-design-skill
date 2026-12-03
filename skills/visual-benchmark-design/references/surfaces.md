# Visual Surfaces and Format Contracts

Pick the row that matches the deliverable in Stage 1. Use the matching preset in `scripts/compose_side_by_side.py` so benchmarks and adaptations share the same canvas proportions.

## Surface matrix

| Surface | Typical deliverables | Default preset (`compose_side_by_side.py`) | Canvas (`W×H`) | Recommended candidate renderer | Stage 5 real-context verification |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **Web section or landing page** | Hero, feature spotlight, pricing, comparison, footer | `desktop` | `1440×900` (`16:10`) | Standalone HTML/CSS + headless Chrome | Deploy to preview or staging; test `1440px`, `~900px`, and `390px` plus interactive states in a real browser |
| **Widescreen hero or slide deck** | 16:9 landing hero, keynote slide, pitch deck, YouTube thumbnail | `widescreen` | `1920×1080` (`16:9`) | HTML/CSS + headless Chrome (or direct high-res PNG for key art) | Inspect full-bleed `16:9` frame and scaled-down thumbnail legibility (240px wide for YouTube) |
| **Mobile app UI** | Onboarding screen, product detail, paywall, dashboard card | `mobile` | `390×844` (`@2x` DPR) | HTML/CSS + headless Chrome (`--dpr 2`) | Test on mobile viewport (`390×844` and `430×932`), verify tap targets (`>=44px`) and safe areas |
| **Social portrait cover (3:4)** | Xiaohongshu (小红书) cover and carousel cards, editorial posters | `portrait-3x4` | `1080×1440` (`3:4`) | Bespoke visual + HTML/CSS typography overlay via headless Chrome | Inspect at both `100%` and mobile feed-grid scale (`~180px` wide) to confirm headline and focal hook read immediately |
| **Social feed or portrait ad (4:5)** | Instagram carousel, Meta/TikTok static ad, newsletter hero | `portrait-4x5` | `1080×1350` (`4:5`) | Bespoke visual + HTML/CSS overlay or direct composited PNG | Check 0.3-second feed scroll stop at small preview scale; verify platform text/compliance rules |
| **Vertical full-screen (9:16)** | Reels/Shorts/TikTok cover, mobile poster, story ad | `story` | `1080×1920` (`9:16`) | Bespoke visual + HTML/CSS overlay | Verify top/bottom UI safe zones (leave top 14% and bottom 20% free of critical copy) |
| **Square product or catalog visual (1:1)** | E-commerce main image, Shopify/Amazon gallery tile, app icon showcase | `square` | `1080×1080` (`1:1`) | Bespoke studio photo/render + optional HTML/CSS badge layer | Check crispness on both white and dark marketplace cards; verify zero product geometry distortion |
| **Print poster, flyer, or packaging** | Event poster, insert card, box front panel, lookbook spread | `a4-portrait` (or custom `--width`/`--height`) | `1240×1754` (or exact dieline ratio) | Bespoke art + HTML/CSS or vector/PNG master | Verify bleed and safe margins, minimum readable print type size, barcode/regulatory zones, and high-DPI export |
| **Pure product photography or 3D render** | Hardware monolith shot, macro material detail, in-hand lifestyle shot | `auto` (matches reference aspect ratio) | Matches reference or target campaign spec | Direct photography or image generation anchored on ground-truth product photos | Inspect `100%` crop for product geometry fidelity, logo accuracy, seam realism, and zero hallucinated parts |

## Stage 2 benchmark capture guidelines by surface

### Web and mobile UI
- Capture real rendered screens scrolled directly to the target section or component.
- Use a consistent viewport (`1440×900` desktop or `390×844` mobile) across all 5 benchmarks so spatial proportions compare honestly.
- Dismiss normal cookie banners or age gates before screenshotting. Never bypass CAPTCHAs or login walls.

### Social covers, ads, posters, and thumbnails
- Collect full, uncropped frames of top-performing references in the same orientation (`3:4`, `4:5`, `16:9`, or `9:16`).
- Include references from outside the immediate niche when category peers look homogeneous (for example: pair top Xiaohongshu visual creators with Kinfolk, Monocle, or Apple Keynote layouts).
- Keep the reference clean of surrounding browser chrome or platform sidebars so the 1:1 board compares artwork to artwork.

### Product photography, e-commerce, and packaging
- Match the shooting genre per reference: pitch-black studio monolith, bright gallery catalog, extreme macro hardware jewelry, overhead flat-lay, or human-in-hand editorial.
- Never compare a raw phone snapshot against a studio campaign on the same lighting assumptions; shoot or generate an equivalent studio frame for our product first.

### Slides and data storytelling
- Capture single full-frame `16:9` slides solving the same narrative job (single metric callout, before/after comparison, architecture diagram, product launch reveal).
- Reject dense text walls as references unless the job explicitly requires a dense technical spec table.

## Choosing between HTML/CSS rendering and direct image rendering

- **Use HTML/CSS + headless Chrome (`--html`)** whenever typography precision, grid alignment, UI controls, data tables, badges, or pixel-exact spacing determine quality. Composite your bespoke product photo or illustration inside the HTML layout so typography stays razor-sharp instead of AI-garbled.
- **Use direct image generation or photo compositing (`--our-png`)** when the deliverable has zero or minimal typography (hero studio photography, lifestyle scenes, pure 3D renders, physical material macros) or when final art comes from Figma, Blender, or Photoshop.
- **Best hybrid for marketing and social visuals:** generate or shoot clean, text-free photography or art first, inspect it via `read_file`, then lay out exact brand typography, grids, and badges in HTML/CSS and render to PNG via `compose_side_by_side.py --html`.

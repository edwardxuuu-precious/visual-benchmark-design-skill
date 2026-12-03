---
name: visual-benchmark-design
description: >-
  Use whenever designing, redesigning, or benchmarking any visual deliverable, including website sections,
  landing pages, web or mobile app UI, product photography, e-commerce main and A+ images, ad creatives,
  posters, social covers (Xiaohongshu, YouTube thumbnails, Instagram carousels), slides, packaging, or brand visuals.
  Enforces a visual-first 5-stage 1:1 soul-benchmarking workflow: scout at least 5 top-tier references for the same
  visual job, deconstruct each reference's core visual soul, prepare bespoke visuals matching that lighting and framing,
  render true-aspect 1:1 side-by-side comparison boards with real brand assets and copy, and wait for explicit user
  approval before final production or code implementation.
---

# Visual Benchmark Design (1:1 Soul-First Visual Workflow)

Do not jump straight into production code, final asset export, or blind image generation for a high-impact visual deliverable. Do not ask the user to pick from abstract text pitches or unrelated screenshots. Run this 5-stage visual-first workflow from start to finish.

## Hard rules

1. **No production work before visual approval.** Do not edit production UI templates, overwrite live brand assets, or export final campaign packs until the user explicitly selects one candidate or a named hybrid from the side-by-side comparison boards.
2. **No lazy asset recycling.** Never paste one existing photo, render, or illustration across 5 different reference adaptations. If a benchmark works because of a pitch-black upright monolith, a 400% macro detail crop, a bright gallery flat-lay, or warm editorial daylight, prepare bespoke visuals matching that exact lighting polarity, backdrop, camera distance, and angle first.
3. **No uninspected visuals.** Inspect every captured benchmark, generated asset, cropped derivative, and composed side-by-side board with your image-reading tool (`read_file` or runtime equivalent) before presenting it to the user.
4. **No placeholder slop.** Every right-hand adaptation must use the real subject or product, real brand fonts, real color and radius tokens, and verified compliant copy. Never present wireframes or lorem ipsum as candidate designs.
5. **No bypassing access walls.** When capturing live web references, dismiss normal cookie or age banners only. Never solve or bypass CAPTCHAs, Cloudflare Turnstile challenges, or login paywalls. Skip blocked sites and replace them with open top-tier benchmarks.

## Stage 1. Lock the visual job, surface, and baseline

Before scouting references, write down four brief items:

1. **Visual job.** The single decision, emotion, or product truth the viewer must grasp in 0.3 to 3 seconds (for example: instant trust above the fold, tactile hardware craft, clear 3-tier pricing, thumb-stopping feed click, executive slide clarity).
2. **Surface and format contract.** The medium (web or app UI, e-commerce graphic, ad creative, social cover, poster, slide deck, packaging, or photography), exact canvas aspect ratio and dimensions, and real viewing context. Pick the matching preset and production specs from [references/surfaces.md](./references/surfaces.md).
3. **Brand baseline.** Ground-truth product or subject reference images, exact typography files or font stack, color palette, corner radii and spacing rules, verified facts, and legal, patent, or platform compliance red lines.
4. **Current flaw (redesigns only).** The concrete failure of the existing visual (for example: flat focal hierarchy, cluttered controls, weak subject scale, muddy contrast at thumbnail size, or broken narrow-screen stacking).

## Stage 2. Scout at least 5 top-tier benchmarks

1. Select at least 5 live or published top-tier references that solve the exact same visual job. Mix direct category leaders with world-class adjacent icons (industrial design, consumer hardware, luxury editorial, top consumer apps, or top creators). Ensure all 5 represent distinct visual archetypes rather than 5 clones of one template.
2. Capture or collect clean reference frames matching the target surface orientation and viewing context. Follow the capture conventions in [references/surfaces.md](./references/surfaces.md). For live web captures, batch browser screenshots in small groups so sessions do not time out.
3. Inspect every benchmark image via `read_file` to confirm it cleanly frames the target composition without modal popups, cut-off focal elements, or mismatched orientation.

## Stage 3. Deconstruct each benchmark's visual soul

Analyze why each of the 5 or more benchmarks works across five axes before designing any adaptation. Use the full checklist in [references/soul-rubric.md](./references/soul-rubric.md).

1. **Backdrop and polarity.** Pitch-black void, bright gallery off-white, editorial split, architectural color block, or tactile physical surface.
2. **Subject scale, angle, and framing.** Dead-center upright monolith, extreme 300 to 500% macro crop, 90-degree flat-lay, in-hand human context, full-bleed edge tension, or generous negative space.
3. **Lighting, contrast, and 0.3-second focal hierarchy.** Where the eye lands first, key and rim light polarity, subject-to-typography dominance ratio, and contrast separation.
4. **Copy, chrome, and restraint.** What the reference omitted to feel expensive, and how buttons, badges, selectors, labels, or captions integrate without visual clutter.
5. **Context resilience.** How the visual holds up in its real distribution channel (tablet and mobile reflow for web or app UI, small feed-card legibility for covers and ads, physical safe margins for print or packaging, room-distance legibility for slides).

## Stage 4. Build 1:1 soul-faithful adaptations and run the comparison gate

1. **Prepare soul-matched visual assets.** Generate, photograph, or compose bespoke visuals for our subject that match each benchmark's lighting polarity, backdrop, framing scale, and camera angle. Anchor every visual on both our real subject ground truth and the reference benchmark. Inspect every asset via `read_file`.
2. **Render true-format candidates.**
   - For typography-driven or layout-driven surfaces (web or app UI, social cards, posters, ad banners, slides, e-commerce A+ modules): author standalone HTML and CSS mockups at the exact target dimensions using real brand fonts, bespoke visuals, real UI tokens, and verified copy, then render via headless Chrome.
   - For image-native surfaces (hero product photography, 3D packaging renders, key art): produce full-resolution candidate PNGs directly with real brand geometry, labels, and materials.
3. **Compose 1:1 side-by-side comparison boards.** Run [scripts/compose_side_by_side.py](./scripts/compose_side_by_side.py) with the matching `--preset` (or explicit `--width` and `--height`) so every panel preserves true aspect ratio without stretching:
   - Left (`50%`): `REF | <Brand and Archetype>`
   - Right (`50%`): `OUR ADAPTATION | Option <X>`
   - Optionally combine all pair boards into one overview sheet using `--contact-sheet` so the user can compare every option at a glance before zooming into individual boards.
4. **Audit every comparison board.** Inspect all rendered side-by-side PNGs via `read_file`. Check for overlapping text, clipped subjects, mismatched aspect ratios, muddy contrast, unreadable small text, or lighting drift. Fix defects and re-render before showing anything to the user.
5. **Present the gallery and stop.** Deliver all verified side-by-side boards (copying images into the conversation artifact directory when required by your runtime) with a concise breakdown of each option's extracted soul, interaction or layout behavior, and trade-offs. Ask the user which option or explicit hybrid to build. Stop here until the user replies.

## Stage 5. Produce the approved deliverable and verify in context

After the user confirms one option or a named hybrid, execute the surface-specific production pass from [references/surfaces.md](./references/surfaces.md):

1. **Complete asset variants.** Produce required interactive states, hover frames, responsive crops, or platform aspect variants, and optimize file sizes for delivery.
2. **Build or export the real deliverable.** Implement responsive production or staging code (for web and app UI) or export final high-resolution master files (for static, social, print, deck, or photography work). Run project compliance and lint checks.
3. **Verify in real viewing context.** Never trust a blind export or unverified code edit:
   - For web and app UI: deploy to staging or preview first (never overwrite live without explicit approval), drive the live page in a real browser across desktop, mobile, and interactive states, and inspect live screenshots via `read_file`.
   - For static, social, marketing, slide, or packaging visuals: inspect final masters at both 100% detail and real distribution scale (for example, feed thumbnail size or print bleed check) via `read_file`.
4. **Report with evidence.** Share the verified output paths or preview URL alongside inspected screenshots and any compliance check results.

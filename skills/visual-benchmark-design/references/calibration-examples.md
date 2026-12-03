# Calibration Examples (Positive vs. Negative Anchors)

Use these three layers of concrete positive and negative examples to calibrate trigger routing, Stage 3 visual DNA extraction, and Stage 4 visual quality control.

## Layer 1. Trigger boundary examples (When to run vs. skip)

| Category | Positive — Trigger `mimic` | Positive — Trigger `explore` | Negative — Skip (Do NOT invoke) |
| :--- | :--- | :--- | :--- |
| **Web / App UI** | "Imitate this Linear Bento section layout for our feature showcase." / "Match these 2 Stripe pricing screenshots for our B2B tiers." | "Redesign our homepage hero to feel flagship." / "Turn our current light hero into dark mode." / "Make our 3-tier pricing cards less cramped and prettier." | "Change the CTA button hex to `#1a73e8`." / "Fix 8px mobile padding misalignment." / "Implement this finalized Figma mockup 1:1 in React." / "Add a 6th team member card to our existing grid." / "Build an internal admin CRUD table." |
| **Social / Editorial** | "Copy the visual grammar of these 2 Xiaohongshu covers for a 6-card carousel." / "Make a YouTube thumbnail in the style of this reference." | "Design 3 high-CTR YouTube thumbnail directions." / "Create a WeChat Moments promo poster (digital)." / "Here is 1 competitor screenshot — make something way better." | "Crop this approved poster PNG to 1:1 and 4:5." / "Change the event date from Dec 3 to Dec 5." / "Redesign our CLI ASCII terminal banner." |
| **E-Com / Slides / Print** | "Recreate this Aesop studio lighting setup for our product SKU." / "Format our 10-slide deck to match this Sequoia deck reference." | "Benchmark top hardware brands for our 1:1 Amazon main image + A+ stack." / "Make our landing hero feel like Apple meets Aesop." | "Draw an internal Mermaid architecture diagram." / "Design 12 custom 24×24 SVG icons." / "Compress product PNGs to WebP." / "Plot Q1–Q4 churn for internal Slack retro." |

## Layer 2. Stage 3 visual DNA extraction (Bad vs. Good)

Reject fluffy adjectives in Stage 3. Every benchmark deconstruction must look like the **Positive** column so Stage 4 code and asset prompts have unambiguous targets.

| Domain | Negative (Vague — Reject) | Positive (Quantified Mechanics — Require) |
| :--- | :--- | :--- |
| **Web Hardware Hero (Dark Monolith)** | "Sleek dark modern hero with a clean centered product photo, bold white headline, strong contrast, and a minimal CTA that feels premium." | "Low-key `#08090A` ground (`L50=6`, ~74% quiet space), zero card boxes; subtle radial lift `#16181C` (38% width) directly behind product silhouette. Subject: `0°` front elevation, 44% canvas height, twin `45°` back-rim specular highlights separating dark anodized edges from ground. Typography: 2 text nodes only; Display Neo-Grotesque `76px / 0.98 lh / -0.035em / weight 500` (`H1:body = 4.75x`), muted eyebrow `12px / +0.14em` uppercase `#8A8F98`; single hairline pill CTA (`1px solid rgba(255,255,255,0.22)`), high-chroma accent `<1.5%` area. Omitted: trust badges, feature bullets, drop shadows, background gradients." |
| **Xiaohongshu 3:4 Editorial Cover** | "Warm minimalist cover with nice Chinese typography, clean natural photography, and clear hierarchy that stands out in feed." | "High-key warm paper `#F4F0E8` (`L50=91`), 6% outer frame rail enclosing an inset 3:4 photo window (64% canvas height, `0px` crisp corners, `4800K` side window daylight, subtle 3% film grain). Top band: 2-line licensed Serif/Songti CJK headline (`72px / 1.12 lh / -0.02em`, `#1E1B18`, max 9 chars/line, zero trailing orphan) + muted italic English index (`18px`, `#6E655A`). Bottom `1px #1E1B18` rule separating issue number (`NO.04`) and 4-char hook tag. Clear of top-right `1/N` pill and bottom 14% avatar/title fade; reads sharply at `180px` feed scale (11.4:1 contrast)." |
| **16:9 Executive Data Slide** | "Clean executive slide with big numbers, modern sans-serif typography, good whitespace, and easy to read from the back of the room." | "Asymmetric 38/62 split on `#FAFAFA` (~68% quiet space), `80px` outer safe margins (`4.2%` width). Left rail: 1 hero metric (`136px` `tabular-nums`, light weight `300`, `-0.04em` tracking, `#0F172A`) + 6-word verdict (`24px`, `#475569`). Right rail: native horizontal bar chart with zero y-axis gridlines, direct end-of-bar values (`18px` bold), 4 muted slate bars `#CBD5E1` vs. 1 highlighted brand-accent bar (`<4%` slide area). Single `11px` muted source note on bottom baseline rail. Omitted: title box, bullet wall, legend box, shadows, 3D effects." |

## Layer 2.5. Stage 2.5/3 — 3-Layer Remix & Beat-It Target (Bad vs. Good)

| Element | Negative (Lazy / Mismatched — Reject) | Positive (Same-Section + Decomposed Remix + Beat-It — Require) |
| :--- | :--- | :--- |
| **Same-section category parity** | "Designing a `/products/sku` transactional Buy-Box PDP -> mixing 1 real Buy-Box PDP (B&O) with 3 editorial marketing heroes (Apple overview, Teenage Engineering manifesto, Stripe landing hero) that lack selectors, prices, or buy boxes." | "Designing a `/products/sku` Buy-Box PDP -> ALL `>= 3` references are real transactional Hardware Buy-Box PDPs with gallery + selector + price + CTA (`B&O #overview split`, `Apple Store /shop/buy-* configurator`, `Nothing PDP`, `Ridge PDP`) across distinct layouts." |
| **Direction recipe** | "Copy Ref A's whole page and swap in our logo and product photo." | "**Recipe A (Precision Monolith):** Borrow Ref A's centered dark stillness & `44%` hardware scale (Layer 2 Lighting/Backdrop) + Ref B's clean 3-column hairline spec rail (Layer 1 Skeleton) + our licensed Grotesk `4.8x` display-to-caption scale with `<2%` forest-emerald CTA accent (Layer 3 Brand Voice)." |
| **Beat-It critique** | "Ref A already looks super clean and premium, so we will match it closely." | "**Ref A weakness:** Hides technical specs too aggressively for skeptical B2B wholesale buyers, forcing extra clicks. **Our Beat-It upgrade (budgeted in Stage 3 Layer 1 Skeleton):** Preserve Ref A's quiet dark presence by replacing its generic marketing tagline slot with 1 whisper-quiet 3-voltage tabular spec bar along the bottom rail — staying inside the `+1` region budget and `±10pp` whitespace while delivering engineering proof in 1 second." |
| **Xiaohongshu cover remix** | "Make our cover look just like this viral XHS post." | "**Recipe B (Editorial Hook):** Borrow Ref 1's low-follower viral curiosity headline structure and `180px` contrast punch (Persuasion Hook) + Ref 2's Kinfolk warm-paper inset frame and crisp Songti typography (Layer 1 & 3) -> **Beat-It upgrade:** Ref 1 suffers from messy sticker clutter and weak font hierarchy; we keep the thumb-stopping hook while elevating typography to clean magazine clarity." |

## Layer 3. Stage 4 adaptation — 8 named uncanny-valley anti-patterns

Check every right-hand adaptation against these 8 failure modes before presenting to the user:

1. **Sticker-on-Void (Lighting & Seam Mismatch)**
   - *Negative:* Dropping a flat front-lit white-backdrop product cutout onto a `#000000` benchmark -> glowing white alpha halo, floating weightless cutout, warm yellow tint clashing against cool dark canvas.
   - *Positive:* Match lighting polarity and color temperature natively (Track A defringed cutout + matched dual-layer contact/ambient shadow + color-temp grade, or Track B grounded studio relight).
2. **Frankenstein Theme (Unarbitrated Token Collision)**
   - *Negative:* Imitating a razor-sharp `0px`-radius brutalist dark layout while forcing bubbly `24px` pastel brand pills and soft serif copy onto it.
   - *Positive:* Honor Stage 1 Token Transfer Contract: under `brand-strict`, reject incompatible benchmarks in Stage 2; map tokens role-by-role rather than colliding opposing grammars.
3. **Default Tailwind Syndrome (Type-Scale Flattening)**
   - *Negative:* Reference uses `88px` tight display (`-0.04em`, `0.96 lh`) vs. `14px` technical caption (`6.3x` contrast); adaptation drops to `44px` bold sans (`0em`, `1.2 lh`) vs. `18px` body (`2.4x`), destroying authority.
   - *Positive:* Preserve the reference's exact `H1:Body` scale multiplier, tracking tightness, line-height tension, and weight polarity on licensed brand fonts.
4. **Accent Flooding (Color Proportion Blowout)**
   - *Negative:* Reference keeps accent color to `2.5%` canvas area (one CTA or highlight bar); adaptation paints headlines, icon circles, border glows, badges, and buttons in brand color (`30%+` area).
   - *Positive:* Cap high-chroma accent area at `<=1.5x` of the benchmark's accent ratio; let disciplined neutrals carry `85%+` of the frame.
5. **Anti-Void Panic (Clutter Creep)**
   - *Negative:* Reference leaves `60%` intentional quiet space; agent panics that the frame looks "empty" and stuffs in trust badges, star ratings, 3 extra feature pills, and ambient glow blobs.
   - *Positive:* Stay within `+1` text node of the benchmark and `±10pp` of its negative-space ratio. Quiet space is structural, not wasted pixels.
6. **Wrong-Silhouette Transplant (Blind Geometry Copy)**
   - *Negative:* Reference anchors a wide horizontal laptop (`2.4:1` silhouette) across the lower half; adaptation pastes a tall narrow vertical device (`1:4` silhouette) in the same center slot, leaving a tiny toothpick in empty space.
   - *Positive:* Preserve **visual mass occupancy** (`~40–50%` focal footprint) by adapting staging geometry (for example, a 3-unit staggered lineup, `35°` diagonal sweep, or dramatic macro crop).
7. **One-Hit Cover Syndrome (Series Coherence Collapse)**
   - *Negative:* Carousel Card 1 or Deck Slide 1 matches the benchmark tightly, while Cards 2–6 / Slides 2–10 devolve into generic centered bullet lists with drifting margins and font sizes.
   - *Positive:* Lock a Master-Rail Blueprint and verify a Representative Archetype Anchor Strip (`--series-strip`) before producing remaining frames.
8. **AI-Garbled Text & Hallucinated Geometry**
   - *Negative:* Asking an image generator to render headlines, spec tables, UI buttons, or etched hardware logos directly into raster pixels -> misspelled micro-type, melted bezels, wrong port counts.
   - *Positive:* Keep raster generation strictly text-free and geometry-verified; composite all typography, logos, hairlines, charts, and badges via crisp vector/HTML/native layers.

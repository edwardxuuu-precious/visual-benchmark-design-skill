# Visual Soul Deconstruction and QA Rubric

Use this rubric in Stage 3 to extract why a benchmark works and in Stage 4 to audit your right-hand adaptations before showing them to the user.

## Part 1. Five-axis soul extraction (Stage 3)

For each of the 5 or more benchmarks, record concrete observations rather than vague adjectives ("modern", "clean", "premium").

### 1. Backdrop and polarity
- What is the exact luminance polarity (pitch black `#000000`, deep charcoal, warm paper `#f5f2eb`, gallery neutral `#f3f5f4`, pure white `#ffffff`, or saturated color block)?
- Does the background stay flat, use a subtle radial spotlight behind the subject, or carry physical surface texture (stone, brushed metal, fabric, linen paper)?
- How does the subject edge separate from the background (rim light, drop shadow, contact shadow, hard cutout, or tonal fade)?

### 2. Subject scale, angle, and framing
- What percentage of the canvas area does the primary subject occupy (for example: 15% floating jewelry, 55% balanced hero, 120% cropped edge-bleed macro)?
- What is the exact camera angle (dead-on 0-degree elevation, 3/4 isometric hero, 90-degree overhead flat-lay, low heroic upward angle, or over-the-shoulder human point of view)?
- Where does the subject sit (dead center symmetry, asymmetric 60/40 split, bottom anchor bleeding off the edge)?

### 3. Lighting, contrast, and 0.3-second focal hierarchy
- Trace the viewer's eye path in the first second: Entry point (0.3s) -> Second read (1.0s) -> Supporting proof or CTA (2.5s).
- Where is the key light coming from, and what creates depth (specular metal edge, soft diffused wrap, backlit glow, crisp directional shadow)?
- What is the visual dominance ratio between subject and typography (image-first 80/20, balanced 50/50, typography-as-hero 20/80)?

### 4. Copy, chrome, and restraint
- Count the distinct text blocks, font sizes, and interactive or decorative elements.
- List what the benchmark intentionally omitted (no floating pill soup, no redundant subtitles, no boxed cards around every bullet, no multi-color gradient noise).
- Note how controls, specs, or metadata stay quiet while remaining usable (hairline dividers, monospaced technical captions, understated active states).

### 5. Context resilience
- **Web and app UI:** How does the layout stack at `~900px` tablet and `390px` mobile without giant empty slabs or tiny unreadable overlays?
- **Social covers, thumbnails, and ads:** Shrink the image mentally (or literally) to 180px wide. Does the core hook still read in half a second?
- **Slides:** Can someone at the back of a room read the main takeaway in 3 seconds?
- **Packaging and print:** Are critical elements clear of fold lines, bleed edges, and regulatory marks?

## Part 2. Pre-delivery visual QA audit (Stage 4)

Inspect every composed side-by-side PNG via `read_file` against these pass/fail gates before presenting to the user:

1. **Soul fidelity check.** Squint at left and right panels together. Do they share the same polarity, focal weight, framing scale, and restraint? If the right side looks like a generic template while the left feels sculpted, redo the right side.
2. **Asset authenticity check.** Does the right side show our real product geometry, accurate proportions, and honest materials (no hallucinated ports, warped logos, or recycled wrong-lighting photos)?
3. **Typography and alignment check.** Are brand fonts loaded properly (no accidental fallback to Times New Roman or unstyled system serif)? Are baselines aligned, line heights breathable, and zero characters clipped or overlapping?
4. **Aspect and framing check.** Are both panels proportional without stretching, ugly unintended black bars, or chopped heads/edges?
5. **Compliance and truth check.** Are all numbers, claims, certifications, and copy lines verified against the project's facts base and compliance rules?
6. **Real-scale legibility check.** For covers, ads, thumbnails, or mobile UI, confirm the primary headline and subject remain unmistakably clear even at small preview sizes.

If any single gate fails, fix the asset or mockup and re-render before showing the comparison board.

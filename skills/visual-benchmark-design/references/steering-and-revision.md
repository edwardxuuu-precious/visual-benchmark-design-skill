# Human Steering Dictionary, Surgical Revision, and Run Manifest

Visual direction rarely lands in one blind shot. Use this guide at Stage 4.5 whenever the user gives imprecise aesthetic feedback or requests a hybrid splice across options, so revisions stay surgical and never break already-approved zones.

## 1. Ten-Phrase Human Steering Dictionary

Translate subjective human critiques into concrete, repeatable visual parameter moves:

| User Feedback | Concrete Parameter Moves |
| :--- | :--- |
| **"Too stiff / too corporate / boring"** | Break dead-center symmetry into an asymmetric 60/40 or editorial split; warm neutral ground slightly; widen `H1:Body` scale ratio to `>=3.5x`; delete boxed card borders and heavy drop shadows. |
| **"Feels cheap / like an AI template"** | Cut high-chroma accent area to `<5%`; kill generic gradients and icon-in-circle grids; tighten display tracking (`-0.03em` to `-0.04em`) and line-height (`0.98–1.05`); replace generic bullets with 1 sharp visual proof. |
| **"Muddy / flat / lacks pop"** | Widen foreground-to-background luminance gap (`>=45 L*`); add crisp rim highlight or specular edge on the subject; deepen contact shadow; raise primary text contrast above WCAG AA/AAA. |
| **"Too crowded / noisy / overwhelming"** | Cut secondary copy by 30–40%; remove decorative badges/pills/subtitles; raise quiet whitespace to `>=35–50%`; consolidate to max 1 focal subject + 2 text levels. |
| **"Make typography punchier / stronger"** | Increase `H1` size +25–35% while dropping body/eyebrow down 1 step; increase weight polarity (heavy display vs. quiet muted caption); tighten display leading; keep text block compact (`<=2` lines). |
| **"Quieter / more luxury / elevated"** | Lower chroma saturation; widen outer margin rails (+2–4% canvas); shrink CTA/chrome visual weight to hairline borders; drop headline size slightly while increasing surrounding negative space. |
| **"More thumb-stopping / higher CTR"** | Enlarge primary subject/hook to `55–70%` frame height; limit cover headline to `<=8` words or `<=12` Chinese chars readable at `180px`; boost subject/ground contrast and check `--diagnostic` thumbnails. |
| **"Feels off-brand / looks too much like competitor"** | Enforce the 2-Second Brand Blindfold Test: swap >=3 orthogonal axes (brand hue/temp family, licensed brand display voice, backdrop surface/prop staging, container geometry). |
| **"Product looks pasted / floating sticker"** | Defringe cutout edges; tint product shadows toward canvas ground color; add tight dark contact shadow (ambient occlusion) directly under base + soft directional cast shadow. |
| **"Chart or slide is hard to read"** | Delete legend box and gridlines; place bold direct value labels at bar/line ends; mute all non-hero series to neutral slate and highlight only 1 takeaway bar/curve in brand accent. |

## 2. Scope-Locked Surgical Revision Protocol (Stage 4.5)

Never re-roll an entire candidate or multi-frame series when the user only asked to tweak one dimension:

1. **Declare `LOCKED` vs. `MUTATED` explicitly** before editing:
   - `LOCKED:` exact files, frames, lighting plates, crops, or tokens that must remain untouched (for example: *"Slide 1–3 layouts, Option B product lighting plate, brand palette"*).
   - `MUTATED:` exact parameter delta being executed (for example: *"Option B headline scale from 56px to 76px, tracking -0.035em; Slide 4 chart stripped of gridlines"*).
2. **Prove zero regression with a Delta Board:** Run `compose_side_by_side.py` comparing the prior version against the patched version:
   ```bash
   python3 scripts/compose_side_by_side.py \
     --preset <preset> \
     --ref option_B_v1.png \
     --our-png option_B_v2.png \
     --ref-label "BEFORE | Option B v1" \
     --our-label "AFTER | Option B v2 (Surgical Patch)" \
     --out delta_B_v1_v2.png
   ```
3. **Hybrid Reconciliation Gate:** When the user picks a hybrid (*"Option B lighting + Option A typography + Option C selector"*), render **1 reconciled Hybrid PNG** and inspect it via `read_file` before Stage 5 production code or final export. Never splice unseen combinations straight into live code.

## 3. Lightweight Run Manifest (`benchmark_run.json`) & Taste Memory (`taste_log.jsonl`)

Write a compact `benchmark_run.json` inside the working artifact/scratch directory at Stage 1 and update it at each stage. This preserves persuasion goals, chosen 3-layer remix recipes, Beat-It upgrades, and surgical locks across long sessions:

```json
{
  "run_id": "2026-12-03-briar-voltage-section",
  "mode": "explore",
  "scope": "single-frame",
  "surface": "desktop",
  "section_archetype": "transactional-hardware-buy-box-pdp",
  "transfer_contract": "brand-strict",
  "persuasion_core": {
    "audience_state": "Skeptical B2B wholesale buyer evaluating hardware reliability",
    "belief_shift": "Generic OEM vape -> Precision ceramic engineering with 3-voltage control",
    "visual_proof": "Studio hardware monolith with glowing LED mode states + whisper-quiet spec bar"
  },
  "available_sku_angles": ["front_0deg", "three_quarter_left"],
  "benchmarks": [
    {"id": "ref_a", "source": "https://example.com", "archetype": "dark-monolith", "path": "refs/ref_a.png", "cross_category": true}
  ],
  "selected_recipes": [
    {"option": "A", "skeleton_ref": "ref_b", "lighting_ref": "ref_a", "voice": "brand-grotesk", "beat_it_target": "Surface 3-voltage specs cleanly without extra clicks", "visual_hypothesis": "Dark monolith + inline spec bar improves B2B sample inquiries"}
  ],
  "candidates": [
    {"option": "A", "asset_track": "B", "our_png": "renders/opt_a.png", "pair_board": "boards/pair_a.png", "critic_rounds": 1, "status": "pass"}
  ],
  "decision": {
    "winner": "Option A",
    "locked_elements": ["Option A dark rim-lit hardware plate", "Brand dark palette"],
    "mutated_elements": ["Eyebrow spacing +0.14em"]
  },
  "retro": {
    "critic_missed_issues": [],
    "human_revision_cause": ""
  }
}
```

### Optional Cross-Session Taste & Outcome Memory (`.visual-benchmark/taste_log.jsonl`)

When working inside a persistent project workspace, read `.visual-benchmark/taste_log.jsonl` in Stage 1 (if it exists) and append **1 compact JSON line** at Stage 5. Keep it zero-setup and optional:

```json
{"date":"2026-12-03","surface":"desktop","approved_traits":["pitch-black studio restraint","quiet hairline tabular specs","high display-to-body jump"],"rejected_traits":["glowing neon borders","pill-badge clutter"],"proven_archetype":"dark-monolith + inline spec rail","visual_hypothesis":"Higher perceived engineering authority for B2B buyers","real_world_outcome":"pending"}
```

When real CTR, conversion, or audience feedback comes back later, update `real_world_outcome` (for example `"XHS CTR 9.4%, top quartile"` or `"low clicks — too quiet for feed"`) so future runs double down on visually effective winners rather than pretty designs that underperform.

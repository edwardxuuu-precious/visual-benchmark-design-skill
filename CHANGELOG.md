# Changelog

All notable changes to `visual-benchmark-design` are documented in this file.

## [3.1.0] - 2026-12-03

### Added
- **`--responsive-sheet` (`compose_side_by_side.py`):** Renders `--html` across `desktop (1440×900)`, `tablet (900×900)`, and `mobile (390×844 @2x)` with strict horizontal-overflow checks into ONE equal-height stitched responsive proof PNG + per-viewport JSON telemetry.
- **Reusable Local Reference Cache (`--cache-ref` + `--init-run` lookup):** Caches verified same-section reference PNGs into `.visual-benchmark/ref_cache/<archetype>/` (auto-gitignored) with collision-proof SHA-1 keys and `ref_index.jsonl`, automatically surfaced by `--init-run` on repeat tasks.

### Fixed (Post-v3.0 Full-Repo Deep Audit)
- **Strict Horizontal Overflow under `--allow-scroll`:** Decoupled `Horizontal overflow` from `--allow-scroll` so scrollable mobile/tablet/dashboard pages allow vertical scrolling while ALWAYS failing `scrollWidth > viewport`.
- **Hardened Host Filesystem Confinement (`compute_allowed_root`):** Fixed ancestor climbing in `/tmp` (`/private/tmp` -> `/private`), Windows drive roots (`C:\`), and `/Users` / `/home` shared roots; added `/tmp` `../../etc/passwd` 404 regression test.
- **CJK/Unicode Cache-Key Parity & Collision Safety:** Unified `make_cache_key` across `--cache-ref` and `--init-run` so CJK archetypes never bypass filtering or collide, honored `--matte` on transparent cached refs, confined `ref_index.jsonl` paths to `.visual-benchmark/`, and deduplicated `write_json_report` + `compose_pair`.
- **Inline `<svg><style>` False Font Failures & Input Validation:** Skipped lowercase SVG `<style>`/`<title>`/`<desc>`/`<metadata>`/`<template>` nodes and escaped quotes in Canvas font checks; rejected `NaN`/`Inf` `--dpr`, `--wait-ms > 55000`, and conflicting mode flags; honored `--safe-zone` in `--render-only`; fixed `--contact-sheet --cell-width` auto-column estimation and `install.sh` legacy plugin migration path.
- **Doc & Critic Rule Parity:** Restored locked-copy preservation in `craft-and-firewall.md`, added compact Domain QA Overrides (SaaS, Amazon A+, Pitch Slides, Print/Packaging) to `critic-checklist.md`, and aligned `ecommerce-and-photo.md`, `web-and-app.md`, `--help`, and `README*.md`.

## [3.0.0] - 2026-12-03

### Changed (4-Level True Progressive-Disclosure Architecture — ~75–80% Token Reduction)
- **Lean `SKILL.md` Kernel (`<= 6.5 KB`, cut in half from `12.5 KB`):** Removed inline surface/CLI boilerplate and added an explicit **Strict Progressive Loading Table** forbidding preloading unused references or reading `scripts/*.py` source code, plus main-thread vision-token hygiene (inspect composite boards in main thread; delegate per-option pixel inspection to the disposable Blind Critic subagent).
- **4 Self-Contained Domain Packs (`references/domains/*.md`, each `<= 5.5 KB`):** Replaced the monolithic `surfaces.md` + `sourcing-playbook.md` with `web-and-app.md`, `social-and-video.md`, `ecommerce-and-photo.md`, and `decks-and-print.md` so any single run loads only 1 domain file (~85% domain-rule token savings).
- **Role-Scoped Blind Critic Module (`references/critic-checklist.md`):** Separated Stage 4 QA gates, 2-Second Brand Blindfold Test, and 8 Anti-Patterns out of authoring docs so the Blind Critic subagent reads only its compact checklist while the main thread spends **0 tokens** on it.
- **Consolidated Stage 3 Craft & Firewall (`references/craft-and-firewall.md`):** Merged Token Arbitration, Originality Firewall, 3-Layer DNA / 7 Axes, Beat-It precedence, and Bad-vs-Good calibration anchors into one Stage 3 module.

### Added
- `compose_side_by_side.py --init-run <run_dir>`: Scaffolds Stage 1 directories + `benchmark_run.json` (with `section_archetype`) and prints workspace `.visual-benchmark/taste_log.jsonl` automatically so `steering-and-revision.md` costs **0 tokens** on happy-path runs.
- Enforced `SKILL.md <= 6.5 KB`, per-module progressive-disclosure byte caps, recursive `references/**/*.md` link validation, and `--init-run` regression testing in `verify_all.py`.

## [2.2.0] - 2026-12-03

### Changed (Real-World Live Test Upgrades)
- **Direct-to-Render Stage 4 Approval Gallery (No Forced Raw-Ref Pause):** Removed the default Stage 2.5 human pause on raw other-brand screenshots. The workflow now synthesizes `2–3` distinct directions / 3-layer remix recipes internally and directly builds, audits, and blind-critiques **actual rendered candidates of the user's own section**, presenting our rendered candidates first (`--ref-board` of our options + `REF | OUR` comparison sheet) at the single Stage 4 approval gate. Raw reference preview pauses are now opt-in only.
- **Strict Same-Section Functional Parity Gate (Stage 1 & Stage 2):** Required declaring the exact `section_archetype` and functional UI slots in Stage 1 and hard-rejecting category mismatches in Stage 2 (e.g., never mixing brand editorial overview heroes or manifestos into a transactional Hardware Buy-Box PDP reference set). Added Law #1 in `sourcing-playbook.md`, a Bad-vs-Good calibration row in `calibration-examples.md`, and `section_archetype` in `benchmark_run.json`.

### Fixed
- **macOS Chrome Headless Narrow Mobile (`390×844`) Viewport Clipping (`compose_side_by_side.py`):** Wrapped viewports `< 520px` wide in an exact-sized local loopback `<iframe>` so macOS Chrome `--headless=new` no longer clamps layout to `500px` and crops `110px` off the right edge; true `clientWidth === 390` and `@media (max-width: 400px)` triggers are now verified in `verify_all.py`.

## [2.1.0] - 2026-12-03

### Hardened via 10-Round Adversarial Training & Multi-Model Red-Team Audit
- **Router, Autonomy & Firewall Hardening (`SKILL.md`, `originality-firewall.md`, `sourcing-playbook.md`, `evals/trigger_cases.json`):**
  - Added explicit autonomous/no-pause exception (`/goal`, single-draft) writing only to isolated staging paths via the isolated Visual Critic, eliminating deadlocks on Stage 2.5 / Stage 4 pauses.
  - Closed the `"locked template"` competitor-clone bypass, added an explicit competitor-clone refusal protocol, and unified the global `max 1` direct competitor cap across both `mimic` and `explore` modes (`0` for packaging/identity).
  - Sharpened scope exclusions (finalized pixel-exact Figma handoffs, internal admin CRUD UI, internal analytical plots, CLI/ASCII banners, standalone micro-icon packs) and expanded `evals/trigger_cases.json` to 21 golden & adversarial edge cases.
  - Prevented digital social/WeChat posters from being routed to `a4-print-300dpi` CMYK and resolved Beat-It vs. `+1` text-node budget conflicts.
- **Multi-Surface & Native Delivery Contracts (`surfaces.md`, `asset-compositing.md`, `soul-rubric.md`, `calibration-examples.md`):**
  - Added `tablet` (`900×900`), `og-card` (`1200×630`), `email-header` (`600×300 @2x`), `aplus-std` (`970×600`), plus `--safe-zone reels` (TikTok/Reels right action column + `3:4` crop) and `--safe-zone xhs-inner`.
  - Fixed LibreOffice `.pptx` multi-slide export (`soffice --convert-to pdf && pdftoppm -png`), upgraded 3-frame strips to Representative Archetype Anchor Strips, and added sparse-SKU (1-photo), Remotion keyframes, dense SaaS (`--allow-scroll`), and pre-press vector/CMYK caveats.
  - Upgraded the isolated Visual Critic read packet (`originality-firewall.md`, `json_report`, verified facts) and clarified Gate 2 (competitor vs. cross-category archetype) & Gate 6 (desktop web hero `180px` secondary-copy exemption).
- **Compositor, Security & Audit Engine (`compose_side_by_side.py`, `install.sh`, `verify_all.py`):**
  - Hardened the ephemeral loopback HTTP server with per-run random URL tokens, project-root-first resolution & host filesystem confinement, absolute audit URLs (immune to `<base href>`), last-`</body>` injection, UTF-8 fallback, and Windows path/Chrome support.
  - Upgraded Chrome font auditing to script-aware CSS fallback stacks (stopping false positives on `'Noto Sans SC','PingFang SC','Microsoft YaHei'` and `'SF Pro Display'` while still catching missing CJK/Latin stacks), caught CSS/background-image HTTP 404s, enforced `--wait-ms >= 200` + timeout error handling, and added `--render-only` standalone audited HTML->PNG mode.
  - Fixed `I;16` 16-bit PNG scaling, CMYK ICC conversion, multiline/emoji labels, `luma_p50` 0–100 normalization, portrait/ultra-wide/tall `--diagnostic` strip proportions, OUR-only `--series-strip` + `--safe-zone`, `--ref-board` low-res warnings, `--vertical-stitch --strict-aspect` mixed-width rejection, and RGB per-channel + median-filtered `amazon-main` `#FFFFFF` / `>=85%` fill / unflattened-alpha auditing.
  - Fixed `install.sh --uninstall --migrate-legacy` and symlinked plugin target unlinking; expanded `verify_all.py` with permanent regression tests for every bug uncovered across all 10 rounds.

## [2.0.0] - 2026-12-03

### Changed (Conceptual Framework Overhaul)
- **Persuasion Core before visual form (Stage 1):** Lock audience state, belief shift (`Old Doubt -> New Belief`), and concrete visual proof object before scouting references.
- **Minimum 3 stylistically varied references floor:** Even in `mimic` mode when a user provides 1–2 references, automatically top up to `>= 3` strong same-job references with slight stylistic variation (unless one exact template is explicitly locked).
- **Double-Diamond Direction Funnel (Stage 2.5):** Added `--ref-board` in `compose_side_by_side.py` to present `3–5` varied references plus proposed 3-layer remix recipes so the user cuts to `1–2` winning directions *before* heavy asset generation and polish.
- **3-Layer Decomposed Remix + Beat-It Transcendence (Stage 3):** Reorganized visual DNA into three orthogonal remixable layers (Skeleton & Info Architecture, Lighting/Backdrop/Material, Typography & Brand Voice) and added a mandatory **Beat-It** critique naming one benchmark flaw our version deliberately improves.
- **Two-Step Lossless Build (Stage 4):** Added Step 4A (parameterized skeleton fidelity pass) -> Step 4B (100% brand transmutation & Beat-It injection) to eliminate prose-compression drift into generic AI templates.
- **Optional Cross-Session Taste & Outcome Memory (Stage 1 & Stage 5):** Added zero-setup `.visual-benchmark/taste_log.jsonl` precedent logging (`approved_traits`, `rejected_traits`, `proven_archetype`, `visual_hypothesis`, `real_world_outcome`) alongside updated `benchmark_run.json`.

### Added
- `compose_side_by_side.py --ref-board` with `--labels` and smart 3-up / 2×2 / 3×2 grid layout, plus 3-up and 5-up regression tests in `verify_all.py`.
- Layer 2.5 in `references/calibration-examples.md` illustrating Bad-vs-Good 3-Layer Remix recipes and Beat-It critiques.

## [1.1.1] - 2026-12-03

### Added
- Added `references/sourcing-playbook.md` with per-platform benchmark sources, tool routing (`xiaohongshu` MCP, live web directories, YouTube CDN, Meta Ad Library, DTC/Amazon, `apps.apple.com`, Deck archives, `The Dieline` / `Fonts In Use`), winner filters, and 3 universal sourcing laws.

## [1.1.0] - 2026-12-03

### Added
- 2-Mode Router (`mimic` / `explore`) + Scope Exclusion Gate (`SKILL.md <= 12.5 KB`).
- Progressive-disclosure references: `calibration-examples.md`, `originality-firewall.md`, `asset-compositing.md`, `steering-and-revision.md`, and `evals/trigger_cases.json`.
- `compose_side_by_side.py` upgrades: un-conflated presets (`youtube-thumb`, `slide-16x9`, `amazon-main`, `aplus-*`, `a4-print-300dpi`), `--save-our-png`, `--json-report`, `--strict-aspect`, `--safe-zone`, `--diagnostic`, `--series-strip`, `--vertical-stitch`, and `--cols auto`.

### Fixed
- B1–B5 regressions in `compose_side_by_side.py` (wide-banner `240px` distortion, RGBA black-box corruption, EXIF orientation, silent Chrome broken-img/font/overflow failure, asymmetric green chrome) plus regression fixtures in `verify_all.py`.

## [1.0.0] - 2026-12-03

### Added
- Initial release generalizing `section-benchmark-design` into `visual-benchmark-design` with 5-stage workflow, `compose_side_by_side.py`, `verify_all.py`, `plugin.json`, `install.sh`, bilingual READMEs, MIT license, and GitHub Actions CI.

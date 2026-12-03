# Changelog

All notable changes to `visual-benchmark-design` are documented in this file.

## [1.0.0] - 2026-12-03

### Added
- Generalized the earlier web-only `section-benchmark-design` workflow into `visual-benchmark-design` covering all visual design deliverables: web and mobile UI, product photography, e-commerce graphics, ad creatives, posters, social covers, slides, and packaging.
- Added progressive-disclosure references:
  - `skills/visual-benchmark-design/references/surfaces.md` (format contracts, presets, capture guidelines, and Stage 5 real-context verification per surface).
  - `skills/visual-benchmark-design/references/soul-rubric.md` (5-axis soul extraction criteria and 6-gate pre-delivery visual QA checklist).
- Upgraded `scripts/compose_side_by_side.py`:
  - Built-in presets (`desktop`, `widescreen`, `mobile`, `story`, `square`, `portrait-3x4`, `portrait-4x5`, `a4-portrait`, and `auto`).
  - Aspect-ratio-preserving `contain` default (plus `cover` and explicit `stretch`), with stderr mismatch warnings when input ratio diverges by more than 8%.
  - Cross-platform headless Chrome/Chromium discovery, `--dpr` retina scaling, CJK-safe font fallback, label truncation, and `--contact-sheet` overview composition.
- Added `scripts/verify_all.py` self-test suite validating frontmatter, byte budget, relative links, all compositor modes, mismatch warnings, negative controls, and live headless browser rendering.
- Packaged as a cross-runtime repository with `plugin.json`, `install.sh` (Antigravity, Codex, Claude Code, plus `--migrate-legacy`), bilingual READMEs, MIT license, and GitHub Actions CI.

# Domain Pack: Web Sections, Landing Pages, SaaS Dashboards & App UI

Load ONLY this domain pack for website sections, PDPs, landing pages, customer-facing SaaS/analytics dashboards, mobile app UI, OG cards, and email headers.

## 1. Surface & Preset Contracts (`compose_side_by_side.py`)

| Surface | Preset (`W×H`) | Safe-Zone / Flags | Stage 4 Renderer | Stage 5 Real-Context Exit Check |
| :--- | :--- | :--- | :--- | :--- |
| **Web section, PDP, or landing page** | `desktop` (`1440×900`), `widescreen` (`1920×1080`), `tablet` (`900×900`), or `--width 1440 --height H` | Respect sticky header height & adjacent section colors; `--save-our-png`, `--json-report` | HTML/CSS inside host-token shell + Chrome (`--html`) | Staging deploy; run `--responsive-sheet` (add `--allow-scroll` for tall multi-section landing pages; horizontal overflow still fails strictly), hover/focus states, hero media `<=250 KB` WebP/AVIF |
| **Dense B2B SaaS / analytics dashboard** | `desktop` (`1440×900`) + `tablet` (`900×900`) | Pass `--allow-scroll` for tall scrollable dashboards | HTML/CSS + real domain data + crisp SVG icons | Verify `1440px` & `900px` reflow, tabular alignment, clear filter/table hierarchy |
| **Mobile app UI / App Store cards** | `mobile` (`390×844 @2x`) | Status bar & home indicator safe areas; tap targets `>=44px` | HTML/CSS + Chrome (`--dpr 2`; narrow `<520px` auto-isolated in exact-width iframe) | Verify `390×844` and `430×932` viewports, touch targets, and contrast |
| **OG link card & email header** | `og-card` (`1200×630`), `email-header` (`600×300 @2x`) | High-contrast focal title readable at small chat/inbox preview width (`--diagnostic`) | Bespoke visual + HTML/CSS overlay | Verify crispness on both dark (`#0F0F0F`) and light (`#FFFFFF`) mail/chat clients |

## 2. Per-Surface Sourcing & Same-Section Parity (Stage 2)

- **Universal Sourcing Laws:**
  1. **Strict Same-Section Parity:** Every ref in the `>=3` set MUST match the declared `section_archetype` & functional slots. For a **transactional Buy-Box PDP** (gallery + tier/variant selector + visible price + transactional CTA + specs), use ONLY real Buy-Box PDPs (`apple.com/shop/buy-*`, B&O `#overview`, Nothing PDP, Ridge PDP) — **hard reject** brand editorial heroes (`apple.com/airpods-pro/`) or mid-page manifestos.
  2. **1 + 2/4 Rule:** Max `1` direct category competitor (functional IA only) + `2–4` cross-category craft leaders.
  3. **Resolution, Cache & Context:** Capture live shipped pages at `1440×900` (`390×844` mobile) via browser subagent, strip browser chrome, and extract computed CSS tokens (`bg`, `h1` size/lh/tracking/weight, CTA radius/height). Optionally cache verified refs via `--cache-ref <png> --section-archetype <arch> --ref-label <name>` so `--init-run` reuses them in 0s on future runs. Never pad with blurry `240px` thumbnails (`>1.5x` upscale auto-warns). Skip Cloudflare/Turnstile/login walls immediately; hard-stop after 2 consecutive blocks and ask the user for `1–2` clean screenshots.
- **Web Marketing & PDPs:** Scout via `Godly.website`, `Land-book`, `SaaSFrame`, `Dark.design`, `Minimal.gallery`, `Awwwards` -> jump to **live shipped brand URLs** (Linear, Stripe, Apple Store, B&O, Nothing, Aesop, Raycast, Ridge). Reject 2-word Dribbble concept shots.
- **Authenticated SaaS Dashboards:** Use live public OSS/product dashboards (**Grafana Play**, **Plausible Live**, **PostHog / GitHub Insights**, **Shadcn / Tremor** live blocks), `SaaSFrame`, `Refero`. Avoid fake dark-neon Dribbble charts. If target SaaS sits behind login, pair 2 public OSS dashboards + 1 user screenshot.
- **Mobile App UI / ASO:** Fetch `apps.apple.com` public full-res pages for App Store cards; use `PageFlows`, `ScreensDesign`, `Refero`, public `Mobbin` previews for in-app flows (keep ASO marketing cards separate from live in-app screens).

## 3. Domain Craft Rules (Stage 3–4)

- **Web Marketing / PDP UI:** Honor host-repo tokens (`brand-strict`), keyboard/focus ring clarity, `1440 / 900 / 390px` reflow, and desktop hero `180px` diagnostic rule (use `180px` for H1 + silhouette check only; inspect `12–13px` spec rails at full `1440px`/`900px`/`390px`).
- **Dense SaaS / Analytics Dashboards:** Exempt from marketing-hero `4.5x` type jumps and `+1` per-cell text caps! Enforce `H1:Body` `1.5x–2.2x` + `KPI:Body` `2.0x–3.0x` `tabular-nums`; count **layout regions, card density, and table column count**; separate muted semantic status tints (`green/amber/red`) from decorative brand accent `<5%`; mark Gate 3 photo audit `N/A` when `0` product photos exist (audit realistic non-Lorem data & uniform SVG icons instead); exempt from `180px` table-cell legibility.
- **Multi-Section Pages:** Lock a **Representative Archetype Anchor Strip** (`--series-strip`) covering distinct band archetypes first; audit Stage 5 remaining bands via `--render-only` (no dummy `--ref` needed).

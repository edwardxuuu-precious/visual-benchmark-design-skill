# Domain Pack: Social Covers, Carousels, Thumbnails, Video & Paid Ads

Load ONLY this domain pack for Xiaohongshu (小红书), YouTube thumbnails, Instagram 4:5, 9:16 Stories/Reels/TikTok/Remotion keyframes, digital social/WeChat posters, and paid social static ads/emails.

## 1. Surface & Preset Contracts (`compose_side_by_side.py`)

| Surface | Preset (`W×H`) | Safe-Zone / Platform Rules | Stage 4 Renderer | Stage 5 Exit Check |
| :--- | :--- | :--- | :--- | :--- |
| **Xiaohongshu 3:4 cover & carousel** | `portrait-3x4` (`1080×1440`) | Cover Slide 1: `--safe-zone xhs` (`1/N` pill, bottom title/avatar fade, amber `1:1` profile crop); inner slides: `--safe-zone xhs-inner` (auto-applied by `--series-strip --safe-zone xhs`); commercial CJK fonts only | Bespoke visual + HTML/CSS CJK overlay (`--diagnostic` + `--series-strip`) | `180px` dark/light feed clarity, `1:1` center-crop safety, zero CJK trailing orphans (`孤字`), all remaining frames audited via `--render-only` + full `--series-strip` |
| **YouTube 16:9 thumbnail** | `youtube-thumb` (`1280×720`) | `--safe-zone youtube` (duration pill, queue, red bar); **file `<=2 MB`**; zero text duplication with video title | Bespoke text-free art + HTML/CSS display type (`--diagnostic` required) | `180px` dark (`#0F0F0F`) & light (`#FFFFFF`) legibility and perimeter separation |
| **Digital social / WeChat poster** | `portrait-3x4` (`1080×1440`) or `story` (`1080×1920`) | Keep focal copy inside `1:1` share-card crop; reserve clean QR corner when needed; **never route digital posters to `a4-print-300dpi` CMYK** | Bespoke visual + HTML/CSS overlay (`--diagnostic`) | Phone-screen clarity, QR scanability, feed-crop integrity |
| **Instagram 4:5 feed / ad** | `portrait-4x5` (`1080×1350`) | Check `1:1` grid crop safety and platform ad-text limits | Bespoke art + HTML/CSS overlay (`--diagnostic`) | 0.3s mobile scroll stop at `180px` width & ad policy compliance |
| **9:16 Story / Reels / TikTok / Motion** | `story` (`1080×1920`) | `--safe-zone story` (top 14% / bottom 20%) or `--safe-zone reels` (adds right `18%` action column + `3:4` profile crop); `--diagnostic` | Static: art + HTML/CSS. Motion/Remotion: author `.tsx` -> `npx remotion still <Comp> out.png --frame=<N>` -> `--our-png` + 3-beat `--series-strip` | Clear of right-hand like/comment icons & `3:4` crop; smooth playback & readable holds in `.mp4` |

## 2. Per-Platform Sourcing & Winner Filters (Stage 2)

- **Universal Sourcing Laws:** Enforce **strict same-section parity** (covers with covers, carousel inner cards with inner cards, ads with ads), `<= 1` direct competitor + `2–4` cross-category craft leaders, resolution floor (no `240px` scrapes), and capture channel context (title, outlier ratio, saves/likes, active ad days). Never bypass CAPTCHAs/login walls; after 2 consecutive blocks, keep 2–3 open cross-category vertical refs and ask the user for `1–2` in-platform screenshots.
- **Xiaohongshu:** 1) Authorized `xiaohongshu` MCP first (`search_feeds` + `get_feed_detail`) to pull full-res URLs, captions, and top comment pain points; 2) Pair with cross-category editorial craft (`Kinfolk`, `Monocle`, `Wallpaper*`, `Fonts In Use`). Filter for **low-follower, high-save/like outlier notes** (cover/hook won, not creator fame); capture Slides `1–3` + closer.
- **YouTube Thumbnails:** Locate outlier videos beating channel baseline -> fetch official clean `1280×720` frame from `https://i.ytimg.com/vi/<VIDEO_ID>/maxresdefault.jpg`; always log **thumbnail + video title as a pair**.
- **9:16 Short-Form & Motion:** YouTube Shorts (`maxresdefault.jpg`), **Motionographer**, **LottieFiles**, **Remotion** showcase; extract 3-beat keyframes (`Hook t=0`, `Climax t=mid`, `CTA t=end`).
- **Paid Social Ads & Emails:** **Meta Ad Library** (public, no login), **TikTok Creative Center Top Ads**, **Milled** (email archive). Select ads **running 30–90+ days with repeated iterations** (sustained ad spend = real conversion proof).

## 3. Domain Craft & Multi-Frame Series Rules (Stage 3–4)

- **Feed-Scale Legibility:** Every cover, thumbnail, and ad MUST read unmistakably in `0.5s` on `--diagnostic` `180px` dark & light rows with zero safe-zone occlusion.
- **Carousel Master-Rail Blueprint:** Before Stage 4 rendering, lock outer margins, running header/eyebrow coordinate, pagination indicator (`01/06`), `H1/H2/Body` scale, and `3–4` fixed archetype slots (`Cover Hook | Step/Proof | Comparison/Data | Closer CTA`).
- **Representative Archetype Anchor Strip:** Build `3–4` representative frames covering every distinct slot and verify via `--series-strip --safe-zone xhs` (`--our-inputs` alone is valid for 3-Layer Remixes). In Stage 5, render & audit ALL remaining HTML slides via `--render-only` + full `--series-strip`.

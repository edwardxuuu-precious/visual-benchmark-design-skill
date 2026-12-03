# Visual Benchmark Design（`visual-benchmark-design`）

[English](./README.md) | 简体中文

[![CI](https://github.com/edwardxuuu-precious/visual-benchmark-design-skill/actions/workflows/ci.yml/badge.svg)](https://github.com/edwardxuuu-precious/visual-benchmark-design-skill/actions/workflows/ci.yml)
![Version](https://img.shields.io/badge/version-3.1.0-blue)
![Python](https://img.shields.io/badge/python-%3E%3D3.9-brightgreen)
![License](https://img.shields.io/badge/license-MIT-lightgrey)

一套面向**全品类高质感视觉对标、结构模仿与品牌再创作**的 Agent Skill，原生支持 **Google Antigravity**、**OpenAI Codex** 与 **Claude Code**，覆盖官网模块、商品页 PDP、落地页、Web/移动端 App UI、产品摄影、亚马逊主图与 A+、信息流广告、海报、小红书 3:4 轮播、YouTube 缩略图、可编辑 `.pptx` Pitch Deck、印刷包装与品牌视觉系统。

## `v3.0` 四层渐进式懒加载架构

1. **极简主入口 + 严控上下文（`SKILL.md <= 6.5 KB`）**：主入口体积直接砍半至 `~1,600 Token`，内置硬性「按需加载路由表」：禁止预读无关文档、禁止读取 `scripts/*.py` 源码；单次任务只加载 **1 个对应媒介包**，盲审清单仅由隔离评审子 Agent 读取（主对话 `0 Token`），改稿词典与生图协议未触发时不加载，整体文本 Token 消耗直降 **~75%–80%**。
2. **先定说服点与精确模块类别**：找图前先锁死“给谁看、打消什么顾虑、拿什么真证据”以及 `section_archetype` 必备功能槽位，并通过 `--init-run` 一键生成 `benchmark_run.json` 并自动读取 `.visual-benchmark/taste_log.jsonl`。
3. **保底 3 张严格同类别、风格微异参考**：严禁把品牌宣传大字首屏和商品购买区混在一起对标；即使 `mimic` 模式只给 1–2 张参考，也会自动按**严格同类别、跨行业非竞品**补齐到至少 3 张。
4. **直出我方实做方案（不拿别人截屏强停让你脑补）**：默认内部完成三层混搭规划后，**直接渲染 2–3 套对应你目标 section 的成品**，跑完 Chrome 硬检与独立盲审，在 Stage 4 一次性先摆出**我方成品对比板**给你挑（仅在显式要求“先看参考”时才预停）。
5. **两步无损落地 + 挑刺反超 + 视觉 Token 瘦身**：先立住精确骨架再 100% 置换成品牌真资产与授权字体；主对话优先看合成总览板，将逐张细节与像素核验下放给用完即弃的独立盲审子 Agent。

## 极简双模式 + 排除门禁

- **排除门禁（不触发）**：明确给出像素/色值/文案/日期的机械修改、成图批量裁切转 WebP、已定稿 Figma 像素级 1:1 还原、复用已有网格加同款卡片、内部后台 CRUD 表单、内部技术架构/分析图表、CLI ASCII 横幅或独立微图标包。
- **模式 1 — 定向模仿（`mimic`）**：用户提供正向非竞品目标参考（1–2 张时自动按严格同类别跨品类非竞品补齐至 `>=3` 张），直接产出 2 套实做校准变体并在 Stage 4 审批。
- **模式 2 — 对标探索（`explore`，默认）**：按跨品类配额采 3–5 张严格同类别差异化标杆 -> 内部规划 2–3 套方向/三层混搭配方 -> **直接精做并渲染我方成品** + Chrome/Pillow 硬检 + 独立盲审（`<=2` 轮）-> Stage 4 成品总览与对比板硬停拍板。
- **多帧系列规则**：轮播、Pitch Deck 与多模块落地页先锁定**代表性版式锚点条**（覆盖封面/正文/主图表/尾页），Stage 5 剩余帧用 `--render-only` + `--series-strip` 全量硬检；亚马逊 A+ 纵栈用 `--vertical-stitch --strict-aspect` 逐条校验真实相邻接缝。

## 渐进式按需加载结构（`SKILL.md <= 6.5 KB`）

- [SKILL.md](./skills/visual-benchmark-design/SKILL.md)：极简双模式路由、6 条硬规则、5 阶段骨架与硬性按需读取路由表（`<= 6.5 KB`）。
- **4 个独立媒介包（每次任务只加载对应的 1 个）：**
  - [references/domains/web-and-app.md](./skills/visual-benchmark-design/references/domains/web-and-app.md)：官网模块、商品页 PDP、落地页、高密 SaaS 后台、移动端 App UI、OG 卡片与邮件头图。
  - [references/domains/social-and-video.md](./skills/visual-benchmark-design/references/domains/social-and-video.md)：小红书（`xiaohongshu` MCP）、YouTube 缩略图、IG 4:5、9:16 Reels/TikTok/Remotion、数字海报与信息流广告。
  - [references/domains/ecommerce-and-photo.md](./skills/visual-benchmark-design/references/domains/ecommerce-and-photo.md)：亚马逊主图（`#FFFFFF` + `>=85%`）、亚马逊 A+ 纵栈、独立站商品图与纯产品摄影。
  - [references/domains/decks-and-print.md](./skills/visual-benchmark-design/references/domains/decks-and-print.md)：可编辑 `.pptx` Pitch Deck、300 DPI 印刷海报、包装刀版（`0` 竞品）与多媒介品牌系统。
- **4 个按阶段/角色触发的专职模块（不触发不占 Token）：**
  - [references/craft-and-firewall.md](./skills/visual-benchmark-design/references/craft-and-firewall.md)：Stage 3 — 三层拆解、7 轴量化 DNA、挑刺反超、令牌合同与原创防抄袭防火墙。
  - [references/critic-checklist.md](./skills/visual-benchmark-design/references/critic-checklist.md)：Stage 4 **仅限独立盲审子 Agent 读取** — 7 道门禁、2 秒品牌蒙眼测试与 8 大反模式（主对话 `0 Token`）。
  - [references/asset-compositing.md](./skills/visual-benchmark-design/references/asset-compositing.md)：仅在需要抠图、AI 重光/生图或矢量图表/商用中文字体排查时加载。
  - [references/steering-and-revision.md](./skills/visual-benchmark-design/references/steering-and-revision.md)：仅在 Stage 4.5 用户提出微调或混搭时加载。

## 快速开始

```bash
git clone https://github.com/edwardxuuu-precious/visual-benchmark-design-skill.git \
  ~/.gemini/config/plugins/visual-benchmark-design
cd ~/.gemini/config/plugins/visual-benchmark-design

# 一键安装到 Antigravity、Codex、Claude Code
./install.sh --all

# 运行全量回归与自检套件（Python 3.9+ 与 Pillow）
python3 skills/visual-benchmark-design/scripts/verify_all.py
```

### 核心命令（`compose_side_by_side.py`）

```bash
# Stage 1：缓存已验好的同类别高分参考，再一键初始化工作区并自动读取 taste_log 与缓存参考
python3 skills/visual-benchmark-design/scripts/compose_side_by_side.py \
  --cache-ref refs/bo_pdp.png --section-archetype transactional-hardware-buy-box-pdp \
  --ref-label "B&O Split PDP" --ref-url "https://www.bang-olufsen.com/en/us/speakers/beosound-a1"

python3 skills/visual-benchmark-design/scripts/compose_side_by_side.py \
  --init-run scratch/my_pdp_run --mode explore --surface desktop \
  --section-archetype transactional-hardware-buy-box-pdp --transfer-contract brand-strict

# Stage 5：一键生成桌面 1440 / 平板 900 / 手机 390 三端响应式验收总览图（严格拦横向溢出）
python3 skills/visual-benchmark-design/scripts/compose_side_by_side.py \
  --responsive-sheet --html deliverable/section.html \
  --title "三端响应式验收（1440 / 900 / 390）" --out boards/responsive_3vp.png

# Stage 4：生成我方 3 套成品直接对比总览板
python3 skills/visual-benchmark-design/scripts/compose_side_by_side.py \
  --ref-board \
  --inputs renders/option_a.png renders/option_b.png renders/option_c.png \
  --labels "OPTION A | 冷静分栏" "OPTION B | 三视角 Bento" "OPTION C | 阳光洞石" \
  --title "我方 3 套成品对比总览 — 直接挑选或混搭" \
  --out boards/our_options_showcase.png

# Stage 4：渲染 HTML + 断图/真字体/溢出硬检 + 安全区红线 + 眯眼/灰度/180px 诊断条
python3 skills/visual-benchmark-design/scripts/compose_side_by_side.py \
  --preset portrait-3x4 \
  --safe-zone xhs \
  --ref refs/ref_a.png \
  --html option_a.html \
  --save-our-png renders/option_a_full.png \
  --diagnostic boards/diag_A.png \
  --json-report reports/option_a.json \
  --ref-label "对标 | 编辑风基准" \
  --our-label "我方 | 混搭方案 A（排版反超版）" \
  --out boards/pair_A.png

# Stage 5：无对标单帧独立渲染与硬检（无需假传 --ref）
python3 skills/visual-benchmark-design/scripts/compose_side_by_side.py \
  --render-only --preset portrait-3x4 --html slide_04.html --out renders/slide_04.png --json-report reports/slide_04.json
```

## 许可协议

[MIT](./LICENSE)

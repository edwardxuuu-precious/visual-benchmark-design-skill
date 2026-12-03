# Visual Benchmark Design（`visual-benchmark-design`）

[English](./README.md) | 简体中文

[![CI](https://github.com/edwardxuuu-precious/visual-benchmark-design-skill/actions/workflows/ci.yml/badge.svg)](https://github.com/edwardxuuu-precious/visual-benchmark-design-skill/actions/workflows/ci.yml)
![Version](https://img.shields.io/badge/version-2.2.0-blue)
![Python](https://img.shields.io/badge/python-%3E%3D3.9-brightgreen)
![License](https://img.shields.io/badge/license-MIT-lightgrey)

一套面向**全品类高质感视觉对标、结构模仿与品牌再创作**的 Agent Skill，原生支持 **Google Antigravity**、**OpenAI Codex** 与 **Claude Code**，覆盖官网模块、落地页、Web/移动端 App UI、产品摄影、电商主图与亚马逊 A+、信息流广告、海报、小红书 3:4 轮播、YouTube 缩略图、可编辑 `.pptx` Pitch Deck、印刷包装与品牌视觉系统。

## `v2.2` 核心思路框架

1. **先定说服点与精确模块类别**：找图前先锁死“给谁看、打消什么顾虑、拿什么真证据”，并显式声明本次 `section_archetype` 与必备功能槽位（例如商品购买区 PDP 必须有图库+选配+价格+购买按钮）。
2. **保底 3 张严格同类别、风格微异的优质参考**：严禁把品牌宣传大字首屏和商品购买区混在一起对标；即使 `mimic` 模式只给 1–2 张参考，也会自动按**严格同类别、跨行业非竞品**补齐到至少 3 张。
3. **直出我方实做方案（不拿别人截屏强停让你脑补）**：默认不在 Stage 2.5 拿别人家的原始网页截屏暂停让你想象，而是内部完成三层混搭规划后，**直接把对应你这个 section 的 2–3 套实做设计稿渲染出来**，跑完 Chrome 硬检与独立盲审，在 Stage 4 一次性把**我方成品对比板**摆给你挑（仅在你显式要求“先看参考再做”时才预停）。
4. **三层拆解混搭 + 挑刺反超**：把参考拆成**骨架布局 / 光影材质 / 字体符号**三层按需混搭，同时强制挑出原对标的一个毛病并明确我方在哪一点反超它。
5. **两步无损落地**：先立住精确比例的参数化骨架，再 100% 置换我方真产品、授权字体、合规文案与原创分化要素，告别“文字拆解像大师、动手画回默认模板”。
6. **可选审美与结果记忆**：工作区存在 `.visual-benchmark/taste_log.jsonl` 时自动读取你的偏好与忌口，交付后追加 1 行判例与视觉假设（支持后续回填真实点击率/转化结果），越用越懂你。

## 极简双模式 + 排除门禁

- **排除门禁（不触发）**：明确给出像素/色值/文案/日期的机械修改、成图批量裁切转 WebP、已定稿 Figma 像素级 1:1 还原、复用已有网格加同款卡片、内部后台 CRUD 表单、内部技术架构/分析图表、CLI ASCII 横幅或独立微图标包。
- **模式 1 — 定向模仿（`mimic`）**：用户提供正向非竞品目标参考（1–2 张时自动按严格同类别跨品类非竞品补齐至 `>=3` 张），直接产出 2 套实做校准变体并在 Stage 4 审批。
- **模式 2 — 对标探索（`explore`，默认）**：按跨品类配额采 3–5 张严格同类别差异化标杆 -> 内部规划 2–3 套方向/三层混搭配方 -> **直接精做并渲染我方成品** + Chrome/Pillow 硬检 + 独立盲审（`<=2` 轮）-> Stage 4 成品总览与对比板硬停拍板。
- **多帧系列规则**：轮播、Pitch Deck 与多模块落地页先锁定**代表性版式锚点条**（覆盖封面/正文/主图表/尾页），Stage 5 剩余帧用 `--render-only` + `--series-strip` 全量硬检；亚马逊 A+ 纵栈用 `--vertical-stitch --strict-aspect` 逐条校验真实相邻接缝。

## 模块化文档结构（`SKILL.md <= 12.5 KB`）

- [SKILL.md](./skills/visual-benchmark-design/SKILL.md)：双模式路由、7 条硬规则与 5 阶段门禁骨架。
- [references/sourcing-playbook.md](./skills/visual-benchmark-design/references/sourcing-playbook.md)：8 大平台寻标路由表（官网、`xiaohongshu` MCP、YouTube CDN、Meta 广告库、独立站/亚马逊、App Store、Pitch Deck、`The Dieline` / `Fonts In Use`）与赢家筛法。
- [references/surfaces.md](./skills/visual-benchmark-design/references/surfaces.md)：细分媒介画幅合同、原生早渲规范（`.pptx`、300 DPI 印刷）与多帧母版轨线蓝图。
- [references/soul-rubric.md](./skills/visual-benchmark-design/references/soul-rubric.md)：三层拆解映射 7 轴视觉 DNA、分领域工艺模块、挑刺反超与 7 道 QA 门禁。
- [references/calibration-examples.md](./skills/visual-benchmark-design/references/calibration-examples.md)：触发边界正反例、Stage 3 量化示例、三层混搭与反超示例、Stage 4 八大恐怖谷反例。
- [references/originality-firewall.md](./skills/visual-benchmark-design/references/originality-firewall.md)：`brand-strict | brand-stretch | master-study` 仲裁、跨品类配额、多源混搭优势与 **2 秒品牌蒙眼防混淆测试**。
- [references/asset-compositing.md](./skills/visual-benchmark-design/references/asset-compositing.md)：实拍机位盘点、双轨合成/重光协议、可见事实公式、矢量图表与商用 CJK 排版规则。
- [references/steering-and-revision.md](./skills/visual-benchmark-design/references/steering-and-revision.md)：10 条口语微调词典、`LOCKED`/`MUTATED` 锁区手术、`benchmark_run.json` 与 `.visual-benchmark/taste_log.jsonl`。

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
# Stage 2.5：生成 3-5 张差异化参考的快速方向筛选板
python3 skills/visual-benchmark-design/scripts/compose_side_by_side.py \
  --ref-board \
  --inputs refs/ref_a.png refs/ref_b.png refs/ref_c.png \
  --labels "REF A | 暗底工业风" "REF B | 暖纸编辑风" "REF C | 强对比微距" \
  --title "Stage 2.5 方向筛选板 — 请挑选 1-2 个方向或拼装方案" \
  --out boards/direction_board.png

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

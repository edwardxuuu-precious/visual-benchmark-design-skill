# Visual Benchmark Design（`visual-benchmark-design`）

[English](./README.md) | 简体中文

[![CI](https://github.com/edwardxuuu-precious/visual-benchmark-design-skill/actions/workflows/ci.yml/badge.svg)](https://github.com/edwardxuuu-precious/visual-benchmark-design-skill/actions/workflows/ci.yml)
![Version](https://img.shields.io/badge/version-1.1.1-blue)
![Python](https://img.shields.io/badge/python-%3E%3D3.9-brightgreen)
![License](https://img.shields.io/badge/license-MIT-lightgrey)

一套面向**全品类高质感视觉对标与模仿设计**的 Agent Skill，覆盖网站模块、落地页、Web 与移动端 App UI、产品摄影、电商主图与亚马逊 A+、广告创意、海报、社媒封面与多图轮播（小红书、YouTube 缩略图、Instagram）、融资 Pitch Deck、印刷包装与品牌视觉系统。

原生支持 **Google Antigravity**、**OpenAI Codex** 与 **Claude Code**。

## 极简双模式 + 排除门禁

- **排除门禁（不触发）**：单个按钮改色、8px 错位修复、文案/日期微调、已有成图批量裁切转 WebP、内部 Mermaid 架构图，或在已有锁定模板内新增同款项。
- **模式 1 — 定向模仿（`mimic`）**：用户已自带 1–3 张明确参考图或点名具体风格。跳过大范围发散抓图，直接产出 2–3 套校准变体（如严格结构迁移 vs 品牌平衡转译），只在 Stage 4 停一次确认。
- **模式 2 — 对标探索（`explore`，默认）**：0 到 1 或无固定参考的重做。按跨品类配额采集 3–5 个差异化视觉原型，跑脚本确定性校验 + 隔离视觉评审（最多 2 轮），在 Stage 4 给出总览对比板和决策表硬停拍板。
- **多帧系列规则**：小红书轮播、Pitch Deck、多模块落地页与亚马逊 A+ 长图均先锁定 **3 帧系统锚点条**（封面 + 核心内容 + 收尾），确认主网格轨线后再无额外抓图地铺开剩余帧。

## 五阶段工作流

```text
Stage 1 锁定基线     -> 视觉任务、模式(mimic/explore)、媒介画幅预设、实拍机位盘点、Token 迁移合同
Stage 2 获取对标     -> 1-3 张自带参考(mimic) 或 3-5 个跨品类原型(explore) + 准入门禁 + 可选 2.5 缩略条
Stage 3 七轴灵魂拆解 -> 量化色板比例、排版微工艺、网格留白、主体尺度、光影物理、克制度与场景韧性
Stage 4 适配与门禁   -> 双轨素材准备 -> 真画幅/原生早渲 -> Chrome/Pillow硬检 + 隔离评审(<=2轮) -> 硬停审批
Stage 4.5 局部手术   -> 10 条口语微调翻译词典 + LOCKED/MUTATED 锁区修改 + 前后对比板/混搭核验板
Stage 5 原生落地验收 -> 按选定方向原生交付（.pptx / 300 DPI 印刷 PDF / 网页 staging）并实景核验
```

## 模块化文档结构（主文件 `< 12 KB`）

- [SKILL.md](./skills/visual-benchmark-design/SKILL.md)：主路由、7 条硬规则与 5 阶段门禁索引。
- [references/surfaces.md](./skills/visual-benchmark-design/references/surfaces.md)：拆分后的媒介画幅合同（`desktop`、`mobile`、`youtube-thumb`、`slide-16x9` 原生 `.pptx`、`portrait-3x4`、`amazon-main`、`aplus-hero`/`aplus-banner`、`a4-print-300dpi`）、封闭平台降级策略与多帧母版轨线蓝图。
- [references/sourcing-playbook.md](./skills/visual-benchmark-design/references/sourcing-playbook.md)：分平台寻标路由表与赢家筛选标准（网页、小红书 MCP、YouTube CDN、Meta/TikTok 广告库、独立站与亚马逊、App Store、Pitch Deck、The Dieline/Fonts In Use 印刷包装）及 3 条通用寻标铁律。
- [references/soul-rubric.md](./skills/visual-benchmark-design/references/soul-rubric.md)：7 轴视觉 DNA 拆解框架、分领域工艺模块、7 道 QA 门禁与上限 2 轮隔离评审协议。
- [references/calibration-examples.md](./skills/visual-benchmark-design/references/calibration-examples.md)：三层正反例（触发边界、Stage 3 量化 vs 空话示例、Stage 4 八大恐怖谷模仿反例）。
- [references/originality-firewall.md](./skills/visual-benchmark-design/references/originality-firewall.md)：`brand-strict | brand-stretch | master-study` 品牌仲裁合同、跨品类配额、净室提示词与 **2 秒品牌蒙眼防混淆测试**。
- [references/asset-compositing.md](./skills/visual-benchmark-design/references/asset-compositing.md)：实拍机位覆盖盘点、轨道 A 几何锁死合成 vs 轨道 B 锚定重打光、可见事实公式、禁用“留白给文字”陷阱、矢量图表规范与商用中文字体/防孤字规则。
- [references/steering-and-revision.md](./skills/visual-benchmark-design/references/steering-and-revision.md)：10 条人类模糊反馈翻译词典、`LOCKED`/`MUTATED` 锁区局部修改协议与 `benchmark_run.json` 运行清单。

## 快速开始

### 1. 克隆并安装到三端

推荐直接克隆到 `~/.gemini/config/plugins/visual-benchmark-design`，以后 `git pull` 即可原地更新 Antigravity，Codex 与 Claude Code 软链共用同一份源码：

```bash
git clone https://github.com/edwardxuuu-precious/visual-benchmark-design-skill.git \
  ~/.gemini/config/plugins/visual-benchmark-design
cd ~/.gemini/config/plugins/visual-benchmark-design

# 安装到 Antigravity、Codex、Claude Code
./install.sh --all

# 仅预览变更
./install.sh --dry-run --all

# 若升级自旧版 section-benchmark-design，清理旧软链
./install.sh --all --migrate-legacy

# 卸载
./install.sh --uninstall --all
```

### 2. 运行回归与自检套件

依赖 Python 3.9+ 与 `Pillow`（`pip install pillow`），仅 `--html` 渲染与预检需要本机 Chrome/Chromium：

```bash
python3 skills/visual-benchmark-design/scripts/verify_all.py
```

### 3. 合成对比板、诊断条与多帧拼接

```bash
# 查看内置画幅预设
python3 skills/visual-benchmark-design/scripts/compose_side_by_side.py --list-presets

# 网页模块：本地临时 HTTP 渲染 + 断图/缺字体/溢出硬校验 + 保留原生高分 PNG + 遥测 JSON
python3 skills/visual-benchmark-design/scripts/compose_side_by_side.py \
  --preset desktop \
  --ref ref_a.png \
  --html option_a.html \
  --save-our-png renders/option_a_1440.png \
  --json-report reports/option_a.json \
  --ref-label "REF | 暗底工业立柱" \
  --our-label "OUR ADAPTATION | 方案 A" \
  --out boards/pair_A.png

# 小红书 3:4 封面：叠小红书安全区红线 + 生成眯眼模糊/灰度/180px 信息流诊断条
python3 skills/visual-benchmark-design/scripts/compose_side_by_side.py \
  --preset portrait-3x4 \
  --safe-zone xhs \
  --ref xhs_ref.png \
  --our-png option_a.png \
  --diagnostic boards/diag_A.png \
  --ref-label "对标 | 编辑风封面" \
  --our-label "适配 | 方案 A" \
  --out boards/pair_A.png

# 多图轮播 / Deck 3 帧系统锚点条对比
python3 skills/visual-benchmark-design/scripts/compose_side_by_side.py \
  --series-strip \
  --ref-inputs ref_1.png ref_2.png ref_3.png \
  --our-inputs our_1.png our_2.png our_3.png \
  --ref-label "对标 | 3 帧轮播" \
  --our-label "我方 | 3 帧锚点条" \
  --out boards/series_A.png

# 亚马逊 A+ 零缝垂直拼接检查
python3 skills/visual-benchmark-design/scripts/compose_side_by_side.py \
  --vertical-stitch \
  --inputs module_1.png module_2.png module_3.png \
  --out boards/aplus_stack.png
```

## 许可协议

[MIT](./LICENSE)

# Visual Benchmark Design（`visual-benchmark-design`）

[English](./README.md) | 简体中文

[![CI](https://github.com/edwardxuuu-precious/visual-benchmark-design-skill/actions/workflows/ci.yml/badge.svg)](https://github.com/edwardxuuu-precious/visual-benchmark-design-skill/actions/workflows/ci.yml)
![Version](https://img.shields.io/badge/version-1.0.0-blue)
![Python](https://img.shields.io/badge/python-%3E%3D3.9-brightgreen)
![License](https://img.shields.io/badge/license-MIT-lightgrey)

一套面向**全品类视觉设计**的 5 阶段 1:1 灵魂对标 Agent Skill，覆盖网站模块、落地页、Web 与移动端 UI、产品摄影、电商主图与 A+ 图、广告创意、海报、社媒封面（小红书、YouTube 缩略图、Instagram 轮播）、PPT 幻灯片及包装设计。

原生支持 **Google Antigravity**、**OpenAI Codex** 与 **Claude Code**。

## 解决什么问题

AI 参与视觉设计时，最常见四个翻车点：

1. **未看视觉稿先改生产。** 在用户未确认方向前就直接修改线上代码或批量导出成品。
2. **拿一张旧图硬套所有风格。** 不同对标的灵魂来自完全不同的背景极性、光影方向、拍摄角度与主体比例，不能复用同一张普通素材。
3. **不看真实像素直接交付。** 字体静默回退、文字裁切、画幅被拉伸变形却无人核查。
4. **线框占位符糊弄方案。** 用 lorem ipsum 和假图做方案，换上真实产品和合规文案后立刻崩坏。

`visual-benchmark-design` 用 5 阶段强门禁工作流解决这些问题，要求所有方向先通过真实资产渲染的 1:1 左右对比板审核，经用户明确拍板后再进入最终实现或导出。

## 五阶段工作流

```text
Stage 1 锁定视觉任务 -> 明确单一核心传达目标、媒介与画幅预设、品牌基线和合规红线
Stage 2 采集 5+ 对标 -> 寻找至少 5 个同任务顶级参考，确保覆盖 5 种差异化视觉原型
Stage 3 拆解视觉灵魂 -> 从背景极性、主体尺度与角度、光影与 0.3 秒焦点层级、克制度、场景韧性五轴拆解
Stage 4 1:1 对比门禁 -> 制作匹配光影的新素材 -> 按真实画幅渲染适配稿 -> 拼接左右对比板 -> 硬停待选
Stage 5 成品落地验收 -> 按用户选定方案（或混合方案）生产/开发 -> 在真实浏览器或真实展示尺度下核验
```

## 支持的视觉媒介与预设

完整媒介规范与验证清单见 [skills/visual-benchmark-design/references/surfaces.md](./skills/visual-benchmark-design/references/surfaces.md)。

| 视觉媒介 | 内置预设 | 画布尺寸 (`W×H`) |
| :--- | :--- | :--- |
| 网站模块 / 落地页首屏 | `desktop` | `1440×900` |
| 宽屏 Hero / 幻灯片 / YouTube 缩略图 | `widescreen` | `1920×1080` |
| 移动端 App UI | `mobile` | `390×844`（默认 `@2x` DPR） |
| 竖屏 9:16 封面 / Story 广告 | `story` | `1080×1920` |
| 电商主图 / 方形商品卡片 | `square` | `1080×1080` |
| 小红书封面 / 3:4 编辑海报 | `portrait-3x4` | `1080×1440` |
| Instagram 信息流 / 4:5 竖版广告 | `portrait-4x5` | `1080×1350` |
| 印刷海报 / 传单 | `a4-portrait` | `1240×1754` |
| 纯产品摄影 / 自定义刀版尺寸 | `auto` 或 `--width`/`--height` | 按素材或指定尺寸自适应 |

## 快速开始

### 1. 克隆并安装到多端

推荐直接克隆到 `~/.gemini/config/plugins/visual-benchmark-design`，这样 `git pull` 即可原地更新 Antigravity，并通过软链同步到 Codex 和 Claude Code：

```bash
git clone https://github.com/edwardxuuu-precious/visual-benchmark-design-skill.git \
  ~/.gemini/config/plugins/visual-benchmark-design
cd ~/.gemini/config/plugins/visual-benchmark-design

# 一键安装到 Antigravity、Codex、Claude Code
./install.sh --all

# 仅预览变更，不写入文件
./install.sh --dry-run --all

# 若此前装过旧版 section-benchmark-design，顺手清理旧路径
./install.sh --all --migrate-legacy

# 卸载
./install.sh --uninstall --all
```

### 2. 运行自动化自检

依赖 Python 3.9+ 与 `Pillow`（`pip install pillow`）。仅在使用 `--html` 渲染本地 HTML 视觉稿时需要本机安装 Chrome 或 Chromium。

```bash
python3 skills/visual-benchmark-design/scripts/verify_all.py
```

### 3. 合成 1:1 左右对比板与总览图

```bash
# 查看内置画幅预设
python3 skills/visual-benchmark-design/scripts/compose_side_by_side.py --list-presets

# 网页模块：渲染 1440x900 HTML 适配稿并与原对标左右拼接
python3 skills/visual-benchmark-design/scripts/compose_side_by_side.py \
  --preset desktop \
  --ref ref_a.png \
  --html option_a.html \
  --ref-label "REF | 工业极简暗底" \
  --our-label "OUR ADAPTATION | 方案 A" \
  --out pair_A.png

# 小红书 3:4 封面：直接拼接 PNG，保持原比例不拉伸且支持中文标签
python3 skills/visual-benchmark-design/scripts/compose_side_by_side.py \
  --preset portrait-3x4 \
  --ref xhs_ref.png \
  --our-png option_a.png \
  --ref-label "对标 | 高点击编辑风" \
  --our-label "适配 | 方案 A" \
  --out pair_A.png

# 将多张对比板合成一张总览图
python3 skills/visual-benchmark-design/scripts/compose_side_by_side.py \
  --contact-sheet \
  --inputs pair_A.png pair_B.png pair_C.png \
  --title "视觉对标方案总览" \
  --out overview.png
```

## 许可协议

[MIT](./LICENSE)

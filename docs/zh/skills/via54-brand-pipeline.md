# via54-brand-pipeline — 单一矢量源品牌资产与多端 UI 规范

- **标识符**: `via54-brand-pipeline` · **版本**: `v1.0.0` · **路径**: `skills/via54-brand-pipeline/SKILL.md`
- **触发词**: `品牌Logo统一`、`矢量图标打包`、`防双Logo审查`、`设计Token同步`

## 适用场景（When to Use）

- Auditing and standardizing logos, icons, and design tokens across desktop apps, web portals, and GitHub READMEs.
- Preventing double-logo headers and rasterized/corrupt thumbnails.
- Automating dark/light `<picture>` SVG mark swaps and static asset compression.

## 互斥边界（When NOT to Use）

- Do NOT use for generative AI image/video prompt writing (use `via54-prompt-generation`).
- Do NOT commit ephemeral preview renders or 100s of scratch PNGs to source branches.

## 正负触发测试示例

**正例（应触发）**：
- Enforce standalone mark in top nav and full lockup in footer
- Generate multi-size ICO/PNG/favicon assets from one master SVG
- Optimize oversized PNG assets to WebP/Gzip for fast page loads

**负例（不应触发）**：
- Generate AI photography prompts for Midjourney
- Run Dependabot vulnerability scans
- Audit medical PPTX citations against PDFs

## Core Visual Rules

1. **Single Vector Source of Truth**: Generate all ICO/PNG/PWA icons from the canonical master SVG; never hand-edit exported bitmaps.
2. **Mark vs Lockup Hierarchy**: Use the compact standalone **mark** in sticky navbars, favicons, and compact headers; reserve the full **lockup** for footers and splash screens.
3. **Dark/Light Parity**: Wrap README headers in `<picture>` with `prefers-color-scheme: dark` sources.
4. **Performance Hygiene**: Compress hero media (WebP/AVIF + pre-compressed `.gz` where applicable) and avoid inline multi-megabyte data URIs.

> **中文注释**: 任何新仓或网页接入时，先校验顶栏无双 Logo、favicon/图标清晰且暗亮色切换可读。

See `references/asset-matrix.md`.

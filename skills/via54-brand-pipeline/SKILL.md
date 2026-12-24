---
name: via54-brand-pipeline
description: Use when unifying product logos, vector marks vs lockups, multi-platform icons (ICO/PNG/SVG/favicon), anti-double-logo headers, and static asset optimization across web and desktop tools.
license: MIT
metadata:
  author: veawho
  version: 1.0.0
  tags: brand svg logo icon favicon design-tokens web-perf
---

# via54-brand-pipeline — Single-Source Vector Brand & Multi-Platform UI Pipeline

> **中文摘要**: via54-brand-pipeline — 单一矢量源品牌资产与多端 UI 规范。Use when unifying product logos, vector marks vs lockups, multi-platform icons (ICO/PNG/SVG/favicon), anti-double-logo headers, and static asset optimization across web and desktop tools.

## When to Use

- Auditing and standardizing logos, icons, and design tokens across desktop apps, web portals, and GitHub READMEs.
- Preventing double-logo headers and rasterized/corrupt thumbnails.
- Automating dark/light `<picture>` SVG mark swaps and static asset compression.

## When NOT to Use

- Do NOT use for generative AI image/video prompt writing (use `via54-prompt-generation`).
- Do NOT commit ephemeral preview renders or 100s of scratch PNGs to source branches.

## Core Visual Rules

1. **Single Vector Source of Truth**: Generate all ICO/PNG/PWA icons from the canonical master SVG; never hand-edit exported bitmaps.
2. **Mark vs Lockup Hierarchy**: Use the compact standalone **mark** in sticky navbars, favicons, and compact headers; reserve the full **lockup** for footers and splash screens.
3. **Dark/Light Parity**: Wrap README headers in `<picture>` with `prefers-color-scheme: dark` sources.
4. **Performance Hygiene**: Compress hero media (WebP/AVIF + pre-compressed `.gz` where applicable) and avoid inline multi-megabyte data URIs.

> **中文注释**: 任何新仓或网页接入时，先校验顶栏无双 Logo、favicon/图标清晰且暗亮色切换可读。

See `references/asset-matrix.md`.

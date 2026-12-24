# via54-brand-pipeline — Single-Source Vector Brand & Multi-Platform UI Pipeline

- **Slug**: `via54-brand-pipeline` · **Version**: `v1.0.0` · **Source**: `skills/via54-brand-pipeline/SKILL.md`
- **Triggers**: `brand icon pipeline`, `vector logo unification`, `double logo audit`, `design tokens sync`

## When to Use

- Auditing and standardizing logos, icons, and design tokens across desktop apps, web portals, and GitHub READMEs.
- Preventing double-logo headers and rasterized/corrupt thumbnails.
- Automating dark/light `<picture>` SVG mark swaps and static asset compression.

## When NOT to Use

- Do NOT use for generative AI image/video prompt writing (use `via54-prompt-generation`).
- Do NOT commit ephemeral preview renders or 100s of scratch PNGs to source branches.

## Trigger Test Fixtures

**Positive cases**:
- Enforce standalone mark in top nav and full lockup in footer
- Generate multi-size ICO/PNG/favicon assets from one master SVG
- Optimize oversized PNG assets to WebP/Gzip for fast page loads

**Negative cases**:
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

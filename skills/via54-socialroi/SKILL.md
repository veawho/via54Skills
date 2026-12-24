---
name: via54-socialroi
description: Use when predicting omni-channel social media campaign ROI, 30-day search index lift, e-commerce spillover, P10/P50/P90 AI citation intervals, adstock decay, and DTC unit economics.
license: MIT
metadata:
  author: veawho
  version: 4.0.0
  tags: social-roi geo marketing-analytics adstock mmm dtc
---

# via54-socialroi — Omni-Channel Social ROI, Spillover & GEO Modeling

> **中文摘要**: via54-socialroi — 全渠道社媒 ROI 精算与 GEO 声量评估。Use when predicting omni-channel social media campaign ROI, 30-day search index lift, e-commerce spillover, P10/P50/P90 AI citation intervals, adstock decay, and DTC unit economics.

## When to Use

- Pre-campaign ROI forecasting across CN (Xiaohongshu, Douyin, Bilibili, WeChat Channels) and global (TikTok, YouTube, Instagram, X) channels.
- Measuring Generative Engine Optimization (GEO SoM), geometric adstock decay, and 11-day AI citation half-life.
- Evaluating cross-border DTC waterfalls (Stripe/3PL/returns) and SaaS LTV/CAC unit economics.

## When NOT to Use

- Do NOT use for clinical literature retrieval (use `via54-medit`).
- Do NOT use for AI image/video prompt authoring (use `via54-prompt-generation`).
- Do NOT mix private enterprise calibration data from commercial forks into public repositories.

## Core Modeling Framework

1. **Brand Stature & AI Citation Volatility**: Baseline presence priors + P10/P50/P90 confidence intervals.
2. **Geometric Adstock Decay**: `R(t) = S0 * 2^(-t / 11)` for bi-weekly refresh planning.
3. **E-Commerce Spillover & Pocket Waterfall**: 30-day search lift mapped to store UV and net contribution margin (channel fees, 3PL, return allowance).
4. **KDD GEO-Bench Signals**: Authority, statistics, citations, BLUF structure, schema markup, and independent third-party verification.

## CLI Quick Reference

```bash
python skills/via54socialroi/scripts/social_roi_cli.py --help
```

> **中文注释**: 公开开源版与私有商业版（含实盘回测校准数据集）保持仓库隔离，严禁将私密客户投放数据写入公网技能。

---
name: via54-sciforge
description: Use when orchestrating multi-stage scientific research pipelines involving AST-sandboxed simulation, statistical testing, MAP-Elites algorithm evolution, and academic manuscript drafting.
license: MIT
metadata:
  author: veawho
  version: 1.0.0
  tags: research simulation map-elites scipy statistics autonomous-science
---

# via54-sciforge — Autonomous Scientific Research, Simulation & Evolution

> **中文摘要**: via54-sciforge — 自主科研编排、沙箱模拟与算法进化。Use when orchestrating multi-stage scientific research pipelines involving AST-sandboxed simulation, statistical testing, MAP-Elites algorithm evolution, and academic manuscript drafting.

## When to Use

- End-to-end scientific pipelines combining literature synthesis, AST-sandboxed Python simulations, statistical tests (Welch t, Mann-Whitney, ANOVA, Log-Rank, BH-FDR), and 300-DPI figures.
- Evolutionary algorithm optimization via MAP-Elites grids and novelty filtering.
- Orchestrating downstream Go search (`via54ScholaBot`), EBM (`via54Medit`), and slide (`via54MedSlide`) engines via JSON contracts.

## When NOT to Use

- Do NOT use for standalone clinical PICO/GRADE queries (use `via54-medit`).
- Do NOT use for slide-by-slide PDF bbox citation audits (use `via54-evidence-slide-audit`).
- Do NOT use for AI image/video prompting (use `via54-prompt-generation`).

## 4-Repo Ecosystem Contract

| Component | Role | Language |
|---|---|---|
| `via54ScholaBot` | Fast deep-research & report search JSON producer | Go (zero Python) |
| `via54Medit` | Clinical EBM router & PDF bbox evidence verifier | Go + Python |
| `via54MedSlide` | Zero-overlap PPTX engine & PPTEval critic | Python |
| `via54SciForge` | Upstream orchestrator, sandbox simulator & evolver | Python |

> **中文注释**: `via54SciForge` 通过标准 JSON 契约编排下游引擎，避免重复造轮子。

## Safety & Reproducibility Checklist

1. Run generated experiment code only inside the AST-checked sandbox.
2. Seed RNGs deterministically and record exact parameters + statistical corrections (BH-FDR).
3. Ground manuscript claims solely in verified simulation outputs and retrieved citations.

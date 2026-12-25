---
name: via54-scholabot
description: Use when running fast headless Go CLI deep-research queries across academic databases (OpenAlex, Semantic Scholar, PubMed, arXiv, Crossref), corporate/regulatory/pharmacovigilance reports (SEC EDGAR, OpenFDA FAERS), or DOI open-access literature resolution via via54ScholaBot (`schola`).
license: MIT
metadata:
  author: veawho
  version: 1.0.0
  tags: scholabot deep-research academic sec-edgar openfda faers doi crossref go-cli
---

# via54-scholabot — Headless Go Deep-Research Engine

> **中文摘要**: via54-scholabot — 单文件 Go 无头深度研究 CLI（`schola`），聚合 OpenAlex/Semantic Scholar/PubMed/arXiv/Crossref 学术检索、SEC EDGAR 企业披露与 OpenFDA FAERS 药物警戒报告、以及 DOI 开放获取定位，无 Key 也可离线完成检索与报告骨架生成。

## When to Use

- Running multi-source deep-research synthesis across academic, regulatory, and literature scopes (`schola research "<query>" --scope all --depth 2 --out report.md`).
- Retrieving corporate filings, regulatory disclosures, and pharmacovigilance signals via **SEC EDGAR** and **OpenFDA (FAERS)** (`schola report "<company-or-drug>"`).
- Running fast, zero-Python academic aggregation across OpenAlex, Semantic Scholar, PubMed, arXiv, and Crossref (`schola academic "<topic>"`).
- Resolving a DOI to open-access full text and metadata via Unpaywall, PubMed, and Crossref (`schola lit "<doi>"`).
- Managing 3-tier persistent research memory (`schola memory`) and built-in research skills (`schola skill list`) with optional BYOK LLM routing.

## When NOT to Use

- Do NOT use for clinical EBM PICO extraction, GRADE evidence appraisal, or PDF bbox clinical audits (use `via54-medit`).
- Do NOT use for PPTX slide citation verification, PDF highlighting, or PPTEval layout checks (use `via54-evidence-slide-audit`).
- Do NOT use for AST-sandboxed scientific simulations, statistical hypothesis testing, or MAP-Elites algorithm evolution (use `via54-sciforge`).

## CLI Subcommands

| Command | Purpose |
| :--- | :--- |
| `schola research "<query>" --scope all --depth 2 --out report.md` | Full multi-source deep research pipeline (academic + report + literature) |
| `schola academic "<topic>"` | Concurrent academic search, deduplication, and ranking |
| `schola report "<company-or-drug>"` | Corporate & regulatory filings (SEC EDGAR, OpenFDA FAERS, Crossref) |
| `schola lit "<doi>"` | DOI literature metadata and open-access full-text resolution |
| `schola memory save "<key>" "<note>"` | Save persistent session/project/long-term research memory |
| `schola skill list` | List built-in research skills (review outline, evidence grading, citation check) |
| `schola doctor` | Run environment, binary, and source readiness diagnostics |
| `schola version` | Print engine version information |

## Environment & Offline Mode

- Retrieval, deduplication, memory persistence, and structured report skeleton generation work **without any API keys**.
- Optional BYOK model routing reads environment variables: `SCHOLA_DEEPSEEK_API_KEY`, `SCHOLA_MINIMAX_API_KEY`, `SCHOLA_GLM_API_KEY`, or `SCHOLA_OPENAI_API_KEY` + `SCHOLA_OPENAI_BASE_URL`.
- Never ask users to paste API keys into chat; request keys via `via54askpass` or pre-configured process environment variables.

## Standard Workflow

```bash
# 1. Verify binary and environment readiness
schola doctor

# 2. Targeted corporate/regulatory or pharmacovigilance report
schola report "Tesla"

# 3. Academic aggregation or DOI open-access resolution
schola academic "GLP-1 receptor agonists"
schola lit "10.1038/s41586-020-2649-2"

# 4. Full multi-source deep-research synthesis to Markdown
schola research "CRISPR gene editing advances" --scope all --depth 2 --out ./research.md
```

## Ecosystem Contract

- **`via54-scholabot`** (Go CLI): Fast multi-source academic, SEC EDGAR / OpenFDA FAERS regulatory report, and DOI retrieval.
- **`via54-medit`** (Go + Python): Clinical EBM (PICO / GRADE) and medical PDF bbox evidence verification.
- **`via54-evidence-slide-audit`** (Python): PPTX slide citation verification and PPTEval layout quality scoring.
- **`via54-sciforge`** (Python): Upstream autonomous research orchestration, AST-sandboxed simulation, and MAP-Elites evolution.

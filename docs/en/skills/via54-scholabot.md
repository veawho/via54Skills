# via54-scholabot — Headless Go Deep-Research Engine

- **Slug**: `via54-scholabot` · **Version**: `v1.0.0` · **Source**: `skills/via54-scholabot/SKILL.md`
- **Triggers**: `scholabot research`, `sec edgar report`, `openfda faers lookup`, `doi literature lookup`

## When to Use

- Running multi-source deep-research synthesis across academic, regulatory, and literature scopes (`schola research`).
- Querying **SEC EDGAR** corporate filings and **OpenFDA (FAERS)** pharmacovigilance signals (`schola report`).
- Fast zero-Python concurrent academic search across OpenAlex, Semantic Scholar, PubMed, arXiv, and Crossref (`schola academic`).
- Resolving DOI open-access full text (`schola lit`) with optional 3-tier persistent memory (`schola memory`).

## When NOT to Use

- Do NOT use for clinical EBM PICO extraction, GRADE appraisal, or PDF bbox clinical audits (use `via54-medit`).
- Do NOT use for PPTX citation verification or PPTEval layout audits (use `via54-evidence-slide-audit`).
- Do NOT use for AST-sandboxed scientific simulations, stats tests, or MAP-Elites evolution (use `via54-sciforge`).

## Core Subcommands

- `schola doctor` — Environment and readiness diagnostics
- `schola research "<query>" --scope all --depth 2 --out ./research.md` — Full deep-research synthesis
- `schola report "<company-or-drug>"` — SEC EDGAR / OpenFDA FAERS report lookup
- `schola academic "<topic>"` — Multi-source academic aggregation
- `schola lit "<doi>"` — DOI open-access literature resolution
- `schola memory save "<key>" "<note>"` — Persistent 3-tier research memory

## Trigger Test Fixtures

**Positive cases**:
- Run a deep research report on a public company via SEC EDGAR using schola CLI
- Query OpenFDA FAERS pharmacovigilance signals with via54ScholaBot
- Resolve a DOI to open-access full text via schola lit

**Negative cases**:
- Perform clinical PICO extraction and GRADE evidence appraisal
- Verify PPTX slide citation bounding boxes against source PDFs
- Run MAP-Elites code evolution inside an AST sandbox

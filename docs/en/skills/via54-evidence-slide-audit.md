# via54-evidence-slide-audit — PDF Citation Evidence & Academic Slide Audit

- **Slug**: `via54-evidence-slide-audit` · **Version**: `v1.0.0` · **Source**: `skills/via54-evidence-slide-audit/SKILL.md`
- **Triggers**: `pptx citation audit`, `pdf bbox highlight`, `slide layout audit`, `ppteval scoring`

## When to Use

- Auditing claims, citations, and numerical tables on presentation slides against source PDF documents.
- Running strict evidence-highlighting (`anno2ppt`) workflows with 4-dimension alignment checks.
- Scoring generated decks with deterministic Content, Design (AABB collision/margins), and Coherence metrics (`via54MedSlide`).

## When NOT to Use

- Do NOT use for initial clinical literature discovery or GRADE rating (use `via54-medit`).
- Do NOT use for AI image/video prompt crafting (use `via54-prompt-generation`).
- Do NOT use for general-purpose Python sandbox simulation (use `via54-sciforge`).

## Trigger Test Fixtures

**Positive cases**:
- Verify slide claim numbers against source PDF bbox evidence
- Run PPTEval Content/Design/Coherence audit on a deck
- Highlight matched evidence spans in a PDF cleanly

**Negative cases**:
- Query PubMed for new clinical trials
- Run Bayesian social media adstock forecasting
- Configure Synology DSM reverse proxy

## End-to-End Evidence & Slide Audit Workflow

1. **Extract Claims**: Parse slide index, citation markers, figures, and quantitative claims into a 4-column manifest (`slide`, `mark`, `citation`, `visual_content`).
2. **Evidence Matching (4-Dim Alignment)**: Match subject, intervention/comparator, metric/value equivalence, and timeframe against source PDF text, tables, and charts.
3. **Strict PDF Highlighting**: Only emit highlight bboxes that pass numerical-equivalence verification; flag ambiguous or missing matches as `UNVERIFIED` rather than guessing.
4. **Deterministic Slide QA (PPTEval 3-Axis)**:
   - **Content**: Citation coverage percentage and claim density.
   - **Design**: Zero AABB collisions, safe margin compliance, font/overflow checks.
   - **Coherence**: Outline-to-slide traceability and logical flow.

> **中文注释**: 严禁伪造匹配高亮。凡跨页/跨版本引文或表格口径不一致，一律标记待人工复核。

See `references/anno2ppt-workflow.md` for sanitized verification checklist and common failure modes.

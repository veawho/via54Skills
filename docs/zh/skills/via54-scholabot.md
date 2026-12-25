# via54-scholabot — Go 无头深度研究引擎

- **标识符**: `via54-scholabot` · **版本**: `v1.0.0` · **路径**: `skills/via54-scholabot/SKILL.md`
- **触发词**: `深度研报检索`、`SEC财报检索`、`OpenFDA药物警戒`、`DOI文献定位`

## 适用场景（When to Use）

- 通过 `schola research` 一次性串联学术、报告与文献多源深度检索并生成报告骨架。
- 检索 **SEC EDGAR** 企业财报披露与 **OpenFDA (FAERS)** 药物警戒信号（`schola report`）。
- 零 Python 依赖快速并发检索 OpenAlex / Semantic Scholar / PubMed / arXiv / Crossref（`schola academic`）。
- 通过 DOI 定位开放获取全文与元数据（`schola lit`），并利用三层本地记忆持久化研究进度。

## 互斥边界（When NOT to Use）

- 临床循证医学 PICO 提取、GRADE 证据评级或医学 PDF bbox 核查 → 使用 `via54-medit`。
- PPTX 幻灯片引文应证与 PPTEval 排版评分 → 使用 `via54-evidence-slide-audit`。
- AST 沙箱科学模拟、统计假设检验或 MAP-Elites 算法进化 → 使用 `via54-sciforge`。

## 常用子命令

- `schola doctor` — 环境自检
- `schola research "<query>" --scope all --depth 2 --out ./research.md` — 全链路深度研究
- `schola report "<company-or-drug>"` — SEC EDGAR / OpenFDA FAERS 报告检索
- `schola academic "<topic>"` — 多源学术检索与去重
- `schola lit "<doi>"` — DOI 开放获取文献定位
- `schola memory save "<key>" "<note>"` — 三层记忆持久化

## 正负触发测试示例

**正例（应触发）**：
- Run a deep research report on a public company via SEC EDGAR using schola CLI
- Query OpenFDA FAERS pharmacovigilance signals with via54ScholaBot
- Resolve a DOI to open-access full text via schola lit

**负例（不应触发）**：
- Perform clinical PICO extraction and GRADE evidence appraisal
- Verify PPTX slide citation bounding boxes against source PDFs
- Run MAP-Elites code evolution inside an AST sandbox

---
title: "SK-001｜研究階段技能盤點、路由與工單規格"
task_id: "SK-001"
status: "AI 建議，待主責者驗收"
updated: 2026-12-08
---

> **更新紀錄（2026-12-08）**：修正 §1「既有審查成果」與 §3 工單表中 `RV-001`～`RV-008` 狀態，反映八份獨立審查報告已完成交付，待主責者驗收。
>
> **更新紀錄（2026-12-08，Phase 2.1 完成）**：§3 工單表中 `RM-001`～`RM-008` 狀態更新為「已完成（待主責者驗收）」；八份修正報告已交付 `01_Research/remediation/`；Phase 2.1 完成，停止等待主責者確認，不進入 Phase 3。

# SK-001｜研究階段技能盤點、路由與工單規格

本文件為 `SK-001`（Skill Discovery and Routing）之正式交付物，依實際掃描結果盤點專案技能庫（`skills/`）、全域技能庫（`D:\System_Assets\skills\library\`）與 Hermes 本機技能目錄（`C:\Users\m8508\.hermes\skills\`），建立研究驗證、證據整合、跨研究綜整、設計建議、獨立品質審查與人工決策門檻的技能派用表與工單規格。

> **合規聲明：** 本盤點僅列示實際存在並已檢視 `SKILL.md` 之技能；未未經主責者同意安裝任何外部技能庫（如 `KalarisLabs/research-agent-skills`、`ramzacc/deep-research-skill`、`necopinus/hermes-skill-deep-research`）或開發 `[CUSTOM]` 技能（遵守 `AGENTS.md` §3、§8.2 與 `Decision-Log.md` `P-010`）。

---

## 1. 環境與既有資產確認

| 檢查項目 | 實際確認結果（2026-12-08） | 備註 |
| --- | --- | --- |
| 專案實際目錄結構 | 編號資料夾骨架已存在；`02_Curriculum/Book-01-Curriculum.md` 已移至 `02_Curriculum/`（`00_Governance/Progress.md` 仍記錄舊路徑，屬 `P-007` 範疇） | 嚴格以 `02_Curriculum/Book-01-Curriculum.md` 六篇 32 章為現行基準 |
| 研究報告狀態 | `01_Research/reports/R-001`～`R-008` 共 8 份均存在 | `R-001/003/005/006` 符合 13 節 Protocol 與 APA 7；`R-002/004/007/008` 為未編輯之 Gemini Deep Research 原始輸出，缺 Protocol 結構與 APA 7 書目 |
| 既有審查成果 | `01_Research/reviews/` 已有 8 份獨立審查報告：`RV-001-Review.md` 至 `RV-008-Review.md`（對應 R-001～R-008） | **已完成審查，待主責者驗收**；各報告採用 `tw-edu-citation-checker`、`literature-search-openalex`、`ai-output-critical-audit-designer` 等技能，配合 OpenAlex API 獨立驗證書目真實性 |
| 既有引用帳本 | `01_Research/citations-ledger.json`、`.r001-citations.json`、`.r002-citations.json` 存在 | 僅涵蓋部分 R-001/R-002 來源且 `title` 欄位為空，無法直接充當全量書目庫 |
| 現有 Agent Profiles | `00_Governance/Agent-Roles.md`（AI 建議，待 `P-009` 確認）；本機 Hermes 僅有 `C:\Users\m8508\.hermes\skills\gemini-deep-research\`，無既有 Kanban 板或獨立 Profile 設定檔 | 工單依賴與狀態記錄於本文件與 `00_Governance/Progress.md` |
| 可用研究工具與 API | Python 3、OpenAlex API（免費 polite pool）、Crossref / `doi.org`（免費）、WebSearch/WebFetch；**不啟用付費 Deep Research API** | 符合成本最佳化與零未授權付費規範 |

---

## 2. 候選技能盤點表

### 2.1 核心與建議研究技能對照

| Candidate Skill（需求類別） | Actual Skill Name | Source Repository | Skill Path | Version / Commit | Description（依實讀 SKILL.md） | Required Tools / API / MCP | Availability | Applicable Tasks | Potential Cost |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `citation-verification` | `tw-edu-citation-checker` | 全域教育技能庫（奇老師・數位敘事力社群） | `D:\System_Assets\skills\library\education\tw-edu-citation-checker\SKILL.md` | `2.2.0` | 逐筆查核作者、年份、題名、出版來源與 DOI；分開檢查文獻存在、書目正確、格式與是否支持主張 | OpenAlex / Crossref / `doi.org` / WebFetch | **Available（已實讀）** | `RV-001`～`RV-008`、`RS-002`、`QA-RS-001` | $0（免費 API） |
| `paper-lookup` | `literature-search-openalex` | 全域研究技能庫 | `D:\System_Assets\skills\library\research\literature-search-openalex\SKILL.md` | `domain` | 查詢 OpenAlex 學術資料庫、批次解析 DOI、驗證作者與期刊書目 | Python / OpenAlex REST API（polite pool） | **Available（已實讀）** | `RV-001`～`RV-008`、`RS-002` | $0（免費 polite pool） |
| `source-credibility-evaluation-protocol` | `source-credibility-evaluation-protocol` | `GarethManning/education-agent-skills` | `skills/research/source-credibility-evaluation-protocol/SKILL.md` | `v1.0 · 17b648ed` | 基於橫向閱讀與 SIFT 框架（Stop, Investigate, Find, Trace）評估來源可信度 | 瀏覽／檢索工具、模型推理 | **Available（已實讀）** | `RV-001`～`RV-008` | 模型推理（無外部費用） |
| `ai-hallucination-fact-check-protocol` | `ai-hallucination-fact-check-protocol` | `GarethManning/education-agent-skills` | `skills/research/ai-hallucination-fact-check-protocol/SKILL.md` | `v1.0 · 17b648ed` | AI 幻覺查核協議：來源重建、識別虛構引用／捏造數據／誤植年份／假共識 | OpenAlex / Crossref / 原始頁面 | **Available（已實讀）** | `RV-001`～`RV-008`、`QA-RS-001` | $0（免費 API） |
| `peer-review` / Critical Appraisal | `ai-output-critical-audit-designer` + 獨立 `reviewer` Subagent | `GarethManning/education-agent-skills` + OpenCode Subagent | `skills/editorial/ai-output-critical-audit-designer/SKILL.md` | `v1.0 · 17b648ed` | 依 Ennis 六大批判思考標準（清晰、準確、精確、相關、深度、廣度）與 AI 典型失效模式審計輸出 | 獨立 Subagent（非原作者） | **Available（已實讀）** | `RV-001`～`RV-008`、`QA-RS-001` | 模型推理 |
| `editorial-review` | `editorial-review`（故事／出版編輯）＋`content-editing`（教材內容編輯） | `danjdewhurst/story-skills` / `twe-nextgen/skills` | `skills/editorial/editorial-review/SKILL.md`、`skills/editorial/content-editing/SKILL.md` | `5176568c` / `541e1ddf` | 註：`editorial-review` 專用於小說敏感度、版權授權與人類編輯輪次（已實讀）；研究報告結構與內容編審改以 `content-editing`＋`ai-output-critical-audit-designer` 承接 | 模型推理 | **Available（已實讀，功能已校準）** | `RS-003`～`RS-007`、`QA-RS-001`、`DG-001` | 模型推理 |
| `literature-review` / Research Synthesis | 無獨立同名技能；以 `tw-edu-citation-checker` + `Research-Protocol.md` + 確定性 Python 腳本承接 | — | 缺口記錄（見 §2.3） | — | 專案與全域庫均無 `literature-review` / `evidence-mapping` 獨立技能 | Python（CSV/BibTeX 整合）+ 模型綜整 | **Missing → Equivalent Workflow** | `RS-001`、`RS-003` | $0 額外工具費 |
| `bibtex-hygiene` | 無獨立同名技能；以確定性 Python BibTeX 生成與語法驗證腳本承接 | — | 缺口記錄（見 §2.3） | — | 執行書目合併、DOI 正規化、Citation Key 統一、去重與語法檢查 | Python 3 | **Missing → Deterministic Script** | `RS-002`、`QA-RS-001` | $0 |
| `reference-manager-interop` | 無獨立安裝技能 | — | 選用，本次不需要 | — | — | — | **Not Installed（選用）** | 不適用 | $0 |
| `systematic-review-prisma` | 無獨立安裝技能（`tw-edu-research-viz` 僅供視覺化） | — | 條件式使用；本專案非 PRISMA 系統性回顧 | — | 依規範不得將本綜整宣稱為 PRISMA 系統性回顧 | — | **Not Used（依規範排除）** | 不適用 | $0 |
| `deep-research` | `gemini-deep-research`（本機 Hermes）＋原生 `deep-research` | 本機自建 / 內建 | `C:\Users\m8508\.hermes\skills\gemini-deep-research\SKILL.md` | 本機版 | 深度研究（涉及額外 API 費用） | `GEMINI_API_KEY`（未設定） | **Restricted（須主責者批准）** | **本次不執行**（缺口記錄於交付報告） | 付費（禁止未批准啟用） |

### 2.2 領域設計支援技能（已安裝於專案 `skills/`）

| 功能類別 | 專案實際已安裝技能 | 路徑 | 適用工單 |
| --- | --- | --- | --- |
| Curriculum Design / Learning Objectives / Sequencing | `curriculum-knowledge-architecture-designer`、`learning-progression-builder`、`scope-and-sequence-designer`、`backwards-design-unit-planner`、`learning-objectives`、`coverage-audit` | `skills/curriculum/*/SKILL.md` | `RS-004` |
| Narrative Design / Continuity | `plot-structure`、`character-management`、`worldbuilding`、`series-continuity`、`revision-continuity`、`scenario-generation` | `skills/narrative/*/SKILL.md`、`skills/integration/scenario-generation/SKILL.md` | `RS-005` |
| Instructional Design / Learning Science | `explicit-instruction-sequence-builder`、`didactic-reduction`、`variation-theory-task-designer`、`cognitive-load-analyser`、`worked-example-fading-designer`、`retrieval-practice-generator`、`spaced-practice-scheduler`、`interleaving-unit-planner`、`erroneous-example-designer` | `skills/pedagogy/*/SKILL.md`、`skills/learning-science/*/SKILL.md` | `RS-006` |
| Assessment / Rubrics / Feedback | `assessment-design`、`criterion-referenced-rubric-generator`、`assessment-validity-checker`、`checking-for-understanding-protocol-designer`、`feedback-quality-analyser`、`error-analysis-protocol` | `skills/assessment/*/SKILL.md`、`skills/metacognition/error-analysis-protocol/SKILL.md` | `RS-007` |
| Data / Format Processing & QA | 確定性 Python 腳本（CSV/BibTeX/Markdown 驗證）＋獨立 `reviewer` Subagent | 暫存執行腳本（不污染專案目錄） | `RS-001`、`RS-002`、`QA-RS-001` |

### 2.3 技能缺口與第三方來源評估建議（未安裝，供主責者參考）

- **缺失但可由現有工具充分替代者**：`bibtex-hygiene`（確定性 Python 腳本更可靠且零幻覺）、`CSV/YAML processing`（Python 標準庫 `csv`/`json`）。
- **可選評估之外部來源**：若後續階段需長期執行大規模學術文獻回顧，可於取得主責者審查與同意後，針對性評估 `KalarisLabs/research-agent-skills` 中的單一文獻綜整技能（不得整庫安裝，須先查核授權與程式碼，遵守 `V-003`、`R-009`）。本階段不需安裝即可完成所有驗收目標。

---

## 3. Hermes Kanban 工單與技能派用總表

> **工作區說明**：所有正式成果直接寫入專案持久性目錄 `01_Research/`；本機環境未啟用獨立 Hermes Kanban 資料庫，故以本表與 `00_Governance/Progress.md` 作為工單狀態與依賴追蹤基準。

| Task ID | Objective | Assigned Role | Dependencies | Input Files | Primary Skills | Supporting Skills / Tools | Output Path | Acceptance Criteria | Cost Restrictions | Status |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `SK-001` | 盤點全域／Hermes／專案技能並建立路由 | Research Orchestrator (`ORCH`) | 無 | `AGENTS.md`、`skills/SKILL-REGISTRY.md`、全域與 Hermes 技能目錄 | 技能盤點與路由規範 | `task-observer` | `01_Research/Skill-Discovery-and-Routing.md` | 實讀候選 `SKILL.md`；不虛構安裝狀態；零未授權安裝 | $0 外部 API | 已完成（待驗收） |
| `RV-001`～`RV-008` | 獨立審查 R-001～R-008 之引用真實性、結論一致性、方法強度、台灣 EFL 適用性與 Protocol 合規度 | Research Reviewer (`RES`) | `SK-001` | `01_Research/reports/R-001`～`R-008`、`Research-Protocol.md`、`02_Curriculum/Book-01-Curriculum.md`、`Decision-Log.md` | `tw-edu-citation-checker`、`ai-output-critical-audit-designer` | `literature-search-openalex`、`source-credibility-evaluation-protocol`、`ai-hallucination-fact-check-protocol`、OpenAlex/Crossref API | `01_Research/reviews/RV-001-Review.md`～`RV-008-Review.md` | 每筆核心證據標記 Verified / Partially Verified / Unverified / Contradicted；區分書目核實與結論核實；明記全文取得限制 | 僅免費學術 API | **已完成（待主責者驗收）** |
| `RS-001` | 整合八份研究與審查結果為統一證據矩陣 | Evidence Integrator (`RES`) | `RV-001`～`RV-008` | `RV-001`～`RV-008`、`R-001`～`R-008`、`Research-Protocol.md` | `tw-edu-citation-checker` + Evidence Mapping 規範 | Python `csv` 確定性驗證腳本 | `01_Research/evidence/Evidence-Matrix.csv` | 18 欄完整、統一 `EV-xxx` ID、合併重複、保留衝突、不將未查證標為已確認、AI 推論不混入 `Key_Finding` | $0 外部 API | 待執行 |
| `RS-002` | 合併去重八份報告參考文獻並建立正規化 BibTeX | Evidence Integrator (`RES`) | `RV-001`～`RV-008` | `RV-001`～`RV-008`、OpenAlex/Crossref 驗證紀錄 | `tw-edu-citation-checker` + Python BibTeX 確定性驗證 | `literature-search-openalex` | `01_Research/evidence/Bibliography.bib` | 書目去重、DOI 正規化、Citation Key 統一、BibTeX 語法通過腳本檢查、無虛構書目 | $0 外部 API | 待執行 |
| `RS-003` | 跨研究證據綜整與六層論述分離 | Research Synthesizer (`RES`/`CUR`) | `RS-001`、`RS-002` | `Evidence-Matrix.csv`、`Bibliography.bib`、`RV-001`～`RV-008` | Research Synthesis 規範、`ai-output-critical-audit-designer` | `content-editing` | `01_Research/synthesis/Research-Synthesis.md` | 明確區分 6 層論述；重要論述皆附 `EV-xxx`；整合衝突與互補，非摘要串接 | 模型推理 | 待執行 |
| `RS-004` | 轉化課程設計研究建議 | Research Synthesizer (`CUR`) | `RS-003` | `Research-Synthesis.md`、`Evidence-Matrix.csv`、`02_Curriculum/Book-01-Curriculum.md` | `curriculum-knowledge-architecture-designer`、`learning-progression-builder` | `scope-and-sequence-designer`、`backwards-design-unit-planner` | `01_Research/synthesis/Curriculum-Design-Recommendations.md` | 每項含統一 11 欄位、初始狀態 `Proposed`、無直接實證者標 `Design Hypothesis`、不擅改 32 章基準 | 模型推理 | 待執行 |
| `RS-005` | 轉化敘事設計研究建議 | Research Synthesizer (`NAR`) | `RS-003` | `Research-Synthesis.md`、`Evidence-Matrix.csv`、`Project-Charter.md` | `plot-structure`、`series-continuity` | `scenario-generation`、`revision-continuity` | `01_Research/synthesis/Narrative-Design-Recommendations.md` | 同統一 11 欄位；僅提研究支持原則，不建 Story Bible 或撰寫正式故事 | 模型推理 | 待執行 |
| `RS-006` | 轉化教學設計研究建議 | Research Synthesizer (`IDW`) | `RS-003` | `Research-Synthesis.md`、`Evidence-Matrix.csv`、`R-001/005/006` | `explicit-instruction-sequence-builder`、`cognitive-load-analyser` | `worked-example-fading-designer`、`spaced-practice-scheduler`、`interleaving-unit-planner`、`variation-theory-task-designer` | `01_Research/synthesis/Instructional-Design-Recommendations.md` | 同統一 11 欄位；每項說明適用條件與反例，不盲從流行策略 | 模型推理 | 待執行 |
| `RS-007` | 轉化評量設計研究建議 | Research Synthesizer (`IDW`/`QA-L`) | `RS-003` | `Research-Synthesis.md`、`Evidence-Matrix.csv`、`R-005/007`、`Decision-Log.md` (`D-009`, `P-005`) | `assessment-design`、`criterion-referenced-rubric-generator` | `assessment-validity-checker`、`feedback-quality-analyser`、`error-analysis-protocol` | `01_Research/synthesis/Assessment-Design-Recommendations.md` | 同統一 11 欄位；遵守 `D-009`；所有權重與門檻標為 `Proposed` / `Design Hypothesis` | 模型推理 | 待執行 |
| `QA-RS-001` | 獨立品質審查與自動化格式／引用稽核 | QA Reviewer（獨立 `reviewer` Subagent） | `RS-004`～`RS-007` | 所有 `RV-*`、`evidence/*`、`synthesis/*`、`Project-Charter.md`、`Research-Protocol.md`、`Decision-Log.md` | 獨立 `reviewer` Subagent + `ai-output-critical-audit-designer` | 確定性 Python 稽核腳本（CSV/BibTeX/EV-ID/11欄檢查） | `01_Research/reviews/Research-QA-Report.md` | 非原作者獨立執行；檢核 11 項品質門檻；不通過則退回修正並重驗 | 模型推理（$0 外部 API） | 待執行 |
| `DG-001` | 彙整待專案主責者裁決之設計決策 | Research Orchestrator (`ORCH`) | `QA-RS-001` | `Research-Synthesis.md`、四份 Recommendations、`Research-QA-Report.md`、`Decision-Log.md` | Decision Analysis 規範 | `content-editing` | `01_Research/synthesis/Pending-Design-Decisions.md` | 每項含 12 欄位、狀態 `Pending`；不修改 `Decision-Log.md` 或批准任何決策 | 模型推理 | 待執行 |

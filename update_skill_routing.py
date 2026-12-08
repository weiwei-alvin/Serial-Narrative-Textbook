# -*- coding: utf-8 -*-
with open('01_Research/Skill-Discovery-and-Routing.md', 'r', encoding='utf-8') as f:
    content = f.read()

# Replace the RS-003 row
old_rs003 = '| `RS-003` | 跨研究證據綜整與六層論述分離 | Research Synthesizer (`RES`/`CUR`) | `RS-001`、`RS-002` | `Evidence-Matrix.csv`、`Bibliography.bib`、`RV-001`～`RV-008` | Research Synthesis 規範、`ai-output-critical-audit-designer` | `content-editing` | `01_Research/synthesis/Research-Synthesis.md` | 明確區分 6 層論述；重要論述皆附 `EV-xxx`；整合衝突與互補，非摘要串接 | 模型推理 | 待執行 |'

new_rs003 = '| `RS-003` | 跨研究證據綜整與六層論述分離，四類設計建議併入 | Research Synthesizer (`RES`/`CUR`) | `RS-001`、`RS-002` | `Evidence-Matrix.csv`、`Bibliography.bib`、`RV-001`～`RV-008` | Research Synthesis 規範、`ai-output-critical-audit-designer` | `content-editing` | `01_Research/synthesis/Research-Synthesis.md` | 明確區分 6 層論述；重要論述皆附 `EV-xxx`；整合衝突與互補，非摘要串接；包含四類 Design Recommendations（課程、敘事、教學、評量） | 模型推理 | 待執行 |'

content = content.replace(old_rs003, new_rs003)

# Remove RS-004 to RS-007 rows
old_rs004 = '| `RS-004` | 轉化課程設計研究建議 | Research Synthesizer (`CUR`) | `RS-003` | `Research-Synthesis.md`、`Evidence-Matrix.csv`、`02_Curriculum/Book-01-Curriculum.md` | `curriculum-knowledge-architecture-designer`、`learning-progression-builder` | `scope-and-sequence-designer`、`backwards-design-unit-planner` | `01_Research/synthesis/Curriculum-Design-Recommendations.md` | 每項含統一 11 欄位、初始狀態 `Proposed`、無直接實證者標 `Design Hypothesis`、不擅改 32 章基準 | 模型推理 | 待執行 |'
content = content.replace(old_rs004, '')

old_rs005 = '| `RS-005` | 轉化敘事設計研究建議 | Research Synthesizer (`NAR`) | `RS-003` | `Research-Synthesis.md`、`Evidence-Matrix.csv`、`Project-Charter.md` | `plot-structure`、`series-continuity` | `scenario-generation`、`revision-continuity` | `01_Research/synthesis/Narrative-Design-Recommendations.md` | 同統一 11 欄位；僅提研究支持原則，不建 Story Bible 或撰寫正式故事 | 模型推理 | 待執行 |'
content = content.replace(old_rs005, '')

old_rs006 = '| `RS-006` | 轉化教學設計研究建議 | Research Synthesizer (`IDW`) | `RS-003` | `Research-Synthesis.md`、`Evidence-Matrix.csv`、`R-001/005/006` | `explicit-instruction-sequence-builder`、`cognitive-load-analyser` | `worked-example-fading-designer`、`spaced-practice-scheduler`、`interleaving-unit-planner`、`variation-theory-task-designer` | `01_Research/synthesis/Instructional-Design-Recommendations.md` | 同統一 11 欄位；每項說明適用條件與反例，不盲從流行策略 | 模型推理 | 待執行 |'
content = content.replace(old_rs006, '')

old_rs007 = '| `RS-007` | 轉化評量設計研究建議 | Research Synthesizer (`IDW`/`QA-L`) | `RS-003` | `Research-Synthesis.md`、`Evidence-Matrix.csv`、`R-005/007`、`Decision-Log.md` (`D-009`, `P-005`) | `assessment-design`、`criterion-referenced-rubric-generator` | `assessment-validity-checker`、`feedback-quality-analyser`、`error-analysis-protocol` | `01_Research/synthesis/Assessment-Design-Recommendations.md` | 同統一 11 欄位；遵守 `D-009`；所有權重與門檻標為 `Proposed` / `Design Hypothesis` | 模型推理 | 待執行 |'
content = content.replace(old_rs007, '')

# Update QA-RS-001
old_qa = '| `QA-RS-001` | 獨立品質審查與自動化格式／引用稽核 | QA Reviewer（獨立 `reviewer` Subagent） | `RS-004`～`RS-007` | 所有 `RV-*`、`evidence/*`、`synthesis/*`、`Project-Charter.md`、`Research-Protocol.md`、`Decision-Log.md` | 獨立 `reviewer` Subagent + `ai-output-critical-audit-designer` | 確定性 Python 稽核腳本（CSV/BibTeX/EV-ID/11欄檢查） | `01_Research/reviews/Research-QA-Report.md` | 非原作者獨立執行；檢核 11 項品質門檻；不通過則退回修正並重驗 | 模型推理（$0 外部 API） | 待執行 |'

new_qa = '| `QA-RS-001` | 獨立品質審查與自動化格式／引用稽核 | QA Reviewer（獨立 `reviewer` Subagent） | `RS-003` | 所有 `RV-*`、`evidence/*`、`synthesis/*`、`Project-Charter.md`、`Research-Protocol.md`、`Decision-Log.md` | 獨立 `reviewer` Subagent + `ai-output-critical-audit-designer` | 確定性 Python 稽核腳本（CSV/BibTeX/EV-ID/11欄檢查） | `01_Research/reviews/Research-QA-Report.md` | 非原作者獨立執行；檢核 11 項品質門檻；不通過則退回修正並重驗 | 模型推理（$0 外部 API） | 待執行 |'

content = content.replace(old_qa, new_qa)

# Update DG-001
old_dg = '| `DG-001` | 彙整待專案主責者裁決之設計決策 | Research Orchestrator (`ORCH`) | `QA-RS-001` | `Research-Synthesis.md`、四份 Recommendations、`Research-QA-Report.md`、`Decision-Log.md` | Decision Analysis 規範 | `content-editing` | `01_Research/synthesis/Pending-Design-Decisions.md` | 每項含 12 欄位、狀態 `Pending`；不修改 `Decision-Log.md` 或批准任何決策 | 模型推理 | 待執行 |'

new_dg = '| `DG-001` | 彙整待專案主責者裁決之設計決策 | Research Orchestrator (`ORCH`) | `QA-RS-001` | `Research-Synthesis.md`、`Research-QA-Report.md`、`Decision-Log.md` | Decision Analysis 規範 | `content-editing` | `01_Research/synthesis/Pending-Design-Decisions.md` | 每項含 12 欄位、狀態 `Pending`；不修改 `Decision-Log.md` 或批准任何決策 | 模型推理 | 待執行 |'

content = content.replace(old_dg, new_dg)

with open('01_Research/Skill-Discovery-and-Routing.md', 'w', encoding='utf-8') as f:
    f.write(content)

print('Done!')
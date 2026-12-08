---
document_title: "Skill Routing"
chinese_title: "依交付物選用技能"
aka: []
established_date: 2026-12-07
updated_date: 2026-12-07
version: 1.0.0
---

# 依交付物選用技能

從符合工單交付物的一列開始，由左至右讀取並執行。只有命中該列條件才套用。以 [登記表](SKILL-REGISTRY.md) 的分類路徑定位正文；後一步沿用前一步的輸出。表內階段沿用 plan.md。跨階段任務在每次交接附上輸入版本、技能路徑、產出與未決問題。

| 階段與任務 | 執行順序 | 交付與檢核 |
|---|---|---|
| 0 讀者與使用情境 | needs-analysis → learning-objectives | 區分已知需求與訪談假設；待主責者確認讀者 |
| 1 課程地圖 | competency-unpacker → curriculum-knowledge-architecture-designer → learning-progression-builder → scope-and-sequence-designer | 先備、章序與可觀察成果；保留第一冊六篇 32 章 |
| 1 比對基準與單元設計 | curriculum-crosswalk → coverage-audit → backwards-design-unit-planner | 對應證據、缺口、單元終點與評量 |
| 2 故事主線與設定 | premise-workshop → story-init → plot-structure；依需求加 worldbuilding、character-management、theme-craft、genre-craft、voice-style | 主責者確認題材後建立設定、主線與語氣；索引交 story-maintenance |
| 2 課程與故事對照 | scenario-generation → scene-craft → coverage-audit | 一列對應章目標、角色意圖、情境及輸出。人工核對文法範圍與前後章承接 |
| 3 樣章教學與示範 | didactic-reduction → explicit-instruction-sequence-builder → think-aloud-script-generator → worked-example-fading-designer → practice-problem-sequence-designer | 示範、引導練習、獨立應用及解答 |
| 3 難度與差異化 | language-demand-analyser → vocabulary-tiering-tool → text-complexity-analyser → cognitive-load-analyser → differentiation-adapter → scaffolded-task-modifier | 紀錄保留的共同目標與各層撤架點 |
| 3 閱讀、寫作或論證 | reading-comprehension-strategy-selector；寫作採 academic-language-sentence-frame-generator → disciplinary-writing-scaffold；論證再加 argument-structure-scaffold-generator | 依產出選分支，核對閱讀證據、文類與獨立寫作 |
| 3–5 中譯英與評量 | learning-objectives → assessment-design → criterion-referenced-rubric-generator → assessment-validity-checker | 人工核對語意、限制條件、可接受變體及計分；兩項翻譯 Custom 仍待開發 |
| 3–5 理解檢核 | checking-for-understanding-protocol-designer → feedback-quality-analyser；若使用者明示再用 formative-assessment-technique-selector | 檢核問題、判讀依據與後續教學 |
| 4–5 章稿與連續性 | scene-craft → chapter-writing → revision-continuity → series-continuity → story-maintenance | 依核准模板核對章初、章末、知識回收與跨冊銜接 |
| 4–5 概念對比與複習 | variation-theory-task-designer → erroneous-example-designer → retrieval-practice-generator → spaced-practice-scheduler → interleaving-unit-planner | 對比案例、錯例與跨章回收排程 |
| 4–5 反思與自學 | elaborative-interrogation-generator → self-explanation-prompt-designer → error-analysis-protocol → metacognitive-prompt-library → self-regulation-scaffold-generator | 依據實際作答選擇追問、反思與下一次練習 |
| 跨階段 研究查核 | research → source-credibility-evaluation-protocol → ai-hallucination-fact-check-protocol | 主張逐項對應可查來源 |
| 6 編輯與模擬審查 | content-editing → editorial-review → line-editing；AI 稿加 ai-output-critical-audit-designer；使用者指定時才用 panel-review | 分開結構與逐句修訂；模擬分數不可充當人工驗收 |
| 6 試讀與試教 | reader-panel 作模擬預檢；實際試教採 lesson-observation-protocol-designer → gap-analysis-from-student-work → feedback-triage；後續依研究問題選 lesson-study-cycle-designer 或 teacher-inquiry-cycle-designer | 分開記錄模擬意見、真人觀察與匿名作品證據 |
| 6 排版與交付 | publishing → canvas-design（有視覺設計時）→ docx → pdf | 教用、學用版本各自開檔、比對題答及頁面 |
| 治理與技能維護 | 全域 task-observer 依 R7 啟動；共編文件按授權狀態選 doc-coauthoring；獲授權開發技能才用 skill-creator | 可查證的決策、技能測試與交接 |

## 跨分類引用與降級

- 來自 story-skills 的 research、editorial-review、line-editing、reader-panel、feedback-triage、publishing 仍引用上游相鄰的 story-maintenance。遇到該相對路徑，改從 [共用規約](narrative/story-maintenance/references/conventions.md) 或 [連續性檢查](narrative/story-maintenance/references/continuity-checks.md) 讀取同名資源。genre-craft 的上游 examples 需要時從登記表固定 commit 查閱。story-maintenance 的 art/map.png 是文件中的範例。
- 故事技能建立檔案或更新索引前，先對照專案既有目錄與核准範圍。可採用上游列出的手動流程，無須初始化另一套故事專案。
- 六項 Custom 的功能由工單指派人員按既有課程、文本及評量規準人工檢查，清楚記為人工處理；如工單明訂必須執行指定技能，將該步標為受阻。
- `disable-model-invocation: true` 的技能保留使用者呼叫限制。使用者尚未指定時，採同列其他步驟或人工審查。

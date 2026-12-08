---
document_title: "Skill Registry"
chinese_title: "技能登記表"
aka: []
established_date: 2026-12-07
updated_date: 2026-12-07
version: 1.0.0
---

# 技能登記表

74 個專案套件按實際相對路徑列示。來源連結鎖定完整 commit；表內短碼可用來核對版本。輸入、輸出欄是本專案採用的交付契約。依賴列出閱讀或執行的主要先備；工具依工作分支選用。


## assessment

| 技能入口 | 來源版本 | 授權 | 用途 | 輸入 | 輸出 | 依賴／限制 |
|---|---|---|---|---|---|---|
| [assessment-design](assessment/assessment-design/SKILL.md) | [twe-nextgen/skills · 541e1ddf](https://github.com/twe-nextgen/skills/tree/541e1ddf7bae353d6385b4a832a7944fedfc6cad/skills/assessment-design) | MIT | 評量設計 | 目標與可觀察行為 | 評量任務及證據 | 模型與左列輸入 |
| [assessment-validity-checker](assessment/assessment-validity-checker/SKILL.md) | [GarethManning/education-agent-skills · v1.0 · 17b648ed](https://github.com/GarethManning/education-agent-skills/tree/17b648edd3aeab085f3cae80c5c0d769b71cf7c1/skills/curriculum-assessment/assessment-validity-checker) | CC BY-SA 4.0 | 評量效度檢查 | 目標、試題與計分法 | 效度威脅與修正表 | 模型與左列輸入 |
| [checking-for-understanding-protocol-designer](assessment/checking-for-understanding-protocol-designer/SKILL.md) | [GarethManning/education-agent-skills · v1.0 · 17b648ed](https://github.com/GarethManning/education-agent-skills/tree/17b648edd3aeab085f3cae80c5c0d769b71cf7c1/skills/explicit-instruction/checking-for-understanding-protocol-designer) | CC BY-SA 4.0 | 理解檢核協議設計 | 易錯概念與例題 | 全班理解檢核與分流規則 | 模型與左列輸入 |
| [criterion-referenced-rubric-generator](assessment/criterion-referenced-rubric-generator/SKILL.md) | [GarethManning/education-agent-skills · v1.0 · 17b648ed](https://github.com/GarethManning/education-agent-skills/tree/17b648edd3aeab085f3cae80c5c0d769b71cf7c1/skills/curriculum-assessment/criterion-referenced-rubric-generator) | CC BY-SA 4.0 | 標準參照規準生成 | 學習成果與作品樣例 | 含層級描述的評分規準 | 模型與左列輸入 |
| [feedback-quality-analyser](assessment/feedback-quality-analyser/SKILL.md) | [GarethManning/education-agent-skills · v1.0 · 17b648ed](https://github.com/GarethManning/education-agent-skills/tree/17b648edd3aeab085f3cae80c5c0d769b71cf7c1/skills/memory-learning-science/feedback-quality-analyser) | CC BY-SA 4.0 | 回饋品質分析 | 原始回饋及學生作品 | 可操作的回饋修訂 | 模型與左列輸入 |
| [formative-assessment-technique-selector](assessment/formative-assessment-technique-selector/SKILL.md) | [GarethManning/education-agent-skills · v1.0 · 17b648ed](https://github.com/GarethManning/education-agent-skills/tree/17b648edd3aeab085f3cae80c5c0d769b71cf7c1/skills/curriculum-assessment/formative-assessment-technique-selector) | CC BY-SA 4.0 | 形成性評量技術選擇 | 課中決策與時間 | 形成性評量方法及追問 | 模型與左列輸入；上游禁止模型自動呼叫，需使用者明示 |

## curriculum

| 技能入口 | 來源版本 | 授權 | 用途 | 輸入 | 輸出 | 依賴／限制 |
|---|---|---|---|---|---|---|
| [backwards-design-unit-planner](curriculum/backwards-design-unit-planner/SKILL.md) | [GarethManning/education-agent-skills · v1.0 · 17b648ed](https://github.com/GarethManning/education-agent-skills/tree/17b648edd3aeab085f3cae80c5c0d769b71cf7c1/skills/curriculum-assessment/backwards-design-unit-planner) | CC BY-SA 4.0 | 逆向設計單元規劃 | 終點能力與評量證據 | 單元任務及逆向規劃 | 模型與左列輸入 |
| [competency-unpacker](curriculum/competency-unpacker/SKILL.md) | [GarethManning/education-agent-skills · v1.0 · 17b648ed](https://github.com/GarethManning/education-agent-skills/tree/17b648edd3aeab085f3cae80c5c0d769b71cf7c1/skills/curriculum-assessment/competency-unpacker) | CC BY-SA 4.0 | 核心能力拆解 | 能力敘述 | 知識、技能與表現指標 | 模型與左列輸入 |
| [coverage-audit](curriculum/coverage-audit/SKILL.md) | [GarethManning/education-agent-skills · v1.0 · 17b648ed](https://github.com/GarethManning/education-agent-skills/tree/17b648edd3aeab085f3cae80c5c0d769b71cf7c1/skills/curriculum-alignment/coverage-audit) | CC BY-SA 4.0 | 覆蓋率稽核 | 課程基準與現行矩陣 | 漏項與重複覆蓋表 | 模型與左列輸入 |
| [curriculum-crosswalk](curriculum/curriculum-crosswalk/SKILL.md) | [GarethManning/education-agent-skills · v2.0 · 17b648ed](https://github.com/GarethManning/education-agent-skills/tree/17b648edd3aeab085f3cae80c5c0d769b71cf7c1/skills/curriculum-alignment/curriculum-crosswalk) | CC BY-SA 4.0 | 課程對照與映射 | 兩套目標或課程表 | 對應程度及未對應項 | 模型與左列輸入 |
| [curriculum-knowledge-architecture-designer](curriculum/curriculum-knowledge-architecture-designer/SKILL.md) | [GarethManning/education-agent-skills · v1.0 · 17b648ed](https://github.com/GarethManning/education-agent-skills/tree/17b648edd3aeab085f3cae80c5c0d769b71cf7c1/skills/curriculum-assessment/curriculum-knowledge-architecture-designer) | CC BY-SA 4.0 | 課程知識架構設計 | 知識點與先備關係 | 知識架構及關係表 | 模型與左列輸入 |
| [learning-objectives](curriculum/learning-objectives/SKILL.md) | [twe-nextgen/skills · 541e1ddf](https://github.com/twe-nextgen/skills/tree/541e1ddf7bae353d6385b4a832a7944fedfc6cad/skills/learning-objectives) | MIT | 學習目標設計 | 表現目標與學習者資料 | 可觀察學習目標 | 模型與左列輸入 |
| [learning-progression-builder](curriculum/learning-progression-builder/SKILL.md) | [GarethManning/education-agent-skills · v1.0 · 17b648ed](https://github.com/GarethManning/education-agent-skills/tree/17b648edd3aeab085f3cae80c5c0d769b71cf7c1/skills/curriculum-assessment/learning-progression-builder) | CC BY-SA 4.0 | 學習進度建構 | 初始程度與終點能力 | 分級進展描述 | 模型與左列輸入 |
| [needs-analysis](curriculum/needs-analysis/SKILL.md) | [twe-nextgen/skills · 541e1ddf](https://github.com/twe-nextgen/skills/tree/541e1ddf7bae353d6385b4a832a7944fedfc6cad/skills/needs-analysis) | MIT | AI 輔助訓練需求分析，識別技能缺口，整合 SME 輸入 | 使用情境與訪談紀錄 | 依證據區分的落差表 | 模型與左列輸入 |
| [scope-and-sequence-designer](curriculum/scope-and-sequence-designer/SKILL.md) | [GarethManning/education-agent-skills · v1.1 · 17b648ed](https://github.com/GarethManning/education-agent-skills/tree/17b648edd3aeab085f3cae80c5c0d769b71cf7c1/skills/curriculum-assessment/scope-and-sequence-designer) | CC BY-SA 4.0 | 範圍與順序設計 | 課程範圍與先備關係 | 縱橫向課序矩陣 | 模型與左列輸入 |

## editorial

| 技能入口 | 來源版本 | 授權 | 用途 | 輸入 | 輸出 | 依賴／限制 |
|---|---|---|---|---|---|---|
| [ai-output-critical-audit-designer](editorial/ai-output-critical-audit-designer/SKILL.md) | [GarethManning/education-agent-skills · v1.0 · 17b648ed](https://github.com/GarethManning/education-agent-skills/tree/17b648edd3aeab085f3cae80c5c0d769b71cf7c1/skills/ai-literacy/ai-output-critical-audit-designer) | CC BY-SA 4.0 | AI 輸出關鍵審計設計 | AI 稿與可用原始資料 | 待核主張及修訂理由 | 模型與左列輸入 |
| [content-editing](editorial/content-editing/SKILL.md) | [twe-nextgen/skills · 541e1ddf](https://github.com/twe-nextgen/skills/tree/541e1ddf7bae353d6385b4a832a7944fedfc6cad/skills/content-editing) | MIT | 內容編輯 | 章稿與讀者需求 | 內容次序與缺漏修訂 | 模型與左列輸入 |
| [doc-coauthoring](editorial/doc-coauthoring/SKILL.md) | [anthropics/skills · c82f95bc](https://github.com/anthropics/skills/tree/c82f95bc9d46711013adb11f692bcd915f559ce0/skills/doc-coauthoring) | 未確認（無套件 LICENSE） | 文件共同撰寫 | 文件目的、素材與讀者 | 經讀者檢核的文件草案 | 需作者或讀者回饋；可用性受授權查核限制 |
| [editorial-review](editorial/editorial-review/SKILL.md) | [danjdewhurst/story-skills · 5176568c](https://github.com/danjdewhurst/story-skills/tree/5176568c8e49c3b6c83f21ee1e6983970f6023ad/skills/editorial-review) | MIT | 編輯審查 | 完整章稿與編輯簡報 | 結構問題及修訂優先序 | 共用 conventions.md；Story CLI 僅依步驟使用。見路由的跨分類對照 |
| [line-editing](editorial/line-editing/SKILL.md) | [danjdewhurst/story-skills · 5176568c](https://github.com/danjdewhurst/story-skills/tree/5176568c8e49c3b6c83f21ee1e6983970f6023ad/skills/line-editing) | MIT | 行級編輯 | 已定稿情節與段落 | 逐句用字、語氣修訂 | 共用 conventions.md；Story CLI 僅依步驟使用。見路由的跨分類對照 |
| [panel-review](editorial/panel-review/SKILL.md) | [GarethManning/education-agent-skills · v1.0.0 · 17b648ed](https://github.com/GarethManning/education-agent-skills/tree/17b648edd3aeab085f3cae80c5c0d769b71cf7c1/skills/professional-learning/panel-review) | CC BY-SA 4.0 | 小組審查 | 課程構件與審查問題 | 多視角模擬評語及分歧 | 模型與左列輸入；上游禁止模型自動呼叫，需使用者明示 |

## integration

| 技能入口 | 來源版本 | 授權 | 用途 | 輸入 | 輸出 | 依賴／限制 |
|---|---|---|---|---|---|---|
| [scenario-generation](integration/scenario-generation/SKILL.md) | [twe-nextgen/skills · 541e1ddf](https://github.com/twe-nextgen/skills/tree/541e1ddf7bae353d6385b4a832a7944fedfc6cad/skills/scenario-generation) | MIT | 情境生成 | 目標能力與真實情境 | 可選的情境任務 | 模型與左列輸入 |

## language-development

| 技能入口 | 來源版本 | 授權 | 用途 | 輸入 | 輸出 | 依賴／限制 |
|---|---|---|---|---|---|---|
| [academic-language-sentence-frame-generator](language-development/academic-language-sentence-frame-generator/SKILL.md) | [GarethManning/education-agent-skills · v1.0 · 17b648ed](https://github.com/GarethManning/education-agent-skills/tree/17b648edd3aeab085f3cae80c5c0d769b71cf7c1/skills/eal-language-development/academic-language-sentence-frame-generator) | CC BY-SA 4.0 | 學術語言句型框架生成 | 任務語用功能與程度 | 可逐步撤除的句框 | 模型與左列輸入 |
| [argument-structure-scaffold-generator](language-development/argument-structure-scaffold-generator/SKILL.md) | [GarethManning/education-agent-skills · v1.0 · 17b648ed](https://github.com/GarethManning/education-agent-skills/tree/17b648edd3aeab085f3cae80c5c0d769b71cf7c1/skills/literacy-critical-thinking/argument-structure-scaffold-generator) | CC BY-SA 4.0 | 論證結構支架生成 | 主張、證據與反方觀點 | 論證寫作支架 | 模型與左列輸入 |
| [disciplinary-writing-scaffold](language-development/disciplinary-writing-scaffold/SKILL.md) | [GarethManning/education-agent-skills · v1.0 · 17b648ed](https://github.com/GarethManning/education-agent-skills/tree/17b648edd3aeab085f3cae80c5c0d769b71cf7c1/skills/literacy-critical-thinking/disciplinary-writing-scaffold) | CC BY-SA 4.0 | 學科寫作支架 | 學科任務與目標文類 | 文類結構及寫作提示 | 模型與左列輸入 |
| [language-demand-analyser](language-development/language-demand-analyser/SKILL.md) | [GarethManning/education-agent-skills · v1.0 · 17b648ed](https://github.com/GarethManning/education-agent-skills/tree/17b648edd3aeab085f3cae80c5c0d769b71cf7c1/skills/eal-language-development/language-demand-analyser) | CC BY-SA 4.0 | 語言需求分析 | 任務與輸出樣例 | 詞彙、句法與語篇需求 | 模型與左列輸入 |
| [reading-comprehension-strategy-selector](language-development/reading-comprehension-strategy-selector/SKILL.md) | [GarethManning/education-agent-skills · v1.0 · 17b648ed](https://github.com/GarethManning/education-agent-skills/tree/17b648edd3aeab085f3cae80c5c0d769b71cf7c1/skills/literacy-critical-thinking/reading-comprehension-strategy-selector) | CC BY-SA 4.0 | 閱讀理解策略選擇 | 文章與理解障礙 | 閱讀策略與檢核點 | 模型與左列輸入 |
| [scaffolded-task-modifier](language-development/scaffolded-task-modifier/SKILL.md) | [GarethManning/education-agent-skills · v1.0 · 17b648ed](https://github.com/GarethManning/education-agent-skills/tree/17b648edd3aeab085f3cae80c5c0d769b71cf7c1/skills/eal-language-development/scaffolded-task-modifier) | CC BY-SA 4.0 | 支架任務修飾 | 原任務與能力差異 | 保留目標的支援版本 | 模型與左列輸入 |
| [text-complexity-analyser](language-development/text-complexity-analyser/SKILL.md) | [GarethManning/education-agent-skills · v1.0 · 17b648ed](https://github.com/GarethManning/education-agent-skills/tree/17b648edd3aeab085f3cae80c5c0d769b71cf7c1/skills/literacy-critical-thinking/text-complexity-analyser) | CC BY-SA 4.0 | 文本複雜度分析 | 文本與讀者程度 | 複雜度來源及調整建議 | 模型與左列輸入 |
| [vocabulary-tiering-tool](language-development/vocabulary-tiering-tool/SKILL.md) | [GarethManning/education-agent-skills · v1.0 · 17b648ed](https://github.com/GarethManning/education-agent-skills/tree/17b648edd3aeab085f3cae80c5c0d769b71cf7c1/skills/eal-language-development/vocabulary-tiering-tool) | CC BY-SA 4.0 | 詞彙分層工具 | 文本及詞彙表 | 分層詞彙與教學優先序 | 模型與左列輸入 |

## learning-science

| 技能入口 | 來源版本 | 授權 | 用途 | 輸入 | 輸出 | 依賴／限制 |
|---|---|---|---|---|---|---|
| [cognitive-load-analyser](learning-science/cognitive-load-analyser/SKILL.md) | [GarethManning/education-agent-skills · v1.0 · 17b648ed](https://github.com/GarethManning/education-agent-skills/tree/17b648edd3aeab085f3cae80c5c0d769b71cf7c1/skills/memory-learning-science/cognitive-load-analyser) | CC BY-SA 4.0 | 認知負荷分析 | 示例、版面與先備 | 負荷來源及改版建議 | 模型與左列輸入 |
| [elaborative-interrogation-generator](learning-science/elaborative-interrogation-generator/SKILL.md) | [GarethManning/education-agent-skills · v1.0 · 17b648ed](https://github.com/GarethManning/education-agent-skills/tree/17b648edd3aeab085f3cae80c5c0d769b71cf7c1/skills/memory-learning-science/elaborative-interrogation-generator) | CC BY-SA 4.0 | 闡述式追問生成 | 可解釋的因果或原理 | 為什麼追問與預期回答 | 模型與左列輸入 |
| [erroneous-example-designer](learning-science/erroneous-example-designer/SKILL.md) | [GarethManning/education-agent-skills · v1.0 · 17b648ed](https://github.com/GarethManning/education-agent-skills/tree/17b648edd3aeab085f3cae80c5c0d769b71cf7c1/skills/ai-learning-science/erroneous-example-designer) | CC BY-SA 4.0 | 錯誤範例設計 | 常見錯誤與正例 | 錯例、診斷及修正 | 模型與左列輸入 |
| [interleaving-unit-planner](learning-science/interleaving-unit-planner/SKILL.md) | [GarethManning/education-agent-skills · v1.0 · 17b648ed](https://github.com/GarethManning/education-agent-skills/tree/17b648edd3aeab085f3cae80c5c0d769b71cf7c1/skills/memory-learning-science/interleaving-unit-planner) | CC BY-SA 4.0 | 交錯練習單元規劃 | 易混淆知識與練習池 | 交錯練習順序 | 模型與左列輸入 |
| [retrieval-practice-generator](learning-science/retrieval-practice-generator/SKILL.md) | [GarethManning/education-agent-skills · v1.0 · 17b648ed](https://github.com/GarethManning/education-agent-skills/tree/17b648edd3aeab085f3cae80c5c0d769b71cf7c1/skills/memory-learning-science/retrieval-practice-generator) | CC BY-SA 4.0 | 檢索練習生成 | 學習目標與已教內容 | 低提示提取題與核對方式 | 模型與左列輸入 |
| [self-explanation-prompt-designer](learning-science/self-explanation-prompt-designer/SKILL.md) | [GarethManning/education-agent-skills · v1.0 · 17b648ed](https://github.com/GarethManning/education-agent-skills/tree/17b648edd3aeab085f3cae80c5c0d769b71cf7c1/skills/ai-learning-science/self-explanation-prompt-designer) | CC BY-SA 4.0 | 自我解釋提示設計 | 首次教學點與可用課次 | 間隔回收排程 | 模型與左列輸入 |
| [spaced-practice-scheduler](learning-science/spaced-practice-scheduler/SKILL.md) | [GarethManning/education-agent-skills · v1.0 · 17b648ed](https://github.com/GarethManning/education-agent-skills/tree/17b648edd3aeab085f3cae80c5c0d769b71cf7c1/skills/memory-learning-science/spaced-practice-scheduler) | CC BY-SA 4.0 | 間隔練習排程 | 解題步驟與示範 | 逐步撤除示範的練習 | 模型與左列輸入 |
| [worked-example-fading-designer](learning-science/worked-example-fading-designer/SKILL.md) | [GarethManning/education-agent-skills · v1.0 · 17b648ed](https://github.com/GarethManning/education-agent-skills/tree/17b648edd3aeab085f3cae80c5c0d769b71cf7c1/skills/memory-learning-science/worked-example-fading-designer) | CC BY-SA 4.0 | 範例漸隱設計 | 範例與推理步驟 | 自我解釋提示 | 模型與左列輸入 |

## metacognition

| 技能入口 | 來源版本 | 授權 | 用途 | 輸入 | 輸出 | 依賴／限制 |
|---|---|---|---|---|---|---|
| [error-analysis-protocol](metacognition/error-analysis-protocol/SKILL.md) | [GarethManning/education-agent-skills · v1.0 · 17b648ed](https://github.com/GarethManning/education-agent-skills/tree/17b648edd3aeab085f3cae80c5c0d769b71cf7c1/skills/self-regulated-learning/error-analysis-protocol) | CC BY-SA 4.0 | 錯誤分析協議 | 去識別化作答與規準 | 錯誤類型及補救方向 | 模型與左列輸入 |
| [metacognitive-prompt-library](metacognition/metacognitive-prompt-library/SKILL.md) | [GarethManning/education-agent-skills · v1.0 · 17b648ed](https://github.com/GarethManning/education-agent-skills/tree/17b648edd3aeab085f3cae80c5c0d769b71cf7c1/skills/self-regulated-learning/metacognitive-prompt-library) | CC BY-SA 4.0 | 後設認知提示庫 | 策略與學習階段 | 規劃、監控及反思提問 | 模型與左列輸入 |
| [self-regulation-scaffold-generator](metacognition/self-regulation-scaffold-generator/SKILL.md) | [GarethManning/education-agent-skills · v1.0 · 17b648ed](https://github.com/GarethManning/education-agent-skills/tree/17b648edd3aeab085f3cae80c5c0d769b71cf7c1/skills/self-regulated-learning/self-regulation-scaffold-generator) | CC BY-SA 4.0 | 自我規範支架生成 | 學習任務與時間 | 自訂目標及監控記錄 | 模型與左列輸入 |

## narrative

| 技能入口 | 來源版本 | 授權 | 用途 | 輸入 | 輸出 | 依賴／限制 |
|---|---|---|---|---|---|---|
| [chapter-writing](narrative/chapter-writing/SKILL.md) | [danjdewhurst/story-skills · 5176568c](https://github.com/danjdewhurst/story-skills/tree/5176568c8e49c3b6c83f21ee1e6983970f6023ad/skills/chapter-writing) | MIT | 章節寫作 | 場景規格與章初狀態 | 章稿與章末狀態 | 共用 conventions.md；Story CLI 僅依步驟使用。見路由的跨分類對照 |
| [character-management](narrative/character-management/SKILL.md) | [danjdewhurst/story-skills · 5176568c](https://github.com/danjdewhurst/story-skills/tree/5176568c8e49c3b6c83f21ee1e6983970f6023ad/skills/character-management) | MIT | 人物管理 | 角色資料與出場紀錄 | 角色檔及一致性檢查 | 共用 conventions.md；Story CLI 僅依步驟使用。見路由的跨分類對照 |
| [genre-craft](narrative/genre-craft/SKILL.md) | [danjdewhurst/story-skills · 5176568c](https://github.com/danjdewhurst/story-skills/tree/5176568c8e49c3b6c83f21ee1e6983970f6023ad/skills/genre-craft) | MIT | 類型創作技巧 | 類型慣例與故事構想 | 類型承諾及讀者預期 | 共用 conventions.md；Story CLI 僅依步驟使用。見路由的跨分類對照 |
| [plot-structure](narrative/plot-structure/SKILL.md) | [danjdewhurst/story-skills · 5176568c](https://github.com/danjdewhurst/story-skills/tree/5176568c8e49c3b6c83f21ee1e6983970f6023ad/skills/plot-structure) | MIT | 劇情結構設計 | 故事前提與角色目標 | 轉折、衝突與主線 | 共用 conventions.md；Story CLI 僅依步驟使用。見路由的跨分類對照 |
| [premise-workshop](narrative/premise-workshop/SKILL.md) | [danjdewhurst/story-skills · 5176568c](https://github.com/danjdewhurst/story-skills/tree/5176568c8e49c3b6c83f21ee1e6983970f6023ad/skills/premise-workshop) | MIT | 故事前提工作坊，將創意火花測試為可執行前提 | 故事構想與目標讀者 | 前提、賭注及一句話梗概 | 共用 conventions.md；Story CLI 僅依步驟使用。見路由的跨分類對照 |
| [revision-continuity](narrative/revision-continuity/SKILL.md) | [danjdewhurst/story-skills · 5176568c](https://github.com/danjdewhurst/story-skills/tree/5176568c8e49c3b6c83f21ee1e6983970f6023ad/skills/revision-continuity) | MIT | 修訂與連續性檢查 | 修訂稿與既有設定 | 連續性差異及修正 | 共用 conventions.md；Story CLI 僅依步驟使用。見路由的跨分類對照 |
| [scene-craft](narrative/scene-craft/SKILL.md) | [danjdewhurst/story-skills · 5176568c](https://github.com/danjdewhurst/story-skills/tree/5176568c8e49c3b6c83f21ee1e6983970f6023ad/skills/scene-craft) | MIT | 場景設計 | 場景目標、衝突與結果 | 場景節拍與銜接 | 共用 conventions.md；Story CLI 僅依步驟使用。見路由的跨分類對照 |
| [series-continuity](narrative/series-continuity/SKILL.md) | [danjdewhurst/story-skills · 5176568c](https://github.com/danjdewhurst/story-skills/tree/5176568c8e49c3b6c83f21ee1e6983970f6023ad/skills/series-continuity) | MIT | 系列連續性維護 | 各冊設定與章末狀態 | 跨冊承接與伏筆表 | 共用 conventions.md；Story CLI 僅依步驟使用。見路由的跨分類對照 |
| [story-init](narrative/story-init/SKILL.md) | [danjdewhurst/story-skills · 5176568c](https://github.com/danjdewhurst/story-skills/tree/5176568c8e49c3b6c83f21ee1e6983970f6023ad/skills/story-init) | MIT | 故事專案初始化 | 核准前提與現有故事檔 | 故事設定草案與索引 | 共用 conventions.md；Story CLI 僅依步驟使用。見路由的跨分類對照 |
| [story-maintenance](narrative/story-maintenance/SKILL.md) | [danjdewhurst/story-skills · 5176568c](https://github.com/danjdewhurst/story-skills/tree/5176568c8e49c3b6c83f21ee1e6983970f6023ad/skills/story-maintenance) | MIT | 故事維護 | 故事檔與實際變更 | 索引及一致性檢查結果 | 共用 conventions.md；Story CLI 僅依步驟使用。見路由的跨分類對照 |
| [theme-craft](narrative/theme-craft/SKILL.md) | [danjdewhurst/story-skills · 5176568c](https://github.com/danjdewhurst/story-skills/tree/5176568c8e49c3b6c83f21ee1e6983970f6023ad/skills/theme-craft) | MIT | 主題設計 | 主題提問與角色選擇 | 主題發展與場景對應 | 共用 conventions.md；Story CLI 僅依步驟使用。見路由的跨分類對照 |
| [voice-style](narrative/voice-style/SKILL.md) | [danjdewhurst/story-skills · 5176568c](https://github.com/danjdewhurst/story-skills/tree/5176568c8e49c3b6c83f21ee1e6983970f6023ad/skills/voice-style) | MIT | 語氣與文風塑造 | 人物視角與文字樣本 | 角色語氣及風格規格 | 共用 conventions.md；Story CLI 僅依步驟使用。見路由的跨分類對照 |
| [worldbuilding](narrative/worldbuilding/SKILL.md) | [danjdewhurst/story-skills · 5176568c](https://github.com/danjdewhurst/story-skills/tree/5176568c8e49c3b6c83f21ee1e6983970f6023ad/skills/worldbuilding) | MIT | 世界觀建構 | 故事背景與限制 | 場域、規則及其影響 | 共用 conventions.md；Story CLI 僅依步驟使用。見路由的跨分類對照 |

## pedagogy

| 技能入口 | 來源版本 | 授權 | 用途 | 輸入 | 輸出 | 依賴／限制 |
|---|---|---|---|---|---|---|
| [didactic-reduction](pedagogy/didactic-reduction/SKILL.md) | [twe-nextgen/skills · 541e1ddf](https://github.com/twe-nextgen/skills/tree/541e1ddf7bae353d6385b4a832a7944fedfc6cad/skills/didactic-reduction) | MIT | 教學簡化 | 原概念與學生先備 | 保留核心的簡化說明 | 模型與左列輸入 |
| [differentiation-adapter](pedagogy/differentiation-adapter/SKILL.md) | [GarethManning/education-agent-skills · v1.0 · 17b648ed](https://github.com/GarethManning/education-agent-skills/tree/17b648edd3aeab085f3cae80c5c0d769b71cf7c1/skills/curriculum-assessment/differentiation-adapter) | CC BY-SA 4.0 | 差異化調適 | 共同目標與差異需求 | 分層支援及延伸任務 | 模型與左列輸入 |
| [explicit-instruction-sequence-builder](pedagogy/explicit-instruction-sequence-builder/SKILL.md) | [GarethManning/education-agent-skills · v1.0 · 17b648ed](https://github.com/GarethManning/education-agent-skills/tree/17b648edd3aeab085f3cae80c5c0d769b71cf7c1/skills/explicit-instruction/explicit-instruction-sequence-builder) | CC BY-SA 4.0 | 顯式教學序列建構 | 學習目標與先備 | 示範、引導及獨立練習序列 | 模型與左列輸入 |
| [practice-problem-sequence-designer](pedagogy/practice-problem-sequence-designer/SKILL.md) | [GarethManning/education-agent-skills · v1.0 · 17b648ed](https://github.com/GarethManning/education-agent-skills/tree/17b648edd3aeab085f3cae80c5c0d769b71cf7c1/skills/explicit-instruction/practice-problem-sequence-designer) | CC BY-SA 4.0 | 練習題序列設計 | 目標操作與易錯點 | 由易到難的練習序列 | 模型與左列輸入 |
| [think-aloud-script-generator](pedagogy/think-aloud-script-generator/SKILL.md) | [GarethManning/education-agent-skills · v1.0 · 17b648ed](https://github.com/GarethManning/education-agent-skills/tree/17b648edd3aeab085f3cae80c5c0d769b71cf7c1/skills/explicit-instruction/think-aloud-script-generator) | CC BY-SA 4.0 | 放聲思考 腳本生成 | 示範任務與專家思路 | 放聲思考示範稿 | 模型與左列輸入 |
| [variation-theory-task-designer](pedagogy/variation-theory-task-designer/SKILL.md) | [GarethManning/education-agent-skills · v1.0 · 17b648ed](https://github.com/GarethManning/education-agent-skills/tree/17b648edd3aeab085f3cae80c5c0d769b71cf7c1/skills/global-cross-cultural-pedagogies/variation-theory-task-designer) | CC BY-SA 4.0 | 變異理論任務設計 | 關鍵概念與變異維度 | 對比案例與辨識任務 | 模型與左列輸入 |

## pilot-teaching

| 技能入口 | 來源版本 | 授權 | 用途 | 輸入 | 輸出 | 依賴／限制 |
|---|---|---|---|---|---|---|
| [feedback-triage](pilot-teaching/feedback-triage/SKILL.md) | [danjdewhurst/story-skills · 5176568c](https://github.com/danjdewhurst/story-skills/tree/5176568c8e49c3b6c83f21ee1e6983970f6023ad/skills/feedback-triage) | MIT | 回饋分類處理 | 匿名回饋與版本 | 問題分組及修訂優先序 | 共用 conventions.md；Story CLI 僅依步驟使用。見路由的跨分類對照 |
| [gap-analysis-from-student-work](pilot-teaching/gap-analysis-from-student-work/SKILL.md) | [GarethManning/education-agent-skills · v1.0 · 17b648ed](https://github.com/GarethManning/education-agent-skills/tree/17b648edd3aeab085f3cae80c5c0d769b71cf7c1/skills/curriculum-assessment/gap-analysis-from-student-work) | CC BY-SA 4.0 | 學生作品差距分析 | 匿名作品與規準 | 落差證據及教學調整 | 模型與左列輸入 |
| [lesson-observation-protocol-designer](pilot-teaching/lesson-observation-protocol-designer/SKILL.md) | [GarethManning/education-agent-skills · v1.0 · 17b648ed](https://github.com/GarethManning/education-agent-skills/tree/17b648edd3aeab085f3cae80c5c0d769b71cf7c1/skills/professional-learning/lesson-observation-protocol-designer) | CC BY-SA 4.0 | 課堂觀察協議設計 | 課堂目標與觀察焦點 | 可記錄的觀察指標 | 模型與左列輸入 |
| [lesson-study-cycle-designer](pilot-teaching/lesson-study-cycle-designer/SKILL.md) | [GarethManning/education-agent-skills · v1.0 · 17b648ed](https://github.com/GarethManning/education-agent-skills/tree/17b648edd3aeab085f3cae80c5c0d769b71cf7c1/skills/professional-learning/lesson-study-cycle-designer) | CC BY-SA 4.0 | 課例研究週期設計 | 共同研究問題與試教紀錄 | 備課、觀察、修訂循環 | 模型與左列輸入 |
| [reader-panel](pilot-teaching/reader-panel/SKILL.md) | [danjdewhurst/story-skills · 5176568c](https://github.com/danjdewhurst/story-skills/tree/5176568c8e49c3b6c83f21ee1e6983970f6023ad/skills/reader-panel) | MIT | 讀者評議團 | 教師問題與可收集證據 | 探究設計及檢討點 | 共用 conventions.md；Story CLI 僅依步驟使用。見路由的跨分類對照 |
| [teacher-inquiry-cycle-designer](pilot-teaching/teacher-inquiry-cycle-designer/SKILL.md) | [GarethManning/education-agent-skills · v1.0 · 17b648ed](https://github.com/GarethManning/education-agent-skills/tree/17b648edd3aeab085f3cae80c5c0d769b71cf7c1/skills/professional-learning/teacher-inquiry-cycle-designer) | CC BY-SA 4.0 | 教師探究週期設計 | 章稿與讀者輪廓 | 模擬讀者反應與待實測問題 | 模型與左列輸入 |

## publishing

| 技能入口 | 來源版本 | 授權 | 用途 | 輸入 | 輸出 | 依賴／限制 |
|---|---|---|---|---|---|---|
| [canvas-design](publishing/canvas-design/SKILL.md) | [anthropics/skills · c82f95bc](https://github.com/anthropics/skills/tree/c82f95bc9d46711013adb11f692bcd915f559ce0/skills/canvas-design) | Apache-2.0（套件 LICENSE.txt） | 畫布設計 | 視覺簡報與素材 | 排版視覺稿 | 套件內 canvas-fonts；字型授權依附檔 |
| [docx](publishing/docx/SKILL.md) | [anthropics/skills · c82f95bc](https://github.com/anthropics/skills/tree/c82f95bc9d46711013adb11f692bcd915f559ce0/skills/docx) | Apache-2.0（套件 LICENSE.txt） | Word .docx 建立、編輯、分析 | 定稿及格式需求 | 可開啟的 Word 文件 | 建立用 Node.js/docx；編修用 Python/XML；轉檔用 LibreOffice 或 Pandoc |
| [pdf](publishing/pdf/SKILL.md) | [anthropics/skills · c82f95bc](https://github.com/anthropics/skills/tree/c82f95bc9d46711013adb11f692bcd915f559ce0/skills/pdf) | Apache-2.0（套件 LICENSE.txt） | PDF 檔案處理 | 定稿或既有 PDF | 產生、擷取或檢查後的 PDF 結果 | 依操作使用 pypdf、pdfplumber、ReportLab、Poppler；掃描件另需 OCR |
| [publishing](publishing/publishing/SKILL.md) | [danjdewhurst/story-skills · 5176568c](https://github.com/danjdewhurst/story-skills/tree/5176568c8e49c3b6c83f21ee1e6983970f6023ad/skills/publishing) | MIT | 出版流程 | 核准書稿與版本需求 | 出版準備清單 | 共用 conventions.md；Story CLI 僅依步驟使用。見路由的跨分類對照 |

## research

| 技能入口 | 來源版本 | 授權 | 用途 | 輸入 | 輸出 | 依賴／限制 |
|---|---|---|---|---|---|---|
| [ai-hallucination-fact-check-protocol](research/ai-hallucination-fact-check-protocol/SKILL.md) | [GarethManning/education-agent-skills · v1.0 · 17b648ed](https://github.com/GarethManning/education-agent-skills/tree/17b648edd3aeab085f3cae80c5c0d769b71cf7c1/skills/ai-literacy/ai-hallucination-fact-check-protocol) | CC BY-SA 4.0 | AI 幻覺事實查核協議 | 主張與可查證依據 | 錯誤、證據與不確定性 | 模型與左列輸入 |
| [research](research/research/SKILL.md) | [danjdewhurst/story-skills · 5176568c](https://github.com/danjdewhurst/story-skills/tree/5176568c8e49c3b6c83f21ee1e6983970f6023ad/skills/research) | MIT | 研究與事實查核 | 故事設定與事實問題 | 可追溯的研究筆記 | 共用 conventions.md；Story CLI 僅依步驟使用。見路由的跨分類對照 |
| [source-credibility-evaluation-protocol](research/source-credibility-evaluation-protocol/SKILL.md) | [GarethManning/education-agent-skills · v1.0 · 17b648ed](https://github.com/GarethManning/education-agent-skills/tree/17b648edd3aeab085f3cae80c5c0d769b71cf7c1/skills/literacy-critical-thinking/source-credibility-evaluation-protocol) | CC BY-SA 4.0 | 來源可信度評估協議 | 來源與待驗主張 | 可信度及適用限制 | 模型與左列輸入 |

## skill-engineering

| 技能入口 | 來源版本 | 授權 | 用途 | 輸入 | 輸出 | 依賴／限制 |
|---|---|---|---|---|---|---|
| [skill-creator](skill-engineering/skill-creator/SKILL.md) | [anthropics/skills · c82f95bc](https://github.com/anthropics/skills/tree/c82f95bc9d46711013adb11f692bcd915f559ce0/skills/skill-creator) | Apache-2.0（套件 LICENSE.txt） | 技能建立與維護 | 經授權的技能需求與案例 | 技能規格、測試及評估 | 人工授權；評測工具另用 Python、Claude CLI |

## 共用技能與保留項目

`task-observer` 由全域指令啟動。本機來源為 System_Assets/skills/library/system/task-observer/SKILL.md，宣告作者 Eoghan Henn、CC BY 4.0，上游 rebelytics/one-skill-to-rule-them-all。版本未固定。輸入為 session 活動及共用 observation-log，輸出為啟動檢查及符合條件的觀察紀錄。依賴全域觀察工作區。六項未實作技能的用途及狀態見 [Custom backlog](CUSTOM-SKILL-BACKLOG.md)。

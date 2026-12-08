# Serial-Narrative-Textbook｜專案架構與文件基準

- 版本：v1.0
- 核定日期：2026-12-08
- 狀態：專案主責者已核准（依本次對話）
- 適用範圍：雙冊連載式敘事英文教材之完整生命週期

本文件為已核准架構的交付快照，供更新既有 README.md、plan.md、AGENTS.md 與 Decision-Log.md 使用，不另增加一份必須長期同步維護的治理文件。核心文件清單凍結；未經主責者批准不得擴充。

## 1. 專案架構

標記：已有＝前次盤點已有；必要＝生命週期內必須建立；產出＝執行時自然產生；選用＝按實際需求建立。已有不等於內容已驗收。

```text
Serial-Narrative-Textbook/
├── README.md [已有]
├── AGENTS.md [已有]
├── CLAUDE.md [已有]
├── GEMINI.md [已有]
├── .gitignore [已有]
├── 00_Governance/
│   ├── Project-Charter.md [已有]
│   ├── plan.md [已有]
│   ├── Agent-Roles.md [已有]
│   ├── Decision-Log.md [已有]
│   ├── Progress.md [已有]
│   ├── Risk-Register.md [已有]
│   ├── Acceptance-Criteria.md [已有]
│   ├── Roadmap.md [已有；歷史]
│   └── T-001-Audit.md [已有；紀錄]
├── 01_Research/
│   ├── Research-Protocol.md [已有]
│   ├── Skill-Discovery-and-Routing.md [已有]
│   ├── citations-ledger.json [已有；輔助]
│   ├── prompts/ [選用]
│   ├── reports/ [已有：R-001～R-008]
│   ├── reviews/ [已有：RV-001～RV-008]
│   ├── remediation/ [產出：RM-001～RM-008]
│   ├── evidence/
│   │   ├── Evidence-Matrix.csv [必要]
│   │   └── Bibliography.bib [必要]
│   └── synthesis/
│       └── Research-Synthesis.md [必要]
├── 02_Curriculum/
│   ├── Learner-Profile.md [必要]
│   ├── Curriculum-Framework.md [必要]
│   ├── Book-01-Curriculum.md [已有]
│   ├── Book-02-Curriculum.md [必要]
│   ├── Grammar-Inventory.yaml [必要]
│   └── Spiral-Learning-Map.csv [必要]
├── 03_Narrative/
│   ├── Story-Bible.md [必要]
│   ├── Plot-Outline.md [必要]
│   └── Chapter-Story-Mapping.csv [必要]
├── 04_Instructional-Design/
│   ├── Instructional-Design-Framework.md [必要]
│   ├── Assessment-Framework.md [必要]
│   └── Editorial-Style-Guide.md [必要]
├── 05_Book-01/
│   ├── Book-Manifest.yaml [產出]
│   ├── Part-01/
│   ├── Part-02/
│   ├── Part-03/
│   ├── Part-04/
│   ├── Part-05/
│   ├── Part-06/
│   ├── Final-Assessment.md [產出]
│   └── Appendices/ [產出]
├── 06_Book-02/
│   ├── Book-Manifest.yaml [產出]
│   ├── parts/
│   ├── Final-Assessment.md [產出]
│   └── Appendices/ [產出]
├── 07_Quality-Assurance/
│   ├── QA-Framework.md [必要]
│   └── reports/ [產出]
├── 08_Pilot-Teaching/
│   ├── Pilot-Protocol.md [必要]
│   ├── anonymized-student-work/ [產出]
│   └── Pilot-Evaluation.md [產出]
├── 09_Publishing/
│   ├── Publishing-Guide.md [必要]
│   └── styles/ [產出]
├── 10_Knowledge-Base/ [選用]
├── skills/
│   ├── README.md [已有]
│   ├── catalogue.md [已有；歷史]
│   ├── SKILL-REGISTRY.md [已有]
│   ├── SKILL-ROUTING.md [已有]
│   ├── CUSTOM-SKILL-BACKLOG.md [已有；輔助]
│   ├── 既有技能資料夾/
│   └── custom/ [選用]
├── tools/ [按需求]
├── templates/
│   └── Chapter-Template.md [必要]
├── tests/ [按需求]
├── assets/ [按需求]
├── output/ [產出]
└── archive/ [按需求]
```

## 2. 固定核心文件清單（35 份）

初始勾選表示前次盤點已有文件，不代表已核定內容或驗收完成。最新本機狀態以 Progress.md 或已核定的 Kanban 為準。

### 根目錄與治理（11）

- [x] `README.md` — 專案簡介與導航。
- [x] `AGENTS.md` — 跨 Agent 共用規範。
- [x] `CLAUDE.md` — Claude 專屬執行規範。
- [x] `GEMINI.md` — Gemini 專屬執行規範。
- [x] `00_Governance/Project-Charter.md` — 願景、範圍與核心原則。
- [x] `00_Governance/plan.md` — 階段、依賴、里程碑及交付清單。
- [x] `00_Governance/Agent-Roles.md` — 分工與權限。
- [x] `00_Governance/Decision-Log.md` — 正式決策與待決事項。
- [x] `00_Governance/Progress.md` — 實際進度與待辦。
- [x] `00_Governance/Risk-Register.md` — 風險與因應措施。
- [x] `00_Governance/Acceptance-Criteria.md` — 工單共用驗收標準。

### 研究（5）

- [x] `01_Research/Research-Protocol.md` — 研究方法、證據及引用規範。
- [x] `01_Research/Skill-Discovery-and-Routing.md` — 研究技能盤點及派用。
- [ ] `01_Research/evidence/Evidence-Matrix.csv` — 有效證據、來源、查證狀態、適用條件及限制。
- [ ] `01_Research/evidence/Bibliography.bib` — 統一書目及去重。
- [ ] `01_Research/synthesis/Research-Synthesis.md` — 跨研究共識、分歧、限制、課程／敘事／教學／評量四類設計建議及驗收紀錄。

### 課程設計（6）

- [ ] `02_Curriculum/Learner-Profile.md` — 讀者、程度、先備能力、使用情境及學習成果。
- [ ] `02_Curriculum/Curriculum-Framework.md` — 課程理念、知識架構、排序原則及雙冊分工。
- [x] `02_Curriculum/Book-01-Curriculum.md` — 第一冊六篇、32章現行課程基準。
- [ ] `02_Curriculum/Book-02-Curriculum.md` — 第二冊課程架構及表達功能。
- [ ] `02_Curriculum/Grammar-Inventory.yaml` — 文法清單、分類、先備依賴及所屬章節。
- [ ] `02_Curriculum/Spiral-Learning-Map.csv` — 首次教授、跨章複習、整合應用及遷移。

### 敘事設計（3）

- [ ] `03_Narrative/Story-Bible.md` — 題材、主題、世界觀、人物、關係、敘事視角、時間線、地點、故事規則及 Canon。
- [ ] `03_Narrative/Plot-Outline.md` — 雙冊劇情主線、故事弧、重大事件、伏筆、回收及結局。
- [ ] `03_Narrative/Chapter-Story-Mapping.csv` — 各章劇情事件、學習目標、文法、表達功能、翻譯寫作情境及複習。

### 教學設計（3）

- [ ] `04_Instructional-Design/Instructional-Design-Framework.md` — 單章流程、文法講解、鷹架、翻譯、自主寫作、差異化、提取及複習。
- [ ] `04_Instructional-Design/Assessment-Framework.md` — 診斷、形成性及總結性評量、多元譯法、評分規準、錯誤分類、回饋及精熟判定。
- [ ] `04_Instructional-Design/Editorial-Style-Guide.md` — 台灣繁體中文體例、中英術語、英文拼寫、標點、例句及文體。

### 品質、試教、出版與模板（4）

- [ ] `07_Quality-Assurance/QA-Framework.md` — 品質審查流程、檢核及缺陷處理。
- [ ] `08_Pilot-Teaching/Pilot-Protocol.md` — 試教程序、回饋蒐集、匿名化及成效驗證。
- [ ] `09_Publishing/Publishing-Guide.md` — 排版、出版設定、授權及交付。
- [ ] `templates/Chapter-Template.md` — 學生教材、解答及 QA 三種結構。

### 技能管理（3）

- [x] `skills/README.md` — 技能庫說明。
- [x] `skills/SKILL-REGISTRY.md` — 技能來源、版本、授權及可用狀態。
- [x] `skills/SKILL-ROUTING.md` — 依任務派用技能。

合計：35 份；前次盤點已有 17 份，待建立 18 份。不含環境設定、歷史紀錄、研究報告、教材章節、程式及出版產物。

## 3. 文件合併與取消獨立維護對照

| 原規劃文件 | 核准後管理位置 |
|---|---|
| Roadmap、Milestones | plan.md |
| Requirements | Project-Charter.md |
| Next-Actions、tickets | Progress.md 或已核定 Kanban |
| Pending-Design-Decisions | Decision-Log.md |
| 結構圖 | README.md |
| Research-Disposition | RM 修正紀錄及 Research-Synthesis |
| Curriculum／Narrative／Instructional／Assessment-Design-Recommendations | Research-Synthesis 四個對應章節 |
| Research-QA-Report | Research-Synthesis 驗收紀錄及 Progress.md |
| Entry-Requirements、Learning-Outcomes | Learner-Profile.md |
| Grammar-Dependencies | Grammar-Inventory.yaml |
| Curriculum-Mapping | 各冊 Curriculum |
| Expression-Inventory | Book-02-Curriculum.md |
| Vocabulary-Inventory | 有實際追蹤需求才建立 |
| Assessment-Blueprint | Assessment-Framework.md |
| Learning-Design | Curriculum-Framework 與 Instructional-Design-Framework |
| Narrative-Principles、World-Building、Character-Registry、Master-Timeline | Story-Bible.md |
| Book-01-Arc、Book-02-Arc、Foreshadowing-Registry | Plot-Outline.md |
| Continuity-Log | Plot-Outline 或實際審查紀錄 |
| Chapter-Architecture、Scaffolding-Framework、Translation-Task-Framework、Writing-Task-Framework、Differentiation-Framework | Instructional-Design-Framework.md |
| Feedback-Framework、Mastery-Criteria、Translation-Rubric、Error-Taxonomy | Assessment-Framework.md |
| Terminology | Editorial-Style-Guide.md |
| Review-Protocol、QA Checklists、Defect-Taxonomy | QA-Framework.md |
| Student-Feedback-Template、Teacher-Observation-Template、Error-Analysis-Framework | Pilot-Protocol.md；實際表單按需產出 |
| Copyright-and-Licensing、Release-Notes | Publishing-Guide.md；實際出版紀錄按需產出 |
| Chapter-Spec、Chapter-Brief、Student-Chapter、Teacher-Chapter、Answer-Key、Rubric 等獨立模板 | Chapter-Template.md 與對應核心規範 |

既有歷史文件不直接刪除；保留有價值的紀錄，停止重複維護。Story Skills 若有原生資料格式需求，可產生必要結構化資料，但不得形成另一套重複的正式設定。

## 4. 教材章節與研究產出

### 4.1 每章固定三份來源文件

```text
05_Book-01/Part-01/B01-C03/
├── B01-C03.md
├── B01-C03-Answers.md
└── B01-C03-QA.md
```

| 文件 | 內容 |
|---|---|
| B01-C03.md | YAML frontmatter 章節規格、故事、文法解說、鷹架練習、中譯英、自主寫作、複習 |
| B01-C03-Answers.md | 參考答案、多元合理譯法、錯誤分析、評分依據、教師指引、自學提示 |
| B01-C03-QA.md | 課程、語言、教學、翻譯、敘事審查及修訂紀錄 |

第二冊沿用三檔結構，章節 ID 使用 B02-CXX。第一冊32章共96份章節來源文件，不含全書評量、附錄及出版產物。正式學生版、教師版由來源組裝，不平行維護重複內容。

### 4.2 研究成果

保留 R-001～R-008、RV-001～RV-008 原始報告；依核准的 Phase 2.1 指令產出 RM-001～RM-008 修正紀錄。Phase 3 僅有三項主要交付：RS-001 Evidence-Matrix.csv、RS-002 Bibliography.bib、RS-003 Research-Synthesis.md。獨立審查仍須執行，驗收紀錄納入既有文件，不另增加強制報告。待決事項納入 Decision-Log.md，不視為已批准決策。

### 4.3 其他執行產物

兩冊 Book-Manifest、綜合評量、附錄、全書品質審查及重大缺陷紀錄、匿名試教作品與紀錄、Pilot-Evaluation、出版樣式及正式出版檔，均於實際工作中產生，不預先建立空白文件。

## 5. Skills 與工具

沿用已備妥的既有技能庫（前次盤點74份 SKILL.md），依任務載入。catalogue.md 作為歷史需求清單，不與 Registry 平行維護。

六項 Custom Skills 均為選用，不是教材製作的強制前置條件：

| Skill | 開發條件 |
|---|---|
| grammar-scope-auditor | 現有技能無法可靠檢查文法覆蓋 |
| curriculum-story-integrator | 課程與劇情整合反覆出現問題 |
| grammar-explanation-writer | 樣章解說體例定稿且需要大量重用 |
| textbook-pedagogy-reviewer | 通用教育技能無法完成專案驗收 |
| translation-task-designer | 翻譯任務需要規模化生成 |
| translation-answer-validator | 多元譯法審查反覆耗費大量人工 |

若既有 Skills 與正式 Framework 足以完成任務，可以不開發 Custom Skills。tools、tests、assets、知識庫均按實際需求使用，不以填滿目錄為目標。

## 6. 固定執行路線與停止條件

| 階段 | 必要交付 | 停止條件 |
|---|---|---|
| 1 研究修正與結案 | RM-001～008、Evidence Matrix、Bibliography、Research Synthesis | 有效證據、限制及設計建議可追溯 |
| 2 課程設計 | Learner Profile、Curriculum Framework、雙冊 Curriculum、Grammar Inventory、Spiral Learning Map | 讀者、學習成果、課程範圍及排序確認 |
| 3 敘事設計 | Story Bible、Plot Outline、Chapter Story Mapping | 故事主線、人物及課程映射確認 |
| 4 教學與教材規範 | Instructional Design Framework、Assessment Framework、Editorial Style Guide、QA Framework、Chapter Template | 具備製作及驗收樣章所需規格 |
| 5 樣章製作 | B01-C03 三份章節文件、必要試教成果 | 內容驗收通過並依試教條件校準 |
| 6 正式教材製作 | 第一冊32章、第二冊各章、解答、綜合評量及附錄 | 兩冊內容驗收完成 |
| 7 全書試教與出版 | Pilot Protocol、Pilot Evaluation、Publishing Guide、正式出版檔 | 修訂、出版驗收及交付完成 |

Pilot-Protocol 必須在首次正式試教前完成。各階段依實際依賴執行；已完成且通過驗收的工作不得重做。現行 Phase 2.1 修正與 Phase 3 整合仍須分開執行。

## 7. 文件範圍控制（納入 AGENTS.md）

1. 本專案的目標是完成雙冊教材，而非持續增加研究、治理或設計文件。
2. 所有 Agent 必須遵循已核准架構及35份核心文件清單；優先更新既有文件。
3. 不得因新分析角度、工作階段或 Agent 角色自行新增文件；不得拆分既有章節，除非有明確技術或維護需求。
4. 不得建立職責重複的文件，或為管理文件而新增管理文件。
5. 不得將 AI 建議自動轉為必要交付物；選用文件、Custom Skills 及自動化工具不得成為強制前置條件。
6. 不得自行擴充工單範圍。完成指定交付與驗收後提交成果並停止，不得自動追加研究、分析或審查。
7. 新增核心文件須先說明名稱、用途、既有文件無法承擔的原因、對交付的貢獻、維護成本及不新增的影響，取得主責者批准後才能建立。
8. 同一資訊僅維護一個正式權威來源，其他文件引用即可。
9. 實際教材、解答、必要審查紀錄、匿名試教資料、出版產物及已批准工具所需資料可依工作流程產生，不得藉此擴充核心文件清單。

### 權威來源

| 資訊 | 正式來源 |
|---|---|
| 願景與範圍 | Project-Charter.md |
| 工作階段與交付 | plan.md |
| 正式決策與待決事項 | Decision-Log.md |
| 實際進度與待辦 | Progress.md 或已核定 Kanban |
| 研究證據 | Evidence-Matrix.csv |
| 研究整合 | Research-Synthesis.md |
| 課程規範 | Curriculum-Framework.md |
| 敘事設定 | Story-Bible.md |
| 教學規範 | Instructional-Design-Framework.md |
| 評量規範 | Assessment-Framework.md |
| 教材體例 | Editorial-Style-Guide.md |
| 單章結構 | Chapter-Template.md |
| 品質驗收 | QA-Framework.md |

## 8. 核准後的同步事項

將本基準同步至既有 plan.md、README.md、AGENTS.md、Decision-Log.md；不另建立長期維護的基準文件。更新原計畫中已被合併的交付物名稱，保留歷史紀錄。主責者本次核准的是架構及文件清單，不代表其他待決事項或文件內容已一併核定。

目前優先完成 Phase 2.1 的 RM-001～RM-008，再依核准的收斂範圍完成三項研究整合交付，之後進入課程設計。文件存在狀態沿用前次盤點，未重新檢查本機最新變更。

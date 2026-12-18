---
title: "連載式敘事教材｜進度紀錄"
status: "持續更新"
updated: 2026-12-13
---

# 進度紀錄（Progress）

本文件記錄**實際**製作與審查狀態，對應 `plan.md` §10 預定的 `review/progress.md`（路徑對應見 Decision-Log `P-007`）。只記錄可在專案中查到的成果；未完成或未經審查的項目不勾選。「已驗收」指內容符合既定規格，不代表已經試教。

## 1. 專案目前位置

| 項目 | 狀態 |
| --- | --- |
| 目前階段 | **階段 0「確立範圍」進行中（`plan.md` §1）<br>研究驗證（RV-001～RV-008）與研究修正（RM-001～RM-008）已完成<br>文件基準已核准（Baseline v1.0，2026-12-08）<br>Phase 3 研究整合（RS-001～RS-003）已完成交付並通過 `QA-RS-001` 獨立審查；`DG-001` 待決事項已於 2026-12-11 由主責者逐項裁決（見下「DG-001 裁決摘要」），Phase 3 形式驗收紀錄仍待補；Story Bible 已於 2026-12-13 逐項裁決入庫；章節模板與術語表已於 2026-12-13 經主責者核准修訂方向（`D-011`），B01-C03 樣章三檔初稿已於同日完成，待主責者審查與試讀校準，未自動進入量產** |
| 已產出的教材內容 | B01-C03 樣章學生版、解答檔與 QA 初稿已完成（待主責者審查與試讀）；其餘正式章稿、故事稿及解答均未開始 |
| 主要阻擋 | `P-004` 故事框架已於 2026-12-12 確立（福爾摩斯改編、維多利亞倫敦原味版、青年福爾摩斯與青年華生、倫敦為主、莫里亞蒂式對手暗線雙冊收束），階段 0 主要阻擋解除；`P-002` 讀者定位已於 2026-12-08 全部確立（`V-001` 已於 2026-12-07 解除）；`DG-001` 已裁決，Phase 3 形式驗收紀錄待補；Story Bible 已於 2026-12-13 逐項裁決入庫（`03_Narrative/Story-Bible.md`）；章節模板 T-01～T-10 與術語譯名已裁決（`D-011`），B01-C03 樣章三檔初稿已完成，下一步為主責者審查與試讀 |
| 版本控制 | **已初始化 Git（2026-12-08）**，初始提交 `7758f0f`；`outputs/` 正式成品是否入版控待 `P-011` 確認，學生私有資料位置約定 `08_Pilot-Teaching/_private/` |
| 最後盤點 | **2026-12-13，同步 README 與本文件至 B01-C03 樣章初稿完成狀態；Story Bible 已於同日逐項裁決入庫，`P-004` 故事框架於 2026-12-12 確立，`DG-001` 於 2026-12-11 裁決完成，Phase 3（RS-001～RS-003）已交付且 `QA-RS-001` 11 項品質門檻全數通過（2026-12-09）** |

## 2. 階段 0 檢核（對照 `plan.md` §2）

| `plan.md` 項目 | plan 勾選 | 實際狀態（2026-12-13） |
| --- | --- | --- |
| 確立雙冊基本分工 | 已勾選 | 已確立（`D-001`） |
| 確立中譯英與寫作為核心、連載故事貫穿雙冊 | 已勾選 | 已確立（`D-002`） |
| 形成第一冊六篇、32 章現行課程架構 | 已勾選 | 現行基準（`D-003`）；基準檔 `Book-01-Curriculum.md` 已提供並核對 32 章 |
| 建立 `README.md` 與 `plan.md` 初稿 | 已勾選 | 兩檔皆存在；`README.md` 已於 2026-12-13 同步至目前狀態；`plan.md` 內「目前階段／下一步」文字仍停留在較早狀態，待另行同步（不在本次 README／Progress 同步範圍） |
| 確認主要讀者、程度、先備知識與使用情境 | 已勾選（2026-12-08） | **已完成**：國中以上、A2–B1、有單字基礎但文法觀念弱、動機為升學或自學；對照大考中心詞表；不設課堂版本，以自學為設計前提（`P-002`） |
| 確認每冊期望能力、預計篇幅與製作限制 | 未勾選 | **部分裁決**：`P-005` 已定為樣章描述性紀錄後校準、不預設權重與門檻；`P-006` 試教設計已定為樣章單組追蹤，正式試教再決定對照設計。篇幅、題量、資源、時程與出版規格仍待樣章或後續決策校準 |
| 確認專案總綱及執行計畫，建立 `review/decision-log.md` | 未勾選 | **部分**：決策紀錄已建於 `00_Governance/Decision-Log.md`；總綱（章程 v0.1）與計畫尚未經主責者確認（`P-001`）。不勾選 |

## 3. 工單狀態

| ID | 工單 | 執行角色 | 狀態 | 交付物 | 下一步 |
| --- | --- | --- | --- | --- | --- |
| T-001 | Project Governance & Skill Integration | ORCH（接力） | 治理交付，待主責者驗收 | [工單報告與逐檔清單](T-001-Audit.md) | Gemini 模型驗證與授權補件；讀者定位可獨立推進 |
| RS-001 | Evidence Matrix（統一證據矩陣重建） | RES (`rs001-matrix`) | 已完成並通過 QA-RS-001，待主責者驗收 | `01_Research/evidence/Evidence-Matrix.csv`（66 列 `EV-001`–`EV-066`，18 欄） | 待主責者正式驗收 |
| RS-002 | Unified Bibliography（統一去重書目重建） | RES (`rs002-bib`) | 已完成並通過 QA-RS-001，待主責者驗收 | `01_Research/evidence/Bibliography.bib`（66 筆唯一條目，66/66 鍵值對齊） | 待主責者正式驗收 |
| RS-003 | Research Synthesis（跨研究綜整＋四類設計建議） | RES/CUR (`rs003-synthesis`) | 已完成並通過 QA-RS-001，待主責者驗收 | `01_Research/synthesis/Research-Synthesis.md`（六層分離、7 主題、22 項建議） | 待主責者正式驗收（未經試教） |
| QA-RS-001 | Phase 3 獨立品質審查（11 項品質門檻） | QA (`qa-verifier`，獨立非原作者) | 獨立審查通過（11/11 PASS），待主責者驗收 | `01_Research/synthesis/Research-Synthesis.md` §`獨立品質審查紀錄（QA-RS-001）` | 待主責者核可 Phase 3 結案 |
| DG-001 | 待決設計決策彙整（12 欄裁決表同步） | ORCH / RES | **已裁決（2026-12-11）**；`P-004` 題材本體已於 2026-12-12 裁決確立 | `00_Governance/Decision-Log.md`（§B 狀態欄、Phase 3 裁決表、D 節變更紀錄） | 章節模板與術語表已核准修訂方向（`D-011`）；其後推進樣章 B01-C03 與第二冊功能盤點（`P-003`）；Phase 3 形式驗收紀錄待補 |
| T-002 | 學習者輪廓、先備能力與整體學習成果 | CUR | AI 建議草案，待主責者驗收；未經試教 | `02_Curriculum/Learner-Profile.md` | 主責者驗收；注意檔內 P-001／章程版本敘述與章程、Decision-Log 現況不一致，待一併校正 |
| — | Story Bible | NAR / ORCH | **已逐項裁決入庫（2026-12-13）** | `03_Narrative/Story-Bible.md` | 第一冊對手姓名待定；第二冊結局再討論 |
| — | 章節模板 | INS | **修訂方向與 T-01～T-10 已核准（2026-12-13，`D-011`）** | `04_Instructional-Design/Chapter-Template.md` | 依模板製作 B01-C03；模板實際位置與 Baseline 規劃路徑 `templates/Chapter-Template.md` 仍待對齊 |
| — | 術語表 | INS / CUR | **譯名與修訂方向已核准（2026-12-13，`D-011`）** | `04_Instructional-Design/Terminology.md` | B01-C03 子集供樣章使用；完整表平行修訂，量產前併入 `Editorial-Style-Guide.md` |
| — | B01-C03 樣章 | CUR / NAR / INS | **初稿完成，待主責者審查與試讀（2026-12-13）** | `05_Book-01/Part-01/B01-C03/B01-C03.md`、`B01-C03-Answers.md`、`B01-C03-QA.md` | 主責者審查後安排試讀；依描述性紀錄校準篇幅、鷹架與題量 |

狀態定義：待製作 → 撰寫中 → 待審查 → 修訂中 → 已驗收；卡在未決事項時另標「阻塞」及原因（`plan.md` §10）。治理工單交付後狀態為「待主責者驗收」。

## 4. 文件盤點（2026-12-13，Git 倉庫實際檔案）

### 4.1 根目錄與治理文件

| 檔案 | 狀態 | 備註 |
| --- | --- | --- |
| `README.md` | 存在，2026-12-13 同步 | 專案狀態、核心文件狀態、資料夾導覽與開發入口已同步至目前進度 |
| `02_Curriculum/Book-01-Curriculum.md` | 存在（主責者 2026-12-07 提供） | 第一冊六篇、32 章現行基準；已依 `P-007` 自根目錄移至 `02_Curriculum/`，根目錄無副本；章程內連結已同步修正（2026-12-08） |
| `.ignore` | 存在（主責者新增） | 讓搜尋工具仍可讀取 `graft/` 內容；不影響版控 |
| `AGENTS.md` | 存在，T-001 完善 | 跨 agent 共用規範 |
| `CLAUDE.md` | 存在，T-001 建立 | Claude 補充規範 |
| `GEMINI.md` | 存在，T-001 建立 | Gemini 補充規範 |
| `.gitignore` | 存在，T-001 建立 | Git 已初始化，忽略規則生效 |
| `所序文檔.md` | 不在 Git 倉庫 | 早期本機盤點曾記錄；屬參考資料，未經確認，不列為已入庫成果 |
| `00_Governance/Project-Charter.md` | 存在 | v0.1 草案，待確認（`P-001`） |
| `00_Governance/plan.md` | 存在 | 現行執行計畫；檔內目前階段／下一步文字待另行同步 |
| `00_Governance/Roadmap.md` | **空白（0 位元組）** | 依 `P-013` 保留為未來里程碑摘要位置，不合併、不刪除 |
| `00_Governance/結構圖.md` | 不在 Git 倉庫 | 早期本機盤點曾記錄且內容截斷（`V-005`）；不列為已入庫成果 |
| `00_Governance/Agent-Roles.md` | 存在，T-001 建立 | AI 建議，待確認（`P-009`） |
| `00_Governance/Decision-Log.md` | 存在，持續更新 | 已記錄至 2026-12-13 Story Bible 裁決 |
| `00_Governance/Progress.md` | 存在，持續更新 | 本文件；2026-12-13 同步 |
| `00_Governance/Risk-Register.md` | 存在，T-001 建立 | — |
| `skills/catalogue.md` | 存在 | 需求清單；任務對照已建立於 `skills/SKILL-ROUTING.md` |
| `00_Governance/T-001-Audit.md` | 存在 | T-001 工單報告與逐檔清單 |

早期規劃提及但尚未建立的治理檔案：`Milestones.md`、`Requirements.md`、`tickets/`（`P-014`）。

### 4.2 內容資料夾（依 Baseline v1.0 核准結構）

| 資料夾 | 狀態 | 實際內容（2026-12-13） |
| --- | --- | --- |
| `01_Research/` | **已有內容** | `reports/` 8 份研究報告、`reviews/` 8 份審查報告、`remediation/` 8 份修正報告、`evidence/Evidence-Matrix.csv`（66 列 `EV-001`–`EV-066`）、`evidence/Bibliography.bib`（66 筆）、`synthesis/Research-Synthesis.md`（含 4 類 22 項建議與 QA-RS-001 紀錄）、`Research-Protocol.md`、`Skill-Discovery-and-Routing.md`、`citations-ledger.json` |
| `02_Curriculum/` | **已有內容** | `Book-01-Curriculum.md`（現行基準）、`Learner-Profile.md`（AI 建議草案，待主責者驗收） |
| `03_Narrative/` | **已有內容** | `Story-Bible.md`（已逐項裁決入庫；第二冊結局與第一冊對手姓名待定） |
| `04_Instructional-Design/` | **已有內容** | `Chapter-Template.md`、`Terminology.md`（修訂方向與譯名已核准；樣章參數待試讀校準） |
| `05_Book-01/` | **已有樣章初稿** | `Part-01/B01-C03/` 學生版、解答檔與 QA 三檔，待主責者審查與試讀 |
| `06_Book-02/`、`07_Quality-Assurance/`、`08_Pilot-Teaching/`、`09_Publishing/`、`10_Knowledge-Base/`、`assets/`、`output/`、`templates/`、`tools/` | 規劃中 | 尚未建立於 Git 倉庫；本機空資料夾不入版控，不列為已交付成果 |
| `skills/` | **已有內容** | 74 套已安裝技能 |

> **註**：`01_Research/架構.md` 為舊規劃文件，已停止作為正式權威來源，且不在目前 Git 倉庫中（見 Baseline v1.0 §6）。

### 4.3 尚不存在的基準文件（被既有文件引用，依 Baseline §1、§2）

| 文件 | 引用處 | 狀態 |
| --- | --- | --- |
| `02_Curriculum/Book-02-Curriculum.md` | README、章程、`plan.md` | 待建立（先依 `P-003` 做跨冊功能盤點與映射） |
| `04_Instructional-Design/Instructional-Design-Framework.md`、`04_Instructional-Design/Assessment-Framework.md`、`04_Instructional-Design/Editorial-Style-Guide.md` | Baseline、`plan.md`、`AGENTS.md` | 待建立 |
| `templates/Chapter-Template.md` | Baseline、`plan.md`、`AGENTS.md` | Baseline 規劃路徑尚未建立；目前模板在 `04_Instructional-Design/Chapter-Template.md`，位置待與 Baseline 對齊 |
| `03_Narrative/Plot-Outline.md`、`03_Narrative/Chapter-Story-Mapping.csv` | Baseline、`plan.md`、`AGENTS.md` | 待建立（Story Bible 已含 32 章案件對映，獨立文件仍待建立） |
| `07_Quality-Assurance/QA-Framework.md`、`08_Pilot-Teaching/Pilot-Protocol.md`、`08_Pilot-Teaching/Pilot-Evaluation.md`、`09_Publishing/Publishing-Guide.md` | Baseline | 待建立 |

## 5. 章節進度

| ID | 教學設計 | 劇情 | 教材 | 解答 | 審查 | 狀態 | 問題／下一步 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| B01-C03 | 模板已核准修訂方向 | Story Bible 場景已裁決 | 初稿完成 | 初稿完成 | QA 初稿完成 | 待主責者審查與試讀 | 學生版、解答檔與 QA 三檔已完成；已知限制含 C01／C02 尚未製作、CEEC 詞表未逐詞核對、鷹架與篇幅待試讀校準，詳見 `B01-C03-QA.md` |

其餘章節均未開始；第一冊批次表見 `plan.md` §6（全部「待製作」）。

## 5.1 技能安裝狀態（2026-12-07）

本次任務：將專案 `skills/catalogue.md` 列出之既有技能，從四個上游 Repository 安裝至專案 `skills/` 目錄。

| 項目 | 數量 | 說明 |
|---|---|---|
| 已安裝既有技能 | 74 | 來自 4 個上游 Repository，完整資料夾複製（含 `SKILL.md`、`references`、`scripts` 等），未修改上游內容 |
| 安裝失敗 | 0 | — |
| [CUSTOM] 待開發技能 | 6 | 未安裝，未開發，詳見 `skills/CUSTOM-SKILL-BACKLOG.md` |
| 技能分類數 | 14 | curriculum、narrative、integration、pedagogy、learning-science、language-development、translation、assessment、metacognition、research、editorial、pilot-teaching、publishing、skill-engineering |
| 上游 Repository 數 | 4 | GarethManning/education-agent-skills、danjdewhurst/story-skills、twe-nextgen/skills、anthropics/skills |

已安裝技能的詳細來源、授權、Commit SHA 與狀態詳見 `skills/SKILL-REGISTRY.md`；技能庫說明詳見 `skills/README.md`。

## 6. 更新紀錄

| 日期 | 工單 | 更新內容 |
| --- | --- | --- |
| 2026-12-07 | T-001 | 建立本文件；依實際檔案盤點階段 0 狀態、文件與資料夾、工單與章節進度 |
| 2026-12-07 | T-001 後續 | 主責者提供 `Book-01-Curriculum.md`；解除 `V-001` 阻擋，更新文件盤點與 B01-C03 阻擋原因 |
| 2026-12-07 | 技能安裝任務 | 從四個上游 Repository 安裝 74 個既有技能至專案 `skills/`；建立 `skills/README.md`、`skills/SKILL-REGISTRY.md`、`skills/CUSTOM-SKILL-BACKLOG.md` |
| 2026-12-08 | SK-001 | 完成技能盤點與路由規格，交付 `01_Research/Skill-Discovery-and-Routing.md` |
| 2026-12-08 | RV-001～RV-008 | 完成八份研究報告獨立審查（R-001～R-008），交付 `01_Research/reviews/RV-001-Review.md` 至 `RV-008-Review.md`；更新文件盤點反映 01_Research 實際內容 |
| 2026-12-08 | G-003 / G-004 | 統一文件路徑：README、Project-Charter、plan、AGENTS、CLAUDE 修正為編號資料夾路徑（`02_Curriculum/Book-01-Curriculum.md`、`00_Governance/` 等） |
| 2026-12-08 | G-008 | Git 初始化完成，提交 `7758f0f`；`.gitignore` 生效，排除機密、學生資料、AI 快取、生成產物 |
| 2026-12-08 | RM-001～RM-008 | **Phase 2.1 研究修正階段完成**：八份修正報告（RM-001～RM-008）已交付 `01_Research/remediation/`；依 RV-001～RV-008 審查結果逐項修正，包含書目修正、因果降級、參數標記、固定門檻撤回、Evidence-to-Design Matrix 補建、評量邏輯修正、來源分級與定位修正 | 
| 2026-12-08 | Baseline v1.0 核准 | 主責者核准 Project Documentation Baseline v1.0：凍結 35 份核心文件清單、確認編號資料夾結構、確認 Phase 3 僅含 RS-001～RS-003 三項交付物、確認四類 Design Recommendations 併入 RS-003、確認 P-007/P-013/P-014 狀態 |
| 2026-12-09 | RS-001～RS-003 / QA-RS-001 / DG-001 | **Phase 3 研究整合重建交付與獨立審查通過**：`Evidence-Matrix.csv`（66 列）、`Bibliography.bib`（66 筆）與 `Research-Synthesis.md`（六層論述分離、7 大跨研究主題、4 類 22 項設計建議、11 項已駁回清單、7 項差異稽核）從零重建完成，並經獨立非原作者 `qa-verifier` 完成 2 輪審查（11/11 品質門檻 PASS）；同步更新 `Decision-Log.md` Phase 3 12 欄表、`V-008`、`Skill-Discovery-and-Routing.md` 與本進度檔，停待主責者正式驗收與裁決 |
| 2026-12-10 | T-002 | `Learner-Profile.md` 入庫：學習者輪廓、先備能力與整體學習成果 AI 建議草案，待主責者驗收；未經試教 |
| 2026-12-11 | DG-001 | **主責者逐項裁決完成**：`P-015` 四級證據強度分級正式採用（定義補入 Research-Protocol）；`P-016` 保留教師版名稱、模板註明自學者；`P-012` 美式拼寫＋台灣繁體術語表；`P-003` 第二冊功能盤點驅動；`P-005` 樣章描述性紀錄後校準；`P-006` 樣章單組追蹤、正式試教再定對照設計；`P-008` 每章局部收束＋第一冊階段收束、第二冊完結。`P-004` 題材仍待 brainstorming；詳見 Decision-Log D 節 |
| 2026-12-12 | P-004 | **故事框架確立**：福爾摩斯改編、維多利亞倫敦原味版、青年福爾摩斯與青年華生、莫里亞蒂式對手暗線雙冊收束；階段 0 主要阻擋解除 |
| 2026-12-13 | Story Bible | 主責者逐項裁決 Story Bible 並入庫 `03_Narrative/Story-Bible.md`；第二冊結局再討論，第一冊對手另創姓名待定 |
| 2026-12-13 | 章節模板／術語表 | `Chapter-Template.md` 與 `Terminology.md` 初版入庫 `04_Instructional-Design/`，提交主責者審查 |
| 2026-12-13 | README／Progress 同步 | 同步 README 專案狀態、核心文件狀態、資料夾導覽與開發入口，並更新本文件目前位置、工單、文件盤點、章節進度與更新紀錄至 Git 倉庫實際狀態；未變更任何已裁決事項，未將待審草案標為已驗收 |
| 2026-12-13 | D-011 | 主責者核准章節模板與術語表修訂方向及 T-01～T-10 裁決；模板落實三檔結構、移除預設試讀門檻、統一 EX-C 詞數並拆分版本／CEFR 欄位，術語表核准譯名並修正 C03 概念；下一步製作 B01-C03 樣章三檔 |
| 2026-12-13 | B01-C03 樣章 | 完成學生版、解答檔與 QA 三檔初稿：故事 814 詞、平均句長 8.8 詞、鷹架註解 30 條、EX-B 8 題、EX-C 60–80 詞；待主責者審查與試讀，不視為正式定稿 |

## T-001 交付與下一工單

T-001 治理文件與路由已交付，待主責者驗收。詳見 [盤點與變更清單](T-001-Audit.md) 及 [驗收結果](Acceptance-Criteria.md)。三個 CLI 通過探索對照測試；Codex、Claude 完成專案讀檔，Gemini 帳戶資格阻擋模型測試。doc-coauthoring 授權待釐清。專案仍在階段 0；讀者定位與故事題材其後已分別於 2026-12-08、2026-12-12 確立，章程核定（`P-001`）仍依 Decision-Log 追蹤。

| 工單 | 可立即執行的工作 | 驗收及停止點 |
|---|---|---|
| T-002 讀者與使用情境需求盤點（待重新界定：主責者已於 2026-12-08 直接確立 `P-002` 主要部分，原「讀者定位提案」目的已不需要；剩餘可做的是依已確立讀者整理先備缺口，並訂定大考中心詞表的對照級別與使用方式） | ORCH 讀 P-002、章程、第一冊基準與 plan §2；用 needs-analysis 整理程度、先備、使用情境、自學／教師支援的已知與缺口。以 learning-objectives 草擬可觀察成果，整理待主責者回答的具體問題 | 交付一份有證據來源及假設標記的讀者定位提案；主責者核定才更新 P-002。此單不製作樣章 |
| T-001 驗證補件（受阻） | 使用支援的 Gemini CLI 帳戶後重跑正文探針；取得 doc-coauthoring 逐項授權依據後回填登記表 | 分別附模型讀檔結果、退出碼及固定版本授權文件；互不阻擋 |

## SK-001 / RV-001～RV-008 交付與下一工單

**SK-001** 技能盤點與路由規格已交付 `01_Research/Skill-Discovery-and-Routing.md`，待主責者驗收。

**RV-001～RV-008** 八份獨立審查報告已交付 `01_Research/reviews/`，待主責者驗收。審查摘要：
- **RV-001（R-001）**：通過（附微幅書目修正，E4 歸因錯誤）
- **RV-002（R-002）**：**重大缺陷**——未讀取實際基準檔，對 32 章目錄錯誤重建並據此提出錯誤排序建議；僅保留底層語言學理論（CGEL、LGSWE、Pienemann、Goldschneider & DeKeyser、EGP）
- **RV-003（R-003）**：通過（高品質標竿報告，尊重治理邊界）
- **RV-004（R-004）**：條件式採納——需降級因果宣稱、剔除低可信度來源、補建 Evidence Mapping
- **RV-005（R-005）**：通過（高品質標竿報告，誠實呈現台灣本地研究限制）
- **RV-006（R-006）**：通過（高品質標竿報告，嚴格區分直接與間接證據）
- **RV-007（R-007）**：條件式採納——駁回所有擅自設定之固定權重、扣分矩陣與精熟門檻數值（治理越權），保留底層評量理論
- **RV-008（R-008）**：條件式採納——保留教材設計模式與著作權紅線；降級未核實成效宣稱、剔除誤植引用

後續工單依下列 Baseline v1.0 表執行。

## Baseline v1.0 核准與 Phase 3 研究整合準備

**Baseline v1.0（2026-12-08 主責者核准）**已確認：
- 35 份核心文件清單凍結（不得擴張）
- 編號資料夾結構正式生效（P-007 完成）
- Phase 3 僅含 RS-001 Evidence Matrix、RS-002 Bibliography、RS-003 Research Synthesis 三項交付物
- 四類 Design Recommendations（課程、敘事、教學、評量）併入 RS-003 Research-Synthesis.md，不再獨立維護
- P-007 路徑一致性完成、P-013 Roadmap 保留空白、P-014 tickets 待工單量增加再建

| 工單 | 可立即執行的工作 | 驗收及停止點 |
|---|---|---|
| RS-001 Evidence Matrix | 整合八組原始報告、審查與修正報告，建立統一 `EV-xxx` 證據矩陣（18 欄 CSV） | 合併重複、保留衝突、不將未查證標為已確認、AI 推論不混入 Key_Finding |
| RS-002 Bibliography | 合併去重八份報告參考文獻，建立正規化 BibTeX | 書目去重、DOI 正規化、Citation Key 統一、BibTeX 語法驗證通過 |
| RS-003 Research Synthesis | 跨研究證據綜整，六層論述分離（實證／理論／解讀／設計啟示／設計建議／待驗證），四類 Design Recommendations 併入 | 重要論述皆附 `EV-xxx`；整合衝突與互補、非摘要串接；Curriculum/Narrative/Instructional/Assessment 四類建議納入同一文件 |
| QA-RS-001 | 獨立品質審查（非原作者），檢核 11 項品質門檻 | 不通過退回修正；確定性腳本驗證 CSV/BibTeX/EV-ID/11欄 |
| DG-001 | 彙整待主責者裁決之設計決策（12 欄位） | 已於 2026-12-11 由主責者逐項裁決（`P-004` 題材本體除外），見 Decision-Log 與文末「DG-001 裁決摘要」 |

## Phase 3（RS-001～RS-003）與 QA-RS-001 獨立驗收摘要（2026-12-09）

- **交付成果（3 項，嚴格符合 Baseline v1.0 凍結範圍，無新增檔案）**：
  1. `01_Research/evidence/Evidence-Matrix.csv`：66 列（`EV-001`–`EV-066`）、18 欄 UTF-8 無 BOM、11 筆跨報告去重；`Evidence_Strength` 分布 `Strong` 9 / `Moderate` 28 / `Weak` 15 / `Not-Applicable` 14；`Verification_Status` 分布 `Verified` 36 / `Partially Verified` 29 / `Contradicted` 1（`EV-057` Brown 1973）。
  2. `01_Research/evidence/Bibliography.bib`：66 筆唯一 BibTeX 條目（`article` 39、`book` 20、`misc` 5、`incollection` 1、`techreport` 1），100% 對齊 CSV `Source_ID`；`Verification_Status` 分布 `Verified` 48 / `Partially Verified` 17 / `Contradicted` 1；已修正 `lee2008visual` 作者與 DOI（`10.1017/S0272263108080479`）、省略 `vanpatten2004processing` 404 DOI 並標註 `V-008`。
  3. `01_Research/synthesis/Research-Synthesis.md`：六層論述分離、7 大跨研究主題、7 項衝突張力、台灣 A2–B1 自學適用條件（對齊 `P-002`）、四類併入式設計建議合計 22 項（`REC-CUR` 6、`REC-NAR` 5、`REC-INS` 6、`REC-ASM` 5，全標 `AI 建議`）、11 項已駁回清單、8 項待試教假說（`H1`–`H8`）、7 項來源差異稽核與 `DG-001` 12 欄裁決預覽。
- **獨立品質審查（`QA-RS-001`）**：由獨立非原作者 `qa-verifier`（全程唯讀）執行 2 輪審查（第 1 輪檢出 3 項 Gate 3／Gate 5 Must-Fix 缺陷，經修正後第 2 輪實盤重驗 **11/11 品質門檻 PASS**，0 剩餘缺陷），詳見 `Research-Synthesis.md` 文末審查紀錄。
- **停止點**：Phase 3 成果與 `DG-001` 待決事項（`P-003`、`P-004`/`P-008`、`P-005`、`P-006`、`P-012`、`P-015`、`P-016`；`P-002` 維持已確立）提交主責者正式驗收與裁決，**不自動進入下一階段**；編輯驗收不等同試教成效驗證（`D-006`）。

## DG-001 裁決摘要（2026-12-11）

主責者逐項裁決結果（依據：主責者對話指示，2026-12-11；完整紀錄見 `Decision-Log.md` §B 與 D 節）：

- `P-015`：正式採用四級證據強度分級（Strong／Moderate／Weak／Not-Applicable），須與 `Verification_Status` 及 `Limitations` 併讀；定義已補入 `01_Research/Research-Protocol.md`。
- `P-016`：採乙案，保留「教師版／教師指引」名稱與 Baseline v1.0 不動，章節模板註明解答對象為自學者。
- `P-012`：美式拼寫為預設、英美關鍵差異附註；台灣繁體中文術語表於樣章前完成。
- `P-003`：第二冊依溝通功能／表達意圖規劃，先跨冊功能與語域盤點及映射，再定章數與正式書名。
- `P-005`：樣章不預設評分權重與精熟門檻，四維度描述性紀錄後由主責者校準。
- `P-006`：樣章單組縱向追蹤、不推因果；正式試教再依同意與人力決定對照設計。
- `P-008`：每章局部收束＋主線伏筆，第一冊階段性收束、第二冊完結；必要劇情資訊全留學生版正文，不以答題正確解鎖。
- `P-004`：故事框架已於 2026-12-12 確立——改編自福爾摩斯、維多利亞倫敦原味版（貝克街 221B 為據點，偶爾近郊與鄉間莊園）、青年福爾摩斯與青年華生（二十多歲）、莫里亞蒂式對手暗線貫穿雙冊（第一冊只留影子、冊末首次正面交鋒，第二冊完結），人物成長為副線。階段 0 主要阻擋解除，Story Bible 已於 2026-12-13 逐項裁決入庫（原著內容可保留、語言 B1–B2、第一冊對手另創姓名、32 章對映表核准；第二冊結局再討論），章節模板與術語表已於 2026-12-13 核准修訂方向（`D-011`），下一步推進樣章 B01-C03。

## 2026-12-15 進度更新

- 第一章〈貝克街 221B 的午後〉完成學生版（22 頁 PDF／Word）：標題頁定稿、學習目標獨立一頁、故事與文法聚焦穿插、編號註解、時代圖鑑 inline（圖說中文＋英文括號）、文法聚焦另起一頁且後接小練習、生活化例句、章末練習（文件寫作取消，改翻譯練習推進下一章開場）、本章單字 10 個、文化小窗。福爾摩斯第一章不露面。
- 第三章〈第一頁觀察紀錄〉標題頁完成（照定裝重畫章首圖）；內文仍舊版式，待遷移。
- 角色定裝表全齊定稿：福爾摩斯、華生、哈德森太太、雷斯垂德、威金斯（`03_Narrative/characters/`）。
- 章節模板同步上述版式與練習規則（`04_Instructional-Design/Chapter-Template.md`、`print.css`）。
- 待主責者指示：第二章撰寫／第三章版式遷移／樣章試讀。未經試教，學習成效未驗證。

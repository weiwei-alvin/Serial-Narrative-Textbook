# 連載式敘事教材

> 字不離詞，詞不離句，句不離文，文不離境，學不離用。

## 專案簡介

開發一套以中譯英與寫作為核心、以連貫故事為載體的雙冊英文教材。每章皆推進劇情，讓學生在閱讀、翻譯、寫作與修訂的過程中建立自主運用英文的能力，同時享受追讀故事的樂趣。

| 教材 | 核心定位 | 課程狀態 |
|---|---|---|
| 第一冊：文法 | 建立完整的核心語法知識，成為學生最後一次需要系統性學習文法的教材 | 現行架構：六篇、32 章 |
| 第二冊：句型與表達 | 掌握常用與進階句式，依情境選擇自然、精確的英文表達 | 依溝通功能盤點規劃（`P-003` 已裁決）；正式目錄待建立 |

## 專案狀態（2026-12-13）

- **目前階段**：階段 0「確立範圍」與教材設計階段；研究整合與主要設計決策已完成，B01-C03 樣章三檔初稿已完成，待主責者審查與試讀。其餘正式章稿、故事正文及解答均未開始。
- **已完成**：雙冊定位、第一冊六篇 32 章課程基準、讀者定位（`P-002`）、8 份研究報告／8 份審查報告／8 份修正報告、Phase 3 研究整合（RS-001～RS-003，`QA-RS-001` 11/11 通過）、`DG-001` 設計決策裁決、故事框架（`P-004`）及 Story Bible 逐項裁決入庫。
- **下一步**：主責者審查 B01-C03〈五大句型與動詞類型〉樣章初稿，之後安排試讀；篇幅、鷹架密度與題量等參數依描述性紀錄校準。
- **其他待辦**：Phase 3 形式驗收紀錄待補；專案章程仍為 v0.1 草案（`P-001`）；第一冊對手姓名與第二冊結局待定；第二冊正式目錄待功能盤點後建立。
- **版本控制**：Git 倉庫使用 `master` 分支，`.gitignore` 生效；實際進度以 `00_Governance/Progress.md` 為準。

## 核心文件清單（35 份，已核准 Baseline v1.0）

專案核心文件限定為 **35 份**（詳細清單見 `Project-Documentation-Baseline.md` §2），嚴禁新增或刪減；新增需經主責者書面審批。此處不再平行維護完整清單，完整 35 份清單以 Baseline §2 為唯一權威來源。

| 類別 | 關鍵文件 | 路徑 | 狀態 |
|------|----------|------|------|
| 治理 | 專案章程 | `00_Governance/Project-Charter.md` | v0.1 草案待確認 |
| 治理 | 執行計畫 | `00_Governance/plan.md` | 現行計畫；總綱確認仍待 `P-001` |
| 治理 | 決策紀錄 | `00_Governance/Decision-Log.md` | 持續更新 |
| 治理 | 進度紀錄 | `00_Governance/Progress.md` | 持續更新 |
| 治理 | 風險登錄 | `00_Governance/Risk-Register.md` | 持續更新 |
| 治理 | Agent 角色 | `00_Governance/Agent-Roles.md` | AI 建議待確認 |
| 治理 | 驗收標準 | `00_Governance/Acceptance-Criteria.md` | 已建立 |
| 治理 | 專案總綱 | `README.md` | 持續更新（2026-12-13 同步） |
| 課程 | 第一冊課程基準 | `02_Curriculum/Book-01-Curriculum.md` | 現行基準 |
| 課程 | 學習者輪廓 | `02_Curriculum/Learner-Profile.md` | AI 建議草案，待主責者驗收 |
| 課程 | 第二冊課程基準 | `02_Curriculum/Book-02-Curriculum.md` | 待建立（先做功能盤點與映射） |
| 課程 | 教學設計框架 | `04_Instructional-Design/Instructional-Design-Framework.md` | 待建立 |
| 課程 | 章節模板 | `04_Instructional-Design/Chapter-Template.md` | 修訂方向與 T-01～T-10 已核准；Baseline 規劃路徑為 `templates/Chapter-Template.md`，位置待對齊 |
| 課程 | 術語表 | `04_Instructional-Design/Terminology.md` | 譯名已核准，B01-C03 子集可供樣章；完整表量產前校訂並併入編輯風格指南 |
| 課程 | 編輯風格指南 | `04_Instructional-Design/Editorial-Style-Guide.md` | 待建立 |
| 敘事 | 故事設定 | `03_Narrative/Story-Bible.md` | 已逐項裁決入庫（2026-12-13）；第二冊結局與第一冊對手姓名待定 |
| 敘事 | 劇情大綱 | `03_Narrative/Plot-Outline.md` | 待建立 |
| 敘事 | 章節對照表 | `03_Narrative/Chapter-Story-Mapping.csv` | 待建立 |
| 教材 | 第一冊 32 章學生版 | `05_Book-01/Part-*/B01-CXX/B01-CXX.md` | B01-C03 樣章初稿完成，其餘待製作 |
| 教材 | 第一冊 32 章教師版 | `05_Book-01/Part-*/B01-CXX/B01-CXX-Answers.md` | B01-C03 樣章初稿完成，其餘待製作 |
| 教材 | 第二冊學生版 | `06_Book-02/parts/B02-CXX.md` | 待製作 |
| 教材 | 第二冊教師版 | `06_Book-02/parts/B02-CXX-Answers.md` | 待製作 |
| 研究 | 研究協定 | `01_Research/Research-Protocol.md` | 已建立；含四級證據強度分級 |
| 研究 | 8 份研究報告 | `01_Research/reports/R-001.md` 至 `R-008.md` | 已完成 |
| 研究 | 8 份審查報告 | `01_Research/reviews/RV-001.md` 至 `RV-008.md` | 已完成 |
| 研究 | 8 份修正報告 | `01_Research/remediation/RM-001.md` 至 `RM-008.md` | 已完成 |
| 研究 | 證據矩陣 | `01_Research/evidence/Evidence-Matrix.csv` | 已完成交付（RS-001，66 列）；待正式驗收 |
| 研究 | 統一書目 | `01_Research/evidence/Bibliography.bib` | 已完成交付（RS-002，66 筆）；待正式驗收 |
| 研究 | 研究綜整 | `01_Research/synthesis/Research-Synthesis.md` | 已完成交付（RS-003）；`QA-RS-001` 11/11 通過，待正式驗收 |
| 品質 | QA 框架 | `07_Quality-Assurance/QA-Framework.md` | 待建立 |
| 出版 | 正式成品 | `output/` | 尚未建立／尚無正式成品 |

> **每章三份來源文件規則**（依 Baseline §4.1）：每章教材必須包含三份同步維護的來源文件 —— (1) 學生版 `05_Book-01/Part-*/B01-CXX/B01-CXX.md`、(2) 教師版 `05_Book-01/Part-*/B01-CXX/B01-CXX-Answers.md`、(3) 審查紀錄 `05_Book-01/Part-*/B01-CXX/B01-CXX-QA.md`。三份文件的章節 ID、題號、答案、術語必須完全一致；任何修改需同步更新三份文件並在 `Progress.md` 登錄。第二冊沿用三檔結構，章節 ID 使用 B02-CXX，路徑為 `06_Book-02/parts/B02-CXX.md` 等。

## 資料夾導覽（已核准編號骨架，依 Baseline §1）

| 路徑 | 內容 | 狀態 |
|---|---|---|
| `00_Governance/` | 專案章程、執行計畫、決策紀錄、進度、風險登錄、Agent 角色、驗收標準 | 已建立 |
| `01_Research/` | 研究報告、審查報告、修正報告、證據矩陣、書目、綜整 | **已有內容** |
| `02_Curriculum/` | 第一冊現行課程基準、學習者輪廓草案 | **已有內容** |
| `03_Narrative/` | Story Bible（故事設定、人物、32 章案件對映、伏筆原則） | **已有內容**；Plot Outline 與章節對照 CSV 待建立 |
| `04_Instructional-Design/` | 章節模板、術語表 | **已有內容**；教學設計／評量／編輯風格框架待建立 |
| `05_Book-01/` | 第一冊教材與解答（Part-01 至 Part-06） | B01-C03 樣章三檔初稿已建立，待審查與試讀 |
| `06_Book-02/` | 第二冊教材與解答（parts） | 規劃中，尚未建立於 Git 倉庫 |
| `07_Quality-Assurance/` | QA 框架、審查報告 | 規劃中，尚未建立於 Git 倉庫 |
| `08_Pilot-Teaching/` | 試教資料（含 `_private/` 學生原始資料） | 規劃中，尚未建立於 Git 倉庫 |
| `09_Publishing/` | 排版與出版成品 | 規劃中，尚未建立於 Git 倉庫 |
| `10_Knowledge-Base/` | 可重用知識資產 | 規劃中，尚未建立於 Git 倉庫 |
| `output/` | 正式交付成品 | 規劃中，尚無正式成品 |
| `skills/` | 專案技能庫（74 套已安裝技能） | **已有內容** |
| `templates/` | Baseline 規劃的 Chapter-Template.md 位置 | 尚未建立；目前草案在 `04_Instructional-Design/`，位置待對齊 |
| `tools/` | 工具腳本 | 規劃中，尚未建立於 Git 倉庫 |

> 上表狀態以 Git 倉庫實際內容為準；本機空資料夾不入版控，不視為已交付成果。

## 主要文件連結

| 文件 | 用途 |
|---|---|
| [Project-Charter.md](00_Governance/Project-Charter.md) | 專案章程：願景、範圍、設計原則、治理及成功標準（待確認草案） |
| [plan.md](00_Governance/plan.md) | 執行計畫：階段、任務、里程碑與驗收標準 |
| [Book-01-Curriculum.md](02_Curriculum/Book-01-Curriculum.md) | 第一冊現行課程架構（六篇、32 章） |
| [Decision-Log.md](00_Governance/Decision-Log.md) | 決策紀錄：已確立決策、待決策、待驗證 |
| [Progress.md](00_Governance/Progress.md) | 進度紀錄：實際製作與審查狀態 |
| [Risk-Register.md](00_Governance/Risk-Register.md) | 風險登錄 |
| [Learner-Profile.md](02_Curriculum/Learner-Profile.md) | 學習者輪廓、先備能力與整體學習成果（草案，待驗收） |
| [Story-Bible.md](03_Narrative/Story-Bible.md) | 故事設定與 32 章案件對映（已逐項裁決；少數項目待定） |
| [Chapter-Template.md](04_Instructional-Design/Chapter-Template.md) | 章節模板（T-01～T-10 已裁決，樣章參數待試讀校準） |
| [Terminology.md](04_Instructional-Design/Terminology.md) | 台灣繁體中文術語表（譯名已核准） |

## 開發入口

目前處於樣章審查與試讀準備階段。研究整合（RS-001～RS-003）與主要設計決策已完成，Story Bible、章節模板與術語譯名已裁決，B01-C03 學生版、解答檔與 QA 三檔初稿已完成；下一步是主責者審查、安排試讀，並補 Phase 3 形式驗收紀錄。樣章試讀校準後再逐批製作；第二冊則依 `P-003` 先完成跨冊功能盤點與映射，再定正式目錄與章數。

本文件僅供專案導覽；詳細原則與範圍請參閱專案章程，任務狀態及驗收以執行計畫與後續審查紀錄為準。若涉及既有課程或重大設定變更，須經專案主責者確認。

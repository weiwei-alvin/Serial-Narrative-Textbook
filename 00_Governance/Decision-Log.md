---
title: "連載式敘事教材｜決策紀錄"
status: "持續更新"
updated: 2026-12-11
---

# 決策紀錄（Decision Log）

本文件是專案決策的單一紀錄處，對應 `plan.md` 與章程中預定的 `review/decision-log.md`（路徑對應見 `P-007`）。

## 使用規則

- **狀態標記**依 `AGENTS.md` §4。「現行基準（計畫層級）」指出自 `plan.md`、尚未經章程確認的工作基準。
- **ID 規則**：`D-` 已確立決策／現行基準；`P-` 待決策事項；`V-` 待驗證資訊。ID 一經發出不重用，關閉的項目保留並標狀態。
- **只有主責者能確立決策。** agent 可登錄 `P-`、`V-` 及 AI 建議，但不得把 `P-` 改為 `D-`，除非主責者在對話或文件中明確確認；確認後記下日期與確認依據。
- **來源欄**須指向可查閱的文件與段落；無法指出來源的內容不得列為已確立。
- 決策變更時不刪除舊紀錄：在原列標「已取代」，新增一列並互相引用。
- 重大變更（教材定位、章序、目標程度、正式劇情、評量規則、出版方向）記錄：日期、決策、理由、受影響章節／文件、後續待辦（`plan.md` §10）。

## A. 已確立決策與現行基準

以下僅收錄既有文件中**明確標示為已確立或現行基準**的事項。

| ID | 決策 | 狀態 | 來源 | 備註 |
| --- | --- | --- | --- | --- |
| D-001 | 雙冊分工：第一冊建立核心文法知識；第二冊教授常用與進階句式及表達策略 | 已確立 | `Project-Charter.md` §8；`plan.md` §2 第 1 項（已勾選） | — |
| D-002 | 中譯英與寫作為核心輸出，連載故事貫穿雙冊，每章推進劇情 | 已確立 | `Project-Charter.md` §8；`plan.md` §2 第 2 項（已勾選） | — |
| D-003 | 第一冊採六篇、32 章課程架構 | 現行基準 | `Project-Charter.md` §8；`plan.md` §2 第 3 項（已勾選）；`Book-01-Curriculum.md` | 基準檔已於 2026-12-07 由主責者提供，現位於 `02_Curriculum/Book-01-Curriculum.md`（`P-007`），六篇章數 6／6／8／6／4／2，合計 32 章，已核對（`V-001` 關閉） |
| D-004 | 以第一冊第 03 章〈五大句型與動詞類型〉（`B01-C03`）為優先樣章；為製作順序，非閱讀順序變更 | 現行基準（計畫層級） | `plan.md` §5、§12；章程 §8 標為「現行計畫提出的優先樣章」 | 章名已與 `Book-01-Curriculum.md` 第一篇第 03 章核對一致 |
| D-005 | 製作採成果與依賴關係驅動，不預設完稿日期、每週產量或第二冊章數 | 現行基準（計畫層級） | `plan.md` 前言、§12 | — |
| D-006 | 內容驗收與學習成效驗證分開記錄；未經試教不得宣稱成效 | 現行基準（計畫層級） | `plan.md` §5 驗收、§10；章程 §6 | — |

| D-007 | 第一冊定位為學生最後一次系統性學習英文文法的教材；最終目標為自主分析、理解、運用及修訂英文 | 已確立 | `Book-01-Curriculum.md`「已確立的教材設計原則」 | 與章程 §1 一致；「最後一次」的解釋見章程 §1 |
| D-008 | 課程採螺旋式學習，並分 Foundation／Core／Extension 三層 | 已確立 | `Book-01-Curriculum.md`「已確立的教材設計原則」 | 與章程原則 4、5 一致 |
| D-009 | 評量區分文法正確性、語意忠實度與指定學習目標達成程度，接受合理多元譯法；以翻譯寫作為核心，而非以文法選擇題為主體 | 已確立 | `Book-01-Curriculum.md`「已確立的教材設計原則」 | `plan.md` §9 另列表達適切性、修訂能力兩維度，權重待樣章校準（`P-005`） |
| D-010 | 第一冊書名「英文文法：從結構到意義」（*English Grammar: From Structure to Meaning*） | 暫定 | `Book-01-Curriculum.md` 第 94 行；章程 §3 | 正式書名仍屬 `P-003` |

章程本身仍為 v0.1 草案（`P-001`）。D-007～D-009 由主責者提供的課程檔明確標為「已確立」，因此不再視為僅屬章程提案；章程中其餘未標示「已確立」的內容（例如範圍界線、角色權限）在 `P-001` 確認前仍屬提案。

## B. 待決策事項

| ID | 事項 | 提出來源 | 選項／AI 建議 | 影響 | 阻擋 | 狀態 |
| --- | --- | --- | --- | --- | --- | --- |
| P-001 | 確認專案章程 v0.1（含範圍界線、核心原則、治理權限） | 章程確認狀態 | AI 建議：逐節確認，未確認節次標提案 | 全部後續文件的上位依據 | 治理基準 | 待決策 |
| P-002 | 主要讀者、程度範圍、先備能力、使用情境（自學／課堂／兩者） | 章程 §8；`plan.md` §2、§12 第 1 項 | **主責者 2026-12-08 決定**：第一冊主要讀者為國中以上；程度約 CEFR A2–B1；已有一定單字基礎，但文法觀念較弱；學習動機為升學或自學。**子題（同日決定）**：(1) 詞彙對照大考中心詞表；對照的級別範圍與使用方式於詞彙控管規格中訂定；(2) 不另設教師帶領的課堂版本，教材以自學使用為設計前提，解答供自學核對 | 課程難度、詞彙負荷、故事題材、評量 | 否 | **已確立（2026-12-08）** |
| P-003 | 第二冊正式目錄、章數、兩冊正式書名 | 章程 §3、§8 | 無 | 階段 1、5；跨冊對照 | 階段 1 | **已裁決（2026-12-11，DG-001）**：採功能盤點驅動——第二冊依溝通功能／表達意圖規劃、每單元標記回收之第一冊章節，先完成跨冊盤點與映射再定章數與正式書名，不預設章數 |
| P-004 | 故事題材、角色、時空背景、視角、情節與結局 | 章程 §5、§8；`plan.md` §4 | 主責者 2026-12-08 表示題材尚未決定，將於後續 brainstorming 繼續；選材須適合 P-002 的國中以上讀者 | 階段 2 全部、樣章場景 | 階段 2 | 待決策（題材、角色、世界觀待 brainstorming；跨冊結構已由 `P-008` 於 2026-12-11 確立） |
| P-005 | 章節篇幅、題量、精熟門檻、評分權重 | 章程 §8；`plan.md` §9 | `plan.md`：於樣章階段校準 | 模板、評量、量產 | 階段 3 定案 | **已裁決（2026-12-11，DG-001）**：樣章階段不預設固定權重與精熟門檻，先以四維度描述性紀錄收集作答、耗時、初稿與 Draft 2，試評後由主責者校準篇幅、題量、撤架條件與門檻 |
| P-006 | 試教對象、製作資源、時程、預算、出版規格 | 章程 §8 | 無 | 階段 3 試教、階段 6 | 部分 | **已裁決（2026-12-11，DG-001，試教設計部分）**：樣章先單組縱向追蹤（初稿 → Draft 2 → 延宕無底稿新題）、不推因果；正式跨章試教再依同意與人力決定是否升級等時數對照設計。製作資源、時程、預算、出版規格仍待決 |
| P-007 | 正式採用編號資料夾結構，並將 `README.md`、章程、`plan.md`、`AGENTS.md`、`CLAUDE.md` 中的舊路徑（`review/`、`design/`、`story/`、`book-01/`、`book-02/`、`output/`、`design/Learning-Design.md`、`design/Chapter-Template.md`、`story/Story-Bible.md` 等）更新為編號資料夾對應位置 | T-001 一致性審查、主責者 2026-12-08 核准 Baseline v1.0 | 已完成：README.md、plan.md、AGENTS.md、CLAUDE.md、Project-Charter.md 統一指向編號資料夾路徑（`00_Governance/`、`02_Curriculum/`、`03_Narrative/`、`04_Instructional-Design/`、`05_Book-01/`、`06_Book-02/`、`07_Quality-Assurance/`、`outputs/`） | 文件連結、agent 找檔、新檔位置 | 否 | **已完成（2026-12-08，主責者核准 Baseline v1.0）** |
| P-008 | 跨冊敘事結構：第一冊階段性收束、第二冊承接主線並完成結局 | 章程 §5（「既有設計提案」） | 沿用提案 | 階段 2 主線設計 | 階段 2 | **已確立（2026-12-11，DG-001）**：每章局部收束＋主線伏筆，第一冊階段性收束、第二冊承接並完結；必要劇情資訊全留學生版正文，不以答題正確解鎖劇情 |
| P-009 | 採用 `Agent-Roles.md` 的角色分工及 `所序文檔.md` 的 AI 平台指派 | T-001 | AI 建議：先採用角色定義，平台指派逐工單確認 | 工單派發、審查分工 | 否 | 待決策 |
| P-010 | 技能路由已交付；追加安裝及 Custom 是否開發 | T-001、skills/SKILL-ROUTING.md | 現有 74 套件可依路由使用，另開工單決定新增項目 | 教材工單 | 僅阻擋需新增技能的步驟 | 部分已執行，開發待決策 |
| P-011 | 是否初始化 Git；正式成品（`outputs/`）是否入版控；學生原始資料私有資料夾約定（建議 `08_Pilot-Teaching/_private/`） | T-001 | **已執行（2026-12-08）**：`git init` 完成，初始提交 `7758f0f`；`.gitignore` 已生效（排除機密、學生私有資料、AI 快取、生成產物）；`outputs/` 是否入版控與正式版本標記策略待主責者確認 | 版本追溯、資料保護 | 否 | **部分完成（Git 初始化已執行，成品策略待確認）** |
| P-012 | 英文拼寫變體（美式／英式）、中英語法術語表 | `AGENTS.md` §7 | 無 | 全部教材與解答 | 樣章前 | **已確立（2026-12-11，DG-001）**：美式拼寫為預設，關鍵英美差異附註說明；另建台灣繁體中文術語表並訂教學簡化邊界，樣章前完成 |
| P-013 | `Roadmap.md`（目前空白）與 `plan.md` 的分工：合併、刪除或另作高層時程 | T-001、主責者 2026-12-08 核准 Baseline v1.0 | 已確認：保留 `plan.md` 為唯一執行計畫，`Roadmap.md` 保留空白作為未來里程碑摘要位置，不合併、不刪除 | 文件重複 | 否 | **已確認（2026-12-08，依 Baseline v1.0）** |
| P-014 | `結構圖.md` 規劃但尚未建立的治理檔案（`Milestones.md`、`Requirements.md`、`tickets/`）是否建立及時機 | T-001、主責者 2026-12-08 核准 Baseline v1.0 | 已確認：工單量增加後再建 `tickets/`；`Milestones.md`、`Requirements.md` 依專案規模決定是否建立；`結構圖.md` 保留為歷史規劃參考，不再作為正式權威來源 | 治理完整度 | 否 | **已確認（2026-12-08，依 Baseline v1.0）** |
| P-015 | 研究證據強度分級（`Evidence_Strength`）是否採用 | RS-001；`Research-Protocol.md` 未定義分級 | AI 建議採四級：Strong／Moderate／Weak／Not-Applicable（定義見下表） | `Evidence-Matrix.csv`、`Research-Synthesis.md` 的強度判讀 | 否 | **已確立（2026-12-11，DG-001）**：正式採用四級證據強度分級，須與查證狀態及限制欄併讀；定義已補入 `01_Research/Research-Protocol.md` |
| P-016 | 解答檔在不設課堂版本後是否仍稱「教師版」，其中「教師指引」是否保留 | `P-002` 子題決定；Baseline §4.1 | AI 建議：改稱自學解答，教師指引併入自學提示；涉及凍結中的 Baseline，須主責者核准 | `AGENTS.md`、Baseline §4.1、章節模板 | 否（樣章模板定案前處理） | **已裁決（2026-12-11，DG-001）**：採乙案——保留「教師版／教師指引」名稱與 Baseline v1.0 不動，於章節模板註明解答對象為自學者 |

### Phase 3 研究整合提出的裁決資料（2026-12-09，QA-RS-001 審查通過版）

沿用 B 節 P-ID，並對齊 Phase 3 重建且通過 `QA-RS-001` 獨立審查之 `01_Research/evidence/Evidence-Matrix.csv`（`EV-001`–`EV-066`）與 `01_Research/synthesis/Research-Synthesis.md` §7。`P-002` 已由主責者於 2026-12-08 正式確立（保留原決策不覆寫），其餘各列原維持 **`Pending`**，已於 2026-12-11 由主責者逐項裁決（`DG-001`），結果記於各列 `Decision Status` 與 D 節變更紀錄；僅 `P-004` 題材本體仍待 brainstorming。

| Decision ID | Decision Question | Background | Available Options | Supporting Evidence | Advantages | Disadvantages | Risks | Recommended Option | Required Validation | Affected Documents | Decision Status |
|---|---|---|---|---|---|---|---|---|---|---|---|
| `P-002` | 第一冊主要讀者、程度範圍、詞表對照與使用情境為何？ | 不同讀者帶入之詞彙與自學支援需求不同；已於 2026-12-08 獲主責者正式裁決。 | 已定案：國中以上、CEFR A2–B1、有單字基礎但文法觀念弱、升學或自學；對照大考中心（CEEC）詞表；不設課堂版本，以自學為設計前提。 | `EV-007`、`EV-015`–`EV-019`、`EV-060`；RM-003 §3–5；Synthesis §0.1, §2.4 | 明確鎖定自學與詞表基準，消除後續規格分歧 | 須由教材本身完整承擔示範與回饋，對解答品質要求極高 | 若高階章節未做三層降階，A2 起點自學者易過載 | **已由主責者確立（維持不變）** | 於詞彙控管規格訂定 CEEC 級距，並於 `B01-C03` 試讀檢核負荷 | `02_Curriculum/Learner-Profile.md`、`02_Curriculum/Curriculum-Framework.md`、`04_Instructional-Design/Editorial-Style-Guide.md` | **Decided (2026-12-08，見 B 節 P-002，保留原決策不覆寫)** |
| `P-003` | 第二冊正式目錄、章數、雙冊正式書名與第一冊 Extension 切分界線為何？ | `D-001` 確立雙冊分工、`D-003` 確立第一冊 32 章、`D-010` 僅暫定第一冊書名；第二冊功能單元與跨冊邊界待定。 | 甲：依溝通功能／表達意圖規劃第二冊目錄（每單元標記回收之第一冊章節 ID），不預設章數直至功能盤點完成；乙：先固定第二冊章數再分配功能。 | `EV-011`、`EV-015`、`EV-016`、`EV-017`；RM-002 §4、RM-003 §4；Synthesis `REC-CUR-05` | 甲方案對齊 `D-005`（不預設章數）且有效避免兩冊重複（`R-003`） | 甲方案前期需完成跨冊功能與語域盤點 | 第一冊 Extension 與第二冊核心重疊導致內容重複 | 建議採甲方案（功能盤點驅動，先確立跨冊映射再定章數與正式書名） | 跨冊覆蓋與無重講編輯審查 | `02_Curriculum/Book-02-Curriculum.md`、`02_Curriculum/Curriculum-Framework.md`、`00_Governance/Project-Charter.md` | **Decided (2026-12-11，DG-001)：採甲方案（功能盤點驅動，先映射再定章數與書名）** |
| `P-004`、`P-008` | 故事題材、角色與世界觀為何？跨章線索與跨冊主線如何承接與收束？ | 連載敘事能穩定情境模型並促成詞彙再現，但須防誘惑細節與雙重負荷過載；題材與結局屬主責者決策。 | 題材待後續 brainstorming（須適合 `P-002` 國中以上讀者）；結構選項：(a) 每章局部收束＋保留主線伏筆，第一冊階段性收束、第二冊承接結局（沿用章程提案）；(b) 單一長線連續推進不設局部收束。 | `EV-008`、`EV-009`、`EV-022`–`EV-028`、`EV-060`、`EV-063`；RM-004 §3–4、RM-008 §4；Synthesis `REC-NAR-01`–`05` | (a) 便於間隔自學者重返劇情並兼顧升學節奏，降低迷失風險 | (a) 局部收束與脈絡提示略占篇幅；(b) 高度依賴前章記憶 | 若以答題正確作為解鎖下章劇情前提，將導致自學卡關與主線分歧 | 建議採 (a)（每章局部收束＋第一冊階段收束、第二冊完結），且必要劇情資訊 100% 留存於學生版正文 | 試讀者重述人物行動與前後因果核對，搭配精簡版 NES／SWAS | `03_Narrative/Story-Bible.md`、`03_Narrative/Plot-Outline.md`、`03_Narrative/Chapter-Story-Mapping.csv` | **Partially Decided (2026-12-11，DG-001)：結構採 (a) 每章局部收束＋第一冊階段收束、第二冊完結（P-008 已確立）；P-004 題材、角色、世界觀仍 Pending，待 brainstorming** |
| `P-005` | 單章篇幅、題量、鷹架撤架條件、評分權重與精熟門檻應如何訂定？ | 9 步驟自學流程與四維度評量已整併；R-007 全部擅設數值（`EV-056` 30/20/30/15/5、`EV-057` **Contradicted** 90% SOC、`EV-054` 75–80%、40 天常數、`EV-055` ATA 17 錯點）已於 RM-007 撤回（詳見 Synthesis §4 `REJ-04`–`REJ-07`）。 | (a) 於 `B01-C03` 樣章階段先採無固定權重之四維度描述性紀錄，收集自學作答、耗時、初稿與 Draft 2 後再由主責者校準篇幅、題量與門檻；(b) 樣章前由主責者先指定暫行數值。 | `EV-004`、`EV-036`、`EV-038`、`EV-041`–`EV-046`、`EV-048`–`EV-053`；RM-006 §3–4、RM-007 §3–4；Synthesis `REC-INS-01`–`05`、`REC-ASM-01`–`02` | (a) 避免無實證預設門檻與過度工程化，能依真實台灣自學數據校準 | (a) 樣章初試階段尚無單一總分可報 | 過早設定硬性門檻易誤判學習者或壓垮自學動機；反之長期無準則難做跨章一致審查 | 建議採 (a)（先留初稿、提示量、耗時、Draft 2 與延宕表現，於 `B01-C03` 試評後由主責者定案） | 雙評者比較合理替代譯法判定之一致性；記錄樣章完成時間與漏答分布 | `04_Instructional-Design/Instructional-Design-Framework.md`、`04_Instructional-Design/Assessment-Framework.md`、`templates/Chapter-Template.md` | **Decided (2026-12-11，DG-001)：採 (a) 樣章描述性紀錄、試評後校準** |
| `P-006` | 試教對象如何招募？採何種比較設計檢驗「中譯英遷移至無提示自主寫作」及相關假說（`H1`–`H8`）？ | 系統回顧（`EV-031`）顯示中譯英遷移至延宕無提示寫作缺乏直接因果證據；須在不洩漏個資前提下規劃務實試教。 | (a) 資源允許時採等時數「中譯英鷹架 vs. 非翻譯寫作」對照設計，測延宕無提示新題；(b) 資源有限時採單組縱向追蹤（初稿 → Draft 2 → 延宕無底稿新題），明記不推因果。 | `EV-020`、`EV-031`、`EV-033`、`EV-035`、`EV-037`；RM-005 §3、§5；Synthesis §5.2 `H1`–`H8` | (a) 較具因果區辨力；(b) 執行門檻低、適合早期樣章快速迭代 | (a) 需較大樣本、時數與倫理同意管理；(b) 無法分離成熟與練習效應 | 單組進步被誤讀為因果成效；未去識別化導致個資外洩（`R-014`） | 建議樣章 `B01-C03` 先以 (b) 快速檢核可用性與錯誤語料，跨章正式試教視同意與人力由主責者決定是否採 (a) | 核對知情同意、去識別化流程、時數對等性與評分者信度 | `08_Pilot-Teaching/Pilot-Protocol.md`、`08_Pilot-Teaching/Pilot-Evaluation.md`、`04_Instructional-Design/Assessment-Framework.md` | **Decided (2026-12-11，DG-001)：樣章先採 (b) 單組追蹤，正式試教再決定是否採 (a) 對照設計** |
| `P-012` | 全書英文拼寫變體（美式／英式）與中英語法術語表如何定案？ | 台灣升學與教學實務普遍採美式拼寫，但參考之描述語法與 EGP/EVP 含英式體例；須於樣章前統一。 | (a) 以美式英語拼寫為預設，遇關鍵英美用法差異僅於附註說明，並依 CGEL/LGSWE/OMEG 審校台灣繁體中文術語表；(b) 採英式拼寫或雙軌並列。 | `EV-006`、`EV-010`–`EV-012`、`EV-018`；RM-002 §4；Synthesis `REC-CUR-06` | (a) 高度貼合台灣國中以上與大考中心（CEEC）日常習慣，降低拼寫干擾 | 參考劍橋／牛津語料時須做拼寫轉換核對 | 跨章拼寫與術語漂移（`R-006`） | 建議採 (a)（美式拼寫＋統一台灣繁體術語表與教學簡化邊界） | `Editorial-Style-Guide.md` 術語與拼寫檢核清單抽查 | `04_Instructional-Design/Editorial-Style-Guide.md`、`02_Curriculum/Grammar-Inventory.yaml` | **Decided (2026-12-11，DG-001)：採 (a) 美式拼寫＋台灣繁體術語表** |
| `P-015` | 是否正式採用四級證據強度分級（`Strong` / `Moderate` / `Weak` / `Not-Applicable`）？ | `Research-Protocol.md` 要求評估證據強度但未定義統一等級；RS-001 已依四級建表。 | (a) 正式採用四級（`Strong`＝直接相關統合分析／系統回顧；`Moderate`＝原始實證／語料庫／間接統合分析；`Weak`＝理論專書、行動研究、出版商自評；`Not-Applicable`＝描述語法、官方框架、標竿教材、法例）；(b) 改採其他等級；(c) 僅保留查證狀態不設強度。 | `01_Research/evidence/Evidence-Matrix.csv`（66 列）；Synthesis §0.3 | 便於快速區分直接實證、間接證據與非實證設計模式 | 等級判讀含人工主觀成分，仍須併讀 `Verification_Status` | 將 `Strong` 誤讀為本教材學習成效已獲證實 | 建議採 (a)，並強制與 `Verification_Status` 及 `Limitations` 併讀 | 抽查 `Evidence-Matrix.csv` 66 列分級規則一致性 | `01_Research/Research-Protocol.md`、`01_Research/evidence/Evidence-Matrix.csv`、`01_Research/synthesis/Research-Synthesis.md` | **Decided (2026-12-11，DG-001)：採 (a) 正式採用四級分級並強制併讀** |
| `P-016` | 確立不設課堂版本（`P-002`）後，每章第二份檔案是否改稱「自學解答」並將「教師指引」併入「自學提示」？ | Baseline v1.0 §4.1 仍列「教師指引」且 `AGENTS.md` §2.2 仍稱「教師版」；與 `P-002` 自學前提產生名詞落差。 | (a) 修訂 Baseline §4.1 與 `AGENTS.md`，改稱「自學解答（`B01-CXX-Answers.md` 檔名不變）」並將教師指引併入自學提示；(b) 不改凍結文件名稱，僅於模板註明對象為自學者。 | `P-002`（已確立）；`EV-050`–`EV-052`；Synthesis `REC-ASM-03`、`REC-ASM-04` | (a) 徹底杜絕作者誤寫課堂教師專用活動；(b) 維持凍結基準不動 | (a) 須經主責者核准修訂 Baseline v1.0；(b) 名稱與實質用途長期不一致 | 進入量產後才修改將牽動第一冊 96 份章節檔 | 建議於 `templates/Chapter-Template.md` 定案前由主責者擇定 (a) | 模板與樣章解答審查 | `Project-Documentation-Baseline.md`、`AGENTS.md`、`templates/Chapter-Template.md` | **Decided (2026-12-11，DG-001)：採 (b) 不改凍結文件名稱，模板註明對象為自學者** |

## C. 待驗證資訊

| ID | 資訊 | 發現來源 | 驗證方式 | 影響 | 狀態 |
| --- | --- | --- | --- | --- | --- |
| V-001 | 第一冊 32 章課程基準檔 `Book-01-Curriculum.md` 不在專案中（2026-12-07 已搜尋本專案及 `D:/Workplace` 五層以內，未找到）；README、章程、`plan.md`、`AGENTS.md` 均引用它 | T-001 目錄盤點 | 請主責者提供檔案或來源 | 無法核對 32 章章名、章序與 `B01-C03` 章名；阻擋階段 1 的第一冊工作與樣章 | **已關閉（2026-12-07）**：主責者提供 `Book-01-Curriculum.md`（原置根目錄，2026-12-08 依 `P-007` 移至 `02_Curriculum/`）；六篇、32 章，各篇章數合計核對無誤 |
| V-002 | `plan.md` 所述「最初討論的第 2 章五大句型在修訂後已移至第 3 章」 | `plan.md` §5 | 以 `V-001` 取得的課程檔核對 | `B01-C03` 範圍與先備知識 | **部分驗證**：現行檔第 03 章確為〈五大句型與動詞類型〉，先備為第 01 章〈詞、片語、子句與句子〉、第 02 章〈詞類與句子成分〉；檔案未記載修訂前版本，「由第 2 章移來」的歷史無法查證，但不影響現行基準 |
| V-003 | `所序文檔.md` 列出的外部技能（GitHub 連結）是否存在、授權條款、內容品質與安全性；連結帶有追蹤參數 | `所序文檔.md` | 固定 commit 與套件子樹已核對；授權及相容性缺口詳見 T-001-Audit.md | 技能可用性、供應鏈風險（`R-009`） | 部分已驗證 |
| V-004 | 技能目錄中的技能在本機是否已安裝：T-001 完成從四個上游 Repository 安裝 74 個既有技能至專案 `skills/`（GarethManning/education-agent-skills、danjdewhurst/story-skills、twe-nextgen/skills、anthropics/skills），完整資料夾複製含 `SKILL.md`、`references`、`scripts`，未修改上游內容。安裝失敗 0 項。早期抽查 11 項僅找到 3 項係因抽查時機早於安裝完成。 | T-001、Progress.md §5.1、`skills/SKILL-REGISTRY.md` | 完整盤點全部技能並記錄安裝位置、授權、Commit SHA | 教材工單能否套用必用技能 | **已關閉（2026-12-08）**：74 套件完整安裝，詳細來源見 `skills/SKILL-REGISTRY.md` |
| V-005 | `結構圖.md` 第 139 行註明「原文於此處截斷」，`assessment/` 以下的規劃結構不完整 | `結構圖.md` | 請主責者提供完整結構圖 | `P-007`、`P-014` | 待驗證 |
| V-006 | Codex 是否為本專案可用的 agent 環境（`所序文檔.md` 指派其維護 `Progress.md`、`Decision-Log.md`） | `所序文檔.md`、T-001 探索測試 | Codex CLI 完成專案讀檔與無技能名需求盤點路由測試；Claude 同步通過；Gemini 受帳戶資格阻擋模型測試 | `P-009` 中 REC 角色 | **部分驗證（2026-12-08）**：Codex 可執行專案檔案讀取與技能路由探索；完整模型推理測試受限於帳戶配置，非工具本身問題 |
| V-007 | `doc-coauthoring` 技能（`anthropics/skills · c82f95bc`）缺少可確認的單項授權文件（套件無 LICENSE 檔案）；`Acceptance-Criteria.md` §技能來源與完整性 標註「doc-coauthoring 授權未確認」 | `skills/SKILL-REGISTRY.md` §editorial、`Acceptance-Criteria.md` | 查明授權來源與條款；確認前不得將該技能納入正式商業出版工作流（`AGENTS.md` §8.2、§9） | `P-010`、`R-009` | 待驗證（2026-12-08 登錄） |
| V-008 | 研究輸入紀錄與書目的未解問題：(1) RM-001、RM-003 記載的原報告修正未落實於 `reports/`；(2) RM-006 §3.1 對照表誤述 R-001 步驟，另寫入無來源的錯例比例；(3) RM-001/RM-004 所列 VanPatten (2004) DOI（`10.4324/9780203505534`）經 Handle API 查核回傳 404（已省略留空）；另 RM-001 所列 Lee & Huang (2008) 誤植 DOI 與作者縮寫已於 2026-12-09 重建核實解決（修正為 `Lee, S.-K., & Huang, H.-T.`，DOI `10.1017/S0272263108080479`）；(4) 德里高等法院案的年份與被告對應有衝突；(5) R-007、R-008 部分來源編號無法解析；(6) 所有 `Verified` 均未達全文核對 | RS-001～RS-003、`QA-RS-001`；`Research-Synthesis.md` §6；`Bibliography.bib` 檔內註記 | 引用相關主張寫入教材前回到原文核對；是否回頭修正 `reports/` 由主責者決定 | 研究引用的可追溯性 | 待驗證（2026-12-08 登錄；2026-12-09 更新 Lee & Huang 已解決） |

## D. 變更紀錄

| 日期 | 工單 | 變更 | 依據／確認 |
| --- | --- | --- | --- |
| 2026-12-07 | T-001 | 建立本文件；整理 D-001～D-006 自既有文件，登錄 P-001～P-014、V-001～V-006。未新增任何已確立決策 | 使用者 T-001 工單指示 |
| 2026-12-07 | T-001 後續 | 主責者提供 `Book-01-Curriculum.md`：關閉 `V-001`，`V-002` 部分驗證；D-003、D-004 補上核對結果；依該檔「已確立的教材設計原則」新增 D-007～D-009，書名列為暫定 D-010 | 主責者提供的課程檔 |
| 2026-12-08 | G-002 / G-006 | 關閉 `V-004`（74 套技能完整安裝）、更新 `V-006`（Codex CLI 專案讀檔與路由測試通過）、新增 `V-007`（doc-coauthoring 授權缺口） | T-001 實測結果、`Progress.md` §5.1、`Acceptance-Criteria.md`、`skills/SKILL-REGISTRY.md` |
| 2026-12-08 | G-003 / G-004 / G-008 | 更新 `P-007` 路徑一致性（README、章程、計畫、AGENTS、CLAUDE 統一指向編號資料夾）；`P-011` Git 初始化完成 | `git init`、`7758f0f`、`.gitignore` 生效 |
| 2026-12-08 | RM-001～RM-008 | Phase 2.1 研究修正階段完成：八份修正報告（RM-001～RM-008）交付 `01_Research/remediation/`；依 RV-001～RV-008 審查結果逐項修正，包含書目修正、因果降級、參數標記、固定門檻撤回、Evidence-to-Design Matrix 補建、評量邏輯修正、來源分級與定位修正 | `01_Research/remediation/RM-001-Remediation.md` 至 `RM-008-Remediation.md`、`Progress.md`、`RV-001`～`RV-008` |
| 2026-12-08 | Baseline v1.0 核准 | 主責者核准 Project Documentation Baseline v1.0：凍結 35 份核心文件清單、確認編號資料夾結構、確認 Phase 3 僅含 RS-001～RS-003 三項交付物、確認四類 Design Recommendations 併入 RS-003、確認 P-007/P-013/P-014 狀態 | `Project-Documentation-Baseline.md` v1.0、`Progress.md`、`Decision-Log.md`、`AGENTS.md`、`plan.md`、`README.md` |
| 2026-12-08 | 主責者決策 | `P-002` 主要部分確立：國中以上、CEFR A2–B1、有單字基礎但文法觀念弱、動機為升學或自學；詞表對照及課堂版本列為子題。`P-004` 註記題材待 brainstorming，狀態不變。上方 Phase 3 裁決表 P-002 列為研究選項的歷史紀錄，以 B 節本列為準 | 主責者對話指示（2026-12-08） |
| 2026-12-08 | 主責者決策 | `P-002` 子題確立：對照大考中心詞表；不設課堂版本（自學為設計前提）。`P-002` 全部確立；`plan.md` §2「確認主要讀者…」改為已勾選 | 主責者對話指示（2026-12-08） |
| 2026-12-08 | RS-001～RS-003 | 登錄 `P-015`（證據強度分級）、`P-016`（解答檔名稱）、`V-008`（研究紀錄未解問題）；`P-004`／`P-008`、`P-005`、`P-006` 裁決資料補上 Evidence ID。未新增任何已確立決策 | Phase 3 工單指示；`01_Research/synthesis/Research-Synthesis.md` |
| 2026-12-09 | RS-001～RS-003 / QA-RS-001 / DG-001 | Phase 3 三項交付物（`Evidence-Matrix.csv` 66 列、`Bibliography.bib` 66 筆、`Research-Synthesis.md` 22 項建議）從零重建完成並通過獨立審查 `QA-RS-001` 全部 11 項品質門檻；同步更新 Phase 3 12 欄裁決表對齊重建後 `EV-001`–`EV-066`（補入 `P-003`、`P-012`，嚴格保留 `P-002` 已確立狀態且 `Supporting Evidence` 零 `Contradicted` ID），並更新 `V-008` 註記 Lee & Huang (2008) DOI／作者已核實解決。未新增任何已確立決策 | `QA-RS-001` 獨立審查通過紀錄（`Research-Synthesis.md`）；`Evidence-Matrix.csv`；`Bibliography.bib` |
| 2026-12-11 | DG-001 | 主責者逐項裁決 Phase 3 待決事項：`P-015` 採四級證據強度分級並強制與查證狀態及限制欄併讀（定義補入 Research-Protocol）；`P-016` 採乙案保留「教師版／教師指引」名稱與 Baseline v1.0，模板註明自學者對象；`P-012` 美式拼寫預設＋台灣繁體術語表；`P-003` 第二冊功能盤點驅動、先映射再定章數與書名；`P-005` 樣章描述性紀錄、試評後校準，不預設權重與門檻；`P-006` 樣章單組追蹤、正式試教再決定對照設計；`P-008` 每章局部收束＋第一冊階段收束、第二冊完結，劇情資訊不以答題解鎖。`P-004` 題材、角色、世界觀仍待 brainstorming | 主責者對話裁決（2026-12-11） |

## T-001 執行註記（2026-12-07）

P-010 的任務對照已交付於 skills/SKILL-ROUTING.md；Custom 開發及新增安裝仍待獨立授權。P-014 的 Acceptance-Criteria.md 已依本工單建立。V-003 的檔案來源與版本比對見 T-001-Audit.md；doc-coauthoring 授權及個別技能功能驗證仍開放。

## G-002/G-006 更新註記（2026-12-08）

- `V-004` 已關閉：74 套技能完整安裝，詳細來源見 `skills/SKILL-REGISTRY.md`；早期抽查 11 項僅找到 3 項係因抽查時機早於安裝完成。
- `V-006` 部分驗證：Codex CLI 完成專案讀檔與技能路由探索測試；Claude 同步通過；Gemini 受帳戶資格阻擋模型測試（非工具本身問題）。
- `V-007` 新增：`doc-coauthoring`（anthropics/skills · c82f95bc）套件無 LICENSE 檔案，授權未確認；確認前不得納入正式商業出版工作流。

## RM-001～RM-008 修正完成註記（2026-12-08）

- **RM-001（R-001）**：Ellis (2005) 歸因修正為單一作者 Rod Ellis；English Grammar Profile 官方網址統一；補充 VanPatten Input Processing 與 Lee & Huang (2008) VIE 認知競爭反面觀點；十步驟教學流程標記 Design Hypothesis。
- **RM-002（R-002）**：全面駁回基於錯誤目錄的 32 章分析與排序建議；保留 CGEL、LGSWE、OMEG、Pienemann、Goldschneider & DeKeyser、EGP 等 6 筆核心語言學理論；排除 30 筆低可信度來源；五大句型邊界擴充（Verb Valency、SVA/SVOA）與語域辨識系統性引入標記為 Design Hypothesis。
- **RM-003（R-003）**：三種讀者定位選項（甲/乙/丙）完整保留待主責者決策（P-002）；N+0 詞彙負荷、MLT/子句密度遞進、三維度先備診斷門檻均標記 Design Hypothesis；CEEC 詞彙表對齊列入開放問題待決。
- **RM-004（R-004）**：重建 10 筆核心 APA 7 References（RM4-E1～E10，含新增 Harp & Mayer 1998 Seductive Details 反面證據）；剔除 75 筆低可信度來源；補充 Seductive Details、認知競爭、學習者偏好 3 項反面證據；杏仁核→長期記憶、LLPSI/TPRS 優越性宣稱降級為 Design Hypothesis/Rejected；確認敘事內化任務對齊中譯英核心輸出（D-002）。
- **RM-005（R-005）**：七階段翻譯任務保留標記 Design Hypothesis；四維度合理譯法判定原則逐項確認對齊 D-009；明確記錄翻譯遷移至無提示自主寫作的直接證據缺口；錯誤分類草案標記「待語料確認」。
- **RM-006（R-006）**：R-001 十步驟與 R-006 九步驟整合為單一 9 步驟核心流程（R-001 第 10 步驟併入修訂環節）；L1–L8 明確區分直接證據（L1、L2、L5、L6、L8）與間接證據（L3、L4、L7）；錯例比例、間隔排程、交錯時機、負荷上限標記 Design Hypothesis；RM-001 依賴已滿足。
- **RM-007（R-007）**：撤回所有固定權重（30/20/30/15/5）、90% SOC、75–80% 門檻、40 天常數、ATA 17 錯點——全部標記 Rejected/Contradicted/Partially Verified，改列 P-005 待決；修正 Brown (1973) L1→L2 跨語境誤用、ATA 職業標準外推、Cizek & Bunch 書籤法適用性過當；補建 Evidence-to-Design Matrix (E1–E7) 與 APA 7 References（12 筆，Brown 標記 Contradicted）；依 D-009 修正評量邏輯：逃避現象不判定為文法錯誤，Treatable/Untreatable 回饋差異化。
- **RM-008（R-008）**：Huffman 年份誤植修正（2021→2014，OpenAlex 核實）；Oxford Impact 出版商自評與獨立實證分開標記 Partially Verified；109 筆來源分級（核心教材 Partially Verified、實證 Verified、部落格/商業站 Unverified）；定位修正為 Design Patterns 而非學習成效因果證據；保留市場空白整合洞見、7 項 Design Patterns、著作權紅線（100% 原創）。

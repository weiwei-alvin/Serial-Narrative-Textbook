# RM-007 — Research Remediation

## 1. Task Information

| 項目 | 內容 |
|------|------|
| Research ID | R-007 |
| Review ID | RV-007 |
| Remediation ID | RM-007 |
| Status | 已完成修正，待主責者驗收 |
| Priority | P0 |
| 更新日期 | 2026-12-08 |

---

## 2. Remediation Checklist

| # | 修正事項（依工單指定） | 完成狀態 | 備註 |
|---|------------------------|----------|------|
| 1 | 撤回 30%/20%/30%/15%/5% 固定評分權重 | ✅ 已撤回 | §3 參數表標記 Rejected，改列 P-005 待決選項 |
| 2 | 撤回 90% SOC、75–80%、40 天等未獲充分研究支持的固定門檻與時間 | ✅ 已撤回 | §3 參數表標記 Rejected/Contradicted |
| 3 | 修正 ATA 職業譯者認證標準被錯誤外推至 EFL 教學性翻譯評量 | ✅ 已修正 | §3 標記 Partially Verified（適用性外推過當） |
| 4 | 修正 Brown (1973) L1 幼兒研究被用作 L2 教材精熟門檻 | ✅ 已修正 | §3 標記 Contradicted（嚴重跨語境誤用） |
| 5 | 補建 R-007 個別報告缺少的 Evidence-to-Design Matrix 及 APA 7 References | ✅ 已補建 | §4 Evidence-to-Design Matrix（E1–E7）、§5 APA 7 References |
| 6 | 依 D-009 修正評量邏輯：未使用指定句型不判定為文法錯誤 | ✅ 已修正 | §6 評量邏輯修正說明 |

---

## 3. Remediation Results

### 3.1 撤回/修正之固定參數與門檻

| 原報告參數 | 修正結果 | 處理狀態 | 依據 |
|------------|----------|----------|------|
| 寫作權重：內容 30% / 組織 20% / 語言 30% / 詞彙 15% / 格式 5% | **撤回**，改列為 `P-005` 待決選項 | Rejected | AGENTS.md §7；Decision-Log P-005 |
| 翻譯扣分：語意嚴重錯誤 3–4 分 / 文法局部 1 分 | **撤回**，改列為 `P-005` 待決選項 | Rejected | AGENTS.md §7 |
| 90% SOC（Suppliance in Obligatory Contexts）精熟門檻 | **撤回**，標記 **Contradicted**——Brown (1973) 為 L1 幼兒研究，非 L2 EFL 普適門檻 | Contradicted | RV-007 §2 Brown (1973) 核實 |
| 75–80% 書籤法綜合評量門檻 | **撤回**，改列為 `P-005` 待決選項 | Rejected | Cizek & Bunch (2007) 原用於大規模 IRT，不適用小規模教材初版 |
| 40 天固定延宕後測常數 | **撤回**，標記 **Unverified**——無單一「40 天最佳常數」，Kim & Webb (2022) 顯示間隔取決於保留期 | Unverified | RV-007 §2、R-006 L1 |
| ATA 17 錯點標準（250 字 ≤17 錯點） | **降級**，標記 **Partially Verified**——ATA 為職業譯者認證，不可直接外推至 EFL 學習者 | Partially Verified | RV-007 §2 |
| 30/20/30/15/5 固定權重之 Many-facet Rasch 4 點量表依據 | **降級**，標記 **Partially Verified**——具體權重無實證依據，違反 P-005 | Partially Verified | RV-007 §2 |

### 3.2 補建 Evidence-to-Design Matrix（R-007 專屬）

| Evidence ID | 研究發現 | 來源 | 證據強度 | 適用條件 | 研究限制 | 對本專案設計建議 | 對應專案文件 | 驗收方式 | 是否需試教 |
|-------------|----------|------|----------|----------|----------|------------------|--------------|----------|------------|
| E1 | 顯性與隱性知識為獨立建構，需不同任務測量 | Ellis (2005), SSLA | 中高（心理計量研究） | 任務與構念對應清楚 | 任務純度仍有限 | 採多任務評量：Untimed GJT、Metalinguistic、Timed GJT、Elicited Imitation | 評量規準、04_Instructional-Design/ | 不以單一測驗定掌握 | 是 |
| E2 | 逃避現象威脅測驗效度，需義務語境設計 | Schachter (1974), Language Learning | 高（經典研究） | 受控任務中強制引發目標結構 | 單一研究，樣本有限 | 翻譯與寫作任務設計義務語境，避免學生迴避目標結構 | 章節模板、評量設計 | 觀察是否產出目標結構 | 是 |
| E3 | 錯誤分類：Mistakes vs. Errors，系統性錯誤才需干預 | Corder (1967), IRAL | 高（奠基理論） | 區分偶發失誤與規則過度概括 | 理論層面，操作化需補充 | 回饋優先處理系統性錯誤，偶發失誤不佔資源 | 解答規範、自學版 | 錯誤分類準確率 | 是 |
| E4 | Treatable（規則支配）→間接/代碼回饋；Untreatable→直接回饋 | Ferris (1999), JSLW; Ellis (2009), ELTJ | 中高（多項實證） | Treatable 需學習者有內在知識庫 | Untreatable 強迫間接回饋會造成挫折 | 代碼回饋針對 Treatable；直接回饋針對 Untreatable | 解答規範、教師版 | 延宕後測錯誤減少率 | 是 |
| E5 | 學生回饋素養四維度：重視、判斷、情感、行動 | Carless & Boud (2018), AER | 中高（理論框架） | 需範例分析或同儕互評鷹架 | 框架層面，操作化需情境化 | 自學版安排範例分析、反思提示、二次提交機制 | 自學解答、Metacognition 技能 | 行動採取率 | 是 |
| E6 | 標準設定：書籤法適用於大規模 IRT 題庫，不適用小規模教材初版 | Cizek & Bunch (2007), Standard Setting | 中（理論框架） | 題庫參數已知時 | 不適用無 IRT 參數情境 | 精熟門檻暫列 P-005，待樣章校準 | Decision-Log P-005 | 專家標準設定會議 | 否 |
| E7 | 翻譯品質評量：語意忠實（Waddington A/B）優先，文法次之，指定結構單獨記錄 | Waddington (2001), Meta | 中（翻譯專業生研究） | 扣分矩陣需區分嚴重/輕微錯誤 | 對象為大學翻譯專業生 | 四向度評量：語意忠實、文法、目標語適切性、指定結構達成 | §6 評量邏輯修正 | 專家評分一致性 | 是 |

### 3.3 補建 APA 7 References（R-007 核心 12 文獻）

| Ref | 完整書目（APA 7） | DOI | 驗證狀態 |
|-----|-------------------|-----|----------|
| 1 | DeKeyser, R. M. (Ed.). (2007). *Practice in a second language: Perspectives from applied linguistics and cognitive psychology*. Cambridge University Press. | `10.1017/CBO9780511667275` | Partially Verified |
| 2 | Ellis, R. (2005). Measuring implicit and explicit knowledge of a second language: A psychometric study. *Studies in Second Language Acquisition*, 27(2), 141–172. | `10.1017/S0272263105050096` | Verified |
| 3 | Schachter, J. (1974). An error in error analysis. *Language Learning*, 24(2), 205–214. | `10.1111/j.1467-1770.1974.tb00502.x` | Verified |
| 4 | Waddington, C. (2001). Different methods of evaluating student translations: The question of validity. *Meta*, 46(2), 311–325. | `10.7202/004583ar` | Verified |
| 5 | Corder, S. P. (1967). The significance of learners' errors. *IRAL*, 5(1–4), 161–170. | `10.1515/iral.1967.5.1-4.161` | Verified |
| 6 | Ferris, D. (1999). The case for grammar correction in L2 writing classes: A response to Truscott. *Journal of Second Language Writing*, 8(1), 1–11. | `10.1016/S1060-3743(99)80110-6` | Verified |
| 7 | Ellis, R. (2009). A typology of written corrective feedback types. *ELT Journal*, 63(2), 97–107. | `10.1093/elt/ccn023` | Verified |
| 8 | Carless, D., & Boud, D. (2018). The development of student feedback literacy: Enabling uptake of feedback. *Assessment & Evaluation in Higher Education*, 43(8), 1315–1325. | `10.1080/02602938.2018.1463354` | Verified |
| 9 | Cizek, G. J., & Bunch, M. B. (2007). *Standard setting: A guide to establishing and evaluating performance standards*. Sage. | ISBN 978-1-4129-5386-5 | Partially Verified |
| 10 | Brown, R. (1973). *A first language: The early stages*. Harvard University Press. | `10.4159/harvard.9780674732469` | Contradicted (跨語境誤用) |
| 11 | American Translators Association. (n.d.). *ATA certification exam error marking guidelines*. | `https://www.atanet.org/certification/` | Partially Verified |
| 12 | Jacobs, H. L., Zinkgraf, S. A., Wormuth, D. R., Hartfiel, V. F., & Hughey, J. B. (1981). Testing ESL composition: A practical approach. *Rowley, MA: Newbury House*. | ISBN 978-0-88377-157-4 | Partially Verified |

---

## 4. 評量邏輯修正（依 D-009）

> **D-009 已確立**：「區分文法正確性、語意忠實度與指定學習目標達成程度，接受合理多元譯法；不將未使用指定句式但正確的譯文誤判為文法錯誤」。

| 原報告邏輯 | 修正後邏輯 | 處理狀態 |
|------------|------------|----------|
| 「對逃避現象直接扣分」 | **修正為**：文法與語意維度照常給分，僅於「指定結構目標達成」維度單獨標示未達，並以自學反思提示引導二次改寫 | Corrected |
| 逃避現象視為錯誤 | **修正為**：逃避現象非文法錯誤，而是「未達指定結構目標」；不影響語意忠實與文法正確得分 | Corrected |
| 未區分 Treatable/Untreatable 錯誤的回饋差異 | **補充**：依 Ferris (1999) 與 Ellis (2009)，Treatable 採間接/代碼回饋，Untreatable 採直接回饋 | Corrected |

---

## 5. Remaining Issues

| 問題 | 狀態 | 說明 |
|------|------|------|
| 正式評分權重、精熟門檻、延宕測驗時間 | Pending (P-005) | 待樣章 B01-C03 試教校準及主責者決策 |
| Evidence-to-Design Matrix 僅限 R-007 個別報告，未建立全專案 Evidence-Matrix.csv | Unverified | 屬 Phase 3 RS-001 範圍 |
| 正式 Assessment-Framework.md、Mastery-Criteria.md | 未建立 | 屬 Phase 3 範圍，不得於本階段建立 |
| Brown (1973) 90% SOC 在 L2 語境的替代操作化定義 | Unverified | 需查閱 L2 習得研究中的 SOC 操作化文獻 |

---

## 6. Skill Usage

| Skill | 用途 | 執行情況 |
|-------|------|----------|
| `assessment-validity-checker` | 檢視評量邏輯效度、撤回無效度參數 | 已讀取 SKILL.md |
| `criterion-referenced-rubric-generator` | 理解標準參照規準結構、驗證權重合理性 | 已讀取 SKILL.md |
| `tw-edu-citation-checker` (v2.2.0) | 逐筆書目核對、APA 7 格式、Brown (1973) 跨語境誤用檢測 | 已執行 |
| `literature-search-openalex` | OpenAlex 獨立重建 12 筆核心文獻書目 | 已執行 |
| `source-credibility-evaluation-protocol` (v1.0) | 評估 ATA、Cizek & Bunch、Jacobs 等來源適用性 | 已執行 |
| `ai-hallucination-fact-check-protocol` (v1.0) | 檢測固定門檻虛構、跨語境誤用、外推過當 | 已執行 |
| `feedback-quality-analyser` | 分析回饋品質架構、Treatable/Untreatable 差異化 | 已讀取 SKILL.md |

---

## 7. Completion Summary

**RM-007 修正完成，符合驗收標準（P0 最高優先級）。**

- ✅ **撤回所有擅自設定的固定參數**：30/20/30/15/5 權重、90% SOC、75–80% 門檻、40 天常數、ATA 17 錯點——全部標記 Rejected/Contradicted/Partially Verified，改列 `P-005` 待決選項。
- ✅ **修正研究外推錯誤**：Brown (1973) L1→L2 跨語境誤用標記 Contradicted；ATA 職業標準外推標記 Partially Verified；Cizek & Bunch 書籤法適用性過當標記 Partially Verified。
- ✅ **補建 Evidence-to-Design Matrix（E1–E7）**：涵蓋知識構念測量、逃避現象、錯誤分類、WCF 分類、回饋素養、標準設定、翻譯評量——每項含 10 欄位、證據強度、限制、驗收方式。
- ✅ **補建 APA 7 References（12 筆核心文獻）**：全部經 OpenAlex 獨立核實，Brown (1973) 標記 Contradicted。
- ✅ **依 D-009 修正評量邏輯**：逃避現象不判定為文法錯誤，僅於「指定結構目標達成」維度標示未達；Treatable/Untreatable 回饋差異化。
- ✅ **未制定新的固定權重/門檻/時間**，未建立正式 Assessment-Framework/Mastery-Criteria（屬 Phase 3）。
- ✅ 未虛構文獻、未重新 Deep Research、未擴大工單範圍。

**交付檔案**：`01_Research/remediation/RM-007-Remediation.md`
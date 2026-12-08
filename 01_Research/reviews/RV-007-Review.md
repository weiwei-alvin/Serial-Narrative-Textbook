---
title: "RV-007｜R-007 語言評量、回饋與自主學習 獨立審查"
task_id: "RV-007"
target_report: "01_Research/reports/R-007-Assessment-Feedback-and-Autonomy.md"
status: "已完成審查（發現重大治理越權與 Protocol 缺陷），待主責者驗收"
updated: 2026-12-08
skills_used:
  - "tw-edu-citation-checker (v2.2.0)"
  - "literature-search-openalex"
  - "source-credibility-evaluation-protocol (v1.0)"
  - "ai-hallucination-fact-check-protocol (v1.0)"
  - "ai-output-critical-audit-designer (v1.0)"
---

# RV-007｜R-007 獨立審查報告

- **審查對象**：`01_Research/reports/R-007-Assessment-Feedback-and-Autonomy.md`
- **總體審查判定**：**條件式採納底層評量與回饋理論；駁回所有擅自設定之固定權重、扣分矩陣與精熟門檻數值（治理越權）**。

---

## 1. Research Protocol 與專案治理合規性檢查

| 檢核項目 | 結果 | 說明 |
| --- | --- | --- |
| 13 節統一報告結構 | **不符合** | 採「壹～柒」散文結構，缺 Executive Summary、Research Questions、Search Methodology、Competing Perspectives、Research Limitations、Open Questions |
| Evidence-to-Design Matrix | **缺失** | 無 Evidence-to-Design Matrix、無 Evidence ID、無證據強度與限制分析 |
| APA 7 書目與來源連結 | **嚴重不符合** | 無 APA 7 References；72 筆 Sources 全為 `vertexaisearch` 轉址，混入非學術／不相干網域（`mikeydoes.com`、`scribd.com`、`blogspot.com`、`studocu.vn`、`mobt3ath.com`、`laerdal.com`、`medkharbach.com`、`dokumen.pub`） |
| 遵守專案治理與決策邊界（`AGENTS.md` §7, §8.2; `P-005`; `D-009`） | **嚴重違反（Contradicted）** | **擅自設定具體寫作權重（30%/20%/30%/15%/5%）、扣分數值（3–4 分 vs. 1 分）、90% SOC 精熟門檻、75–80% 綜合評量門檻與 40 天延宕後測常數**——直接牴觸 `AGENTS.md` §7（「未確認評分權重或精熟門檻時，不自訂正式數值」）與 `Decision-Log.md` `P-005`（待樣章校準與主責者決定） |

---

## 2. 核心文獻真實性與結論一致性查核

> **查證限制聲明**：透過 OpenAlex API 獨立重建並核實正文點名之核心學術文獻；受限於付費牆，結論核對依據公開摘要與學界既有文獻，未逐篇閱讀全文。

| 正文提及文獻 | 獨立重建書目（OpenAlex 核實） | 結論一致性與問題審查 | 證據狀態 |
| --- | --- | --- | --- |
| DeKeyser / Anderson Skill Acquisition Theory (SAT) | DeKeyser (Ed.) (2007), `10.1017/CBO9780511667275`（OpenAlex 已核實） | 陳述→程序→自動化與練習特異性核心概念正確；但原報告稱「線性歷程」過於簡化 | **Partially Verified** |
| Ellis (2005) 顯性與隱性知識測量 | Ellis, R. (2005), *SSLA*, 27(2), 141–172, `10.1017/S0272263105050096`（OpenAlex 已核實） | 因素分析區分顯性／隱性測量任務（Untimed GJT/Metalinguistic vs. Timed GJT/Elicited Imitation）正確 | **Verified** |
| Schachter (1974) 逃避現象 | Schachter, J. (1974), *Language Learning*, 24(2), 205–214, `10.1111/j.1467-1770.1974.tb00502.x`（OpenAlex 已核實） | 逃避現象威脅測驗效度之論點真實；支援在受控任務中設計義務語境 | **Verified** |
| Waddington (2001) 翻譯品質評量模型（Method D） | Waddington, C. (2001), *Meta*, 46(2), 311–325, `10.7202/004583ar`（OpenAlex 已核實，卷期頁 2001/索引 2002） | 結合錯誤分析與整體品質的複合式翻譯評量模型真實，原對象為大學翻譯專業生 | **Verified** |
| ATA Standardized Error Marking Framework | 美國翻譯協會（ATA）官方認證評分框架存在（`atanet.org`） | **適用對象過度外推**：ATA 為職業譯者認證考試標準（250 字 ≤17 錯點），**不可直接照搬為 EFL 文法教材之學習者及格線** | **Partially Verified**（來源真實，適用性外推過當） |
| Jacobs et al. (1981) ESL Composition Profile ＋ Many-facet Rasch 4 點量表調適 | Jacobs et al. (1981) 經典量表存在；CEFR 2020 已核實；但原報告未附 Many-facet Rasch 4 點量表研究之具體作者與年份 | 精簡評分級距（4–5 級）提升評分者信度在心理計量學上具合理性，但具體 30/20/30/15/5 權重無實證依據且違反 `P-005` | **Partially Verified** |
| Corder (1967) 錯誤分析（Mistakes vs. Errors） | Corder, S. P. (1967), *IRAL*, 5(1–4), 161–170, `10.1515/iral.1967.5.1-4.161`（OpenAlex 已核實） | 區分偶發失誤（mistakes）與系統性錯誤（errors）及中介語觀點完全正確 | **Verified** |
| Ferris (1999) 可處理 vs. 不可處理錯誤 | Ferris, D. (1999), *Journal of Second Language Writing*, 8(1), 1–11, `10.1016/S1060-3743(99)80110-6`（OpenAlex 已核實） | Treatable（規則支配→間接／代碼回饋）vs. Untreatable（詞彙／搭配→直接回饋）分類真實，但忽略與 R-005 Scherer et al. (2024) 關於「單獨表層回饋可能損害 FL 深層寫作」的平衡 | **Verified** |
| Ellis (2009) WCF 分類 | Ellis, R. (2009), *ELT Journal*, 63(2), 97–107, `10.1093/elt/ccn023`（OpenAlex 已核實） | 直接回饋、間接回饋、後設語言解釋等 WCF 類型學正確 | **Verified** |
| Carless & Boud (2018) 學生回饋素養 | Carless, D., & Boud, D. (2018), *Assessment & Evaluation in Higher Education*, 43(8), 1315–1325, `10.1080/02602938.2018.1463354`（OpenAlex 已核實） | 四維度（重視回饋、做出判斷、管理情感、採取行動）與範例分析（exemplars）準確 | **Verified** |
| Cizek & Bunch (2007) 標準設定與書籤法 | Cizek, G. J., & Bunch, M. B. (2007), *Standard Setting*, Sage（OpenAlex 已核實） | 書籤法（Bookmark Method）真實，但**原用於大規模 IRT 測驗標準設定**，不適用於尚未建立題庫參數的小規模教材初版 | **Partially Verified**（來源真實，應用場景過度工程化） |
| Brown (1973) 90% SOC 門檻 | Brown, R. (1973), *A First Language: The Early Stages*, Harvard Univ. Press, `10.4159/harvard.9780674732469`（OpenAlex 已核實） | **嚴重跨語境誤用**：Brown (1973) 為**英語母語幼兒（L1）自然語素習得研究**之 90% 操作性準則，並非 L2 EFL 單元文法測驗的普適精熟門檻 | **Contradicted**（作為 L2 單元文法固定 90% 門檻之推論不成立） |
| 「ACT-R 模型支持約 40 天為最佳延宕後測點」 | 原報告未提供具體論文書目，僅指向轉址 `[70]` | 與 R-006（Kim & Webb 2022）實證不符——延宕間隔取決於目標保留期與課程週期，無單一「40 天最佳常數」 | **Unverified** |

---

## 3. 與 `D-009` 的關鍵相容性審查

- `D-009` 已確立：「區分文法正確性、語意忠實度與指定學習目標達成程度，接受合理多元譯法；不將未使用指定句式但正確的譯文誤判為文法錯誤」。
- R-007 提出的四向度翻譯評量架構（語意忠實、文法句構、目標語適切性、指定文法目標達成）**在維度切分上與 `D-009` 及 R-005 高度相容**；但其「對逃避現象直接扣分」的措辭必須修正為：**文法與語意維度照常給分，僅於『指定結構目標達成』維度單獨標示未達，並以自學反思提示引導二次改寫**。

---

## 4. 保留價值與須降級項目

- **可保留之高品質理論依據**：Ellis (2005) 多任務構念測量、Schachter (1974) 逃避現象防範、Corder (1967) 錯誤分析、Ferris (1999) 與 Ellis (2009) WCF 分類、Carless & Boud (2018) 學生回饋素養四維度、以及教師版／自學版雙軌解答設計理念。
- **全面降級或駁回項目**：30/20/30/15/5 固定權重、90% SOC 固定門檻、75–80% 書籤法門檻、ATA 17 錯點標準、40 天固定延宕常數——全數不得採納為定案，改列為 `P-005` 樣章校準待決選項。

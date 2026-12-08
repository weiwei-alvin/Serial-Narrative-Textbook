---
title: "RV-002｜R-002 英文文法知識體系與課程排序研究報告 獨立審查"
task_id: "RV-002"
target_report: "01_Research/reports/R-002-Grammar-Knowledge-Architecture.md"
status: "已完成審查（發現重大缺陷），待主責者驗收"
updated: 2026-12-08
skills_used:
  - "tw-edu-citation-checker (v2.2.0)"
  - "literature-search-openalex"
  - "source-credibility-evaluation-protocol (v1.0)"
  - "ai-hallucination-fact-check-protocol (v1.0)"
  - "ai-output-critical-audit-designer (v1.0)"
---

# RV-002｜R-002 獨立審查報告

- **審查對象**：`01_Research/reports/R-002-Grammar-Knowledge-Architecture.md`（另註：與 `01_Research/reviews/R-002-Grammar-Knowledge-Architecture.cloud-draft.md` 內容幾乎完全相同，均為未經編輯查核之 Gemini Deep Research 原始草稿。）
- **總體審查判定**：**重大缺陷／僅限條件式採納底層語言學理論，全面駁回其「三十二章課綱審查與排序倒置結論」**。

---

## 1. Research Protocol 合規性檢查

| 檢核項目 | 結果 | 說明 |
| --- | --- | --- |
| 13 節統一報告結構 | **不符合** | 使用「第一段～第十三段」散文式標題，缺少 Executive Summary、Research Questions、Competing Perspectives、Research Limitations、Open Questions 等標準章節 |
| Evidence-to-Design Matrix | **不符合** | 第七段表格為對錯誤推估課綱的審查表，缺 Evidence ID、證據強度、適用條件、驗收方式與是否試教 |
| APA 7 書目與來源連結 | **嚴重不符合** | 無 APA 7 References；36 筆 Sources 全為不透明的 `vertexaisearch.cloud.google.com` 轉址連結，混入低可信度／商業／盜版網站（`scribd.com`、`z-library.sk`、`iwangpan.cc`、`freemdict.com`、`lawve.ai`、`skills-hub.ai`、`pptnote.com`、`typingmind.com`、`ones.com`） |
| 讀取並尊重專案基準文件 | **嚴重違反** | **未讀取實際已存在的 `02_Curriculum/Book-01-Curriculum.md`**，憑外部教材臆測重建了一套完全錯誤的 32 章課綱並據此提出「大刀闊斧改排」建議 |

---

## 2. 重大事實矛盾：對第一冊 32 章基準的錯誤重建（Contradicted）

R-002 第七段與第十段指控專案第 4–6 章與第 32 章有「嚴重排序倒置風險」，但與現行基準 `02_Curriculum/Book-01-Curriculum.md` 逐一核對後，**全數與事實不符**：

| 章次 | R-002 臆測主題 | 專案實際基準（`02_Curriculum/Book-01-Curriculum.md`） | 審查判定 |
| --- | --- | --- | --- |
| 第 01 章 | 概論與動詞時態（一） | 詞、片語、子句與句子 | **Contradicted** |
| 第 02 章 | 簡單句與句子基本結構 | 詞類與句子成分 | **Partially Verified**（方向相近，章名不符） |
| 第 03 章 | 五大句型與動詞類型 | 五大句型與動詞類型 | **Verified**（唯一正確核對之章名） |
| 第 04 章 | 名詞性從句（指控 Stage 5 過早） | **基礎名詞片語與主詞動詞一致** | **Contradicted**（名詞子句實際在第 22 章！） |
| 第 05 章 | 狀語從句與連詞（指控編排過早） | **肯定句、否定句與疑問句** | **Contradicted**（副詞子句實際在第 25 章！） |
| 第 06 章 | 特殊句型：倒裝、分裂句、強調句（指控 Stage 6 過早） | **存在句與非人稱主詞** | **Contradicted**（強調句、倒裝與省略實際在第 29 章！） |
| 第 32 章 | 委婉語句／主詞與動詞進階關係 | **中譯英、段落寫作與文章修訂** | **Contradicted** |

**審查結論**：專案現行 `Book-01-Curriculum.md` 的六篇遞進（句法骨架 Ch.1–6 → 動詞與時態語氣 Ch.7–12 → 片語與非限定動詞 Ch.13–20 → 複合子句 Ch.21–26 → 進階句法與資訊組織 Ch.27–30 → 讀寫整合 Ch.31–32）**本質上已經遵循從詞／片語／典型詞序走向從屬子句與資訊包裝的認知梯度**。R-002 關於「推遲第 4–6 章」與「打散第 32 章」的提案（第十二段提案 2、3）因立論前提錯誤，**應予駁回**。

---

## 3. 文獻真實性與書目核對

儘管 R-002 的 36 條轉址來源品質極差，其正文引用的核心語言學與 SLA 學術著作經本審查透過 OpenAlex / Crossref 獨立重建查核如下：

| 正文引用著作 | 獨立書目重建與查核結果 | 結論一致性與查證限制 | 證據狀態 |
| --- | --- | --- | --- |
| Quirk, Greenbaum, Leech, & Svartvik (1985), *A Comprehensive Grammar of the English Language* (CGEL), Longman | 權威英文描述語法專書存在（ISBN 978-0-582-51734-9）；原報告無書目頁與頁碼，僅轉址 | CGEL 採階層句法、區分 Tense（現在／過去）與 Aspect（進行／完成）、提出含強制狀語的七大句型（SVA, SVOA）與補語／附加語之分，與語法學界共識一致（未逐頁查閱原書） | **Partially Verified**（著作與理論真實，原報告無一手書目追溯） |
| Biber, Johansson, Leech, Conrad, & Finegan (1999), *Longman Grammar of Spoken and Written English* (LGSWE), Longman | 權威語料庫語法專書存在（ISBN 978-0-582-23725-4）；原報告無正式書目 | LGSWE 依對話、小說、新聞、學術散文四大語域分析語法分布與多詞動詞高頻性，理論表述一致 | **Partially Verified**（同上） |
| Aarts (2011), *Oxford Modern English Grammar* (OMEG), OUP | 專書存在（Oxford University Press, 2011）；原報告未列作者與年份 | Tense/Aspect 二分與當代描述語法視角與該書一致 | **Partially Verified** |
| Pienemann (1998), *Language Processing and Second Language Development: Processability Theory*, John Benjamins (`10.1075/sibil.15`) | OpenAlex 已核實（DOI `10.1075/sibil.15`） | 處理階層（詞彙 → 範疇 → 片語 → 句子 → 從屬子句）核心架構正確；但原報告將 Stage X/2 與 Stage 6 混用且錯套至錯誤章節 | **Partially Verified** |
| Goldschneider & DeKeyser (2001), *Language Learning*, 51(1), 1–50 (`10.1111/1467-9922.00147`) | OpenAlex 已核實：作者、年份（2001）、期刊與 DOI 完全一致 | 統合分析 5 項決定因素（感知顯著性、語意複雜度、形態音韻規律性、句法類別、頻率）解釋大量語素習得順序變異，核心結論一致（原報告稱「高達 60%」與文獻報導約 71% 或依模型異質性略有出入，未讀全文重算） | **Partially Verified** |
| English Grammar Profile (EGP) | 劍橋大學學習者語料庫實證計畫（見 R-003 O'Keeffe & Mark, 2017, `10.1075/ijcl.14086.oke`） | 逾 1,200 條語法能力陳述跨 A1–C2 分布屬實 | **Verified**（經 R-003 交叉核實） |
| 來源 1–5、12–14、18–19、28、30–36（商業站、部落格、盜版站、不相關 AI 平台） | 經網域審核屬低可信度、無學術同儕審查或不相關來源（如 `lawve.ai` 海關稽核比喻、`z-library.sk`、`scribd.com`、`iwangpan.cc`） | **不應採納**，不得進入正式 `Bibliography.bib` | **Unverified**（低可信度排除） |

---

## 4. 方法強度、台灣 EFL 適用性、證據分離與保留價值

- **可保留之有效洞見（經獨立核實後納入 Evidence Matrix）**：
  1. **第三章五大句型之價值與邊界**：保留五大句型作為華語母語者的初始句法骨架與動詞配價（Valency）入口（對應現行 `B01-C03`），但應明確標註其邊界——例如強制性空間狀語（*put the book on the table* → SVA / SVOA）、多詞／片語動詞與語篇資訊包裝（後續於 Ch.17、Ch.29–30 及第二冊承接）。
  2. **形態與句法整合及螺旋複現**：冠詞（Ch.13）、主謂一致（Ch.04）、時態與相（Ch.07–09）不宜假定單章終結，須跨章螺旋複現（與 Goldschneider & DeKeyser 2001、EGP 一致）。
  3. **Tense 與 Aspect 概念分離、補語與附加語區分、語域意識**：可作為全書術語表（`P-012`）與第二冊語域比較（`D-001`）的理論依據。
- **過度宣稱與需剔除之設計推論**：
  - 剔除「海關貿易稽核 Evidence Ledger」等無關類比與「史無前例」「不可撼動」「顛峰體系」等 AI 誇飾修辭（違反 `ai-output-critical-audit-designer` 準確性與深度標準）。
  - 駁回針對第 4–6 章與第 32 章的課綱重排建議（基於錯誤目錄）。
- **對台灣 EFL 的適用性**：CGEL/LGSWE 為目標語描述基準（直接適用作語法正確性核對）；Pienemann 與 Goldschneider & DeKeyser 為通用 L2 認知限制，對台灣華語母語者具高度參考價值，但仍須考量 L1 主題顯著與無屈折變化的交互影響。

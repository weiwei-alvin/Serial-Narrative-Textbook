---
title: "RV-008｜R-008 國際語言教材標竿研究 獨立審查"
task_id: "RV-008"
target_report: "01_Research/reports/R-008-Textbook-Benchmarking.md"
status: "已完成審查（發現 Protocol 缺陷、來源品質嚴重不均與書目誤植），待主責者驗收"
updated: 2026-12-08
skills_used:
  - "tw-edu-citation-checker (v2.2.0)"
  - "literature-search-openalex"
  - "source-credibility-evaluation-protocol (v1.0)"
  - "ai-hallucination-fact-check-protocol (v1.0)"
  - "ai-output-critical-audit-designer (v1.0)"
---

# RV-008｜R-008 獨立審查報告

- **審查對象**：`01_Research/reports/R-008-Textbook-Benchmarking.md`
- **總體審查判定**：**條件式採納（保留宏觀教材設計模式與著作權警訊；降級未核實之成效宣稱、剔除低品質來源與誤植引用）**。

---

## 1. Research Protocol 合規性檢查

| 檢核項目 | 結果 | 說明 |
| --- | --- | --- |
| 13 節統一報告結構 | **不符合** | 缺 Executive Summary、Research Questions、Search Methodology、Competing Perspectives、Research Limitations、Open Questions |
| Evidence-to-Design Matrix | **缺失** | 有兩張教材比較矩陣，但無 Evidence-to-Design Matrix、無 Evidence ID、無證據強度與驗收標準 |
| APA 7 書目與來源連結 | **嚴重不符合** | 無 APA 7 References；109 筆 Sources 全為 `vertexaisearch` 轉址，混入大量明顯非學術或不相關網站（`grammy.com`、`ebay.com`、`desertcart.lk`、`youtube.com`、`scribd.com`、`blogspot.com`、`wordpress.com`、`fliphtml5.com`、`flalingo.com`、`prepedu.com`、`worldofbooks.com`、`dokumen.pub`） |
| 區分出版商行銷數據與獨立實證 | **不符合** | 將牛津出版社自製的 Oxford Impact 調查（如「90% 教師認為有效」）稱為「強而有力的公開成效證據」，未標明利益衝突與自評性質 |

---

## 2. 核心文獻、教材資訊與法律案例核對

> **查證限制聲明**：透過 OpenAlex API 查核正文點名之實證論文；教材實體結構依公開出版商目錄資訊比對，未翻閱所有十餘套商業教材實體全書；法律案例未進行跨國判例庫全文檢索。

| 正文提及來源／主張 | 獨立查核結果 | 結論一致性與問題審查 | 證據狀態 |
| --- | --- | --- | --- |
| 標竿教材存在性與核心結構（Murphy *EGiU*、Azar *UUEG*、Eastwood 等 *OPG*、Swan *PEU*、Folse *Great Writing*、Oshima/Hogue *Longman Academic Writing*、廖柏森《中英筆譯》、*Headway*、*Interchange*、*English File*、*Outcomes*、*Speakout*、四大分級讀本、Ørberg *LLPSI*） | 上述國際與台灣本土教材均為真實出版品，其核心定位（如 Murphy 雙頁自學、Swan 問題索引、Azar 技能整合、廖柏森中英對比決策分析、ERF 95–98% 覆蓋率原則、LLPSI 連續敘事）與公開出版資訊基本一致 | 作為**教材設計模式參考（Design Patterns）**具高實務價值；但不等於科學成效實證 | **Partially Verified**（教材結構真實，部分細節源自次級部落格未逐頁驗證） |
| Suk (2017) 泛讀實證研究 | OpenAlex 已核實：Suk, N. (2017), *Reading Research Quarterly*, 52(1), 73–89, `10.1002/rrq.152`（線上 2016，紙本 2017） | 韓國大學生泛讀對閱讀理解、速率與詞彙習得具正向效應，結論一致 | **Verified** |
| 「Huffman (2021)」泛讀研究 | **書目年份誤植**：OpenAlex 查無 Huffman (2021) 泛讀論文；著名研究為 **Huffman (2014)**, *Reading in a Foreign Language*, `10.64152/10125/66879`（日本大學生一學期泛讀速率研究） | 年份明顯錯誤，且原報告無正式書目頁 | **Contradicted**（年份誤植，應以 Huffman 2014 或改標為待核對） |
| Oxford Impact（*Headway* 90% 教師認同、*English File* 數位平台回饋） | 牛津大學出版社官方行銷／影響力評估報告存在（`oup.com`） | **利益衝突與方法限制**：屬出版商委託／自評之教師問卷意見，**非獨立隨機對照實證**，不得與同儕審查實驗並列為同等證據強度 | **Partially Verified**（報告存在，但證據強度被過度拔高） |
| 土耳其 B1 大學生 *English Grammar in Use* 被動語態準實驗、英國大學 *LLPSI* + Vygotsky 實證研究 | 原報告未給出作者、年份、期刊名與 DOI，僅列 `researchgate.net` / `cam.ac.uk` / `open.ac.uk` 轉址 | 無法獨立驗證研究設計、樣本數與統計顯著性 | **Unverified** |
| 對 *Outcomes*（Lexical Approach）的「嚴厲學術批評」 | 來源 `[69][71][72][73]` 全為 `wordpress.com` 個人部落格！ | 將個人部落格的論戰意見包裝成「學術界嚴厲批評」，違反來源可信度原則 | **Unverified**（低可信度部落格，不具學界共識地位） |
| 印度德里高等法院 *Advanced Grammar in Use* 侵權案與著作權界線 | 該案（*Cambridge University Press v. Kasturi Lal* 等系列印度教材版權訴訟）具真實背景，且「不得逐字複製商業教材例句、練習題與解答」為普世著作權紅線（對齊 `Risk-Register.md` `R-018`） | 作為**法遵與原創性紅線提醒**高度有效；具體法律意見仍須遵守「不提供正式法律建議」原則 | **Partially Verified** |

---

## 3. 方法強度、台灣 EFL 適用性與設計借鑑分離

- **證據定位重校**：R-008 的真正價值不在於「實證成效證明」，而在於**產品結構與競品差異化定位**：
  1. **市場空白（本專案核心差異化）**：現有國際教材把「系統文法（Murphy/Azar）」、「寫作鷹架（Great Writing/Longman）」、「中英對比翻譯決策（廖柏森）」與「長篇連載沉浸敘事（LLPSI/分級讀本）」完全拆成四條平行產品線；本專案的核心價值即在於將前三者的結構化鷹架與第四者的連載敘事引擎整合（對應 `D-001`、`D-002`）。
  2. **值得借鑑的具體介面與設計模式（屬 Design Inspiration，非因果實證）**：
     - 借鑑 *English Grammar in Use*：清晰視覺版面與快速自學查閱索引（但保留跨章連載與螺旋複習，克服 Murphy 零碎化缺點）。
     - 借鑑 *Understanding and Using English Grammar*：章首短診斷（Pretest）喚起先備。
     - 借鑑廖柏森《中英筆譯》：「翻譯決策過程拆解」與防禦性母語對比鷹架（呼應 `R-005`）。
     - 借鑑 *ERF* 分級讀本：控制非目標生詞密度以維持流暢閱讀（呼應 `R-003`、`R-004`）。
  3. **不可照搬的項目**：*LLPSI* 的「零母語翻譯全浸式拉丁文模式」與本專案「中譯英核心＋明確概念解說」定位不同，僅借鑑其「連貫小說推進＋頁邊語意註解（marginal glosses）」機制。
  4. **著作權紅線（`R-018`）**：嚴禁複製任何標竿教材之例句、練習題、題組或圖表架構，所有敘事、例句與翻譯任務必須 100% 原創。

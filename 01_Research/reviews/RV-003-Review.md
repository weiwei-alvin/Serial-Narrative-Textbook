---
title: "RV-003｜R-003 語言能力分級與學習遞進 獨立審查"
task_id: "RV-003"
target_report: "01_Research/reports/R-003-Proficiency-and-Learning-Progression.md"
status: "已完成審查，待主責者驗收"
updated: 2026-12-08
skills_used:
  - "tw-edu-citation-checker (v2.2.0)"
  - "literature-search-openalex"
  - "source-credibility-evaluation-protocol (v1.0)"
  - "ai-hallucination-fact-check-protocol (v1.0)"
  - "ai-output-critical-audit-designer (v1.0)"
---

# RV-003｜R-003 獨立審查報告

- **審查對象**：`01_Research/reports/R-003-Proficiency-and-Learning-Progression.md`
- **總體審查判定**：**通過（高品質標竿報告）**。結構完整、書目全數可核實、嚴格遵守專案治理與 `Book-01-Curriculum.md` 基準，且對 `P-002`（讀者定位）提供客觀三選項而不越權定案。

---

## 1. Research Protocol 合規性檢查

| 檢核項目 | 結果 | 說明 |
| --- | --- | --- |
| 13 節統一報告結構 | **符合** | 1. Executive Summary 至 13. References 全數完整 |
| Evidence-to-Design Matrix | **符合** | 包含 R3-E1 至 R3-E7，11 欄齊全、判斷理由透明 |
| APA 7 書目與來源連結 | **符合** | 9 筆來源均附官方頁、ERIC 或有效 DOI，並明記查閱限制 |
| 尊重專案基準與決策邊界 | **符合** | 精確引用 `02_Curriculum/Book-01-Curriculum.md` 實章（如 B01-C03、B01-C26、Ch.27–32），不替 `P-002` 定案 |

---

## 2. 文獻真實性與書目核對

> **查證限制聲明**：書目經 OpenAlex API、官方機構網址與 ERIC 識別碼核實；受限於付費牆，期刊與專書之結論一致性係依據公開摘要、官方框架文件與出版者書目資訊檢核，未宣稱對全文進行統計重分析。

| 來源 | 書目核對結果（OpenAlex / 官方） | 結論一致性與限制 | 證據狀態 |
| --- | --- | --- | --- |
| Council of Europe (2020), *CEFR Companion Volume* | 官方機構正式出版物（2020），`coe.int` 官方連結正確 | 正確指出 CEFR 採行動導向、含 Mediation 量表，且不提供單一語言文法排序清單 | **Verified** |
| ACTFL (2024), *ACTFL Proficiency Guidelines 2024* | 官方機構 2024 修訂版，`actfl.org` 連結正確 | 正確描述 Novice/Intermediate/Advanced 文本單位遞進（詞→句→離散句串→段落） | **Verified** |
| O'Keeffe & Mark (2017), *IJCL*, 22(4), 457–489, `10.1075/ijcl.14086.oke` | OpenAlex 已核實 DOI 與標題（註：OpenAlex 索引年標為 2022 轉錄年，原期刊出版確為 2017 年第 22 卷第 4 期） | 逾 1,200 條語法能力陳述與語法跨級別漸進發展之敘述一致 | **Verified** |
| Capel (2012), *English Profile Journal*, 3, e1, `10.1017/S2041536212000013` | OpenAlex 已核實：作者、年份（2012）、期刊與 DOI 一致 | 詞彙不同義項與搭配跨 CEFR 級別分布之敘述一致 | **Verified** |
| Lu (2010), *IJCL*, 15(4), 474–496, `10.1075/ijcl.15.4.02lu` | OpenAlex 已核實：作者、年份（2010）、期刊與 DOI 一致 | 14 項句法複雜度指標（L2SCA）與華人大學生 WECCL 語料（議論文）背景均準確標示限制 | **Verified** |
| Pienemann (1998), *Processability Theory*, `10.1075/sibil.15` | OpenAlex 已核實：作者、年份（1998）與 DOI 一致 | 處理階段限制與「閱讀理解鷹架 vs. 無提示產出」之區分合理 | **Verified** |
| Barnett & Ceci (2002), *Psychological Bulletin*, 128(4), 612–637, `10.1037/0033-2909.128.4.612` | OpenAlex 已核實：作者、年份（2002）、期刊與 DOI 一致 | 遠近遷移多維分類學（內容×情境維度）表述準確 | **Verified** |
| Wiggins & McTighe (2005), *Understanding by Design* (2nd ed.), ASCD, `ED509029` | 經典課程設計專書與 ERIC 編號存在 | 逆向設計三階段框架表述正確；正確標示「本身不提供 SLA 效應量保證」 | **Verified** |
| English Profile (n.d.), `englishprofile.org` | 劍橋官方計畫入口正確 | 作為 EGP/EVP 資源入口適切 | **Verified** |

---

## 3. 方法強度、台灣 EFL 適用性與反面證據審查

- **方法與證據強度**：結合大規模學習者語料庫實證（EGP/EVP）、華人學習者大樣本句法複雜度研究（Lu 2010）、官方能力量表（CEFR/ACTFL）與百年遷移分類學，整體證據基礎紮實且評級合理。
- **台灣 EFL 適用性**：
  - 報告已主動指出 Lu (2010) 源自中國大專英語主修生議論文，不可直接當作台灣青少年敘事閱讀常模；EGP/EVP 源自劍橋考試語料，未對齊台灣大考中心（CEEC）詞表（已列於第 12 節開放問題）。
  - 選項甲／乙／丙對齊台灣國中會考至高中學測／大專自學情境，具備高度決策可用性。
- **理論衝突與反面證據**：已清楚呈現「功能導向 vs. 結構依賴排序」及「單章精熟 vs. 螺旋分層」兩大衝突並提出與 `D-001`、`D-003`、`D-008` 相容的折衷設計。

---

## 4. 證據與推論分離、缺口與建議適足性

- **證據分離良好**：所有具體建議（三種讀者定位選項、三維度入學診斷、三類文本 N+0 詞彙負荷原則、`B01-C03` 與 `B01-C26` Can-do 範例）皆明確標示為 AI 建議或待試教假說。
- **須補充標記之設計假說**：
  - 「文法講解例句與 Foundation 練習題 100% 落入起點級別詞彙（N+0 原則）」與「第一冊各篇 MLT／子句密度遞進梯度」為合理設計推論，屬 `Design Hypothesis`，需於樣章 `B01-C03` 實測校準。
  - 「三維度先備診斷（含台灣 L1 遷移排查）」對齊 `R-005`（Shen 2011），唯題目數與分流門檻仍待樣章試教確立。
- **研究缺口**：台灣國高中生敘事閱讀與中譯英產出的本地詞彙／句法基準尚未建立；是否對齊 CEEC 參考詞表待主責者決策。

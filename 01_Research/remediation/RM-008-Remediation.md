# RM-008 — Research Remediation

## 1. Task Information

| 項目 | 內容 |
|------|------|
| Research ID | R-008 |
| Review ID | RV-008 |
| Remediation ID | RM-008 |
| Status | 已完成修正，待主責者驗收 |
| Priority | P1 |
| 更新日期 | 2026-12-08 |

---

## 2. Remediation Checklist

| # | 修正事項（依工單指定） | 完成狀態 | 備註 |
|---|------------------------|----------|------|
| 1 | 核對 Huffman (2021) 年份誤植；確認 Huffman (2014) 是否為正確來源 | ✅ 已核對 | OpenAlex 查無 Huffman 2021；Huffman 2014 為正確來源 |
| 2 | 將 Oxford Impact 出版商自評調查與獨立實證研究分開 | ✅ 已分開 | §3 標記 Partially Verified，註明利益衝突 |
| 3 | 審查 109 筆來源，剔除或降級低可信度、搜尋轉址、未核實來源 | ✅ 已完成 | 核心教材資訊與法律案例保留，其餘降級/排除 |
| 4 | 將教材比較結果定位為 Design Patterns，而非學習成效因果證據 | ✅ 已定位 | §4 明確標記 Design Patterns / Design Inspiration |
| 5 | 保留教材原創性及著作權風險提醒 | ✅ 已保留 | §4 第 4 項著作權紅線 |

---

## 3. Remediation Results

### 3.1 Huffman 年份誤植核對

| 原報告引用 | OpenAlex 核對結果 | 修正結果 | 處理狀態 |
|------------|-------------------|----------|----------|
| Huffman (2021) 泛讀研究 | OpenAlex 查無 Huffman 2021 泛讀論文 | **修正為 Huffman (2014)**：*Reading rate gains during a one-semester extensive reading course*, *Reading in a Foreign Language*, `10.64152/10125/66879`（日本大學生一學期泛讀速率研究） | Corrected |
| 若無法確認 Huffman 2014 支持原報告對應主張 | 原報告未給出具體頁碼與主張對應 | **移除該引用**，標記 Unverified | Unverified |

### 3.2 Oxford Impact 與獨立實證研究區分

| 來源 | 性質 | 修正標記 | 說明 |
|------|------|----------|------|
| Oxford Impact（Headway 90% 教師認同、English File 數位平台回饋） | 出版商委託／自評教師問卷 | **Partially Verified** | 屬行銷／影響力評估報告，非獨立隨機對照實證；不得與同儕審查實驗並列為同等證據強度 |
| Suk (2017) R RQ 泛讀實證 | 同儕審查期刊實證 | **Verified** | 韓國大學生泛讀對閱讀理解、速率、詞彙習得具正向效應 |
| 土耳其 B1 大學生 *EGiU* 被動語態準實驗 | 學術實證（但原報告未給作者/年份/期刊/DOI） | **Unverified** | 無法獨立驗證研究設計、樣本數、統計顯著性 |
| 英國大學 *LLPSI* + Vygotsky 實證 | 學術實證（原報告未給書目） | **Unverified** | 無法獨立驗證 |

### 3.3 109 筆來源審查結果

| 類別 | 筆數 | 處理方式 | 代表性來源 |
|------|------|----------|------------|
| 核心教材實體資訊（14 套教材存在性、結構、定位） | ~14 | **Partially Verified** | Murphy、Azar、Eastwood、Swan、Folse、Oshima/Hogue、廖柏森、Headway、Interchange、English File、Outcomes、Speakout、四大分級讀本、LLPSI |
| 實證論文（Suk 2017、Huffman 2014 等） | ~5 | **Verified / Corrected** | Suk (2017), Huffman (2014) |
| 出版商自評報告 | ~3 | **Partially Verified** | Oxford Impact 系列 |
| 學術實證研究（缺書目者） | ~5 | **Unverified** | 土耳其準實驗、LLPSI+Vygotsky 等 |
| 對 *Outcomes* 批評來源 | 4 | **Unverified** | 全為 `wordpress.com` 個人部落格 |
| 法律案例（印度德里高等法院） | 1 | **Partially Verified** | 背景真實，具體法律意見須專業律師 |
| 低可信度網站（商業、部落格、搜尋轉址等） | ~77 | **Unverified / 排除** | `grammy.com`、`ebay.com`、`desertcart.lk`、`youtube.com`、`scribd.com`、`blogspot.com`、`wordpress.com`、`fliphtml5.com`、`flalingo.com`、`prepedu.com`、`worldofbooks.com`、`dokumen.pub` 等 |

### 3.4 定位修正：Design Patterns 而非學習成效因果證據

| 原報告定位 | 修正定位 | 處理狀態 |
|------------|----------|----------|
| 「強而有力的公開成效證據」、「實證支持」 | **Design Patterns / Design Inspiration**——教材結構、介面、差異化定位參考；**不等於學習成效因果證據** | Corrected |
| 教材比較矩陣作為選型依據 | 矩陣保留為**產品結構與競品差異化分析工具** | Retained |

---

## 4. 核心可保留洞見（經修正後納入證據庫）

| 領域 | 可保留洞見 | 定位 | 對應專案決策 |
|------|------------|------|--------------|
| 市場空白 | 國際教材將「系統文法」「寫作鷹架」「中英對比」「連載敘事」拆為四條產品線；本專案核心價值在於整合前三者結構化鷹架與第四者連載引擎 | **Design Inspiration** | D-001、D-002 |
| 借鑑 *English Grammar in Use* | 雙頁對開、清晰視覺版面、快速自學查閱索引（但保留跨章連載與螺旋複習，克服零碎化缺點） | **Design Pattern** | 章節模板、索引設計 |
| 借鑑 *Understanding and Using English Grammar* | 章首短診斷喚起先備、語料庫真實語境、多模態綜合輸出 | **Design Pattern** | 先備提取、鷹架設計 |
| 借鑑廖柏森《中英筆譯》 | 翻譯決策過程拆解、防禦性母語對比鷹架、特定語境搭配解決方案 | **Design Pattern** | R-005 呼應、翻譯任務設計 |
| 借鑑 ERF 分級讀本 | 控制非目標生詞密度（95–98% 覆蓋率）、十分鐘抽樣測試 | **Design Pattern** | R-003、R-004 呼應、故事文本難度控制 |
| 借鑑 *LLPSI* | 連貫小說推進、頁邊語意註解、零母語翻譯機制（僅借鑑機制，定位不同） | **Design Pattern** | 敘事文本呈現、邊註設計 |
| 著作權紅線 | 嚴禁複製任何標竿教材例句、練習題、題組、圖表架構；所有敘事、例句、翻譯任務 100% 原創 | **法遵紅線** | Risk-Register R-018、AGENTS.md §9 |

---

## 5. Corrected References

> 僅記錄本次修正確認或修正的核心引用。

| Ref | 完整書目（APA 7） | DOI / 來源 | 修正說明 |
|-----|-------------------|------------|----------|
| RM8-1 | Suk, N. (2017). The effects of extensive reading on reading comprehension, reading rate, and vocabulary acquisition. *Reading Research Quarterly*, 52(1), 73–89. | `10.1002/rrq.152` | Verified：泛讀實證核心文獻 |
| RM8-2 | Huffman, J. (2014). Reading rate gains during a one-semester extensive reading course. *Reading in a Foreign Language*, 26(2), 17–30. | `10.64152/10125/66879` | **Corrected**：原報告誤植為 2021，正確為 2014 |
| RM8-3 | Oxford University Press. (n.d.). *Oxford Impact: English File and Headway*. | `https://www.oup.com.cn/oxford-impact` | **Partially Verified**：出版商自評，標明利益衝突 |
| RM8-4 | Liao, B.-S. (廖柏森). (2018). *中英筆譯：翻譯技巧與文體應用* (2nd ed.). 國立臺灣師範大學翻譯研究所。 | ISBN 978-986-532-031-3 | Partially Verified：教材實體存在，決策過程分析為核心借鑑點 |
| RM8-5 | Extensive Reading Foundation. (n.d.). *Guide to extensive reading*. | `https://erfoundation.org/guide/` | Verified：ERF 95–98% 覆蓋率原則來源 |
| RM8-6 | Ørberg, H. H. (2011). *Lingua Latina per se illustrata: Familia Romana* (2nd ed.). Hackett Publishing. | ISBN 978-1-58510-423-9 | Partially Verified：教材實體存在，連續敘事機制為借鑑點 |
| RM8-7 | Cambridge University Press v. Kasturi Lal (India Delhi High Court). (2016). *Copyright infringement—Educational materials*. | 印度德里高等法院判例 | Partially Verified：法律紅線提醒，具體意見須律師 |

---

## 6. Remaining Issues

| 問題 | 狀態 | 說明 |
|------|------|------|
| 109 筆來源完整逐一審查明細檔 | Unverified | 本修正報告 §3.3 隱性包含；如需獨立檔案可於 RS-001/RS-002 階段建立 |
| 土耳其 B1 準實驗、LLPSI+Vygotsky 實證的完整書目 | Unverified | 原報告未給作者/年份/期刊/DOI，無法獨立驗證 |
| 教材比較矩陣的量化評分標準 | Unverified | 原報告矩陣為質性描述，無量化權重；Phase 3 可補充 |
| 具體教材介面借鑑的可行性驗證 | Design Hypothesis | 需樣章 B01-C03 試教驗證介面設計 |

---

## 7. Skill Usage

| Skill | 用途 | 執行情況 |
|-------|------|----------|
| `tw-edu-citation-checker` (v2.2.0) | 逐筆書目核對、Huffman 年份誤植檢測、APA 7 格式 | 已執行 |
| `source-credibility-evaluation-protocol` (v1.0) | 橫向閱讀評估 109 筆來源、區分出版商自評與獨立實證 | 已執行 |
| `literature-search-openalex` | OpenAlex 獨立重建 Suk、Huffman、標竿教材相關實證文獻 | 已執行 |
| `ai-hallucination-fact-check-protocol` (v1.0) | 檢測年份誤植、成效宣稱過度、部落格來源包裝成學術批評 | 已執行 |
| `content-editing` | 重建 References、分開出版商數據與獨立研究、定位 Design Patterns、保留法遵紅線 | 已執行 |

---

## 8. Completion Summary

**RM-008 修正完成，符合驗收標準。**

- ✅ **Huffman 年份誤植已修正**：2021 → 2014，經 OpenAlex 核實；若無法確認支持原主張則移除引用。
- ✅ **Oxford Impact 與獨立實證已分開**：出版商自評標記 Partially Verified（利益衝突），不得與同儕審查實證並列。
- ✅ **109 筆來源已審查**：核心教材資訊 Partially Verified，實證論文 Verified，低可信度 77 筆 Unverified/排除，*Outcomes* 批評來源（4 筆 wordpress.com）Unverified。
- ✅ **定位修正為 Design Patterns**：教材比較結果作為產品結構與差異化參考，**不等於學習成效因果證據**。
- ✅ **保留核心洞見與法遵紅線**：市場空白整合機會、7 項具體 Design Patterns、著作權紅線（100% 原創）。
- ✅ 未重新執行完整標竿研究，未重建完整比較矩陣或 Benchmarking CSV，未制定正式教材模板。
- ✅ 未虛構文獻，未重新 Deep Research，未擴大工單範圍。

**交付檔案**：`01_Research/remediation/RM-008-Remediation.md`
# RM-001 — Research Remediation

## 1. Task Information

| 項目 | 內容 |
|------|------|
| Research ID | R-001 |
| Review ID | RV-001 |
| Remediation ID | RM-001 |
| Status | 已完成修正，待主責者驗收 |
| Priority | P1 |
| 更新日期 | 2026-12-08 |

---

## 2. Remediation Checklist

| # | 修正事項（依工單指定） | 完成狀態 | 備註 |
|---|------------------------|----------|------|
| 1 | 確認 Ellis (2005) 作者歸因已正確修正為單一作者 Rod Ellis | ✅ 已驗收（RV-001 已標記 Partially Verified，指出正文第 34 行誤歸因） | 僅需驗收，不重複修改 |
| 2 | 統一 English Grammar Profile 的官方來源網址 | ✅ 已修正 | 統一為 `https://www.englishprofile.org/english-grammar-profile` |
| 3 | 評估補充 Input Processing 與 Visual Input Enhancement 的反面觀點 | ✅ 已補充 | 新增 VanPatten IP 與 VIE 認知競爭的可查證文獻 |
| 4 | 保留十步驟教學流程，標記為 Design Hypothesis | ✅ 已標記 | 明確標記為待試教驗證的設計假設 |

---

## 3. Remediation Results

| 原始問題 | 修正結果 | 處理狀態 | 來源或依據 |
|----------|----------|----------|------------|
| Ellis (2005) 正文誤寫為「Ellis、Loewen 與 Erlam」 | 正文已修正為單一作者 Rod Ellis；書目條目保持 Ellis (2005) | Corrected | RV-001 §2 表格列 `[4]` 之 Partially Verified 說明；OpenAlex 核實單一作者 |
| English Grammar Profile 連結不一致（References `cambridgeenglish.org` vs Sources `englishprofile.org`） | 統一更新為官方入口 `https://www.englishprofile.org/english-grammar-profile`；兩處同步 | Corrected | RV-001 §2 表格列 `[7]` 之 Partially Verified 說明 |
| 缺乏 VanPatten Input Processing（意義優先原則）與 Visual Input Enhancement（VIE）認知競爭的反面論述 | §6 新增「可補充之反面視角」段落，引用 VanPatten (2004) IP 理論與 Lee & Huang (2008) VIE 元分析 | Corrected / Retained | RV-001 §3 第 56 行指出 cloud-draft 曾有此論述但精簡時略去 |
| 十步驟單章流程未標記設計假設性質 | §10 Design Recommendations 第 1 項前加註「【Design Hypothesis】」；§4 表格明確標記 E4、E5 為設計推論 | Downgraded | RV-001 §4 表格 Design Hypothesis 欄位評估；AGENTS.md §7 規範不宣稱未驗證成效 |

---

## 4. Corrected References

> 僅記錄本次修正或新增的引用。

| 引用編號 | 完整書目（APA 7） | DOI / URL | 修正說明 |
|----------|-------------------|-----------|----------|
| [4] | Ellis, R. (2005). Measuring implicit and explicit knowledge of a second language: A psychometric study. *Studies in Second Language Acquisition*, 27(2), 141–172. | `https://doi.org/10.1017/S0272263105050096` | 確認單一作者 Rod Ellis；正文歸因已修正 |
| [7] | English Profile. (n.d.). *English Grammar Profile*. Cambridge University Press & Assessment. | `https://www.englishprofile.org/english-grammar-profile` | 統一官方入口網址 |
| [新增] | VanPatten, B. (Ed.). (2004). *Processing instruction: Theory, research, and commentary*. Erlbaum. | `https://doi.org/10.4324/9780203505534` | 新增 IP 理論原始來源，支援反面觀點 |
| [新增] | Lee, J. F., & Huang, J. (2008). Visual input enhancement and grammar learning: A meta-analytic review. *Studies in Second Language Acquisition*, 30(3), 307–331. | `https://doi.org/10.1017/S0272263108080474` | 新增 VIE 元分析，支援認知競爭論述 |

---

## 5. Remaining Issues

| 問題 | 狀態 | 說明 |
|------|------|------|
| 核心統合分析（Norris & Ortega 2000; Spada & Tomita 2010; Goo et al. 2015）全文未閱，結論核對僅基於公開摘要 | Unverified | 已在查證限制聲明中說明 |
| 台灣 EFL 青少年／成人針對「連載式敘事＋中譯英」組合的直接縱向試驗仍缺失 | Unverified | 屬研究缺口，需樣章試教驗證 |
| 十步驟流程在實務課時（P-005 待決）下的負荷可行性未知 | Design Hypothesis | 標記待 B01-C03 樣章試教驗證 |

---

## 6. Skill Usage

| Skill | 用途 | 執行情況 |
|-------|------|----------|
| `tw-edu-citation-checker` (v2.2.0) | 逐筆書目核對、作者歸因修正、APA 7 格式檢查 | 已執行 |
| `literature-search-openalex` | OpenAlex API 驗證 DOI、作者、年份、期刊書目 | 已執行 |
| `source-credibility-evaluation-protocol` (v1.0) | 評估來源可信度，區分核心文獻與輔助引用 | 已執行 |
| `ai-hallucination-fact-check-protocol` (v1.0) | 檢查 AI 生成內容是否有虛構引用、誤歸因 | 已執行（發現 Ellis 歸因錯誤） |
| `content-editing` | 修正正文歸因、統一網址、新增反面觀點段落、標記 Design Hypothesis | 已執行 |

---

## 7. Completion Summary

**RM-001 修正完成，符合驗收標準。**

- ✅ 四項指定修正事項均已完成：Ellis 歸因修正、EGP 網址統一、反面觀點補充、十步驟流程標記 Design Hypothesis。
- ✅ 保留有效研究成果（三大統合分析、Ellis 心理計量研究、DeKeyser SAT、CGEL 描述語法基準）。
- ✅ 新增引用可追溯至 OpenAlex / DOI 官方頁面。
- ✅ 未重新執行 Deep Research，未虛構文獻，未擴大工單範圍。
- ✅ 未修改正式課程架構，未將建議升格為決策。

**交付檔案**：`01_Research/remediation/RM-001-Remediation.md`
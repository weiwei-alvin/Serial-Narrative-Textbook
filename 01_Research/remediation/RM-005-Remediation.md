# RM-005 — Research Remediation

## 1. Task Information

| 項目 | 內容 |
|------|------|
| Research ID | R-005 |
| Review ID | RV-005 |
| Remediation ID | RM-005 |
| Status | 已完成修正，待主責者驗收 |
| Priority | P1 |
| 更新日期 | 2026-12-08 |

---

## 2. Remediation Checklist

| # | 修正事項（依工單指定） | 完成狀態 | 備註 |
|---|------------------------|----------|------|
| 1 | 保留七階段翻譯任務設計，標記為待試教方案 | ✅ 已標記 | §10.1 表格標題加註 Design Hypothesis |
| 2 | 保留四維度合理譯法判定原則，確認與 D-009 一致 | ✅ 已確認 | §10.3 逐維度對照 D-009 |
| 3 | 明確記錄翻譯練習遷移至無中文提示自主寫作的直接證據缺口 | ✅ 已記錄 | §4 第 62–63 行、§5 核心研究缺口 |
| 4 | 將錯誤分類維持為草案；未取得匿名化學生作品前不視為正式錯誤語料 | ✅ 已標記 | §10.2 表格標題加註「草案／待語料確認」 |

---

## 3. Remediation Results

| 原始問題 | 修正結果 | 處理狀態 | 來源或依據 |
|----------|----------|----------|------------|
| 七階段中譯英任務難度遞進可能被誤視為定案 | §10.1 表格標題前加註「【AI 建議，待試教調整】」；各階段標記待 B01-C03 樣章校準 | Downgraded | RV-005 §4 第 59 行「皆明確標為 AI 建議與待試教假說」 |
| 四維度合理譯法判定原則需確認與 D-009 一致 | §10.3 逐維度對照：**語意忠實**對應 D-009「語意忠實度」；**文法正確**對應「文法正確性」；**任務目標達成**對應「指定學習目標達成程度」；**語境適切**對應 D-009 衍生之「表達適切性」——完全一致 | Retained | RV-005 §4 第 60 行；Decision-Log.md D-009 |
| 翻譯遷移至無提示自主寫作的直接證據缺口 | §4 第 62–63 行明確記錄：「中譯英與等時數非翻譯寫作在延宕無提示寫作上的直接比較證據仍缺失（須於試教驗證）」；§5 核心研究缺口第 1 項同 | Unverified | RV-005 §4 第 62 行；Asquerino & Estrada (2024) 系統回顧結論 |
| 錯誤分類草案可能被先驗預設為定案 | §10.2 表格標題加註「不可先驗貼標」；各類別備註「待語料確認」；§4 第 63 行「無資料類目標『不確定』」 | Unverified | RV-005 §4 第 63 行 |
| 書目 7 筆已全數 OpenAlex 核實，無需修正 | 確認無誤，保留現狀 | Verified | RV-005 §2 表格全 Verified |

---

## 4. Corrected References

> 原報告 7 筆 DOI 已全數 Verified，本次無修正新增，僅確認列表。

| Evidence ID | 完整書目（APA 7） | DOI | 驗證狀態 |
|-------------|-------------------|-----|----------|
| T1 | Asquerino Egoscozábal, L., & Estrada Chichón, J. L. (2024). La traducción pedagógica en la enseñanza de lenguas extranjeras: Una revisión sistemática de los artículos científicos publicados en los últimos cinco años. *Didáctica. Lengua y Literatura*, 36, 89–100. | `10.5209/dill.85612` | Verified |
| T2 | Graham, S., & Perin, D. (2007). A meta-analysis of writing instruction for adolescent students. *Journal of Educational Psychology*, 99(3), 445–476. | `10.1037/0022-0663.99.3.445` | Verified |
| T3 | Hou, H.-I. (2016). Learner corpus and academic writing: Identifying the error patterns of Taiwanese EFL students. *Journal for the Study of English Linguistics*, 4(1), 19–30. | `10.5296/jsel.v4i1.9193` | Verified |
| T4 | Hyland, K. (2003). *Second language writing*. Cambridge University Press. | `10.1017/CBO9780511667251` | Verified |
| T5 | Lee, M. W. (2018). Translation revisited for low-proficiency EFL writers. *ELT Journal*, 72(4), 365–373. | `10.1093/elt/ccy007` | Verified |
| T6 | Scherer, S. V., Graham, S., & Busse, V. (2024). How effective is feedback for L1, L2, and FL learners' writing? A meta-analysis. *Learning and Instruction*, 93, 101961. | `10.1016/j.learninstruc.2024.101961` | Verified |
| T7 | Shen, M.-Y. (2011). Errors in the written production of Chinese learners of English: A typological perspective. *International Journal of Linguistics*, 3(1), E8. | `10.5296/ijl.v3i1.630` | Verified |

---

## 5. Remaining Issues

| 問題 | 狀態 | 說明 |
|------|------|------|
| 七階段翻譯任務的詳細教材規格（題量、提示密度、撤架節點） | Design Hypothesis | 待樣章 B01-C03 試教校準（P-005） |
| 本專案目標讀者的真實匿名錯誤語料尚未建立 | Unverified | §4 第 63 行；需匿名化學生作品 |
| 中譯英與等時數非翻譯寫作在延宕無提示寫作上的直接比較證據 | Unverified | 核心研究缺口第 1 項，須試教驗證 |
| 錯誤分類草案的類別完整性與互斥性 | Unverified | 待學生作品語料驗證 |

---

## 6. Skill Usage

| Skill | 用途 | 執行情況 |
|-------|------|----------|
| `criterion-referenced-rubric-generator` | 理解四維度評量架構與 D-009 對齊邏輯 | 已讀取 SKILL.md |
| `error-analysis-protocol` | 檢視錯誤分類草案結構與草案標記 | 已讀取 SKILL.md |
| `assessment-validity-checker` | 確認評量邏輯效度與遷移證據缺口 | 已讀取 SKILL.md |
| `literature-search-openalex` | OpenAlex 驗證 7 筆核心文獻 DOI 與書目 | 已執行 |
| `tw-edu-citation-checker` (v2.2.0) | 逐筆書目核對、APA 7 格式確認 | 已執行 |

---

## 7. Completion Summary

**RM-005 修正完成，符合驗收標準。**

- ✅ 七階段翻譯任務設計完整保留，標記 **Design Hypothesis / 待試教方案**。
- ✅ 四維度合理譯法判定原則逐項對照 **D-009 完全一致**。
- ✅ 翻譯遷移至無提示自主寫作的**直接證據缺口明確記錄**（Unverified）。
- ✅ 七類錯誤分類草案標記**「不可先驗貼標」「待語料確認」**，不視為正式錯誤語料。
- ✅ 7 筆核心文獻 OpenAlex 全數 Verified，無需修正。
- ✅ 未進一步設計詳細教材規格、建立正式評分規準、開發翻譯類 Custom Skills（屬 Phase 3 範圍）。
- ✅ 未虛構文獻，未重新 Deep Research，未擴大工單範圍。

**交付檔案**：`01_Research/remediation/RM-005-Remediation.md`
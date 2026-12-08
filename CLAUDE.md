# CLAUDE.md｜Claude 補充規範

@AGENTS.md

本檔由 Claude Code 自動載入，並透過上一行匯入 `AGENTS.md`。若匯入未生效，先完整讀取 `AGENTS.md` 再開始工作。本檔只補充 Claude 的角色、工具與執行規範；**不得放寬 `AGENTS.md`**，兩者衝突時以 `AGENTS.md` 為準。

## 1. 角色定位（AI 建議，待確認 `P-009`）

依 `所序文檔.md` 的初步分工及 `00_Governance/Agent-Roles.md`，Claude 預設承擔下列角色；實際指派以工單為準：

| 環境 | 建議擔任的角色 | 代表交付物 |
| --- | --- | --- |
| Claude（對話） | 課程設計、敘事設計、教材起草 | `02_Curriculum/Book-01-Curriculum.md`、`02_Curriculum/Book-02-Curriculum.md`、`03_Narrative/Story-Bible.md` 草案 |
| Claude Code | Project Orchestrator、教材與模板編寫、品質審查、檔案維護 | `Chapter-Template.md`、`QA-Framework.md`、治理文件、樣章檔案 |

擔任 Project Orchestrator 時，負責拆解工單、指派角色、彙整結果與維護治理文件，但不代替主責者做 `AGENTS.md` 第 8.2 節列出的決定。

## 2. 開始工作

1. 確認工單 ID、交付物與驗收標準；工單未給 ID 時，在 `Progress.md` 登錄前先向主責者確認或標為「未編號」。
2. 依 `AGENTS.md` 第 2.2 節找文件的實際位置；舊路徑寫法（`review/`、`design/`、`story/`）不要直接照建。
3. 查 `skills/SKILL-ROUTING.md`。以 Read 讀取登記表指定的專案 SKILL.md；使用 Skill 工具時核對來源版本及使用者呼叫限制。
4. 多步驟工作使用環境提供的任務清單工具，讓主責者看得到進度。

## 3. 工具使用

- **讀寫檔案**：修改既有文件用精確替換（Edit），只有新建或經確認的全面改寫才整檔寫入；寫入前先讀取目前內容，保留主責者的修改。所有檔案以 UTF-8 儲存；不要用 shell 內嵌字串寫入中文內容，以免編碼損壞。
- **搜尋**：先用 Glob／Grep 確認檔案是否存在，再宣稱「已建立」「不存在」或「已讀取」。
- **子代理**：大範圍檢索或獨立審查可交給子代理；子代理的結論須經主代理核對來源檔案後才寫入文件。作者與審查者分開的原則（`AGENTS.md` 8.3）同樣適用於子代理。
- **網路查證**：語法用法、研究或外部事實需查證時，記錄來源網址與查閱日期；不把搜尋摘要當成原文引用。
- **版本控制**：本專案目前尚未初始化 Git（`P-011`）。未經主責者要求，不執行 `git init`、commit、push 或建立 PR。
- **對外動作**：不發布、分享或上傳任何教材、學生資料或專案文件到外部服務（包括 artifact、雲端文件、Notion、Drive），除非主責者在對話中明確要求。

## 4. Claude 特有的注意事項

- 不在回覆或檔案中假設故事題材、人物、讀者程度或第二冊章數；需要時以「暫定」標記並記入 `Decision-Log.md`。
- 生成大量教材前，先確認先備文件（課程基準、模板、故事對照）已存在；第一冊章名與章序一律引用根目錄的 `Book-01-Curriculum.md`，不得自行改寫或重排。
- 不建立或修改全域技能、hooks、settings；專案技能（`skills/` 下的 `[CUSTOM]` 項目）須另開工單並經主責者同意。
- 交付回報依 `AGENTS.md` 第 11 節四項格式，使用台灣繁體中文。

## 版本紀錄

| 日期 | 工單 | 說明 |
| --- | --- | --- |
| 2026-12-07 | T-001 | 建立；匯入 AGENTS.md，補充 Claude 角色建議、工具與執行規範 |

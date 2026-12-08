---
document_title: "T-001 Governance and Skill Audit"
chinese_title: "T-001 專案盤點與驗證報告"
aka: []
established_date: 2026-12-07
updated_date: 2026-12-07
version: 1.0.0
---

# T-001 專案盤點與驗證報告

## 盤點基準

2026-12-07 於專案根目錄進行。接手時已有 AGENTS、CLAUDE、GEMINI、.gitignore、角色、決策、風險、進度及三份技能說明。以實檔補上缺少的路由與驗收文件。原始需求為 skills/catalogue.md，專案流程為 00_Governance/plan.md。所序文檔.md 與結構圖.md 為規劃參考，第一冊的現行依據為根目錄 Book-01-Curriculum.md。

| 區域 | 查得狀態 |
|---|---|
| 根目錄 | README、三個 agent 入口、第一冊基準、所序文檔、.ignore、.gitignore；無 .git |
| 00_Governance | 接手時 8 檔；含章程、計畫與結構圖。Roadmap 為 0 bytes |
| 01_Research 至 10_Knowledge-Base | 10 個領域目錄均未含檔案；第一冊課程基準另在根目錄 |
| assets、outputs、templates、tools | 未含檔案 |
| skills | 74 個套件分布於 13 個有實檔的分類，另有治理文件。第 14 類 translation 目前只有待辦 |
| graft | 本機圖譜快取，可重建；不列入教材或技能交付物 |

## 來源與完整性

需求清單 81 項逐名交叉核對，分為 74 個專案套件、全域 task-observer 與 6 個 Custom。四個來源數量分別為教育 44、故事 19、twe-nextgen 6、Anthropic 5。前次摘要的 46／20／6／2 已更正。逐項來源路徑與完整 commit 在 [技能登記表](../skills/SKILL-REGISTRY.md)。

- 以暫存 checkout 的 `git ls-tree -r <commit>` 取得實際技能子樹。對應上游同名的 plugins 鏡像時，以 skills 樹及內容比對辨識來源。逐檔比較相對路徑及 Git blob SHA-1，允許 Windows CRLF 還原 LF。337 個預期檔案均有對應；未見增檔、缺檔或內容差異。
- 所有 74 個 SKILL.md 均可解析 YAML，name 與資料夾名相符，description 及正文非空；名稱及入口內容雜湊均唯一。44 項宣告版本，另 30 項以 commit 識別。未將名稱或雜湊檢查延伸解讀為所有用途均無重疊。
- 授權證據取自固定 commit 的 LICENSE 或套件內 LICENSE.txt。doc-coauthoring 缺單項授權文件，固定版 README 的概括說明不足以逐項定案。canvas-design 的字型另附授權檔，使用時依實際字型核對。
- 套件完整仍可能受目錄重排影響。6 個跨分類故事技能引用相鄰的 story-maintenance 會失效，路由列出實際位置。genre-craft 的選讀示例在上游庫，未隨技能子樹納入。panel-review 與 formative-assessment-technique-selector 設有使用者呼叫限制。reader-panel／panel-review 的模擬輸出不得作真人驗收。
- 內容相近者按用途分流：coverage-audit 比對課程覆蓋，assessment-validity-checker 檢查評量是否支持所作推論；editorial-review 檢查章稿結構，line-editing 處理句子。Word、PDF 的轉換、渲染及 OCR 只列依賴，此工單未執行教材出版。

## CLI 驗證

固定探針為 curriculum/needs-analysis 的第三步。正文期望值為「Produce the gap map」。清單測試另在暫存工作區放置同一技能副本；正式專案使用既有分類路徑，沒有額外安裝 74 份原生入口。

| 本機版本 | 專案原生清單與對照實驗 | 專案正文測試 |
|---|---|---|
| Codex CLI 0.174.0 | app-server 的 skills/list 回傳 519 項，無來源位於本專案。暫存 .agents/skills/needs-analysis 登錄為 enabled | codex exec 使用唯讀沙箱與 ephemeral 模式，出現 read_file 呼叫並取得預期標題，exit 0。亦觀察到技能描述超出上下文預算的提示 |
| Claude Code 2.1.337 | print 模式 stream-json 的初始化清單有 404 項，未含測試技能。暫存 .claude/skills/needs-analysis 成功出現在清單 | 限定 Read 的真實呼叫指向專案 SKILL.md，回傳正確標題，exit 0 |
| Gemini CLI 0.57.0 | 專案執行 gemini skills list 未列出測試技能；隔離工作區以單次程序信任設定讀到 .agents/skills/needs-analysis，回報 Enabled 與完整路徑 | 專案本身未受信任；在已信任的隔離目錄重試仍為 IneligibleTierError，exit 1。原生探索已驗，模型啟動技能未驗 |

可重做：從專案根目錄執行 `codex exec --skip-git-repo-check --ephemeral -s read-only --json "<讀取提示>"`、`claude -p "<讀取提示>" --tools Read --allowedTools Read --verbose --output-format stream-json`、`gemini -p "<讀取提示>" --output-format stream-json`。讀取提示指定「只讀 skills/curriculum/needs-analysis/SKILL.md，回傳 Step 3 標題」。記錄讀檔事件、來源、結果與退出碼。另以無技能名、無路徑的「讀者程度與使用情境需求落差」任務測試。Codex 與 Claude 的工具事件均顯示先查路由、讀取專案版 needs-analysis，且最終回答與第三步標題相符，兩者 exit 0。這是單一交付物的路由實測，其餘 73 項只有登記與路徑覆蓋證據。

官方探索規格參見 [Codex](https://developers.openai.com/codex/skills/)、[Claude Code](https://code.claude.com/docs/en/skills)、[Gemini CLI](https://geminicli.com/docs/cli/skills/)。

## 治理驗證及交付範圍

以臨時 Git 儲存庫測試既有 .gitignore：.env、08_Pilot-Teaching/raw/test.csv、graft/.cache/test 均被忽略；技能入口與 Progress 可納入版控。專案未初始化 Git。章程 SHA-256 為 c37cf36d0284c7462dc53a605f132647ccd3210b2e998fbfcff289cf76959bc9，第一冊基準為 b02f4e068f97053c16b0751a1b2a4ee1a229713a3248eed45907296821b9977e。

| 本次檔案 | 處理 |
|---|---|
| AGENTS.md、CLAUDE.md、GEMINI.md | 補正技能入口與載入方式 |
| 00_Governance/Agent-Roles.md、Decision-Log.md、Risk-Register.md、Progress.md | 補上工單分工、查核結果與未決事項 |
| 00_Governance/Acceptance-Criteria.md、T-001-Audit.md | 新增驗收準則及本報告 |
| skills/README.md、SKILL-REGISTRY.md、CUSTOM-SKILL-BACKLOG.md | 更新來源證據、逐技能交付契約、授權與開發邊界 |
| skills/SKILL-ROUTING.md | 新增階段、任務、技能順序與例外 |
| .gitignore | 實測既有規則，沿用原檔 |

下一張可執行工單、課程未決事項及進度見 [Progress](Progress.md)；驗收簽核見 [Acceptance Criteria](Acceptance-Criteria.md)。

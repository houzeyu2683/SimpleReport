# 技術深度版 — 國際形勢與台股即時彙整報告

## 問題背景

每天追蹤國際時事與台股需要瀏覽多個新聞來源，閱讀時間長、資訊分散，難以快速掌握整體局勢與股市影響。

**痛點：** 減少資料閱讀時間，在短時間內獲得一份根據當天頭條綜合的分析報告。

---

## 解法設計

### 整體架構

```
使用者輸入問題
    ↓
Claude Agent（透過 Skill 引導流程）
    ↓
MCP Server（news-scraper）
    ├── getTopic(source)   → Playwright 爬標題列表
    └── getArticle(source, link) → httpx + BeautifulSoup 抓內文
    ↓
Agent 篩選相關文章 → 生成報告
    ↓
輸出 Markdown 報告存檔
```

### 兩步爬取架構

| 步驟 | Tool | 技術 | 回傳內容 |
|------|------|------|----------|
| 第一步 | `getTopic` | Playwright | 標題 + 連結列表 |
| 第二步 | `getArticle` | httpx + BeautifulSoup | 單篇完整內文 |

**設計原因：** 一次抓所有文章的完整內文會導致 context window 過大，先讓 agent 看標題篩選，只抓真正相關的文章，節省約 80% 的 context 用量。

---

## 技術決策說明

| 決策 | 選擇 | 原因 |
|------|------|------|
| 爬蟲方式 | Playwright（標題）+ httpx（內文） | 標題頁面需要 JS 渲染，內文為靜態 HTML，分開處理更有效率 |
| MCP transport | stdio | 本機使用，不需要架 server，Claude Code 直接啟動 process |
| 資料儲存 | 不建資料庫 | 先爬標題讓 agent 即時判斷，比預存更靈活 |
| Skill 設計 | 兩個 MCP tool | agent 動態決定呼叫哪個來源、呼叫幾次，不寫死邏輯 |

---

## 技術細節

### MCP Server（server.py）

```python
@server.tool()
async def getTopic(source: str) -> str:
    """爬取指定來源的最新文章標題與連結"""

@server.tool()
async def getArticle(source: str, link: str) -> str:
    """根據連結抓取單篇文章的完整內文"""
```

### 爬蟲技術

- **Playwright**：處理動態渲染頁面，使用 `wait_for_selector` 確保元素載入完成
- **httpx**：async HTTP client，抓靜態內文不需要開瀏覽器
- **BeautifulSoup**：CSS selector 解析 HTML，提取純文字

### Skill 定義（SKILL.md）

引導 agent 執行三步流程：判斷來源 → 篩選文章 → 輸出報告，搭配 `reference.md` 規定報告格式與寫作風格。

---

## 成果

- 輸入一句問題，自動爬取最新頭條並生成專業分析報告
- 報告包含：國際局勢摘要、台股走勢分析、三個追蹤指標
- 輸出為 Markdown 格式，存至 `.data/reports/`

---

## 技術棧

| 類別 | 工具 |
|------|------|
| 爬蟲 | Playwright、httpx |
| HTML 解析 | BeautifulSoup4 |
| Agent 工具協定 | MCP（Model Context Protocol） |
| Agent 流程定義 | Claude Code Skill（SKILL.md） |
| 語言 | Python（async/await） |
| Agent | Claude（透過 Claude Code） |

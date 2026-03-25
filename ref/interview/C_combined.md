# 國際形勢與台股即時彙整報告

## 背景與問題

每天追蹤股票需要瀏覽 BBC 中文、鉅亨網等多個來源，閱讀時間長、資訊零散，難以快速判斷哪些國際事件會影響台股走勢。

**目標：** 輸入一句話，自動生成一份根據當天最新頭條綜合的分析報告。

---

## 整體架構

```
使用者輸入
    ↓
Claude Agent（Skill 引導）
    ↓
MCP Server（news-scraper）
    ├── getTopic("bbc")    → 國際時事標題列表
    ├── getTopic("cnyes")  → 台股財經標題列表
    └── getArticle(source, link) → 單篇內文
    ↓
Agent 篩選相關文章
    ↓
生成 Markdown 報告 → 存至 .data/reports/
```

---

## 各階段說明

### 1. 爬蟲層（Playwright + httpx）

兩種技術分工處理不同頁面特性：

| 頁面類型 | 工具 | 原因 |
|----------|------|------|
| 新聞列表頁（動態） | Playwright | 需要 JS 渲染，使用 `wait_for_selector` 等待元素 |
| 文章內頁（靜態） | httpx + BeautifulSoup | 純 HTML，不需要開瀏覽器，速度更快 |

踩過的坑：原本以為靜態頁面不需要等待，實測後發現某些元素仍需等待出現才能穩定抓取。

### 2. MCP Server（server.py）

將爬蟲封裝為兩個 MCP tool：

- **`getTopic(source)`** — 爬取標題與連結，回傳列表
- **`getArticle(source, link)`** — 根據連結抓取完整內文

兩步設計的核心目的：讓 agent 先看標題篩選，只抓相關文章，避免 context window 過大。

### 3. Skill 定義（SKILL.md + reference.md）

- `SKILL.md`：定義 agent 的三步 SOP（判斷來源 → 篩選文章 → 輸出報告）
- `reference.md`：規定報告格式、寫作風格、必要章節，包含追蹤指標要求

---

## 成果

- 自動爬取兩個新聞來源的最新頭條
- Agent 自主決定爬哪個來源、讀哪幾篇
- 輸出包含國際局勢摘要、台股走勢分析、三個數據追蹤指標的專業報告

---

## 核心價值

| 面向 | 說明 |
|------|------|
| 實用性 | 解決個人每日追蹤股票的實際痛點 |
| 技術整合 | 自己寫的爬蟲 → MCP → Agent，端到端自主完成 |
| 設計思維 | 兩步架構控制 context，不為 agentic 而 agentic |
| 可擴展性 | 新增新聞來源只需加一個 MCP tool |

---

## 技術棧

Python、Playwright、httpx、BeautifulSoup4、MCP（Model Context Protocol）、Claude Code Skill

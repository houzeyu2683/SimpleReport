# SimpleReport

A daily news analysis system powered by Claude AI and MCP (Model Context Protocol).

## What It Does

Automatically scrapes international and financial news, then uses Claude to analyze and generate a daily markdown report covering global events and their impact on Taiwan's stock market.

**Sample output** → `.data/reports/YYYY-MM-DD.md`

## Architecture

```
Claude (AI Agent)
    │
    ├── getTopic()     ← list latest article titles & links
    └── getArticle()   ← fetch full article content
            │
            ▼
    MCP Server (server.py)
            │
            ▼
    Web Scraper (utility/_collection_.py)
    ├── BBC Chinese  — international news
    └── cnyes        — Taiwan financial news
```

## Tech Stack

| Layer | Technology |
|---|---|
| AI Integration | MCP (FastMCP), Claude |
| Web Scraping | Playwright (async), BeautifulSoup, httpx |
| Runtime | Python asyncio |

## Key Design Decisions

- **MCP as the AI-tool interface** — Claude calls `getTopic` / `getArticle` as structured tools, keeping scraping logic decoupled from prompting logic
- **Async-first** — Playwright browser lifecycle is fully async, preventing blocking on slow page loads
- **Source-agnostic Collection class** — a single class handles multiple sources via a config map, making it easy to add new sources

## Project Structure

```
server.py          # MCP server entry point (exposes tools to Claude)
utility/
  _collection_.py  # async web scraper (BBC & cnyes)
.data/
  reports/         # generated daily reports (markdown)
  bbc/             # raw scraped articles
  cnyes/           # raw scraped articles
```

## Quick Start

```bash
pip install mcp playwright httpx beautifulsoup4
playwright install chromium
python server.py
```

# Keenable

Keenable（keenable.ai）是面向 AI Agent 的独立网页搜索 API，自有爬虫与索引（1000 亿+ 页面），提供网页搜索和页面抓取（转干净 Markdown）。

## 接入方式

- MCP 服务器：`https://api.keenable.ai/mcp`（Streamable HTTP，无需 API key 即可用，工具有 `search_web_pages` 和 `fetch_page_content`）
- CLI：`keenable` 单二进制，搜索 `keenable search "关键词"`，抓取 `keenable fetch <url>`
- 官方 skill：https://app.keenable.ai/SKILL.md
- 文档：https://docs.keenable.ai

## 额度

- 无 key：按 IP 限流，每小时 1000 次
- 有免费 API key：每月 100,000 次免费请求，超出后 $4/1000 次

## Muse 中的安装状态

- 2026-12-23 已在 Muse 环境安装 keenable CLI 0.14.1 并验证搜索可用
- 官方 skill 已装入 Muse 自定义 skills（keenable-cli）

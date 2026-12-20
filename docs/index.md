# SuZhe AI Open Docs & Billing Field Guide

Engineering reference for **2026–2027 AI model token economics**, **cross-border billing & region error recovery**, **read-only MCP & Python tooling**, and **public machine-readable JSON feeds** maintained by [SuZhe AI](https://suzhe.ai).

All benchmark data in this hub is published under **CC BY 4.0**, and all client code snippets and tool schemas are **MIT licensed**.

## Live Developer Tools & Open Datasets

| Resource | Endpoint / URL | Purpose |
| --- | --- | --- |
| Multi-Model Token Counter | [suzhe.ai/en/token-counter](https://suzhe.ai/en/token-counter) | Estimate CJK/English/code tokens and compare 6 flagship models across 5 currencies |
| AI Region & Payment Checker | [suzhe.ai/en/ai-region-checker](https://suzhe.ai/en/ai-region-checker) | Check country eligibility, card pass rates, and local billing paths |
| MCP Config Generator | [suzhe.ai/en/mcp-config-generator](https://suzhe.ai/en/mcp-config-generator) | Generate ready-to-paste `mcp.json` blocks for Claude Code, Cursor, Windsurf, and Antigravity |
| Live AI Service Status Radar | [suzhe.ai/en/ai-status](https://suzhe.ai/en/ai-status) | 15-minute synthetic uptime, latency (`ms`), and incidents for OpenAI, Anthropic, Cursor, Gemini, Grok, and Stripe |
| Bilingual Structured Q&A Feed | [suzhe.ai/ai-qa.json](https://suzhe.ai/ai-qa.json) | Machine-readable Schema.org `FAQPage` JSON feed (EN & ZH-CN) |
| Open AI Pricing Index (CC BY 4.0) | [suzhe-ai.github.io/ai-pricing-index/](https://suzhe-ai.github.io/ai-pricing-index/) | Neutral open-data benchmark mirror with CSV/JSON exports |
| Subscription vs API Calculator | [suzhe.ai/en/ai-cost-calculator](https://suzhe.ai/en/ai-cost-calculator) | Interactive monthly break-even simulator for Plus, Pro 10X/20X/50X, Gemini Pro, and Veo 3 |
| ChatGPT Pro 50X Benchmark | [suzhe.ai/en/chatgpt-pro-50x](https://suzhe.ai/en/chatgpt-pro-50x) | `$500/mo` Pro 50X parallel Codex Persistent pool vs. raw flagship API break-even guide |
| Remote Streamable HTTP MCP (`v1.3.0`) | [suzhe.ai/mcp](https://suzhe.ai/mcp) | Zero-install read-only MCP endpoint with `pro50x` preset and 10 live diagnostic error codes |
| 1-Second Payment Error Fixer | [suzhe.ai/en/ai-payment-fixer](https://suzhe.ai/en/ai-payment-fixer) | Instant root-cause routing for Stripe declines, 3DS failures, and regional locks |

## Documentation Map

1. **[2026 Pricing Benchmark](pricing-benchmark-2026.md)** — Exact per-1M token rates for **GPT-6.3 Astra**, **GPT-Live-1.2**, **Gemini Helium** (`-40%` default thinking output & 50% Batch discount), **Gemini 4 Carbon**, and **Claude 4.5**, plus subscription break-even thresholds.
2. **[ChatGPT Pro 50X & 10 Error Codes](chatgpt-pro-50x-and-errors.md)** — Full `$500/mo` **ChatGPT Pro 50X** vs. raw flagship API break-even math (`pro50x` preset) and all **10 live `/mcp` v1.3.0 error codes** across Stripe, Google, OpenAI, Claude, and Cursor.
3. **[Payment & Error Field Guide](payment-errors-field-guide.md)** — Step-by-step engineering diagnostics for Stripe declines, Google AI Pro eligibility locks, OpenAI phone verification failures, and Codex HTTP `429` exhaustion.
4. **[MCP Server Guide](mcp-server-guide.md)** — Setup for `@suzhe-ai/ai-pricing-mcp` & remote `https://suzhe.ai/mcp` (`v1.3.0`, `pro50x` preset + 10 error codes) across Claude Code, Cursor, Windsurf, and Google Antigravity.
5. **[Live JSON APIs](live-json-apis.md)** — Unauthenticated read-only endpoints (`/ai-status.json`, `/ai-catalog.json`, `/ai-qa.json`, `/llms.txt`) with `curl` and Python stdlib clients.
6. **[中文速查手册](zh-guide.md)** — 简体中文一站式速查：无海外信用卡官方合规原号直充、全球 AI 实时状态监测、免费在线 2FA TOTP 与多模型 Token 计费工具。

## CLI & Agent Integrations

Query live status, catalog stock, and offline 6-model token math without leaving your terminal or coding agent:

- **MCP Server (Node.js >= 18, zero deps):** `npx -y @suzhe-ai/ai-pricing-mcp` — see [MCP Server Guide](mcp-server-guide.md)
- **Python CLI & SDK (Python >= 3.9, stdlib only):** `pip install suzhe-ai-pricing` → `suzhe-ai status` / `suzhe-ai calc --input-tokens 5000 --output-tokens 2000 --runs 30`

## 中文速览（核心入口）

本开放文档站面向全球与中文开发者，长期维护 2026–2027 主流旗舰模型 Token 定价基准、跨区支付/报错工程排障手册、只读 MCP Server 配置以及免费公开 JSON 数据接口：

- 想快速算清包月订阅（含 **ChatGPT Pro 50X**）与按量 API 盈亏拐点：查看 [2026 定价与盈亏基准](pricing-benchmark-2026.md)、[ChatGPT Pro 50X 与 10 大报错速查](chatgpt-pro-50x-and-errors.md) 或直接使用 [Token 计数器](https://suzhe.ai/en/token-counter)。
- 遇到 Stripe 拒付、Google AI Pro 资格/国家锁、OpenAI 手机号/账单硬上限、Codex 429、Claude 封号或 Cursor 试用限制：直接按 [10 大报错矩阵](chatgpt-pro-50x-and-errors.md) 与 [支付与报错工程排查手册](payment-errors-field-guide.md) 逐项定位。
- 需要中文无外币卡官方开通、实时状态与在线 2FA 工具指引：请移步 [简体中文速查手册](zh-guide.md) 或 [中文 GitHub Pages 计费与排障站](https://suzhe-ai.github.io/ai-subscription-billing-guide/)。

# SuZhe AI Open Docs & Billing Field Guide

Engineering reference for **2026–2027 AI model token economics**, **cross-border billing & region error recovery**, **read-only MCP & Python tooling**, and **public machine-readable JSON feeds** maintained by [SuZhe AI](https://suzhe.ai).

All benchmark data in this hub is published under **CC BY 4.0**, and all client code snippets and tool schemas are **MIT licensed**.

## Live Developer Tools & Open Datasets

| Resource | Endpoint / URL | Purpose |
| --- | --- | --- |
| Multi-Model Token Counter | [suzhe.ai/en/token-counter](https://suzhe.ai/en/token-counter) | Estimate CJK/English/code tokens and compare flagship models across 5 currencies |
| Dec 2026 AI API Pricing & Batch | [suzhe.ai/en/ai-api-pricing](https://suzhe.ai/en/ai-api-pricing) | Verified GPT-6, Claude 5, Gemini 4 & Grok Build rates with 50% Batch and subscription crossover |
| Claude 5 vs. GPT-6 vs. Gemini 4 | [suzhe.ai/en/claude-5-vs-gpt-6-vs-gemini-4](https://suzhe.ai/en/claude-5-vs-gpt-6-vs-gemini-4) | Head-to-head engineering matrix covering reasoning, coding, context cliffs, and pricing |
| Context Window & Cache ROI Tool | [suzhe.ai/en/ai-context-window-calculator](https://suzhe.ai/en/ai-context-window-calculator) | Model GPT-6.3 `272K` 2x cliff, Claude `21.74%` cache breakeven, and `1.1x` US `inference_geo` |
| AI Region & Payment Checker | [suzhe.ai/en/ai-region-checker](https://suzhe.ai/en/ai-region-checker) | Check country eligibility, card pass rates, and local billing paths |
| MCP Config Generator | [suzhe.ai/en/mcp-config-generator](https://suzhe.ai/en/mcp-config-generator) | Generate ready-to-paste `mcp.json` blocks for Claude Code, Cursor, Windsurf, and Antigravity |
| Live AI Service Status Radar | [suzhe.ai/en/ai-status](https://suzhe.ai/en/ai-status) | 15-minute synthetic uptime, latency (`ms`), and incidents for OpenAI, Anthropic, Cursor, Gemini, Grok, and Stripe |
| Bilingual Structured Q&A Feed | [suzhe.ai/ai-qa.json](https://suzhe.ai/ai-qa.json) | Machine-readable Schema.org `FAQPage` JSON feed (EN & ZH-CN) |
| Open AI Pricing Index (CC BY 4.0) | [suzhe-ai.github.io/ai-pricing-index/](https://suzhe-ai.github.io/ai-pricing-index/) | Neutral open-data benchmark mirror with CSV/JSON exports |
| 23-Error Codes Open Reference | [suzhe-ai.github.io/ai-error-codes-reference/](https://suzhe-ai.github.io/ai-error-codes-reference/) | Searchable 23-code diagnostic matrix & JSON taxonomy across 6 AI ecosystems |
| Subscription vs API Calculator | [suzhe.ai/en/ai-cost-calculator](https://suzhe.ai/en/ai-cost-calculator) | Interactive monthly break-even simulator for Plus, Pro 10X/20X/50X, Gemini Pro, and Veo 3 |
| ChatGPT Pro 50X Benchmark | [suzhe.ai/en/chatgpt-pro-50x](https://suzhe.ai/en/chatgpt-pro-50x) | `$500/mo` Pro 50X parallel Codex Persistent pool vs. raw flagship API break-even guide |
| Remote Streamable HTTP MCP | [suzhe.ai/mcp](https://suzhe.ai/mcp) | Zero-install read-only MCP endpoint (`compare_ai_plans`, status, catalog, 23-code triage & cache ROI) |
| 1-Second Payment Error Fixer | [suzhe.ai/en/ai-payment-fixer](https://suzhe.ai/en/ai-payment-fixer) | Instant root-cause routing for Stripe declines, 3DS failures, Cloudflare 1020, and regional locks |
| ChatGPT Plus / Pro Direct Recharge (ZH) | [suzhe.ai/gpt](https://suzhe.ai/gpt) | Passwordless direct recharge for your own OpenAI account with Alipay/WeChat/USDT and full history retention |
| ChatGPT Plus Solo Subscription Guide (EN) | [suzhe.ai/en/chatgpt-plus](https://suzhe.ai/en/chatgpt-plus) | Official ChatGPT Plus solo subscription onboarding, GPT-6.3 Astra quota details, and billing troubleshooting |
| No-Credit-Card AI Subscription Guide | [suzhe.ai/no-credit-card-ai](https://suzhe.ai/no-credit-card-ai) | Compliant AI subscription activation options when international Visa/Mastercard billing is unavailable |
| ChatGPT Russia Payment & Regional Workarounds (RU) | [suzhe.ai/ru/chatgpt-russia-payment](https://suzhe.ai/ru/chatgpt-russia-payment) | Russian-language guide for bypassing card blocks and activating official ChatGPT Plus safely |

## Documentation Map

1. **[Dec 2026 API Pricing & Cache Economics](api-pricing-dec-2026.md)** — Authoritative **December 20, 2026** rate sheet for **OpenAI GPT-6** (`6.3 Astra`, `6.2 Sol`, `6.1 Terra`, `6 Luna`, `272K` 2x cliff), **Anthropic Claude 5** (`Fable 5.2`, `Opus 5.5`, `Sonnet 5.5`, `Haiku 5.5`, `21.74%` cache breakeven, `1.1x` US `inference_geo`), **Google Gemini 4** (`Carbon`, `Neon`, `Helium -40%` & Batch, Jan 1 2027 `3.8 Flash` 2x hike), and **xAI Grok Build**.
2. **[23-Error Diagnostic Code Taxonomy](error-codes-23-taxonomy.md)** — Complete **23-code** triage matrix spanning OpenAI/ChatGPT/Codex/Cloudflare `1020`, Stripe `3DS2`/AVS, Anthropic/Claude, Google Gemini/Veo 3/Payments, xAI Grok, and Cursor IDE.
3. **[2026 Pricing Benchmark](pricing-benchmark-2026.md)** — Historical & subscription break-even benchmarks across flagship tiers and Gemini Helium (`-40%` output & 50% Batch).
4. **[ChatGPT Pro 50X & 10 Error Codes](chatgpt-pro-50x-and-errors.md)** — Full `$500/mo` **ChatGPT Pro 50X** vs. raw flagship API break-even math (`pro50x` preset) and original `/mcp` v1.3.0 diagnostic walkthrough.
5. **[Payment & Error Field Guide](payment-errors-field-guide.md)** — Step-by-step engineering diagnostics for Stripe declines, Google AI Pro eligibility locks, OpenAI phone verification failures, and Codex HTTP `429` exhaustion.
6. **[MCP Server Guide](mcp-server-guide.md)** — Setup for `@suzhe-ai/ai-pricing-mcp` & remote `https://suzhe.ai/mcp` across Claude Code, Cursor, Windsurf, and Google Antigravity.
7. **[Live JSON APIs](live-json-apis.md)** — Unauthenticated read-only endpoints (`/ai-status.json`, `/ai-catalog.json`, `/ai-qa.json`, `/llms.txt`) with `curl` and Python stdlib clients.
8. **[中文速查手册](zh-guide.md)** — 简体中文一站式速查：无海外信用卡官方合规原号直充、全球 AI 实时状态监测、免费在线 2FA TOTP 与多模型 Token 计费工具。

## CLI & Agent Integrations

Query live status, catalog stock, and offline 6-model token math without leaving your terminal or coding agent:

- **MCP Server (Node.js >= 18, zero deps):** `npx -y @suzhe-ai/ai-pricing-mcp` — see [MCP Server Guide](mcp-server-guide.md)
- **Python CLI & SDK (Python >= 3.9, stdlib only):** `pip install suzhe-ai-pricing` → `suzhe-ai status` / `suzhe-ai calc --input-tokens 5000 --output-tokens 2000 --runs 30`

## 中文速览（核心入口）

本开放文档站面向全球与中文开发者，长期维护 2026–2027 主流旗舰模型 Token 定价基准、跨区支付/报错工程排障手册、只读 MCP Server 配置以及免费公开 JSON 数据接口：

- 想快速核对 2026 年 12 月 **GPT-6 / Claude 5 / Gemini 4 / Grok Build** 最新 API 定价、272K 悬崖与 21.74% 缓存拐点：查看 [12 月 API 定价与缓存经济学](api-pricing-dec-2026.md) 或 [ChatGPT Pro 50X 算账指南](chatgpt-pro-50x-and-errors.md)。
- 遇到 Cloudflare 1020、Stripe 3DS2/AVS、Anthropic 余额、Google Veo 3/地区锁、OpenAI 手机/429、Grok 或 Cursor 报错：直接查阅 [23 项完整报错诊断分类表](error-codes-23-taxonomy.md) 与 [支付与报错工程排查手册](payment-errors-field-guide.md)。
- 需要中文无外币卡官方开通、实时状态与在线 2FA 工具指引：请移步 [简体中文速查手册](zh-guide.md) 或 [中文 GitHub Pages 计费与排障站](https://suzhe-ai.github.io/ai-subscription-billing-guide/)。

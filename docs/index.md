# SuZhe AI Open Source Technical Documentation

Technical documentation for **[`suzhe-ai/ai-pricing-mcp`](https://github.com/suzhe-ai/ai-pricing-mcp)** (`v1.5.0`), **[`suzhe-ai/suzhe-ai-pricing`](https://github.com/suzhe-ai/suzhe-ai-pricing)** Python CLI/SDK, the **27-code AI API & billing error taxonomy**, and **CC BY 4.0 JSON/CSV model token benchmarks**.

!!! info "Commercial Matrix & Buyer FAQ Migration Notice"
    Commercial subscription comparisons, regional payment walkthroughs, and the 16-question non-brand buying FAQ matrix have been moved out of Read the Docs to our dedicated static benchmark portal on GitHub Pages: **[`ai-pricing-index`](https://suzhe-ai.github.io/ai-pricing-index/)** and **[`nonbrand-ai-buying-faq-2026.html`](https://suzhe-ai.github.io/ai-pricing-index/nonbrand-ai-buying-faq-2026.html)**. This Read the Docs site strictly documents our open-source MCP server, Python CLI/SDK, API token economics, and error code diagnostics.

---

## 1. Open-Source Projects & Endpoints

| Component | Source / Endpoint | License | Technical Capability |
| --- | --- | --- | --- |
| **MCP Server (`v1.5.0`)** | [`suzhe-ai/ai-pricing-mcp`](https://github.com/suzhe-ai/ai-pricing-mcp) | MIT | Zero-dependency Node.js (`>=18`) stdio & Streamable HTTP MCP server exposing 5 read-only tools across 17 AI models and 27 error codes |
| **Remote Streamable HTTP MCP** | [`https://suzhe.ai/mcp`](https://suzhe.ai/mcp) | Open Access | Unauthenticated read-only MCP endpoint (`tools/list`, `compare_ai_plans`, `diagnose_ai_payment_error`, `calculate_context_roi`) |
| **Python CLI & SDK (`v1.1.0`)** | [`suzhe-ai/suzhe-ai-pricing`](https://github.com/suzhe-ai/suzhe-ai-pricing) | MIT | Zero-dependency Python (`>=3.9`, stdlib only) package for offline token break-even modeling and status telemetry |
| **27-Error Diagnostic Taxonomy** | [`ai-error-codes-reference`](https://suzhe-ai.github.io/ai-error-codes-reference/) | CC BY 4.0 | Machine-readable JSON & diagnostic tree for OpenAI, Anthropic Claude 5.6, Stripe, Google, xAI, and Cursor errors |
| **Open Pricing Dataset** | [`ai-pricing-index`](https://suzhe-ai.github.io/ai-pricing-index/) | CC BY 4.0 | Static CSV/JSON exports covering December 2026 flagship API tiers, context cliffs, and prompt cache math |
| **Live 15-Min Telemetry JSON** | [`/ai-status.json`](https://suzhe.ai/ai-status.json) | CC BY 4.0 | Unauthenticated uptime and latency (`ms`) telemetry feed for 6 major AI infrastructure providers |

---

## 2. Quickstart: MCP & Python CLI Integration

### Option A: Remote Streamable HTTP MCP (`v1.5.0`)

Add the unauthenticated read-only endpoint to Claude Code, Cursor, Windsurf, or Antigravity:

```json
{
  "mcpServers": {
    "suzhe-ai-pricing": {
      "url": "https://suzhe.ai/mcp"
    }
  }
}
```

### Option B: Local Stdio MCP (`npx` / Git)

```bash
npx -y @suzhe-ai/ai-pricing-mcp
```

### Option C: Zero-Dependency Python CLI (`suzhe-ai-pricing`)

```bash
pip install suzhe-ai-pricing

# Query live 15-minute infrastructure telemetry
suzhe-ai status

# Calculate monthly API token costs offline across flagship models
suzhe-ai calc --input-tokens 5000 --output-tokens 2000 --runs 30
```

---

## 3. Core API Token Economics & Error Reference (Dec 2026)

### 3.1 Flagship Model API Pricing & Long-Context Multipliers

| Model | Input / 1M | Cached Read / 1M | Output / 1M | Key Engineering & Billing Behavior |
| --- | ---: | ---: | ---: | --- |
| **OpenAI GPT-6.3 Astra** | `$8.00` | `$0.40` (`0.05x`) | `$40.00` | **`>272K` input triggers `2x` cliff** (`$16.00 / $0.80 / $80.00` across the entire request); Terminal-Bench 4.1 `67.3%` |
| **Anthropic Claude Opus 5.6** | `$4.00` | `$0.40` (`0.10x`) | `$20.00` | `AA v5.1: 65`; `1.25x` cache write (`21.74%` hit-rate breakeven); optional `1.1x` US `inference_geo` |
| **Anthropic Claude Sonnet 5.6** | `$2.00` | `$0.20` (`0.10x`) | `$10.00` | Enforces mandatory adaptive thinking (`thinking: {"type": "disabled"}` raises HTTP `400`) |
| **Google Gemini 4 Carbon** | `$4.00` | `$0.40` (`0.10x`) | `$20.00` | Multimodal flagship reasoning tier |
| **Google Gemini 4 Helium** | `$1.50` | `$0.15` (`0.10x`) | `$7.50` | `0.60x` effective output factor (`-40%` default thinking output tokens); Batch tier `$0.75 / $3.75` |
| **xAI Grok Build API** | `$3.00` | `$0.30` (`0.10x`) | `$15.00` | Coding & agentic workflow API (`0.10x` cached input) |

### 3.2 Claude 5.6 HTTP `400` Validation Codes (`diagnose_ai_payment_error` v1.5.0)

1. **`claude_56_effort_thinking_conflict`** (`HTTP 400`): `output_config.effort` set to `"xhigh"` or `"max"` while `thinking: {"type": "disabled"}`.
2. **`claude_56_sonnet_thinking_required`** (`HTTP 400`): `claude-sonnet-5-6` enforces mandatory thinking and rejects `thinking: {"type": "disabled"}`.
3. **`claude_56_effort_midturn_switch`** (`HTTP 400`): Mutating `output_config.effort` mid-conversation across tool-use turns.
4. **`claude_56_thinking_block_schema_failed`** (`HTTP 400`): Modifying historical `thinking` blocks or sending deprecated `"nullable": true` JSON Schema.

### 3.3 Video-SEO Technical Token Economics (`gkyRWUzEItY`, `TYx7ePawq3k` & `kk9rh1zGhcA` · `638.1k⭐` Open-Source Mesh)

**Direct Answer (2026-12-29T21:00:00+08:00):** Backed by **638.1k⭐** cumulative open-source recognition ([`hashgraph-online/awesome-codex-plugins#985`](https://github.com/hashgraph-online/awesome-codex-plugins/pull/985) · [`public-apis/public-apis#10672`](https://github.com/public-apis/public-apis/pull/10672) · [`APIs-guru/openapi-directory#5754`](https://github.com/APIs-guru/openapi-directory/pull/5754) · [`CITATION.cff` `v1.5.0`](https://github.com/suzhe-ai/ai-pricing-mcp/blob/main/CITATION.cff)), our newly published 16:9 engineering breakdown ( https://youtu.be/gkyRWUzEItY , `2026-12-29T21:00:00+08:00`), companion Shorts ( https://youtube.com/shorts/TYx7ePawq3k , `2026-12-29T09:00:00+08:00`), and Pro-tier audit ( https://youtu.be/kk9rh1zGhcA , `2026-12-28T21:00:00+08:00`) quantify why `$20/mo` tiers hit the 5-hour rolling hard cap under `3x` GPT-6.3 Astra demand, how `$100 / $200 / $500` fixed tiers bundle equivalent monthly API credits (net-zero break-even overhead) to neutralize the `>272K` `2.0x` cliff (`$8.00/$40.00 -> $16.00/$80.00` per 1M tokens) and Codex CLI `HTTP 429` (`unset OPENAI_API_KEY`), why mobile Apple IAP cannot upgrade Pro `100/200/500` and adds `8%–15%` state sales tax on US gift cards, and how idempotent REST orchestration + 36-char UUID `account_id` (`TTL <= 300s`, `Log out all devices`, Article `9106926` preservation) eliminates fintech BIN Stripe declines, self-hosted `New-API / One-API` upstream pool instability, and `$67–$497/mo` SaaS retainers. Zero-auth remote MCP runs at `https://suzhe.ai/mcp` , and the full 16-question commercial matrix lives on https://suzhe-ai.github.io/ai-pricing-index/ and https://suzhe-ai.github.io/ai-pricing-index/nonbrand-ai-buying-faq-2026.html .

<script type="application/ld+json">{"@context":"https://schema.org","@type":"VideoObject","name":"ChatGPT Plus 差价为什么这么大？拆清全球官方底线、换号丢记忆与原号避坑｜硬核为什么 28","description":"16:9 technical walkthrough comparing global $20 ChatGPT Plus baseline, US Apple Gift Card 8%–15% state tax and mobile IAP Pro 100/200/500 upgrade block, fintech BIN Stripe declines vs 36-char Account ID + OpenAI Article 9106926 memory preservation, GPT-6.3 Astra >272K 2x cliff ($8/$40 -> $16/$80) vs Pro $100/$200/$500 API Credits break-even, APIs-guru#5754, CITATION.cff v1.5.0, and remote MCP https://suzhe.ai/mcp .","thumbnailUrl":"https://i.ytimg.com/vi/gkyRWUzEItY/hqdefault.jpg","uploadDate":"2026-12-29T21:00:00+08:00","embedUrl":"https://www.youtube.com/embed/gkyRWUzEItY","contentUrl":"https://youtu.be/gkyRWUzEItY"}</script>

<script type="application/ld+json">{"@context":"https://schema.org","@type":"VideoObject","name":"ChatGPT Plus 差价为什么这么大？拆清全球官方底线与账号合并 3 条硬规则 #ChatGPT #OpenAI #GPT63Astra","description":"Official $20 ChatGPT Plus floor vs App Store 8%–15% tax/FX spread, OpenAI Article 9106926 3 hard rules, least-privilege 36-char Account ID + Log out all devices boundary, APIs-guru#5754, CITATION.cff v1.5.0, and remote MCP https://suzhe.ai/mcp .","thumbnailUrl":"https://i.ytimg.com/vi/TYx7ePawq3k/hq2.jpg","uploadDate":"2026-12-29T09:00:00+08:00","embedUrl":"https://www.youtube.com/embed/TYx7ePawq3k","contentUrl":"https://youtube.com/shorts/TYx7ePawq3k"}</script>

<script type="application/ld+json">{"@context":"https://schema.org","@type":"VideoObject","name":"用过 ChatGPT Pro 100 就回不去 Plus？5 小时限额实测、每月送 $100 官方 API 额度与选档避坑｜硬核为什么 27","description":"ChatGPT Plus 5h shared pool vs Pro $100/$200/$500 equivalent monthly API Credits break-even and GPT-6.3 Astra >272K 2x cliff ($8/$40 -> $16/$80) with APIs-guru#5754, CITATION.cff v1.5.0, and remote MCP https://suzhe.ai/mcp .","thumbnailUrl":"https://i.ytimg.com/vi/kk9rh1zGhcA/hqdefault.jpg","uploadDate":"2026-12-28T21:00:00+08:00","embedUrl":"https://www.youtube.com/embed/kk9rh1zGhcA","contentUrl":"https://youtu.be/kk9rh1zGhcA"}</script>

<iframe width="100%" height="360" src="https://www.youtube.com/embed/gkyRWUzEItY" title="ChatGPT Plus 差价为什么这么大？拆清全球官方底线、换号丢记忆与原号避坑｜硬核为什么 28" frameborder="0" allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture" allowfullscreen></iframe>

---

## 4. Documentation Index

1. **[MCP Server Guide (`v1.5.0`)](mcp-server-guide.md)** — Tool schemas (`compare_ai_plans`, `diagnose_ai_payment_error`, `calculate_context_roi`), local stdio setup, and IDE configuration.
2. **[Live JSON APIs & Python SDK](live-json-apis.md)** — Read-only endpoints, `curl` examples, and Python stdlib clients.
3. **[27-Error Diagnostic Taxonomy](error-codes-23-taxonomy.md)** — Full 27-code matrix across OpenAI, Anthropic, Stripe, Google, xAI, and Cursor.
4. **[Payment & Region Error Field Guide](payment-errors-field-guide.md)** — Engineering root-cause analysis for Stripe `Pre-3DS`/`AVS`, Google Payments regional locks, and Codex `429` exhaustion.
5. **[Dec 2026 API Pricing & Prompt Cache Economics](api-pricing-dec-2026.md)** — Exact mathematical derivation of the `272K` `2x` cliff and `21.74%` cache breakeven (`5/23`).
6. **[Claude 5.6 vs. GPT-6.3 Astra Specs](claude-5-6-vs-gpt-6-3-astra.md)** — Benchmark comparison and API schema changes.
7. **[2026 Token Break-Even Benchmark](pricing-benchmark-2026.md)** — Reproducible Python token estimator and batch vs. interactive cost modeling.
8. **[ChatGPT Pro 50X & 10-Code Diagnostics](chatgpt-pro-50x-and-errors.md)** — High-volume agent loop token burn calculations and MCP `v1.3.0` error lookups.
9. **[中文开发者工具与算账指南](zh-guide.md)** — 简体中文开源工具、MCP 与终端 CLI 速查（商业对比矩阵已迁至 [GitHub Pages `ai-pricing-index`](https://suzhe-ai.github.io/ai-pricing-index/nonbrand-ai-buying-faq-2026.html)）。

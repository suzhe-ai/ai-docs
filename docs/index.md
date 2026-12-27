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

### Regional Field Guides & Multilingual Mirrors (JA / zh-TW / KO / ES / RU / EN)

| Region / Language | Canonical Indexable Guide (`suzhe.ai`) | Telegra.ph Community Mirror (HTTP 200) |
| --- | --- | --- |
| **Japan (`ja`)** | [suzhe.ai/ja/no-credit-card-ai](https://suzhe.ai/ja/no-credit-card-ai) · [suzhe.ai/gpt](https://suzhe.ai/gpt) | [クレジットカードなし ChatGPT Plus / Pro・Codex 2027 比較＆決済ガイド](https://telegra.ph/%E3%82%AF%E3%83%AC%E3%82%B8%E3%83%83%E3%83%88%E3%82%AB%E3%83%BC%E3%83%89%E3%81%AA%E3%81%97-ChatGPT-Plus--ProCodex-2027-%E6%AF%94%E8%BC%83%E6%B1%BA%E6%B8%88%E3%82%AC%E3%82%A4%E3%83%89-12-27) |
| **Taiwan / Hong Kong (`zh-TW`)** | [suzhe.ai/no-credit-card-ai](https://suzhe.ai/no-credit-card-ai) · [suzhe.ai/agent](https://suzhe.ai/agent) | [2027 台灣香港無海外信用卡訂閱 ChatGPT Plus / Pro 與 Codex 272K 成本實測](https://telegra.ph/2027-%E5%8F%B0%E7%81%A3%E9%A6%99%E6%B8%AF%E7%84%A1%E6%B5%B7%E5%A4%96%E4%BF%A1%E7%94%A8%E5%8D%A1%E8%A8%82%E9%96%B1-ChatGPT-Plus--Pro-%E8%88%87-Codex-272K-%E6%88%90%E6%9C%AC%E5%AF%A6%E6%B8%AC-12-27) |
| **Korea (`ko`)** | [suzhe.ai/ko/no-credit-card-ai](https://suzhe.ai/ko/no-credit-card-ai) · [suzhe.ai/en/ai-cost-calculator](https://suzhe.ai/en/ai-cost-calculator) | [해외 신용카드 없이 ChatGPT Plus / Pro · Codex 2027 결제 및 272K 비용 실측 가이드](https://telegra.ph/%ED%95%B4%EC%99%B8-%EC%8B%A0%EC%9A%A9%EC%B9%B4%EB%93%9C-%EC%97%86%EC%9D%B4-ChatGPT-Plus--Pro--Codex-2027-%EA%B2%B0%EC%A0%9C-%EB%B0%8F-272K-%EB%B9%84%EC%9A%A9-%EC%8B%A4%EC%B8%A1-%EA%B0%80%EC%9D%B4%EB%93%9C-12-27) |
| **LATAM / Spain (`es`)** | [suzhe.ai/en/no-credit-card-ai](https://suzhe.ai/en/no-credit-card-ai) · [suzhe.ai/gpt](https://suzhe.ai/gpt) | [Guía 2027: ChatGPT Plus / Pro y Codex sin Tarjeta Internacional (USDT BEP20 +0.5 y Fix 429)](https://telegra.ph/Gu%C3%ADa-2027-C%C3%B3mo-Pagar-ChatGPT-Plus--Pro-y-Codex-sin-Tarjeta-Internacional-USDT-BEP20-05-y-Fix-Error-429-12-27) |
| **Russia / CIS (`ru`)** | [suzhe.ai/ru/chatgpt-russia-payment](https://suzhe.ai/ru/chatgpt-russia-payment) | [СБП → USDT BEP20 (+0.5 USDT) & White-Label API](https://telegra.ph/Oplata-ChatGPT-Plus-i-Pro-10X20X50X-iz-Rossii-2026-SBP--USDT-BEP20-05-USDT-bufer-Article-9106926-i-White-Label-API-agent-12-26) |

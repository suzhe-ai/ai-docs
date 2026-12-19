# `@suzhe-ai/ai-pricing-mcp` v1.1.0 — MCP Server Guide

**Package:** `@suzhe-ai/ai-pricing-mcp` · **Version:** `1.1.0` · **MCP Registry ID:** `io.github.suzhe-ai/ai-pricing-mcp`  
**Repository:** [github.com/suzhe-ai/ai-pricing-mcp](https://github.com/suzhe-ai/ai-pricing-mcp) · **Glama Listing:** [glama.ai/mcp/servers/suzhe-ai/ai-pricing-mcp](https://glama.ai/mcp/servers/suzhe-ai/ai-pricing-mcp)  
**Interactive Config Builder:** [suzhe.ai/en/mcp-config-generator](https://suzhe.ai/en/mcp-config-generator)

`@suzhe-ai/ai-pricing-mcp` is a **zero-dependency, 100% read-only Model Context Protocol (MCP)** stdio server built on Node.js (`>= 18`). It lets coding agents compare 2026 subscription vs. raw API burn, check 15-minute OpenAI/Anthropic/Cursor/Gemini/Grok/Stripe health telemetry, and query live Schema.org stock without API keys or disk writes.

---

## 1. Installation Options

=== "Zero-Install Remote HTTP (Fastest)"

    Connect directly to our public, read-only, zero-auth Streamable HTTP endpoint (`https://suzhe.ai/mcp`) with zero local dependencies:

    ```bash
    claude mcp add --transport http suzhe-ai https://suzhe.ai/mcp
    ```

    Or paste into `mcp.json`:

    ```json
    {
      "mcpServers": {
        "suzhe-ai": {
          "type": "http",
          "url": "https://suzhe.ai/mcp"
        }
      }
    }
    ```

=== "npx (Local Stdio)"

    ```bash
    npx -y @suzhe-ai/ai-pricing-mcp
    ```

=== "From Source (Node.js >= 18)"

    ```bash
    git clone https://github.com/suzhe-ai/ai-pricing-mcp.git
    cd ai-pricing-mcp
    npm test
    node ./bin/server.mjs
    ```

=== "Docker (Isolated Stdio)"

    ```bash
    git clone https://github.com/suzhe-ai/ai-pricing-mcp.git
    cd ai-pricing-mcp
    docker build -t suzhe-ai-pricing-mcp .
    docker run -i --rm suzhe-ai-pricing-mcp
    ```

---

## 2. Client `mcp.json` Configurations

Need a customized snippet for your IDE or proxy environment? Use the web generator at [suzhe.ai/en/mcp-config-generator](https://suzhe.ai/en/mcp-config-generator).

### Claude Code (`~/.claude.json` or `.mcp.json`)

```json
{
  "mcpServers": {
    "suzhe-ai-pricing": {
      "command": "npx",
      "args": ["-y", "@suzhe-ai/ai-pricing-mcp"]
    }
  }
}
```

### Cursor (`.cursor/mcp.json`)

```json
{
  "mcpServers": {
    "suzhe-ai-pricing": {
      "command": "npx",
      "args": ["-y", "@suzhe-ai/ai-pricing-mcp"]
    }
  }
}
```

### Windsurf (`~/.codeium/windsurf/mcp_config.json`)

```json
{
  "mcpServers": {
    "suzhe-ai-pricing": {
      "command": "npx",
      "args": ["-y", "@suzhe-ai/ai-pricing-mcp"]
    }
  }
}
```

### Google Antigravity (`mcp_config.json`)

```json
{
  "mcpServers": {
    "suzhe-ai-pricing": {
      "command": "node",
      "args": ["/path/to/ai-pricing-mcp/bin/server.mjs"]
    }
  }
}
```

!!! tip "Running Behind an HTTP Proxy"
    When using a local corporate or VPN proxy, add an `"env"` block inside the server entry with `"HTTPS_PROXY": "http://127.0.0.1:7890"` (or your local proxy port).

---

## 3. Read-Only MCP Tool Contract (JSON-RPC 2.0 / `stdio`)

Protocol version: `2024-11-05` · Capabilities: `{ "tools": {} }`

### Tool 1: `compare_ai_plans`

Estimates monthly pay-as-you-go API token burn against official retail tiers and live direct-to-account pricing.

- **Arguments:**
  - `workload` (`string`, required): enum `["daily", "code", "deep", "video"]`
  - `daily_tasks` (`number`, required): integer `1..500`
- **Sample Response Payload:**

```json
{
  "workload": "code",
  "daily_tasks": 120,
  "estimated_monthly_tokens_million": 42.84,
  "estimated_raw_api_usd": 232.2,
  "official_retail_usd": 200,
  "recommended_sku": "gpt_pro_5x_660",
  "suzhe_direct_cny": 675,
  "suzhe_direct_est_usd": 93.15,
  "estimated_savings_pct": 60,
  "interactive_calculator": "https://suzhe.ai/en/ai-cost-calculator#m=code&n=120&c=USD",
  "live_store": "https://suzhe.ai/store"
}
```

### Tool 2: `check_ai_service_status`

Queries `https://suzhe.ai/ai-status.json` for 15-minute operational status, latency (`ms`), 48-slot uptime percentage, and active incident notes.

- **Arguments:**
  - `service` (`string`, optional): filter by `openai`, `anthropic`, `cursor`, `gemini`, `grok`, or `stripe`
- **Sample Response Payload:**

```json
{
  "overall": "operational",
  "generatedAtUtc": "2026-12-19T14:48:30Z",
  "radarUrl": "https://suzhe.ai/en/ai-status",
  "services": [
    {
      "id": "openai",
      "name": "OpenAI (ChatGPT & Codex)",
      "status": "operational",
      "latencyMs": 225,
      "uptimePct": 100.0,
      "incidents": []
    }
  ]
}
```

### Tool 3: `get_live_ai_catalog`

Queries `https://suzhe.ai/ai-catalog.json` (Schema.org `OfferCatalog`) and returns real-time pricing and stock status.

- **Arguments:**
  - `query` (`string`, optional): case-insensitive keyword filter (`chatgpt`, `veo3`, `gemini`, `grok`, `codex`)
  - `in_stock_only` (`boolean`, optional): return only `InStock` SKUs

---

## 4. Security & Privacy Architecture

- **Zero third-party npm packages** — uses only Node.js built-in `node:readline` and native `fetch`.
- **100% read-only** — performs only unauthenticated HTTPS `GET` requests to public JSON files on `suzhe.ai`.
- **Zero local state** — no credentials, no environment secrets, no telemetry, and no writes to local disk.
- **Offline fallback** — `compare_ai_plans` works even without outbound network access.

---

## 中文配置说明

`@suzhe-ai/ai-pricing-mcp`（`v1.1.0`）是零第三方依赖的只读 MCP 服务，支持在 Claude Code、Cursor、Windsurf 与 Google Antigravity 中直接查询 2026 订阅与 API 账单对比、六大 AI 服务 15 分钟健康状态以及实时商品库存。需要按客户端一键生成配置代码，可直接打开 [MCP 配置生成器](https://suzhe.ai/en/mcp-config-generator) 或阅读 [公开 JSON 接口文档](live-json-apis.md)。

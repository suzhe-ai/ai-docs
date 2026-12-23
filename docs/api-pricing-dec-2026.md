# December 2026 Authoritative AI API Pricing & Prompt Cache Economics

**Verified Revision:** `2026-12-23` · **License:** [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)  
**Canonical Interactive Tools:** [AI API Pricing & Batch Calculator](https://suzhe.ai/en/ai-api-pricing) · [Direct Top-Up (`/gpt`)](https://suzhe.ai/gpt?utm_source=readthedocs&utm_medium=api_pricing_top&utm_campaign=wo_s4_20261223) · [White-Label Reseller API (`/agent`)](https://suzhe.ai/agent?utm_source=readthedocs&utm_medium=api_pricing_top&utm_campaign=wo_s4_20261223) · [Claude 5.6 vs. GPT-6.3 Astra](claude-5-6-vs-gpt-6-3-astra.md) · [Open AI Pricing Index (CC BY 4.0)](https://suzhe-ai.github.io/ai-pricing-index/)

## Answer-First: Capped Subscriptions (`/gpt`) & White-Label Reseller API (`/agent`) vs. GPT-6.3 Astra `272K` `2x` Cliff

**Direct Answer (SuZhe AI · 1 Year Stable Operation):** When coding agent loops push **GPT-6.3 Astra** past **`272,000` input tokens**, metered rates jump **`2x`** across the entire call from `$8.00 / $40.00` to **`$16.00 / $80.00`** per 1M tokens (`$679.68–$8,294.40/mo` at 120 daily calls). Individual engineers cap monthly spend via 1–3 minute passwordless Session recharge on their own account (**[suzhe.ai/gpt](https://suzhe.ai/gpt?utm_source=readthedocs&utm_medium=api_pricing_top&utm_campaign=wo_s4_20261223)**), while resellers and SaaS teams access wholesale tiers and a **Zero-Brand Activation Page + REST API** via **[suzhe.ai/agent](https://suzhe.ai/agent?utm_source=readthedocs&utm_medium=api_pricing_top&utm_campaign=wo_s4_20261223)** (`¥29.99` permanent).

### Subscription & Reseller Wholesale Matrix vs. `>272K` Metered API

| Tier / Route | Official / Metered Baseline | Direct Top-Up (`/gpt`) | Reseller Wholesale (`/agent`) | Break-Even & Integration Notes |
| --- | ---: | ---: | ---: | --- |
| **ChatGPT Plus (1 Month)** | `$20 / mo` | **`¥119`** | **`¥115`** | **3x GPT-6.3 Astra** quota + **GPT-Live-1.2** video; preserves Memory/Projects (Article 9106926) |
| **ChatGPT Pro 10X** | `$100 / mo` | **`¥675`** | **`¥650`** | Removes Plus 5h shared sliding window bottleneck for daily **Codex CLI** |
| **ChatGPT Pro 20X** | `$200 / mo` | **`¥1,070`** | **`¥1,050`** | **24h Codex Persistent Mode** + native audio/video vs. `$679+` standard Astra API |
| **ChatGPT Pro 50X** | `$500 / mo` | **`¥3,200`** | **`¥3,150`** | Multi-agent Persistent pool (`300+` tasks/day) vs. `$8,294.40/mo` over-cliff API |
| **White-Label Reseller API (`/agent`)** | Custom upstream infra | **`¥29.99`** permanent | Wholesale rates above | **Zero-Brand Activation Page** (no SuZhe AI logo) + automated REST API fulfillment |
| **GPT-6.3 Astra `>272K` API** | `$8.00 / $40.00` (`<=272K`) | **`$16.00 / $80.00`** (`>272K` **2x**) | Flat-rate pools cap cliff | Quadratic context growth hits `272K` ~step 30; migrate heavy interactive turns to Pro |

### Video-SEO Technical Walkthroughs (YouTube · Linked to `/gpt` & `/agent`)

<div class="video-grid" style="display:grid;grid-template-columns:repeat(auto-fit,minmax(260px,1fr));gap:16px;margin:16px 0;">
  <div>
    <p><strong>1. Skydive Windows Plus 1h Weekly &amp; 3 Quota Traps (H21)</strong> (<a href="https://youtu.be/HFa6MEQBBns">Watch on YouTube</a>)</p>
    <iframe width="100%" height="205" src="https://www.youtube.com/embed/HFa6MEQBBns" title="Skydive Windows Plus Weekly Quota Traps (H21)" frameborder="0" allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture" allowfullscreen></iframe>
  </div>
  <div>
    <p><strong>2. GPT-Live-1.2 Full-Duplex Video &amp; Shared Pool Audit (H20)</strong> (<a href="https://youtu.be/7BRZ01Z_Lpg">Watch on YouTube</a>)</p>
    <iframe width="100%" height="205" src="https://www.youtube.com/embed/7BRZ01Z_Lpg" title="GPT-Live-1.2 Full-Duplex Video and Shared Quota Pool (H20)" frameborder="0" allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture" allowfullscreen></iframe>
  </div>
  <div>
    <p><strong>3. GPT-6.3 Astra 24h Codex Persistent Mode &amp; Pro 10X/20X (H15)</strong> (<a href="https://youtu.be/PsV1B_csb-Q">Watch on YouTube</a>)</p>
    <iframe width="100%" height="205" src="https://www.youtube.com/embed/PsV1B_csb-Q" title="GPT-6.3 Astra 24h Codex Persistent Mode (H15)" frameborder="0" allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture" allowfullscreen></iframe>
  </div>
</div>

This engineering reference consolidates verified **December 22, 2026** metered API rates across **OpenAI GPT-6**, **Anthropic Claude 5.6 & 5.5**, **Google Gemini 4**, and **xAI Grok Build**, along with exact breakeven formulas for **272K long-context cliffs**, **Anthropic `1.25x` prompt cache writes (`21.74%` breakeven)**, **US-only `inference_geo` (`1.1x`)**, **Gemini Helium `-40%` thinking output & 50% Batch**, and the scheduled **January 1, 2027 `Gemini 3.8 Flash` 2x rate hike**.

---

## 1. Master API Rate Matrix (USD per 1M Tokens · Dec 20, 2026)

| Vendor & Model | Standard Input | Cached Input Read | Standard Output | Batch / Async (`50%` off) | Key Pricing Mechanics & Engineering Notes |
| --- | ---: | ---: | ---: | ---: | --- |
| **OpenAI GPT-6.3 Astra** | `$8.00` | `$0.40` (`-95%`) | `$40.00` | `$4.00 / $20.00` | Flagship reasoning & Codex engine; **2x cliff (`$16/$80`) above `272K` input tokens** |
| **OpenAI GPT-6.2 Sol** | `$2.00` | `$0.10` (`-95%`) | `$10.00` | `$1.00 / $5.00` | Balanced daily engineering & agent routing workhorse |
| **OpenAI GPT-6.1 Terra** | `$1.00` | `$0.10` (`-90%`) | `$5.00` | `$0.50 / $2.50` | Fast structured extraction, tool validation, and low-latency triage |
| **OpenAI GPT-6 Luna** | `$0.10` | `$0.01` (`-90%`) | `$0.50` | `$0.05 / $0.25` | High-volume classification, routing pre-filters, and bulk tagging |
| **Anthropic Claude Opus 5.6** | `$4.00` | `$0.40` (`-90%`) | `$20.00` | `$2.00 / $10.00` | **AA v5.1: 65**; Holiday `2x` bump (Dec 21–Jan 3); `1.25x` write (`21.74%` breakeven); `1.1x` US geo |
| **Anthropic Claude Sonnet 5.6** | `$2.00` | `$0.20` (`-90%`) | `$10.00` | `$1.00 / $5.00` | Free-tier default; **mandatory thinking**; denser tool calls (`~10%` higher spend at default `effort`) |
| **Anthropic Claude Fable 5.2** | `$8.00` | `$0.80` (`-90%`) | `$40.00` | `$4.00 / $20.00` | Flagship Claude 5 tier; **`1.25x` cache write (`21.74%` breakeven)**; **`1.1x` US `inference_geo`** |
| **Anthropic Claude Opus 5.5** | `$4.00` | `$0.40` (`-90%`) | `$20.00` | `$2.00 / $10.00` | **73% lower** than legacy Opus 4.5 (`$15/$75`); `1.25x` cache write; `1.1x` US `inference_geo` |
| **Anthropic Claude Sonnet 5.5** | `$2.00` | `$0.20` (`-90%`) | `$10.00` | `$1.00 / $5.00` | **33% lower** than legacy Sonnet 4.5 (`$3/$15`); primary Claude Code workhorse |
| **Anthropic Claude Haiku 5.5** | `$0.10` | `$0.01` (`-90%`) | `$0.50` | `$0.05 / $0.25` | Ultra-low-latency summarization, lint checks, and sub-agent dispatch |
| **Google Gemini 4 Carbon** | `$4.00` | `$0.40` (`-90%`) | `$20.00` | `$2.00 / $10.00` | High-capacity multimodal flagship (effective Dec 1, 2026) |
| **Google Gemini 4 Neon** | `$3.00` | `$0.30` (`-90%`) | `$15.00` | `$1.50 / $7.50` | Dedicated software engineering, code generation, and repository refactor tier |
| **Google Gemini Helium** | `$1.50` | `$0.15` (`-90%`) | `$7.50` (`0.60x` eff.) | `$0.75 / $3.75` | Replaces Gemini 4 Hydrogen; **`-40%` default thinking output tokens** at matched quality |
| **Google Gemini 3.8 Flash** | `$0.75` | `$0.075` (`-90%`) | `$3.75` | `$0.375 / $1.875` | **Doubles to `$1.50 / $7.50` on January 1, 2027** — migrate async jobs to Helium Batch |
| **xAI Grok Build API** | `$3.00` | `$0.30` (`-90%`) | `$15.00` | `$1.50 / $7.50` | Coding & real-time X search API; pairs with X consumer plans (`$8 / $30 / $100 / $200`) |

---

## 2. Four Hidden Billing Multipliers Engineers Must Model

### 2.1 OpenAI GPT-6.3 Astra `272K` Long-Context `2x` Cliff

GPT-6.3 Astra's base rate (`$8.00` input / `$0.40` cached / `$40.00` output per 1M tokens) applies only when total prompt input remains at or below **`272,000` tokens**. Crossing `272,000` input tokens triggers an immediate **`2x` full-request surcharge**:

| Context Bucket | Input / 1M | Cached Read / 1M | Output / 1M | Typical Trigger |
| --- | ---: | ---: | ---: | --- |
| `<= 272,000` input tokens | `$8.00` | `$0.40` | `$40.00` | Normal PR diffs, scoped file packs, compacted threads |
| `> 272,000` input tokens | `$16.00` | `$0.80` | `$80.00` | Unpruned monorepo dumps, multi-hour agent histories |

**Mitigation:** Enforce automatic prompt compaction below `240K` tokens in metered pipelines, or run unbounded interactive sessions inside flat-rate **ChatGPT Pro 20X (`$200/mo`)** or **ChatGPT Pro 50X (`$500/mo`)** pools. Model your exact context profile interactively at [suzhe.ai/en/ai-context-window-calculator](https://suzhe.ai/en/ai-context-window-calculator).

### 2.2 Anthropic Claude 5 Prompt Cache `21.74%` Breakeven Math

Anthropic bills 5-minute prompt cache writes at **`1.25x`** base input price and cache reads at **`0.10x`** base input price. For a workload with cache hit rate $h \in [0, 1]$:

```text
Effective Input Multiplier M(h) = (1 - h) * 1.25 + h * 0.10 = 1.25 - 1.15 * h
Breakeven Condition M(h) = 1.00  ==>  h = 0.25 / 1.15 = 5 / 23 = 21.739% (~21.74%)
```

| Cache Hit Rate (`h`) | Effective Input Multiplier `M(h)` | Net Input Impact vs. Uncached | Verdict |
| ---: | ---: | ---: | --- |
| `0%` (all writes) | `1.250x` | `+25.0%` cost penalty | **Negative ROI — disable caching** |
| `15%` | `1.078x` | `+7.8%` cost penalty | **Negative ROI — disable caching** |
| **`21.74%`** | **`1.000x`** | **`0.0%` exact breakeven** | Neutral threshold |
| `50%` | `0.675x` | `-32.5%` input savings | Positive ROI |
| `70%` | `0.445x` | `-55.5%` input savings | Strong ROI (typical coding agent) |
| `90%` | `0.215x` | `-78.5%` input savings | Maximum prefix reuse |

### 2.3 Anthropic US-Only `inference_geo` (`1.1x` Surcharge)

Pinning Anthropic Claude 5 workloads (`Fable 5.2`, `Opus 5.5`, `Sonnet 5.5`, `Haiku 5.5`) to US-only compute via `inference_geo` applies a **`1.1x` (`+10%`)** multiplier across input, cache, and output tokens:

- **Claude Fable 5.2 (US geo):** `$8.80` input / `$44.00` output per 1M tokens.
- **Claude Opus 5.5 (US geo):** `$4.40` input / `$22.00` output per 1M tokens.
- **Claude Sonnet 5.5 (US geo):** `$2.20` input / `$11.00` output per 1M tokens.

Enable `inference_geo` strictly for workloads with explicit US data-residency compliance requirements; otherwise default to global routing.

### 2.4 Google Gemini Helium `-40%` Output & Jan 1, 2027 `Gemini 3.8 Flash` `2x` Hike

!!! warning "Action Required Before January 1, 2027"
    **Gemini 3.8 Flash** promotional API pricing (`$0.75` input / `$3.75` output) doubles on **January 1, 2027** to **`$1.50` input / `$7.50` output** per 1M tokens. At that rate, Flash costs the same per token as **Gemini Helium Standard** while emitting significantly more reasoning tokens. Migrate offline pipelines now to **Gemini Helium Batch (`$0.75 / $3.75` + `-40%` fewer default thinking output tokens)** for an effective output rate equivalent to `$2.25 / 1M` raw reasoning tokens.

---

## 3. Worked 30-Day Bill Comparison (Interactive Coding vs. High-Context Agent)

Comparing **120 daily calls** (`3,600` calls/month), **3,000 raw output tokens/call**, global routing (`us_geo_only = false`):

| Scenario | Avg Input / Call | Cache Hit Rate | GPT-6.3 Astra | Claude Fable 5.2 | Claude Sonnet 5.5 | Gemini Helium Std (`-40%` out) | Gemini Helium Batch | Optimal Stack |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- |
| **Standard IDE Agent** | `20,000` | `60%` | `$679.68` | `$754.56` | `$188.64` | `$98.28` | `$49.14` | **ChatGPT Pro 20X (`$200`) / Claude Max + Helium Batch** |
| **Low-Hit Fragmented Prompts** | `20,000` | `10%` | `$953.28` | `$1,085.76` | `$271.44` | `$146.88` | `$73.44` | **Disable Claude cache (`<21.74%`)** or use flat-rate Pro |
| **Over-Cliff Monorepo Prompt** | `300,000` | `60%` | **`$8,294.40`** (`2x` cliff!) | `$5,270.40` | `$1,317.60` | `$793.80` | `$396.90` | **Compact `<272K` immediately + Pro 50X (`$500`) / Helium Batch** |

---

## 4. Programmatic Query via Remote MCP (`v1.4.0` Spec)

Compute exact 30-day bills—including automatic `>272K` cliff flags and `<21.74%` negative cache ROI alerts—directly from Claude Code, Cursor, Windsurf, or Antigravity via `calculate_context_cache_roi` on `https://suzhe.ai/mcp`:

```json
{
  "jsonrpc": "2.0",
  "id": 10,
  "method": "tools/call",
  "params": {
    "name": "calculate_context_cache_roi",
    "arguments": {
      "avg_input_tokens": 280000,
      "avg_output_tokens": 3000,
      "daily_calls": 100,
      "cache_hit_rate": 0.15,
      "us_geo_only": true
    }
  }
}
```

Explore live side-by-side benchmarks and datasets across the SuZhe AI open network:

- **Main Interactive API Pricing Calculator:** [suzhe.ai/en/ai-api-pricing](https://suzhe.ai/en/ai-api-pricing)
- **Head-to-Head Model Guide:** [suzhe.ai/en/claude-5-vs-gpt-6-vs-gemini-4](https://suzhe.ai/en/claude-5-vs-gpt-6-vs-gemini-4)
- **Context Window & Cache ROI Tool:** [suzhe.ai/en/ai-context-window-calculator](https://suzhe.ai/en/ai-context-window-calculator)
- **CC BY 4.0 Open Pricing Dataset (JSON/CSV):** [suzhe-ai.github.io/ai-pricing-index/](https://suzhe-ai.github.io/ai-pricing-index/)
- **Chinese API Pricing & Cache Guide:** [suzhe-ai.github.io/ai-subscription-billing-guide/api-pricing-2026.html](https://suzhe-ai.github.io/ai-subscription-billing-guide/api-pricing-2026.html)

---

## 中文核心摘要（2026-12-20）

- **OpenAI GPT-6**：`GPT-6.3 Astra` `$8/$0.40/$40`（单次输入超 **`272K` 触发 2 倍悬崖**至 `$16/$80`）、`6.2 Sol` `$2/$10`、`6.1 Terra` `$1/$5`、`6 Luna` `$0.10/$0.50`。
- **Anthropic Claude 5**：`Fable 5.2` `$8/$40`、`Opus 5.5` `$4/$20`（较 4.5 降 73%）、`Sonnet 5.5` `$2/$10`（降 33%）、`Haiku 5.5` `$0.10/$0.50`；缓存写入 `1.25x`、读取 `0.10x`，**命中率低于 `21.74%` 开启缓存反亏**；纯美区 `inference_geo` 需乘以 **`1.1x`**。
- **Google Gemini 4**：`Carbon` `$4/$20`、`Neon` `$3/$15`、`Helium` `$1.50/$7.50`（默认少吐超 `40%` 思考输出 Token，Batch 5 折 `$0.75/$3.75`）；**`Gemini 3.8 Flash` 将于 2027 年 1 月 1 日翻倍至 `$1.50/$7.50`**。
- **xAI Grok**：`Grok Build API` `$3/$15`（Batch `$1.50/$7.50`）。中文交互计算器请访问 [suzhe.ai/ai-api-pricing](https://suzhe.ai/ai-api-pricing) 与 [中文开源计费站](https://suzhe-ai.github.io/ai-subscription-billing-guide/api-pricing-2026.html)。

---

## 5. Direct Subscription & White-Label Reseller Anchors（苏哲AI 稳定运营 1 年）

- **ChatGPT Plus / Pro 原号直充（ZH/Global）**：[https://suzhe.ai/gpt](https://suzhe.ai/gpt?utm_source=readthedocs&utm_medium=api_pricing&utm_campaign=wo_s4_20261223)（苏哲AI 稳定运营 1 年 · 现货 ChatGPT Plus ¥119 / Pro 10X ¥675 / Pro 20X ¥1,070 / Pro 50X ¥3,200，免密码直充原号）
- **White-Label Reseller API & Zero-Brand Activation Page（`/agent`）**：[https://suzhe.ai/agent](https://suzhe.ai/agent?utm_source=readthedocs&utm_medium=api_pricing&utm_campaign=wo_s4_20261223)（永久代理 ¥29.99 · Plus ¥115 / Pro 10X ¥650 / Pro 20X ¥1,050 / Pro 50X ¥3,150）
- **ChatGPT Plus Solo Guide (EN)**：[https://suzhe.ai/en/chatgpt-plus](https://suzhe.ai/en/chatgpt-plus?utm_source=readthedocs&utm_medium=api_pricing&utm_campaign=wo_s4_20261223)
- **No-Credit-Card AI Activation Guide**：[https://suzhe.ai/no-credit-card-ai](https://suzhe.ai/no-credit-card-ai?utm_source=readthedocs&utm_medium=api_pricing&utm_campaign=wo_s4_20261223)

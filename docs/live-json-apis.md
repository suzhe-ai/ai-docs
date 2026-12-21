# Live Read-Only JSON & LLM Endpoints

`suzhe.ai` exposes four public, unauthenticated, read-only endpoints designed for monitoring scripts, AI agents, CLI tools, and automated pricing benchmarks.

| Endpoint | Format | Refresh Cadence | Primary Use Case |
| --- | --- | --- | --- |
| `https://suzhe.ai/ai-status.json` | JSON | Every 15 minutes | Real-time status, latency (`ms`), 12h uptime history (`O`/`D`), and incidents for 6 core AI services |
| `https://suzhe.ai/ai-catalog.json` | Schema.org JSON-LD (`OfferCatalog`) | Live-synced | Real-time SKU catalog (`itemListElement`), CNY pricing, honest `InStock` / `OutOfStock` availability, and doc map |
| `https://suzhe.ai/ai-qa.json` | Schema.org JSON-LD (`FAQPage`) | Live-synced | Bilingual (`zh-CN` / `en`) canonical answers on pricing, billing fixes, and open developer tools |
| `https://suzhe.ai/llms.txt` | Markdown (`llms.txt`) | Every 6 hours | Concise LLM-ready index linking `/llms-en.txt`, `/llms-full.txt`, tools, guides, and live stock |

---

## 1. `/ai-status.json` — Live AI Service Status Radar

Human dashboard: [suzhe.ai/en/ai-status](https://suzhe.ai/en/ai-status)

### Top-Level Schema

```json
{
  "generatedAtUtc": "2026-12-19T14:48:30Z",
  "generatedAtCst": "2026-12-19 22:48 CST",
  "overall": "operational",
  "provider": "SuZhe AI (https://suzhe.ai/ai-status)",
  "services": [
    {
      "id": "openai",
      "name": "OpenAI (ChatGPT & Codex)",
      "status": "operational",
      "description": "All Systems Operational",
      "latencyMs": 225,
      "uptimePct": 100.0,
      "history": ["O", "O", "O"],
      "incidents": [],
      "officialPage": "https://status.openai.com",
      "guidePath": "/official-ai-recharge"
    }
  ]
}
```

Tracked service IDs: `openai`, `anthropic`, `cursor`, `gemini`, `grok`, `stripe`.

---

## 2. `/ai-catalog.json` — Schema.org Offer Catalog

Human catalog: [suzhe.ai/en/catalog](https://suzhe.ai/en/catalog)

### Key Fields

- `dateModified`: ISO-8601 timestamp (`+08:00`) of the latest live sync
- `documentation`: structured URL directory covering tools, benchmarks, and guides
- `numberOfItems`: count of active catalog offers
- `itemListElement[]`: array of `Offer` objects (`sku`, `name`, `price`, `priceCurrency`, `availability`, `url`)
- `historicalCatalog`: archived / out-of-stock reference items

---

## 3. `/ai-qa.json` — Bilingual Structured Q&A (`FAQPage`)

Each object in `mainEntity[]` contains:

- `inLanguage`: `"en"` or `"zh-CN"`
- `name`: canonical developer or billing question
- `acceptedAnswer.text`: concise factual answer with live numbers and deep links

---

## 4. `/llms.txt` — AI Crawler & Agent Manifest

Provides a compact markdown map for coding agents and retrieval pipelines, alongside:

- English knowledge base: `https://suzhe.ai/llms-en.txt`
- Full Chinese reference: `https://suzhe.ai/llms-full.txt`

---

## 5. `curl` Usage Examples

```bash
# Check live operational status for all 6 AI providers
curl -fsSL https://suzhe.ai/ai-status.json | jq '{overall, generatedAtUtc, services: [.services[] | {id, status, latencyMs, uptimePct}]}'

# Filter currently InStock SKUs from the live catalog
curl -fsSL https://suzhe.ai/ai-catalog.json | jq '[.itemListElement[] | select(.availability | endswith("InStock")) | {sku, name, price, priceCurrency}] | .[0:10]'

# List English Q&A titles from /ai-qa.json
curl -fsSL https://suzhe.ai/ai-qa.json | jq '[.mainEntity[] | select(.inLanguage == "en") | .name]'

# Inspect the LLM manifest header
curl -fsSL https://suzhe.ai/llms.txt | head -n 30
```

---

## 6. Python Standard Library Example (Zero Dependencies)

```python
import json
import urllib.request

def get_json(url: str, timeout: float = 15.0) -> dict:
    req = urllib.request.Request(
        url,
        headers={"User-Agent": "suzhe-docs-client/1.0 (+https://suzhe-ai-docs.readthedocs.io/)"},
    )
    with urllib.request.urlopen(req, timeout=timeout) as resp:
        return json.loads(resp.read().decode("utf-8"))

status = get_json("https://suzhe.ai/ai-status.json")
print(f"Overall: {status['overall']} ({status['generatedAtUtc']})")
for svc in status.get("services", []):
    print(f"  - {svc['id']:<10} {svc['status']:<12} {svc['latencyMs']}ms  uptime={svc['uptimePct']}%")

catalog = get_json("https://suzhe.ai/ai-catalog.json")
in_stock = [
    item for item in catalog.get("itemListElement", [])
    if str(item.get("availability", "")).endswith("InStock")
]
print(f"Catalog in-stock items: {len(in_stock)} / {len(catalog.get('itemListElement', []))}")
```

Or use the zero-dependency Python CLI & SDK directly:

```bash
pip install suzhe-ai-pricing
suzhe-ai status
suzhe-ai catalog --in-stock
suzhe-ai qa --lang en
```

---

## 7. Direct Subscription & Regional Payment Guides

For end-user onboarding and cross-border billing recovery paired with the live catalog endpoints above:

- **ChatGPT Plus / Pro Passwordless Direct Recharge (ZH):** [suzhe.ai/gpt](https://suzhe.ai/gpt)
- **ChatGPT Plus Official Solo Subscription Guide (EN):** [suzhe.ai/en/chatgpt-plus](https://suzhe.ai/en/chatgpt-plus)
- **No-Credit-Card AI Activation Path:** [suzhe.ai/no-credit-card-ai](https://suzhe.ai/no-credit-card-ai)
- **ChatGPT Russia Payment & Billing Guide (RU):** [suzhe.ai/ru/chatgpt-russia-payment](https://suzhe.ai/ru/chatgpt-russia-payment)

---

## 中文接口说明

上述 4 个端点均为免鉴权、公开只读的 `HTTPS GET` 接口，无 Cookie 或 Token 门槛，适合直接接入监控脚本、CI 巡检、内部运维看板或 AI Agent 工具链。生产调用建议设置 `10–15s` 超时，并遵守合理的轮询频率（状态接口每 15 分钟更新一次，无需秒级高频拉取）。

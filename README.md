# SuZhe AI Open Docs & Billing Field Guide

Open bilingual documentation hub designed for **Read the Docs** (`https://suzhe-ai-docs.readthedocs.io/`) using **MkDocs Material** with zero heavy build dependencies.

## Contents

| Page | Source File | Focus |
| --- | --- | --- |
| Overview | [`docs/index.md`](docs/index.md) | Tool directory, open datasets, and quick-start navigation |
| 2026 Pricing Benchmark | [`docs/pricing-benchmark-2026.md`](docs/pricing-benchmark-2026.md) | GPT-6.3 Astra, GPT-Live-1.2, Gemini Helium (`-40%` output & Batch), Gemini 4 Carbon, Claude 4.5 break-even math & CC BY 4.0 data |
| Payment & Error Field Guide | [`docs/payment-errors-field-guide.md`](docs/payment-errors-field-guide.md) | Stripe decline codes, Google AI Pro regional/profile locks, OpenAI phone verification, Codex `429` diagnostics |
| MCP Server Guide | [`docs/mcp-server-guide.md`](docs/mcp-server-guide.md) | `@suzhe-ai/ai-pricing-mcp` v1.1.0 installation, Claude Code / Cursor / Windsurf / Antigravity `mcp.json`, read-only schema |
| Live JSON APIs | [`docs/live-json-apis.md`](docs/live-json-apis.md) | Public unauthenticated endpoints (`/ai-status.json`, `/ai-catalog.json`, `/ai-qa.json`, `/llms.txt`) with `curl` and Python examples |
| 中文速查手册 | [`docs/zh-guide.md`](docs/zh-guide.md) | 简体中文无海外信用卡官方开通、实时状态雷达、在线 2FA 与 Token 成本工具指南 |

## Local Preview

```bash
python -m venv .venv
# Linux / macOS: source .venv/bin/activate
# Windows PowerShell: .\.venv\Scripts\Activate.ps1
pip install -r docs/requirements.txt
mkdocs serve
```

## Build Static Site

```bash
mkdocs build --strict
```

## Read the Docs Deployment

1. Push this directory as a public GitHub repository (for example `suzhe-ai/suzhe-ai-docs`).
2. Import the repository at [app.readthedocs.org](https://app.readthedocs.org/) with project slug `suzhe-ai-docs`.
3. Read the Docs automatically reads `.readthedocs.yaml` (v2, Python 3.12, `mkdocs.yml`, `docs/requirements.txt`).

## Companion Links

- Main Platform: [https://suzhe.ai](https://suzhe.ai)
- Live AI Status Radar: [https://suzhe.ai/en/ai-status](https://suzhe.ai/en/ai-status)
- Multi-Model Token Counter: [https://suzhe.ai/en/token-counter](https://suzhe.ai/en/token-counter)
- Open Pricing Dataset (CC BY 4.0): [https://suzhe-ai.github.io/ai-pricing-index/](https://suzhe-ai.github.io/ai-pricing-index/)
- MCP Server Repository: [https://github.com/suzhe-ai/ai-pricing-mcp](https://github.com/suzhe-ai/ai-pricing-mcp)

## License

Dual-licensed:

- **Documentation & benchmark datasets** (`docs/*.md`): [CC BY 4.0](LICENSE)
- **Configuration, scripts, and code examples**: [MIT License](LICENSE)

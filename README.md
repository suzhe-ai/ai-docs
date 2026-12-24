# SuZhe AI Open Source Technical Docs (`ai-pricing-mcp` & `suzhe-ai-pricing`)

Open-source developer documentation for **[`suzhe-ai/ai-pricing-mcp`](https://github.com/suzhe-ai/ai-pricing-mcp)** and **[`suzhe-ai/suzhe-ai-pricing`](https://github.com/suzhe-ai/suzhe-ai-pricing)**, hosted on **Read the Docs** (`https://suzhe-ai-docs.readthedocs.io/`) using **MkDocs Material**.

> **Scope & Migration Notice:** This Read the Docs hub is strictly focused on open-source MCP server integration, Python CLI/SDK usage, the **27-code AI API & billing error taxonomy**, and **CC BY 4.0 JSON/CSV model token benchmarks**. Commercial subscription comparison matrices and buyer FAQs have been migrated to GitHub Pages: **[`ai-pricing-index`](https://suzhe-ai.github.io/ai-pricing-index/)** and **[`nonbrand-ai-buying-faq-2026.html`](https://suzhe-ai.github.io/ai-pricing-index/nonbrand-ai-buying-faq-2026.html)**.

## Documentation Scope

| Section | Source File | Technical Focus |
| --- | --- | --- |
| Overview & Architecture | [`docs/index.md`](docs/index.md) | `ai-pricing-mcp` (`v1.5.0`), `suzhe-ai-pricing` CLI/SDK, 27-error taxonomy, and open JSON feeds |
| MCP Server Guide | [`docs/mcp-server-guide.md`](docs/mcp-server-guide.md) | `@suzhe-ai/ai-pricing-mcp` installation, Streamable HTTP (`https://suzhe.ai/mcp`), and IDE configs |
| Python CLI & JSON Feeds | [`docs/live-json-apis.md`](docs/live-json-apis.md) | Unauthenticated read-only endpoints (`/ai-status.json`, `/ai-catalog.json`, `/ai-qa.json`) |
| 27-Error Diagnostic Taxonomy | [`docs/error-codes-23-taxonomy.md`](docs/error-codes-23-taxonomy.md) | Standardized 27-code error matrix across OpenAI, Anthropic Claude 5.6, Stripe, Google, xAI, and Cursor |
| Payment & Region Error Guide | [`docs/payment-errors-field-guide.md`](docs/payment-errors-field-guide.md) | Root-cause engineering analysis for Stripe Pre-3DS/AVS, Google Payments locks, and Codex `429` |
| Dec 2026 API Pricing Math | [`docs/api-pricing-dec-2026.md`](docs/api-pricing-dec-2026.md) | Token pricing formulas, `>272K` `2x` cliff, `21.74%` cache breakeven, and Gemini Helium Batch |
| Claude 5.6 vs GPT-6.3 Astra | [`docs/claude-5-6-vs-gpt-6-3-astra.md`](docs/claude-5-6-vs-gpt-6-3-astra.md) | Quantitative benchmark comparison and 4 new Claude 5.6 HTTP `400` validation schemas |

## Local Preview & Build

```bash
python -m venv .venv
# Windows PowerShell: .\.venv\Scripts\Activate.ps1
# Linux / macOS: source .venv/bin/activate
pip install -r docs/requirements.txt
mkdocs build --strict
```

## Open-Source Repositories & Datasets

- **MCP Server Repository (MIT):** [github.com/suzhe-ai/ai-pricing-mcp](https://github.com/suzhe-ai/ai-pricing-mcp)
- **Python CLI & SDK (MIT):** [github.com/suzhe-ai/suzhe-ai-pricing](https://github.com/suzhe-ai/suzhe-ai-pricing)
- **Open Pricing Dataset Mirror (CC BY 4.0):** [suzhe-ai.github.io/ai-pricing-index/](https://suzhe-ai.github.io/ai-pricing-index/)
- **27-Error Reference Mirror:** [suzhe-ai.github.io/ai-error-codes-reference/](https://suzhe-ai.github.io/ai-error-codes-reference/)

## License

- **Documentation & benchmark datasets** (`docs/*.md`): [CC BY 4.0](LICENSE)
- **Configuration, scripts, and code examples**: [MIT License](LICENSE)

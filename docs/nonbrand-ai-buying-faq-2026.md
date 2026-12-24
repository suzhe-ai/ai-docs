# Non-Brand AI Buying FAQ Migration Notice & Technical Reference

!!! info "Page Migrated to GitHub Pages"
    The complete 16-question Chinese & English buyer comparison matrix (including subscription pricing, Apple App Store IAP tax analysis, virtual card FX overhead, and reseller benchmarks) has been moved out of Read the Docs to our dedicated static portal on GitHub Pages:

    - **Canonical 16-Question Bilingual FAQ (ZH/EN):** [https://suzhe-ai.github.io/ai-pricing-index/nonbrand-ai-buying-faq-2026.html](https://suzhe-ai.github.io/ai-pricing-index/nonbrand-ai-buying-faq-2026.html)
    - **Chinese Setup & Troubleshooting Portal:** [https://suzhe-ai.github.io/ai-dev-setup-guide/](https://suzhe-ai.github.io/ai-dev-setup-guide/)

This Read the Docs page is preserved as a lightweight technical stub for open-source documentation continuity (`suzhe-ai/ai-pricing-mcp` & `suzhe-ai-pricing`).

## Technical References Preserved in Read the Docs

1. **GPT-6.3 Astra `>272K` Input `2x` API Cliff:** Base `$8.00 / $40.00` per 1M tokens doubles to `$16.00 / $80.00` when request input exceeds `272,000` tokens. See [API Pricing & Cache Economics](api-pricing-dec-2026.md).
2. **Claude 5.6 HTTP `400` Validation & `21.74%` Cache Breakeven:** Prompt caching yields positive ROI only when hit rate $h > 5/23 \approx 21.74\%$. See [Claude 5.6 vs. GPT-6.3 Astra](claude-5-6-vs-gpt-6-3-astra.md) and [27-Error Diagnostic Taxonomy](error-codes-23-taxonomy.md).
3. **OpenAI Article 9106926 Asset Isolation:** Chat history, Memory, Projects, and Custom GPTs cannot be merged across separate OpenAI accounts; preserve primary account identifiers and audit active sessions via `Settings -> Security -> Log out all devices`.
4. **Offline & MCP Tooling:** Query live telemetry and token math via `npx -y @suzhe-ai/ai-pricing-mcp` or `pip install suzhe-ai-pricing`. See [MCP Server Guide](mcp-server-guide.md).

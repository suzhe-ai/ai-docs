# Vending-Bench 3 (366-Day Audit) & GPT-6.3 Astra `272K` Cliff Engineering Notes

**Verified Revision:** `2026-12-24` · **License:** [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)

!!! note "Commercial Comparisons Migrated"
    Regional subscription comparisons and buying FAQs have been moved to GitHub Pages: **[`ai-pricing-index`](https://suzhe-ai.github.io/ai-pricing-index/)** and **[`nonbrand-ai-buying-faq-2026.html`](https://suzhe-ai.github.io/ai-pricing-index/nonbrand-ai-buying-faq-2026.html)**. This Read the Docs page retains only technical benchmark observations and API cost math.

## 1. 366-Day Vending-Bench 3 Technical Summary

In Andon Labs' 366-day **Vending-Bench 3** evaluation (`$5,550` starting budget, `5M` tokens/week cap, 6 runs/model), **GPT-6.3 Astra** averaged **`$73,596.19`** (`$162.86`/run) versus **Claude Fable 5.2** (`$12,961.11`, `$247.51`/run) and **Gemini 4 Neon** (`$11,484.70`). Key technical drivers:

1. **Unit Margin & Tool Cost:** Astra averaged `$2.11` margin/item vs. `$1.29` for Fable 5.2, while Terminal-Bench 4.1 reached **`67.3%`** (`$4.40`/task vs. `$49.98`/task).
2. **State Persistence & Context Reuse:** Retaining longitudinal agent logs under single-account identity boundaries (OpenAI Article 9106926) improved 6-month valuation by `34%`.
3. **272K Context Cliff Math:** When single-turn prompt input crosses `272,000` tokens on GPT-6.3 Astra API, rates jump `2x` from `$8.00 / $40.00` to `$16.00 / $80.00` per 1M tokens. Compact tool loops at `240K` tokens or query exact projections via [`suzhe-ai/ai-pricing-mcp`](https://github.com/suzhe-ai/ai-pricing-mcp).

## 2. Related Technical References

- [API Pricing & Cache Economics](api-pricing-dec-2026.md)
- [Claude 5.6 vs. GPT-6.3 Astra](claude-5-6-vs-gpt-6-3-astra.md)
- [27-Error Diagnostic Taxonomy](error-codes-23-taxonomy.md)

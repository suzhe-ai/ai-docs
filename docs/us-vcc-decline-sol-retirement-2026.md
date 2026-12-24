# Stripe Pre-3DS Declines & GPT-5.6 "Sol" Migration Technical Diagnostics

**Verified Revision:** `2026-12-24` · **License:** [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)

!!! note "Commercial Comparisons Migrated"
    Subscription pricing comparisons and payment alternatives have moved to GitHub Pages: **[`ai-pricing-index`](https://suzhe-ai.github.io/ai-pricing-index/nonbrand-ai-buying-faq-2026.html)** and **[`ai-subscription-billing-guide`](https://suzhe-ai.github.io/ai-subscription-billing-guide/vcc-pre3ds-sol-migration-2026.html)**.

## 1. Stripe Pre-3DS Decline Triage

When OpenAI, Anthropic, or Cursor checkouts on `checkout.stripe.com` reject cards prior to 3-D Secure challenge dispatch (`"result":"blocked"` in Stripe Radar):

1. **Velocity Cooldown:** Stop retrying immediately after 2 failed attempts; additional retries within 24 hours escalate account-level Stripe Radar locks.
2. **Pre-Auth & FX Margin:** Issuer authorization holds plus FX conversion spread typically require `10%–20%` buffer above sticker price, otherwise `insufficient_funds` or `do_not_honor` triggers.
3. **AVS & Browser Frame Integrity:** Match billing ZIP strictly in ASCII to the issuer country and disable script/ad-blockers that intercept `3DS2` ACS iframes.

## 2. OpenAI Model Migration Checklist

- Replace deprecated `gpt-5.6-sol` model identifiers with `gpt-6.3-astra` in client configs.
- Monitor single-request prompt lengths against the `272,000` token `2x` pricing threshold using [`suzhe-ai/ai-pricing-mcp`](https://github.com/suzhe-ai/ai-pricing-mcp) (`calculate_context_cache_roi`).
- See full taxonomy in [27-Error Diagnostic Taxonomy](error-codes-23-taxonomy.md) and [Payment & Region Error Field Guide](payment-errors-field-guide.md).

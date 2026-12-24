# Dec 23 GPT-5.6 "Sol" Deprecation, Claude 5.6 HTTP `400` / `429` & `272K` Cliff Technical Notes

**Verified Revision:** `2026-12-24` · **License:** [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)

!!! note "Commercial Comparisons Migrated"
    Regional subscription comparisons and Video-SEO buyer guides have been moved to GitHub Pages: **[`ai-dev-setup-guide` Sol & Video-SEO](https://suzhe-ai.github.io/ai-dev-setup-guide/sol-retirement-claude56-astra-video-seo.html)** and **[`ai-pricing-index`](https://suzhe-ai.github.io/ai-pricing-index/nonbrand-ai-buying-faq-2026.html)**.

## 1. GPT-5.6 "Sol" Deprecation & Context Accumulation Formula

Following the December 23, 2026 retirement of `GPT-5.6 Sol`, long-horizon Codex CLI loops migrating to **GPT-6.3 Astra** experience quadratic input token growth across multi-turn tool calls:

$$\text{Cumulative Input} = N \cdot C_0 + \frac{N(N-1)}{2} \cdot \Delta C$$

With initial context $C_0 = 40\text{K}$ and $\Delta C = 8\text{K}$ per tool output, turn $N = 30$ exceeds **`272,000` input tokens**, doubling GPT-6.3 Astra metered pricing from `$8.00/$40.00` to `$16.00/$80.00` per 1M tokens. Enforce compaction at `240K` tokens and filter lockfiles via `.codexignore`.

## 2. Claude 5.6 Migration Errors (`HTTP 400` & `429`)

| Error Code / Status | Exact Trigger | Engineering Fix |
| --- | --- | --- |
| `HTTP 400` `claude_56_effort_thinking_conflict` | `output_config.effort` = `"xhigh"`/`"max"` with `thinking: {"type": "disabled"}` | Remove disabled thinking or lower `effort` to `"low"`/`"medium"` |
| `HTTP 400` `claude_56_sonnet_thinking_required` | Sending `thinking: {"type": "disabled"}` to `claude-sonnet-5-6` | Keep adaptive thinking enabled (mandatory on Sonnet 5.6) |
| `HTTP 400` `claude_56_effort_midturn_switch` | Mutating `output_config.effort` mid-thread across tool turns | Pin one `effort` level per conversation |
| `HTTP 400` `claude_56_thinking_block_schema_failed` | Truncating prior `thinking` blocks or sending legacy `"nullable": true` | Replay `thinking` blocks verbatim; use JSON Schema type unions |
| `HTTP 429` `ramp_limit_exceeded` | Burst traffic into Opus 5.6 Fast Mode (`2.5x`) | Pace concurrency ramp-up with exponential backoff |

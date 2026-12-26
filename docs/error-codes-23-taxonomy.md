# Complete 28-Code MCP / 30-Code AI Billing, DeepSeek 529, Claude 5.6 API, Region, Auth & CLI Error Taxonomy

**Revision:** `2026-12-26` · **Coverage:** `28` MCP Diagnostic Codes (`30` Reference JSON Codes) across `7` Provider Ecosystems · **License:** [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)  
**Interactive Fixer:** [1-Second AI Payment & Error Fixer](https://suzhe.ai/en/ai-payment-fixer) · **Standalone Open Reference (JSON + Search):** [AI Error Codes Reference](https://suzhe-ai.github.io/ai-error-codes-reference/)

This taxonomy standardizes **all 28 live `/mcp` v1.5.0 `diagnose_ai_payment_error` codes** (and all `30` structured entries in the CC BY 4.0 dataset at [suzhe-ai.github.io/ai-error-codes-reference/](https://suzhe-ai.github.io/ai-error-codes-reference/)), covering **4 Claude Opus 5.6 / Sonnet 5.6 HTTP 400 diagnostics** and **`provider_overloaded_529`** for DeepSeek / upstream HTTP `529`/`503` inference congestion.

---

## 1. Taxonomy Coverage by Provider

| Provider Group | Codes | Primary Failure Layers |
| --- | ---: | --- |
| **OpenAI / ChatGPT / Codex / Cloudflare 1020** | `8` | Cloudflare WAF `1020`, CLI `429`, Billing Hard Limit, 5h Shared Window, SSE/WebSocket Drops, Unusual Activity, IAP Lock, Carrier SMS HLR |
| **Stripe Checkout (3DS2 / AVS / BIN)** | `3` | Recurring SaaS MCC `5734`/`7372` BIN blocks, AVS `incorrect_zip`, 3DS2 / SCA ACS iframe & split-tunnel failures |
| **Anthropic / Claude 5.6 / Claude Code** | `8` | Claude 5.6 HTTP `400` (`effort` `xhigh`/`max` + `thinking disabled`, Sonnet 5.6 mandatory thinking, mid-turn `output_config.effort`, modified thinking blocks & `schema_enforcement_failed`), Console Balance / `ANTHROPIC_API_KEY` Clash, Org Suspension, Consumer Auto-Review Disable, VoIP / eSIM Phone Block |
| **Google Gemini / Veo 3 / Payments** | `5` | Veo 3 / Flow AI Plan & Rollout Gate, AI Pro Eligibility, Workspace / Brand / 18+ Account Gate, Payments 365-Day Country Lock, Family Group 12-Month Lock |
| **xAI Grok / X Premium** | `2` | X / `grok.com` Stripe Declines, Apple/Google IAP vs. Web SuperGrok & OAuth Conflicts |
| **Cursor IDE** | `1` | Machine Telemetry ID Trial Limit & Stale Pro Auth Cache |

---

## 2. Master 23-Error Diagnostic Matrix

### 2.1 OpenAI / ChatGPT / Codex / Cloudflare WAF (Codes #01–#08)

| # | `error_type` Key | Verbatim Signal | Layer | Root Cause Summary | Canonical Fix Guide |
| ---: | --- | --- | --- | --- | --- |
| 01 | `openai_1020` | `Error 1020 Access denied / You do not have access to chatgpt.com` | Edge / Cloudflare WAF | High-noise datacenter ASN, IPv6/WebRTC exit leak, or anomalous TLS/JA4 fingerprint blocked at Cloudflare edge | [en/error-openai-access-denied-1020](https://suzhe.ai/en/error-openai-access-denied-1020) |
| 02 | `codex_429` | `Codex CLI 429 rate limit / insufficient_quota` | CLI / Quota & Rate Limit | Exported `$0` `OPENAI_API_KEY` overriding Plus/Pro OAuth, depleted 5h shared pool, or unthrottled TPM/RPM burst | [en/error-codex-rate-limit-429](https://suzhe.ai/en/error-codex-rate-limit-429) |
| 03 | `openai_billing_limit` | `You exceeded your current quota / billing_hard_limit_reached` | Billing / API Credit & Cap | `$0` prepaid balance, 12-month credit expiry, Tier 1/monthly Hard Limit hit, or silent auto-recharge failure | [en/error-openai-billing-hard-limit](https://suzhe.ai/en/error-openai-billing-hard-limit) |
| 04 | `openai_too_many_requests` | `Too many requests in 1 hour. Try again later` | Quota / Shared 5h Window | Shared 5h pool across GPT-6.3 Astra, GPT-Live-1.2 & Codex exhausted, polling extensions, or crowded NAT IP 429 | [en/error-openai-too-many-requests](https://suzhe.ai/en/error-openai-too-many-requests) |
| 05 | `chatgpt_something_went_wrong` | `Something went wrong. If this issue persists please contact us` | Session / WebSocket & Edge | Mid-stream SSE/WebSocket drop, stale Service Worker cache, oversized thread rollover, or IPv6 split-tunnel drift | [en/error-chatgpt-something-went-wrong](https://suzhe.ai/en/error-chatgpt-something-went-wrong) |
| 06 | `chatgpt_unusual_activity` | `Unusual activity has been detected / We couldn't authenticate` | Auth / Risk & Session | Abused shared proxy IP, >30s OS clock skew invalidating OAuth/Turnstile, stale `auth.openai.com` cookies | [en/error-chatgpt-unusual-activity](https://suzhe.ai/en/error-chatgpt-unusual-activity) |
| 07 | `chatgpt_upgrade_button_missing` | `Upgrade to Plus currently unavailable / Unable to charge your card` | Platform / IAP & Billing Lock | Active/grace-period Apple App Store or Google Play IAP lock, Team workspace view, or stale Stripe billing lock | [en/error-chatgpt-upgrade-button-missing](https://suzhe.ai/en/error-chatgpt-upgrade-button-missing) |
| 08 | `openai_phone_verification` | `OpenAI phone verification unavailable / too many attempts` | Auth / Carrier HLR & Cooldown | HLR VoIP/landline block, 2-account per-phone hash cap reached, or 24–72h SMS cooldown from rapid retries | [en/error-openai-phone-verification](https://suzhe.ai/en/error-openai-phone-verification) |

### 2.2 Stripe Checkout — BIN, AVS & 3DS2 (Codes #09–#11)

| # | `error_type` Key | Verbatim Signal | Layer | Root Cause Summary | Canonical Fix Guide |
| ---: | --- | --- | --- | --- | --- |
| 09 | `card_not_supported` | `Your card does not support this type of purchase` | Billing / MCC & BIN Rules | Issuer BIN blocks cross-border recurring SaaS MCC `5734`/`7372`, lacks MIT authorization, or Radar prepaid block | [en/error-card-not-supported](https://suzhe.ai/en/error-card-not-supported) |
| 10 | `stripe_zip_declined` | `Your card was declined / postal code mismatch (incorrect_zip)` | Billing / AVS & Radar | Full-width CJK/JP digits, UK/CA spacing/hyphen errors, proxy ZIP entered instead of bank ZIP, or non-AVS bank | [en/error-stripe-zip-declined](https://suzhe.ai/en/error-stripe-zip-declined) |
| 11 | `openai_3ds_failed` | `3D Secure authentication failed / We could not authenticate` | Billing / 3DS2 & SCA | Ad-blocker or popup blocker breaking ACS challenge iframe, split-tunnel IP drift mid-redirect, or bank app timeout | [en/error-openai-3ds-failed](https://suzhe.ai/en/error-openai-3ds-failed) |

### 2.3 Anthropic / Claude / Claude Code (Codes #12–#15)

| # | `error_type` Key | Verbatim Signal | Layer | Root Cause Summary | Canonical Fix Guide |
| ---: | --- | --- | --- | --- | --- |
| 12 | `anthropic_credit_balance_low` | `Your credit balance is too low to access the Anthropic API` | CLI / API Balance & OAuth Clash | Pro/Max subscription separated from Console API balance, stale `ANTHROPIC_API_KEY` override, or `<21.74%` cache write burn | [en/error-anthropic-credit-balance-too-low](https://suzhe.ai/en/error-anthropic-credit-balance-too-low) |
| 13 | `claude_disabled` | `Your account has been disabled / This organization has been disabled` | Account / Org Risk & Billing | Shared datacenter VPN / country hopping, billing country or chargeback dispute, or multi-account fingerprint overlap | [en/error-claude-organization-disabled](https://suzhe.ai/en/error-claude-organization-disabled) |
| 14 | `claude_account_disabled` | `Your account has been disabled after an automatic review` | Account / Consumer Auto-Review | Consumer `claude.ai` anti-abuse hit on noisy VPN ASN, signup phone/IP geo conflict, or overlapping device fingerprints | [en/error-claude-account-disabled](https://suzhe.ai/en/error-claude-account-disabled) |
| 15 | `claude_phone_not_supported` | `Phone number not supported / VoIP number cannot be used` | Auth / Carrier HLR | VoIP carrier (Google Voice/Twilio/TextNow), data-only travel eSIM, unsupported country, or carrier/IP mismatch | [en/error-claude-phone-not-supported](https://suzhe.ai/en/error-claude-phone-not-supported) |

### 2.4 Google Gemini / Veo 3 / Google Payments (Codes #16–#20)

| # | `error_type` Key | Verbatim Signal | Layer | Root Cause Summary | Canonical Fix Guide |
| ---: | --- | --- | --- | --- | --- |
| 16 | `gemini_veo3_credits_unavailable` | `Veo 3 / Flow AI credits are not available in your region or current plan` | Quota / Plan Tier & Rollout | Account on Google AI Pro instead of Google AI Ultra (`45,000` Flow credits), outside Flow rollout region, or Workspace lock | [en/error-gemini-veo3-credits-unavailable](https://suzhe.ai/en/error-gemini-veo3-credits-unavailable) |
| 17 | `gemini_not_eligible` | `This account isn't eligible for Google AI Pro / Ultra` | Account / Eligibility & Policy | Managed Google Workspace policy, conflicting `pay.google.com` country profiles, missing 18+ age check, or Family Group conflict | [en/error-gemini-not-eligible](https://suzhe.ai/en/error-gemini-not-eligible) |
| 18 | `gemini_account_not_supported` | `Google AI Pro is not available for your account` | Account / Workspace & Age Gate | Family Link supervised account, Brand account, Workspace admin restriction, or incomplete 18+ age assurance | [en/error-gemini-account-not-supported](https://suzhe.ai/en/error-gemini-account-not-supported) |
| 19 | `google_region_lock` | `Couldn't complete your purchase. Check that you have the correct country` | Billing / Payments Profile Lock | Legacy country payment profile, multiple conflicting profiles in `pay.google.com`, active 365-day Play lock, or gift card geo mismatch | [en/error-google-payments-region](https://suzhe.ai/en/error-google-payments-region) |
| 20 | `gemini_family_group_country` | `Can't join family group. It looks like you're not in the same country` | Account / Family Group Lock | Invitee Play country/profile differs from Family Manager, hidden secondary profile, or 12-month family switch cooldown | [en/error-gemini-family-group-country](https://suzhe.ai/en/error-gemini-family-group-country) |

### 2.5 xAI Grok & Cursor IDE (Codes #21–#23)

| # | `error_type` Key | Verbatim Signal | Layer | Root Cause Summary | Canonical Fix Guide |
| ---: | --- | --- | --- | --- | --- |
| 21 | `x_premium_grok_declined` | `Your payment was declined / Stripe verification failed on x.com or grok.com` | Billing / Stripe & X Checkout | Strict BIN/IP geo match, 3DS2 challenge block, or issuer block on X/xAI recurring Stripe MCC | [en/error-x-premium-grok-payment-declined](https://suzhe.ai/en/error-x-premium-grok-payment-declined) |
| 22 | `grok_supergrok_upgrade_failed` | `Unable to complete SuperGrok / X Premium+ upgrade / Subscription conflict` | Platform / IAP & OAuth Conflict | Active Apple IAP / Google Play X subscription blocking web Stripe upgrade, or `x.com` vs. `grok.com` OAuth mismatch | [en/error-grok-supergrok-upgrade-failed](https://suzhe.ai/en/error-grok-supergrok-upgrade-failed) |
| 23 | `cursor_trial_limit` | `Too many free trial accounts used on this machine` | Device / Trial Telemetry Limit | Multiple trial logins bound to OS device telemetry ID, shared VM image, or stale cached free-tier token after Pro upgrade | [en/error-cursor-too-many-free-trials](https://suzhe.ai/en/error-cursor-too-many-free-trials) |

### 2.6 Anthropic Claude 5.6 HTTP `400` & Schema Validation Errors (Codes #24–#27)

| # | `error_type` Key | Verbatim Signal | Layer | Root Cause Summary | Canonical Fix Guide |
| ---: | --- | --- | --- | --- | --- |
| 24 | `claude_56_effort_thinking_conflict` | `HTTP 400 invalid_request_error: effort xhigh/max cannot be combined with thinking disabled on Claude 5.6` | Messages API / Request Config | `output_config.effort` = `"xhigh"`/`"max"` combined with `thinking: {"type": "disabled"}` | [Claude 5.6 Guide](claude-5-6-vs-gpt-6-3-astra.md) |
| 25 | `claude_56_sonnet_thinking_required` | `HTTP 400 invalid_request_error: thinking type disabled is not supported on claude-sonnet-5-6` | Messages API / Model Policy | **Claude Sonnet 5.6** enforces mandatory thinking and rejects `disabled` | [Claude 5.6 Guide](claude-5-6-vs-gpt-6-3-astra.md) |
| 26 | `claude_56_effort_midturn_switch` | `HTTP 400 invalid_request_error: effort cannot change when thinking is disabled on this model / mid-turn output_config.effort switch` | Messages API / Multi-Turn State | Switching `output_config.effort` mid-conversation across tool-use turns breaks state invariants | [Claude 5.6 Guide](claude-5-6-vs-gpt-6-3-astra.md) |
| 27 | `claude_56_thinking_block_schema_failed` | `HTTP 400 schema_enforcement_failed: thinking block modified or deprecated nullable JSON schema keyword` | Messages API / History & Structured JSON | Editing/truncating historical `thinking` blocks or sending deprecated `"nullable": true` in JSON Schema | [Claude 5.6 Guide](claude-5-6-vs-gpt-6-3-astra.md) |

### 2.7 DeepSeek / Upstream Inference Congestion (`HTTP 529` / `503`)

| # | `error_type` Key | Verbatim Signal | Layer | Root Cause Summary | Canonical Fix Guide |
| ---: | --- | --- | --- | --- | --- |
| 28 | `provider_overloaded_529` | `DeepSeek HTTP 529 overloaded / overloaded_error / HTTP 503 Service Unavailable` | Inference / Congestion & Failover | Upstream cluster saturation without Exponential Backoff + Jitter; fail over interactive loops to GPT-6.3 Astra `3x` / `24h` Persistent Mode or batch jobs to Gemini 4 Helium (`$0.75/$3.75`) | [Payment & Congestion Field Guide](payment-errors-field-guide.md) |

---

## 3. Fast CLI Triage Commands (Safe & Read-Only)

Run these quick local checks before opening support tickets or retrying checkouts:

```bash
# 1. Confirm no global provider outage (15-min synthetic radar)
curl -fsSL https://suzhe.ai/ai-status.json

# 2. Check Cloudflare WAF / Ray ID on chatgpt.com (for Error 1020)
curl -sI https://chatgpt.com | grep -iE 'HTTP/|cf-ray|server'

# 3. Audit shell env vars overriding Plus/Pro/Max OAuth subscriptions
env | grep -iE 'OPENAI_API_KEY|ANTHROPIC_API_KEY'
```

### Four Zero-Damage Recovery Rules

1. **Enforce a 24-hour pause after 2–3 billing or SMS failures:** Continuous retries escalate Stripe Radar velocity locks and OpenAI/Anthropic SMS cooldowns from 24 hours to multi-day blocks.
2. **Isolate CLI env overrides from subscriptions:** Unset `OPENAI_API_KEY` (Codex) or `ANTHROPIC_API_KEY` (Claude Code) whenever you intend to consume your fixed-rate OAuth subscription pool.
3. **Audit `pay.google.com` before touching Google Play:** Close obsolete country payment profiles so Google One, Gemini, and Veo 3 resolve a single unambiguous region.
4. **Route through verified interactive diagnostics:** Start at [suzhe.ai/en/ai-payment-fixer](https://suzhe.ai/en/ai-payment-fixer) or query the structured JSON taxonomy at [suzhe-ai.github.io/ai-error-codes-reference/](https://suzhe-ai.github.io/ai-error-codes-reference/).

---

## 中文核心速查（全部 28 项 MCP / 30 项开放字典报错）

本分类表完整对齐 `suzhe.ai` 全站排障页、**4 项 Claude 5.6 HTTP 400 API 报错**及 **`provider_overloaded_529`（DeepSeek / 上游 529 过载退避与跨厂商兜底）**（见开放数据集 [ai-error-codes-reference](https://suzhe-ai.github.io/ai-error-codes-reference/)）。需要 1 秒交互分诊请使用 [中文支付与报错诊断器](https://suzhe.ai/ai-payment-fixer) 或 [中文开源报错字典](https://suzhe-ai.github.io/ai-subscription-billing-guide/error-codes-2026.html)；订阅方案对照与买词 FAQ 已迁至 [Open AI Pricing Index (GitHub Pages)](https://suzhe-ai.github.io/ai-pricing-index/nonbrand-ai-buying-faq-2026.html)。

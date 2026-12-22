# Payment, Region & Codex Error Engineering Field Guide

Practical triage handbook for the four most common billing and runtime blockers encountered when subscribing to or running **OpenAI (ChatGPT & Codex)**, **Google AI Pro (Gemini)**, **Anthropic (Claude)**, and **Cursor** from international networks.

Need an interactive decision tree? Open the [1-Second AI Payment & Region Fixer](https://suzhe.ai/en/ai-payment-fixer) or [AI Region Compatibility Checker](https://suzhe.ai/en/ai-region-checker).

---

## 1. Stripe Checkout Declines (`card_declined`, `do_not_honor`, 3DS Failures)

OpenAI, Anthropic, and Cursor process card checkouts through Stripe Radar with strict issuing-BIN, IP geolocation, and AVS/3DS checks.

| Stripe Signal / Message | Most Likely Root Cause | Engineering Remediation |
| --- | --- | --- |
| `Your card was declined` (`generic_decline` / `do_not_honor`) | Issuing bank blocked cross-border recurring MCC, or prepaid/cross-border debit BIN rejected by Radar | Do **not** retry more than twice in 24h (triggers velocity lock). Switch to a domestic-region bank card matching IP country, App Store/Google Play billing, or passwordless direct top-up |
| `Your card does not support this type of purchase` | Card lacks recurring subscription / international e-commerce authorization | Enable international online transactions in banking app, or switch to non-recurring single-month redemption |
| `We are unable to authenticate your payment method` | 3D Secure (3DS2 / SCA) challenge timed out or blocked by browser extensions / proxy split-tunnel | Disable ad-blockers on `checkout.stripe.com`, keep browser IP stable through the ACS redirect, or use a clean profile |
| `Postal code / Billing address mismatch` | AVS check failed against card issuer records | Enter the exact ZIP/postal code registered with the issuing bank rather than a proxy city |

- Detailed Stripe code breakdown: [Stripe Card Declined on AI Checkout Guide](https://suzhe.ai/en/stripe-card-declined-ai)
- US Virtual Card (`Privacy` / `Wise` / `Revolut`) Pre-3DS `"result":"blocked"` & 10%–20% FX Buffer vs. Direct Session Top-Up + Dec 23 `GPT-5.6 Sol` Migration: [US VCC & Sol Migration Field Guide](us-vcc-decline-sol-retirement-2026.md)
- Passwordless Solo Account Direct Top-Up (Plus `¥119` / Pro 10X `¥675` / Pro 20X `¥1,070`, SuZhe AI operating stably for 1 year): [suzhe.ai/gpt](https://suzhe.ai/gpt?utm_source=readthedocs&utm_medium=payment_guide&utm_campaign=us_slot5_20261222) · [English ChatGPT Plus Guide](https://suzhe.ai/en/chatgpt-plus?utm_source=readthedocs&utm_medium=payment_guide&utm_campaign=us_slot5_20261222)

---

## 2. Google AI Pro / Gemini Eligibility & Region Restrictions

Google enforces **Google Payments Profile country** and **Play Store country** consistency separately from browser IP.

### Common Error Patterns
1. **"This offer / plan isn't available in your country"**: Browser IP, Google Play country, and active Google Payments Profile disagree.
2. **"Account not eligible" on Workspace accounts**: Admin console has not enabled Gemini consumer add-ons, or the account is managed by an organization policy.
3. **Silent checkout loop on Google One**: Multiple payment profiles exist under `pay.google.com` and a legacy unsupported profile remains default.

### Verification Checklist
- Open `pay.google.com` → **Settings** → confirm only one active country profile matches your supported billing region.
- Verify regional availability first via [suzhe.ai/en/ai-region-checker](https://suzhe.ai/en/ai-region-checker).
- Separate personal consumer Gmail subscriptions from managed Google Workspace domains.
- Compare flagship AI subscriptions & API tiers: [2026 AI API Pricing & Plans](https://suzhe.ai/en/ai-api-pricing).

---

## 3. OpenAI Phone / SMS Verification Blockers

When activating API billing or onboarding **Codex** workflows, OpenAI performs carrier-grade phone verification:

- **VoIP & recycled numbers rejected**: Commercial VoIP ranges (Google Voice, Twilio, TextNow) return `"This phone number is not supported"` or `"You've made too many phone verification requests"`.
- **Region mismatch**: Using a SIM country code from an unsupported region fails even over a clean residential egress IP.
- **Cooldown rule**: After 3 failed SMS requests, wait at least 24 hours before attempting again on the same account.
- **Dedicated onboarding reference**: [Codex SMS Verification Guide](https://suzhe.ai/en/codex-sms).

---

## 4. Codex & API HTTP `429` Troubleshooting

An HTTP `429 Too Many Requests` does not always mean the same failure mode. Always inspect the JSON `error.code` and response headers before retrying:

| `error.code` / Symptom | Meaning | Fix |
| --- | --- | --- |
| `insufficient_quota` | Prepaid API balance is `$0` or hard monthly budget limit reached | Add billing credits or raise organization hard cap; retrying will never succeed |
| `rate_limit_exceeded` (RPM / TPM) | Short-window tokens-per-minute or requests-per-minute exceeded | Read `retry-after` / `x-ratelimit-reset-tokens` headers; implement truncated exponential backoff with jitter |
| Codex CLI 5-hour / 7-day shared pool exhausted | ChatGPT + Work + Codex shared sliding window depleted during multi-file loops | Pause heavy loops until window reset, offload batch transforms to **Gemini Helium Batch**, or upgrade Plus → Pro 10X/20X |
| Sudden global `429` / `503` spike | Provider-side incident rather than local quota | Check real-time telemetry at [suzhe.ai/en/ai-status](https://suzhe.ai/en/ai-status) or `GET https://suzhe.ai/ai-status.json` |

### Minimal Retry Backoff Pattern (Python)

```python
import random, time

def backoff_seconds(attempt: int, retry_after: float | None = None, cap: float = 30.0) -> float:
    if retry_after is not None and retry_after > 0:
        return min(retry_after, cap)
    base = min(cap, 1.0 * (2 ** attempt))
    return round(base * (0.5 + random.random() * 0.5), 2)
```

- Shared pool & Codex quota planning: [Codex Credits & Shared Pool Guide](https://suzhe.ai/en/codex-credits-guide)
- Account continuity & passwordless official top-up (keeping your own account history and Projects): [Official Direct Top-Up Guide](https://suzhe.ai/en/official-ai-recharge)

---

## 中文高频报错速查表

| 高频报错现象 | 核心原因 | 推荐排查入口 |
| --- | --- | --- |
| Stripe 提示 `Your card was declined` | 发卡行拦截跨境循环扣款、BIN/IP 不一致或高频重试触发风控 | [AI 支付报错 1 秒诊断器](https://suzhe.ai/ai-payment-fixer) / [Stripe 拒付排障](https://suzhe.ai/stripe-card-declined-ai) |
| Google AI Pro 提示地区不可用或账号不符合资格 | Google Payments 付款资料国家与当前网络/账号类型不一致 | [AI 地区兼容性检测](https://suzhe.ai/ai-region-checker) / [Gemini 排障手册](https://suzhe.ai/aboutgemini) |
| OpenAI / Codex 手机号验证失败或提示不支持 | 号段属 VoIP 虚拟运营商、地区不受支持或短时间请求过多 | [Codex 手机号验证说明](https://suzhe.ai/codex-sms) |
| Codex / API 返回 `429` 限流 | 余额耗尽（`insufficient_quota`）、TPM 瞬时超限或 5 小时共用池耗尽 | 先查 [全球 AI 状态雷达](https://suzhe.ai/ai-status) 与 [Codex 额度指南](https://suzhe.ai/codex-credits-guide) |

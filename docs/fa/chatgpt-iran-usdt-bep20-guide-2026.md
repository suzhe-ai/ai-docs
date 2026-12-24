# مستندات فنی خطاهای Stripe، آستانه `272K` مدل GPT-6.3 Astra و بررسی شبکه BEP20 (FA)

> **اطلاعیه انتقال مستندات:** جدول‌های مقایسه اشتراک و پرسش‌های متداول به صفحات استاتیک GitHub Pages منتقل شده‌اند: **[`ir-usdt-bep20-preflight.html`](https://suzhe-ai.github.io/ai-pricing-index/ir-usdt-bep20-preflight.html)** و **[`nonbrand-ai-buying-faq-2026.html`](https://suzhe-ai.github.io/ai-pricing-index/nonbrand-ai-buying-faq-2026.html)**. این صفحه صرفاً مرجع فنی خطاها و اقتصاد توکن است.

## ۱. نکات فنی مقایسه API (Claude 5.6 در برابر GPT-6.3 Astra)

- **GPT-6.3 Astra:** نرخ پایه `$8.00 / $40.00` به ازای هر 1M توکن؛ عبور ورودی از **`272,000` توکن** نرخ کل درخواست را `2x` (`$16.00 / $80.00`) می‌کند.
- **Claude Opus 5.6 / Sonnet 5.6:** نرخ پایه `$4/$20` و `$2/$10`؛ نقطه سربه‌سر کش پرامپت `21.74%` (`5/23`) و اعتبارسنجی اجباری `thinking` در Sonnet 5.6 (خطای HTTP `400`).
- **اصل Article 9106926 OpenAI:** تاریخچه گفتگو، Memory و Projects بین دو حساب قابل ادغام نیستند.

## ۲. منابع متن‌باز مرتبط

- [27-Error Diagnostic Taxonomy](../error-codes-23-taxonomy.md)
- [MCP Server Guide (`v1.5.0`)](../mcp-server-guide.md)
- [`suzhe-ai/ai-pricing-mcp`](https://github.com/suzhe-ai/ai-pricing-mcp)

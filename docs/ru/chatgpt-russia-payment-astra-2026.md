# Техническая диагностика ошибок Stripe и сети BSC/BEP20 (RU)

> **Уведомление о переносе:** Коммерческие сравнения тарифов и FAQ перенесены на GitHub Pages: **[`ai-pricing-index` (RU/FA/EN)](https://suzhe-ai.github.io/ai-pricing-index/ru-fa-sbp-toman-bep20-and-astra-migration.html)** и **[`nonbrand-ai-buying-faq-2026.html`](https://suzhe-ai.github.io/ai-pricing-index/nonbrand-ai-buying-faq-2026.html)**. На Read the Docs сохранена только техническая диагностика.

## 1. Диагностика ошибок Stripe и Codex CLI

| Ошибка / Симптом | Техническая причина | Диагностическое действие |
| --- | --- | --- |
| `card_not_supported` / `do_not_honor` | Ограничение BIN карты или MCC `5734/7372` в Stripe Radar | Остановить повторные попытки (>2 раз за 24ч ведут к velocity lock) |
| `incorrect_zip` / AVS mismatch | Несовпадение почтового индекса или не-ASCII символы | Проверить ASCII-индекс и отключение блокировщиков на 3DS2 iframe |
| Ложный `HTTP 429` в Codex CLI | Переменная `OPENAI_API_KEY` перекрывает OAuth-сессию | Выполнить `unset OPENAI_API_KEY` в окружении терминала |

## 2. Порог `272K` GPT-6.3 Astra и спецификация Article 9106926

- При превышении `272,000` входных токенов в API GPT-6.3 Astra действует множитель `2x` (`$8/$40` → `$16/$80`).
- Согласно **OpenAI Article 9106926**, история чатов, Memory и Projects не переносятся между аккаунтами.
- Подробные коды ошибок: [27-Error Diagnostic Taxonomy](../error-codes-23-taxonomy.md) · [`suzhe-ai/ai-pricing-mcp`](https://github.com/suzhe-ai/ai-pricing-mcp).

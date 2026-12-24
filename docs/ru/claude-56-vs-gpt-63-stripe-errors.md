# Claude Opus 5.6 / Sonnet 5.6 vs GPT-6.3 Astra: экономика `272K` и ошибки HTTP 400 (RU)

> **Уведомление о переносе:** Сравнение подписок перенесено на GitHub Pages: **[`ai-pricing-index`](https://suzhe-ai.github.io/ai-pricing-index/)**. Здесь сохранены только спецификации API и коды ошибок.

## 1. Ключевые параметры API (декабрь 2026)

| Модель | Вход / 1M | Кэш / 1M | Выход / 1M | Технические особенности |
| --- | ---: | ---: | ---: | --- |
| **Claude Opus 5.6** | `$4.00` | `$0.40` | `$20.00` | `AA v5.1: 65`; запись кэша `1.25x` (безубыточность `21.74%`) |
| **Claude Sonnet 5.6** | `$2.00` | `$0.20` | `$10.00` | Обязательный `thinking` (отключение вызывает HTTP `400`) |
| **GPT-6.3 Astra** | `$8.00` | `$0.40` | `$40.00` | Порог `>272K` входных токенов удваивает ставку до `$16.00 / $80.00` |

## 2. Новые ошибки Claude 5.6 HTTP `400`

1. `claude_56_effort_thinking_conflict`
2. `claude_56_sonnet_thinking_required`
3. `claude_56_effort_midturn_switch`
4. `claude_56_thinking_block_schema_failed`

Полное описание: [Claude 5.6 vs. GPT-6.3 Astra](../claude-5-6-vs-gpt-6-3-astra.md) и [27-Error Diagnostic Taxonomy](../error-codes-23-taxonomy.md).

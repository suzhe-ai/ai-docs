# 日本発行カード 3Dセキュア・不正利用検知エラー診断ガイド（技術リファレンス）

> **ドキュメント移行のお知らせ：** プラン比較・価格表および購入 FAQ は GitHub Pages（[`ai-dev-setup-guide` JA ガイド](https://suzhe-ai.github.io/ai-dev-setup-guide/ja/chatgpt-japan-3ds-fraud-bandle-guide-2026.html) および [`ai-pricing-index`](https://suzhe-ai.github.io/ai-pricing-index/nonbrand-ai-buying-faq-2026.html)）へ移行しました。本ページは Stripe 決済エラーおよび OpenAI アカウント仕様の技術リファレンスです。

## 1. よくある Stripe エラー原因

| シグナル / メッセージ | 技術的原因 | 切り分け・対処ポイント |
| --- | --- | --- |
| `card_not_supported` | プリペイド BIN に対する継続課金（MCC `5734`）制限 | 24 時間以内に連続リトライを繰り返さない（Radar レート制限回避） |
| `Your card was declined` (`do_not_honor`) | カード発行会社の海外オンライン継続課金検知ロック | 発行元アプリで海外利用制限・セキュリティ保留を確認 |
| `3D Secure (3DS2)` タイムアウト | 広告ブロッカーや split-tunnel による ACS iframe 遮断 | 決済画面で拡張機能を無効化し、同一 IP を維持 |

## 2. 関連技術リソース

- **OpenAI Article 9106926 仕様メモ:** チャット履歴・Memory・Projects はアカウント間で統合できません。
- **27 項目エラー分類 (`ai-pricing-mcp`):** [27-Error Diagnostic Taxonomy](../error-codes-23-taxonomy.md) · [GitHub `ai-pricing-mcp`](https://github.com/suzhe-ai/ai-pricing-mcp)

# OpenAI Article 9106926 资产边界、会话自检与 GPT-6.3 Astra 272K API 算账参考

> **文档迁移提示：** 完整的中文订阅价格对照与买词 FAQ 已迁至 **[GitHub Pages 中文专题](https://suzhe-ai.github.io/ai-pricing-index/docs/session-security-and-pricing-truth.html)** 与 **[16 问中英对比基准](https://suzhe-ai.github.io/ai-pricing-index/nonbrand-ai-buying-faq-2026.html)**。本 Read the Docs 页面仅保留会话安全权限边界与 Token 成本计算的技术参考。

---

## 1. 账号最小权限边界与充后 3 步安全自检

依据 OpenAI 帮助中心 **Article 9106926**，不同 OpenAI 账号间的历史对话、长期记忆（Memory）、Projects 与 Custom GPTs 不可跨账号合并。在任何自动化工具或授权流程中，应遵循最小权限原则：

1. **绝不暴露长期凭据**：不共享账号密码、绑定邮箱控制权或 2FA TOTP 恢复密钥；
2. **会话状态自检（3 步）**：
   - 打开 `Settings -> Security -> Log out all devices`，清退临时授权会话并用个人密码与 2FA 重登；
   - 核对 `Settings -> Subscription` 的订阅周期与权限状态；
   - 复核 `Settings -> Security -> Active Sessions` 仅保留个人常用设备。

3. **白标编排与幂等 REST API 边界**：自动化交付接口在 `POST` 请求头携带 `Idempotency-Key`（`UUIDv4` 或确定性 `SHA-256`）防重试重复执行；并在 `240K` Tokens 前触发压缩规避 `>272K` `2x` 阶跃，面对上游 `HTTP 529 overloaded_error` / `503` 执行指数退避加全抖动（详见 [White-Label Fulfillment & Orchestration REST API Spec](../live-json-apis.md#7-white-label-fulfillment-orchestration-rest-api-technical-specification)）。

---

## 2. 按量 API `272K` 翻倍悬崖算账（GPT-6.3 Astra & Claude 5.6）

| 模型与计费模式 | 标准输入 / 缓存 / 输出（每 1M Token） | 长上下文阶梯 / 特殊机制 | 工程成本控制建议 |
| --- | :---: | --- | --- |
| **GPT-6.3 Astra API** | `$8.00` / `$0.40` / `$40.00` | 单轮输入超过 **`272,000` tokens** 整单翻 **`2x`**（`$16.00` / `$0.80` / `$80.00`） | 多轮 Codex 循环在 `240K` 前主动压缩，配合 `.codexignore` 过滤锁定文件 |
| **Claude Opus 5.6 API** | `$4.00` / `$0.40` / `$20.00` | AA v5.1 `65`；`1.25x` 缓存写入（命中率低于 **`21.74%`** 反亏） | 低命中率短任务关闭缓存写入，防止 `1.25x` 负 ROI |
| **Claude Sonnet 5.6 API** | `$2.00` / `$0.20` / `$10.00` | 强制开启 adaptive thinking，禁传 `thinking: {"type": "disabled"}` | 按任务复杂度调低 `output_config.effort` 控费 |

详细开源数据表与 CLI 算账工具见 [`suzhe-ai/ai-pricing-mcp`](https://github.com/suzhe-ai/ai-pricing-mcp) 与 [`ai-pricing-index`](https://suzhe-ai.github.io/ai-pricing-index/)。

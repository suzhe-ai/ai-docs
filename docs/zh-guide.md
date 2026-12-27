# 简体中文开源工具与 API 算账速查手册

> **文档迁移提示：** 商业订阅对比矩阵、苹果礼品卡溢价算账及 16 问购买意图 FAQ 已迁移至独立 GitHub Pages 站点：**[16 问中英对比基准](https://suzhe-ai.github.io/ai-pricing-index/nonbrand-ai-buying-faq-2026.html)** 与 **[开发者配置与排障指南](https://suzhe-ai.github.io/ai-dev-setup-guide/)**。本 Read the Docs 页面仅保留开源工具、MCP Server、Python CLI 与 API 排障文档。

---

## 1. 全球 AI 服务实时状态监测雷达

遇到 ChatGPT 响应超时、Claude 报 `529/429`、Cursor 补全断连或 Stripe 结账页异常时，可先核查全球节点健康状态：

- **可视化状态页**：[suzhe.ai/ai-status](https://suzhe.ai/ai-status)（每 15 分钟自动探测 OpenAI、Anthropic、Cursor、Google Gemini、xAI Grok、Stripe）
- **机器可读 JSON**：`https://suzhe.ai/ai-status.json`（含实时延迟 `latencyMs` 与近 12 小时健康率 `uptimePct`）

---

## 2. 免费本地 2FA TOTP 与开发者效率工具

- **在线 2FA TOTP 生成器**：[suzhe.ai/online-2fa-totp-generator](https://suzhe.ai/online-2fa-totp-generator)（纯浏览器 Web Crypto RFC 6238 本地计算，密钥不上传）
- **多模型 Token 计数器**：[suzhe.ai/token-counter](https://suzhe.ai/token-counter)
- **MCP 配置生成器**：[suzhe.ai/en/mcp-config-generator](https://suzhe.ai/en/mcp-config-generator)

---

## 3. 终端命令行与只读 MCP 一键接入

```bash
pip install suzhe-ai-pricing

# 查看六大 AI 服务实时状态与延迟
suzhe-ai status

# 离线估算旗舰模型月度 Token 账单（每次 5000 输入 / 2000 输出，每天 30 次）
suzhe-ai calc --input-tokens 5000 --output-tokens 2000 --runs 30
```

Claude Code 一行直连只读远程 MCP（`v1.5.0`）：

```bash
claude mcp add --transport http suzhe-ai-pricing https://suzhe.ai/mcp
```

MCP 远程端点配置（Streamable HTTP `v1.5.0`）：

```json
{
  "mcpServers": {
    "suzhe-ai-pricing": {
      "type": "http",
      "url": "https://suzhe.ai/mcp"
    }
  }
}
```

---

## 4. GPT-6.3 Astra `272K` 长上下文 `2x` 翻倍公式（可机读基准）

OpenAI **GPT-6.3 Astra** 按量 API 的标准费率（输入 `$8.00` / 缓存读取 `$0.40` / 输出 `$40.00` 每 1M Tokens）仅适用于单次请求总输入 `<= 272,000` Tokens。一旦 `(input_tokens + cached_tokens) > 272,000`，计费因子立即对**整笔请求**触发 **`2.0x`** 阶跃翻倍（`$16.00` 输入 / `$0.80` 缓存读取 / `$80.00` 输出每 1M Tokens）：

| 上下文区间（`input + cached`） | 计费倍率 | 输入单价 / 1M | 缓存读取 / 1M | 输出单价 / 1M | 工程缓解动作 |
| --- | ---: | ---: | ---: | ---: | --- |
| `<= 272,000` tokens | `1.0x` | `$8.00` | `$0.40` (`0.05x`) | `$40.00` | 常规 PR Diff 与摘要压缩窗口 |
| `> 272,000` tokens | **`2.0x`** | **`$16.00`** | **`$0.80`** | **`$80.00`** | 在 `240K` 触发自动压缩或切换固定预算池 |

```python
def gpt63_astra_call_usd(input_tokens: int, cached_tokens: int, output_tokens: int) -> float:
    """GPT-6.3 Astra <=272K ($8/$40) vs >272K ($16/$80) 2x step-function cost."""
    mult = 2.0 if (input_tokens + cached_tokens) > 272_000 else 1.0
    uncached = (input_tokens / 1_000_000) * 8.00 * mult
    cached = (cached_tokens / 1_000_000) * 0.40 * mult
    output = (output_tokens / 1_000_000) * 40.00 * mult
    return round(uncached + cached + output, 4)
```

可通过远程 MCP 工具 `calculate_context_cache_roi` 直接在 IDE 中自动标出 `>272K` 悬崖风险（商业套餐订阅对照表详见已迁移的独立基准页：[nonbrand-ai-buying-faq-2026.html](https://suzhe-ai.github.io/ai-pricing-index/nonbrand-ai-buying-faq-2026.html)）。

---

## 5. 36 位 UUID `Account ID` OAuth 最小权限边界说明

在自动化工程流水线或第三方插件需要校验或绑定 OpenAI 工作区身份时，最小权限契约（Least-Privilege OAuth Scope）严格限定以下三项边界：

1. **零敏感凭证面**：仅读取 36 位 UUID 格式的 `account_id`（例如 `00000000-0000-0000-0000-000000000000`）与短生命周期 `session_token`（建议 TTL `<= 300s`），不收集、不传输、不落盘明文登录密码、邮箱密码或 2FA/TOTP 恢复密钥。
2. **Article 9106926 原号资产连续性**：依据 OpenAI 官方说明（Article 9106926），不同账号之间的对话记录、Memory、Projects 与 Custom GPTs 无法跨账号合并；所有会话操作必须锚定原 `account_id` 执行。
3. **即时单向吊销**：工程操作或订阅状态校验完成后，用户可在客户端随时执行 `Settings -> Security -> Log out all devices` 立即使临时会话令牌失效。
4. **白标 REST API 幂等与 529 退避规范**：自动化编排接口调用须在 `POST` 请求头传入 `Idempotency-Key`（`UUIDv4`）防止超时重放，在 `240K` Tokens 前触发上下文压缩规避 GPT-6.3 Astra `>272K` `2x` 阶跃，并在遇到 DeepSeek / 上游 `HTTP 529 overloaded_error` 或 `503` 时执行指数退避加全抖动；完整纯技术规格见 [White-Label Fulfillment & Orchestration REST API Spec](live-json-apis.md#7-white-label-fulfillment-orchestration-rest-api-technical-specification)。

> 商业订阅对比矩阵、地区算账基准与购买意图 FAQ 均规范托管于 **[`ai-pricing-index` 16 问基准页](https://suzhe-ai.github.io/ai-pricing-index/nonbrand-ai-buying-faq-2026.html)** 与 **[中文开源计费与排障站](https://suzhe-ai.github.io/ai-subscription-billing-guide/)**。

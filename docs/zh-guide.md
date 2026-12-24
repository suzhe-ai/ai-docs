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

MCP 远程端点配置（Streamable HTTP `v1.5.0`）：

```json
{
  "mcpServers": {
    "suzhe-ai-pricing": {
      "url": "https://suzhe.ai/mcp"
    }
  }
}
```

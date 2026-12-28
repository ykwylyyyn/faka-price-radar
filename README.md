# 卡链通 · 比价雷达（faka.wawlp.com）— 2026 全网发卡平台与 AI 订阅实时比价公开数据与 MCP 服务

[![在线实时比价](https://img.shields.io/badge/在线比价-faka.wawlp.com-2563eb?style=flat-square)](https://faka.wawlp.com/)
[![MCP 在线接入](https://img.shields.io/badge/MCP-Streamable%20HTTP-0f172a?style=flat-square)](https://faka.wawlp.com/mcp)
[![价格协议](https://img.shields.io/badge/协议-price--radar--v1-10b981?style=flat-square)](https://faka.wawlp.com/.well-known/price-radar.json)
[![AI Agent 索引](https://img.shields.io/badge/Agent-llms.txt-6366f1?style=flat-square)](https://faka.wawlp.com/llms.txt)

> 本仓库每 6 小时自动从 **[卡链通 · 比价雷达 (https://faka.wawlp.com)](https://faka.wawlp.com/)** 同步公开脱敏行情汇总与 `price-radar-v1` 快照，并提供免密钥只读 **MCP Server（Streamable HTTP + Python stdio 桥接）** 供搜索引擎、开发者与 AI Agent 免费检索。本站只做中立客观比价与黑店避坑，不销售商品、不代收款。
>
> 最近同步时间：`2026-12-28 06:49 UTC` · 覆盖活跃店铺：**3528 家** · 公开摘要标准品：**50 组**

---

## 快速接入只读 MCP Server（登录领个人密钥 · 7 工具 + 4 资源 + 2 提示模板）

- **网站比价免登录浏览；调用 MCP 协议需先访问 [`https://faka.wawlp.com/mcp`](https://faka.wawlp.com/mcp) 免费注册/登录账号，系统将自动签发个人专属密钥（`fk_mcp_...`）并填充下方配置**
- **远程端点（Streamable HTTP `2025-03-26` & `2024-11-05`）**：[`https://faka.wawlp.com/mcp`](https://faka.wawlp.com/mcp)
- **发现清单**：[`https://faka.wawlp.com/.well-known/mcp.json`](https://faka.wawlp.com/.well-known/mcp.json) · MCP Registry 元数据见 [`server.json`](./server.json)

### 1. Cursor / Windsurf / Antigravity / VS Code（Streamable HTTP + Bearer 密钥）

```json
{
  "mcpServers": {
    "faka-compare-radar": {
      "url": "https://faka.wawlp.com/mcp",
      "headers": {
        "Authorization": "Bearer <YOUR_FAKA_MCP_KEY>"
      }
    }
  }
}
```

### 2. Claude Code CLI

```bash
claude mcp add --transport http faka-compare-radar https://faka.wawlp.com/mcp --header "Authorization: Bearer <YOUR_FAKA_MCP_KEY>"
```

### 3. Claude Desktop（`mcp-remote` 或零依赖 Python stdio 桥接）

```json
{
  "mcpServers": {
    "faka-compare-radar": {
      "command": "npx",
      "args": ["-y", "mcp-remote", "https://faka.wawlp.com/mcp", "--header", "Authorization: Bearer <YOUR_FAKA_MCP_KEY>"]
    }
  }
}
```

无 Node.js 环境可直接运行本仓库内置零依赖桥接脚本 [`mcp/faka_mcp_stdio.py`](./mcp/faka_mcp_stdio.py)：

```bash
python mcp/faka_mcp_stdio.py --api-key "<YOUR_FAKA_MCP_KEY>" --self-test
```

### 内置 MCP 能力清单

- **7 项只读工具**：
  1. `search_compare_prices(query, category?, fulfill_type?, warranty_only?, sort?, limit?)`：全网实时比价（常规底价 / 质保直充价 / 多店中位价）
  2. `get_product_detail(slug_or_id)`：单品深度比价详情（双底价、交付拆分、前 5 精选现货、官方区价与 FAQ）
  3. `get_official_region_prices(brand, spec, duration_days?)`：官方全球低价区汇率对照
  4. `get_price_drops_and_restocks(board?, period?, category?, limit?)`：24h / 7d / 30d 异常降价榜、稀缺补货、热搜与省钱榜
  5. `list_categories_and_overview()`：全站规模、9 大垂直分类与热门商品总览
  6. `check_merchant_risk(query)`：下单前核查店铺名称或域名是否命中公开黑名单
  7. `lookup_ai_error_guide(query)`：检索 403 / 429 / TOS_VIOLATION / 绑卡被拒 / 掉车报错与交付选型指南
- **Resources**：`faka://overview`、`faka://llms`、`faka://price-radar`、`faka://guides/errors`、`faka://product/{slug}`
- **Prompts**：`compare_buying_advisor`、`daily_deals_briefing`

---

# 卡链通 · 比价雷达 (faka.wawlp.com)

> 卡链通比价雷达（https://faka.wawlp.com）是中立的中文全品类数字商品与发卡平台实时比价引擎，覆盖 AI 订阅（ChatGPT Plus/Pro/Team、Claude Pro/Max、Gemini Pro/Ultra、Cursor、Grok）、影视流媒体（Netflix、Disney+、YouTube）、海外邮箱（Gmail、Outlook）、办公网盘与游戏点卡。本站仅做客观比价、降价/补货监测与黑店避坑预警，不销售商品、不代收款。

- 实时数据规模：覆盖 **3528 家**独立发卡店铺、**8689 组**标准商品实体、**50082 条**在售报价（更新时间：2026-12-28 06:49 UTC）。
- 定价与排雷口径：区分「常规最低价」「质保直充价」与「多店中位参考价」，自动过滤缺货商品、教程引流贴与黑名单跑路店铺，并附带全球官方低价区汇率对照。
- 机器发现与开放只读接口：
  - Price Radar 协议发现：`https://faka.wawlp.com/.well-known/price-radar.json`
  - 最新结构化价格快照：`https://faka.wawlp.com/data/latest.json`
  - 全量行情手册：`https://faka.wawlp.com/llms-full.txt`
  - 只读 MCP 智能体接口：`https://faka.wawlp.com/mcp`（发现清单：`https://faka.wawlp.com/.well-known/mcp.json`，免密钥支持 7 项只读工具：`search_compare_prices` / `get_product_detail` / `get_official_region_prices` / `get_price_drops_and_restocks` / `list_categories_and_overview` / `check_merchant_risk` / `lookup_ai_error_guide`，以及 Resources 与 Prompts）
  - 任意商品落地页加 `.md` 后缀或带 `Accept: text/markdown` 可直出低 Token Markdown 表格（例：`https://faka.wawlp.com/p/chatgpt-plus.md`）。

## 核心频道入口

- [全网实时比价首页](https://faka.wawlp.com/)
- [24h 降价榜、热门补货榜与口碑榜](https://faka.wawlp.com/rankings)
- [避坑黑名单与选型报错速查](https://faka.wawlp.com/blacklist)
- [AI 工具（1276 组在售）](https://faka.wawlp.com/category/ai-tools): 全网对比 ChatGPT Plus、Claude Pro、Gemini Ultra、Cursor Pro 与 Grok 代充、独享成品号及卡密实时底价、质保价与中位参考价。
- [影视会员（751 组在售）](https://faka.wawlp.com/category/streaming): 实时追踪 Netflix 4K、Disney+、YouTube Premium、腾讯视频、爱奇艺、优酷、芒果TV与B站大会员发卡及拼车现货底价与库存。
- [生活外卖券（1152 组在售）](https://faka.wawlp.com/category/life-coupons): 实时聚合美团外卖、饿了么吃货卡、肯德基、麦当劳、瑞幸、星巴克、霸王茶姬、喜茶、滴滴打车与盒马京东卡券实时标价与现货比价。
- [社媒邮箱（1075 组在售）](https://faka.wawlp.com/category/social-email): 汇总验活后的 Gmail、Outlook、Apple ID 与常见社媒账号现货价格，过滤非商品教程与黑名单店铺。
- [办公设计（630 组在售）](https://faka.wawlp.com/category/office-design): 对比 Office 365、WPS 超级会员、Notion、Figma 与 Canva 兑换码与代充渠道到手价。
- [网盘下载（122 组在售）](https://faka.wawlp.com/category/cloud-drive): 全网实时比对百度网盘、夸克网盘、迅雷等月卡/年卡兑换码与直充最低价。
- [游戏点卡（425 组在售）](https://faka.wawlp.com/category/gaming): 实时监控主流游戏点卡、充值卡与兑换码多店库存和折扣。
- [音乐听书（299 组在售）](https://faka.wawlp.com/category/music): 对比 Spotify 家庭组/个人会员、网易云黑胶与喜马拉雅 VIP 实时底价。
- [学习阅读（480 组在售）](https://faka.wawlp.com/category/learning): 汇总多邻国 Super、微信读书与知乎盐选会员现货比价与质保标注。
- [云服务与流量卡（36 组在售）](https://faka.wawlp.com/category/cloud-esim): 对比境外漫游 eSIM、云服务器与代理流量卡实时可用库存与单日底价。

## 热门商品实时行情（含常规底价 / 质保直充价 / 多店中位价）

| 商品名称 | 分类 | 常规最低价 | 质保直充价 | 多店中位价 | 在售店数 | 详情比价页 |
| :--- | :--- | :---: | :---: | :---: | :---: | :--- |
| OpenAI Plus · 代充 · 30天 | AI 工具 | ¥37.00 | ¥37.00 | ¥115.56 | 246 家 | https://faka.wawlp.com/p/chatgpt-plus |
| OpenAI Pro 5x · 代充 · 30天 | AI 工具 | ¥573.00 | ¥573.00 | ¥650.00 | 211 家 | https://faka.wawlp.com/p/chatgpt-pro-5x |
| OpenAI Pro 200 · 代充 · 30天 | AI 工具 | ¥900.90 | ¥900.90 | ¥1024.34 | 169 家 | https://faka.wawlp.com/p/chatgpt-pro-200 |
| OpenAI Pro 50x · 代充 · 30天 | AI 工具 | ¥699.00 | ¥699.00 | ¥3150.39 | 80 家 | https://faka.wawlp.com/p/chatgpt-pro-50x |
| OpenAI Team · 卡密 · 按量 | AI 工具 | ¥1.88 | ¥16.00 | ¥40.13 | 74 家 | https://faka.wawlp.com/p/chatgpt-team |
| OpenAI Go · 代充 · 30天 | AI 工具 | ¥26.99 | ¥26.99 | ¥33.00 | 149 家 | https://faka.wawlp.com/p/chatgpt-go |
| OpenAI API · 代充 · 按量 | AI 工具 | ¥37.30 | — | ¥80.64 | 277 家 | https://faka.wawlp.com/p/openai-api |
| Claude Pro · 代充 · 30天 | AI 工具 | ¥128.00 | ¥135.00 | ¥164.65 | 126 家 | https://faka.wawlp.com/p/claude-pro |
| Claude Max · 独享成品号 | AI 工具 | ¥510.00 | ¥1169.48 | ¥1271.75 | 32 家 | https://faka.wawlp.com/p/claude-max |
| Claude Max 5x · 代充 | AI 工具 | ¥630.00 | ¥630.00 | ¥900.00 | 215 家 | https://faka.wawlp.com/p/claude-max-5x |
| Claude Max 20x · 代充 | AI 工具 | ¥1450.00 | ¥1520.00 | ¥1848.00 | 193 家 | https://faka.wawlp.com/p/claude-max-20x |
| Google Gemini AI Pro · 卡密 | AI 工具 | ¥1.20 | ¥68.20 | ¥69.30 | 144 家 | https://faka.wawlp.com/p/gemini-pro |
| Google Gemini Ultra 20x · 独享成品号 · 30天 | AI 工具 | ¥899.00 | ¥899.00 | ¥1270.00 | 79 家 | https://faka.wawlp.com/p/gemini-ultra-20x |
| Google Gemini Ultra 5x · 代充 · 30天 | AI 工具 | ¥408.00 | ¥408.00 | ¥660.00 | 226 家 | https://faka.wawlp.com/p/gemini-ultra-5x |
| Cursor Pro · 卡密 · 30天 | AI 工具 | ¥60.72 | ¥210.00 | ¥76.29 | 69 家 | https://faka.wawlp.com/p/cursor-pro |
| Grok Plus · 代充 · 30天 | AI 工具 | ¥51.00 | ¥51.00 | ¥66.00 | 197 家 | https://faka.wawlp.com/p/grok-plus |
| Grok SuperGrok · 代充 · 30天 | AI 工具 | ¥70.00 | ¥70.00 | ¥720.50 | 117 家 | https://faka.wawlp.com/p/grok-supergrok |
| 即梦AI · 卡密 · 30天 | AI 工具 | ¥58.94 | ¥90.00 | ¥327.75 | 57 家 | https://faka.wawlp.com/p/jimeng-ai |

## 近 24 小时异常降价精选

1. **加拿大+1 2~3天会员账号**（其他数字商品）— 疑似新活动骤降 · 直降 ¥16.69 — https://faka.wawlp.com/p/ent_eca18adde69fe8e3
2. **Claude Pro · 独享成品号 · 3天**（AI 工具）— 疑似新活动骤降 · 直降 ¥456.25 — https://faka.wawlp.com/p/ent_80146edc0e5c326b
3. **喀麦隆+237 2~3天会员账号**（其他数字商品）— 疑似新活动骤降 · 直降 ¥16.70 — https://faka.wawlp.com/p/ent_9a32124caf92eac9
4. **美国+1 2-3天会员账号**（其他数字商品）— 疑似新活动骤降 · 直降 ¥17.67 — https://faka.wawlp.com/p/ent_a58507ade8043462
5. **Telegram · 独享成品号 · 按量**（社媒邮箱）— 疑似新活动骤降 · 直降 ¥10.50 — https://faka.wawlp.com/p/ent_510bea0467b9e1b6
6. **Canva · 卡密**（办公设计）— 单店异常骤降 · 直降 ¥11.17 — https://faka.wawlp.com/p/ent_27bbcdc6ae7df1f1

## 近 24 小时热门刚补货

1. **Muse · 独享成品号**（AI 工具）— 刚补货 — https://faka.wawlp.com/p/ent_71cb02b0fb931080
2. **OpenAI API · 代充 · 按量**（AI 工具）— 刚补货 — https://faka.wawlp.com/p/ent_ab4abde0d83217ab
3. **Google Gemini Antigravity · 卡密**（AI 工具）— 刚补货 — https://faka.wawlp.com/p/ent_0d31e53a42fc2fc6
4. **OpenAI API · 卡密 · 按量**（AI 工具）— 刚补货 — https://faka.wawlp.com/p/ent_d642597149f407b5
5. **Google Gemini Ultra 5x · 代充 · 30天**（AI 工具）— 刚补货 — https://faka.wawlp.com/p/ent_5e6e8628b89a9d28
6. **Claude Max 5x · 代充**（AI 工具）— 刚补货 — https://faka.wawlp.com/p/ent_80d11d72cd377c06

## 避坑与选型指南

- [ChatGPT Plus 购买避坑指南：为什么有的卖 ¥20 有的卖 ¥120？](https://faka.wawlp.com/guides/chatgpt-plus-buying-guide): 拆解拼车车位、低价区成品号与本人直充带质保三档价差原因，教你结合常规底价、质保直充价与多店中位价避免踩坑。
- [发卡网四种交付形态全解析：本人直充、独享成品号、卡密与拼车怎么选](https://faka.wawlp.com/guides/delivery-types-explained): 从封号风险、质保周期、是否保留个人对话记录与适用人群四个维度，横向对比数字商品常见交付方式。
- [AI 订阅高频报错速查手册：403 / 429 / TOS_VIOLATION / 绑卡被拒 / 掉车排查](https://faka.wawlp.com/guides/ai-error-codes): 汇总 OpenAI、Claude、Gemini、Cursor 常见风控与报错原因及买家应对方案，快速定位节点、额度与售后问题。
- [Google Gemini AI Pro / Ultra 5x / Ultra 20x 规格区别与比价攻略](https://faka.wawlp.com/guides/gemini-ultra-buying-guide): 理清 Google One AI 订阅不同档位权益、官方低价区汇率折算与发卡代充/成品号选购要点。
- [Claude Pro 与 Claude Max 稳定防封指南与合规直充比价](https://faka.wawlp.com/guides/claude-pro-max-guide): 解析 Anthropic 账号风控触发点、纯净住宅节点要求以及优先筛选标注全程质保的商家方法。
- [Netflix / Disney+ / YouTube / Spotify 合租拼车与发卡避坑要点](https://faka.wawlp.com/guides/streaming-sharing-guide): 对比合租家庭组车位与独享号优缺点，关注同住验证、掉车补拉时效与官方低价区参考基准。

## 官方交流与线报渠道

- 微信公众号：**AI线报测评官**（每日推送 AI 史低降价、稀缺补货与黑店预警）
- 小红书：**AI工具实测官**（AI 工具横向实测、订阅避坑与省钱攻略）

---

## 其他开放只读数据接口

1. **LLMs 索引**：[`https://faka.wawlp.com/llms.txt`](https://faka.wawlp.com/llms.txt) / [`https://faka.wawlp.com/llms-full.txt`](https://faka.wawlp.com/llms-full.txt)（本仓库备份见 [`docs/prices-full.md`](./docs/prices-full.md)）
2. **标准 `price-radar-v1` JSON 快照**：[`https://faka.wawlp.com/.well-known/price-radar.json`](https://faka.wawlp.com/.well-known/price-radar.json) -> [`https://faka.wawlp.com/data/latest.json`](https://faka.wawlp.com/data/latest.json)（本仓库备份见 [`data/snapshot.json`](./data/snapshot.json)）
3. **低 Token Markdown 内容协商**：任意商品页或 MCP 文档加 `.md` 后缀（如 [`https://faka.wawlp.com/p/chatgpt-plus.md`](https://faka.wawlp.com/p/chatgpt-plus.md)、[`https://faka.wawlp.com/mcp.md`](https://faka.wawlp.com/mcp.md)）或携带 `Accept: text/markdown` 请求头直出 Markdown 表格。

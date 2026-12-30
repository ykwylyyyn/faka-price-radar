# 卡链通 · 比价雷达（faka.wawlp.com）— 2026 全网发卡平台与 AI 订阅实时比价公开数据与 MCP 服务

[![在线实时比价](https://img.shields.io/badge/在线比价-faka.wawlp.com-2563eb?style=flat-square)](https://faka.wawlp.com/)
[![MCP 在线接入](https://img.shields.io/badge/MCP-Streamable%20HTTP-0f172a?style=flat-square)](https://faka.wawlp.com/mcp)
[![价格协议](https://img.shields.io/badge/协议-price--radar--v1-10b981?style=flat-square)](https://faka.wawlp.com/.well-known/price-radar.json)
[![AI Agent 索引](https://img.shields.io/badge/Agent-llms.txt-6366f1?style=flat-square)](https://faka.wawlp.com/llms.txt)

> 本仓库每 6 小时自动从 **[卡链通 · 比价雷达 (https://faka.wawlp.com)](https://faka.wawlp.com/)** 同步公开脱敏行情汇总与 `price-radar-v1` 快照，并提供免密钥只读 **MCP Server（Streamable HTTP + Python stdio 桥接）** 供搜索引擎、开发者与 AI Agent 免费检索。本站只做中立客观比价与黑店避坑，不销售商品、不代收款。
>
> 最近同步时间：`2026-12-30 19:39 UTC` · 覆盖活跃店铺：**3721 家** · 公开摘要标准品：**50 组**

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

- 实时数据规模：覆盖 **3721 家**独立发卡店铺、**8849 组**标准商品实体、**33726 条**在售报价（更新时间：2026-12-30 19:30 UTC）。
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
- [AI 工具（1426 组在售）](https://faka.wawlp.com/category/ai-tools): 全网对比 ChatGPT Plus、Claude Pro、Gemini Ultra、Cursor Pro 与 Grok 代充、独享成品号及卡密实时底价、质保价与中位参考价。
- [影视会员（647 组在售）](https://faka.wawlp.com/category/streaming): 实时追踪 Netflix 4K、Disney+、YouTube Premium、腾讯视频、爱奇艺、优酷、芒果TV与B站大会员发卡及拼车现货底价与库存。
- [生活外卖券（940 组在售）](https://faka.wawlp.com/category/life-coupons): 实时聚合美团外卖、饿了么吃货卡、肯德基、麦当劳、瑞幸、星巴克、霸王茶姬、喜茶、滴滴打车与盒马京东卡券实时标价与现货比价。
- [社媒邮箱（842 组在售）](https://faka.wawlp.com/category/social-email): 汇总验活后的 Gmail、Outlook、Apple ID 与常见社媒账号现货价格，过滤非商品教程与黑名单店铺。
- [办公设计（520 组在售）](https://faka.wawlp.com/category/office-design): 对比 Office 365、WPS 超级会员、Notion、Figma 与 Canva 兑换码与代充渠道到手价。
- [网盘下载（111 组在售）](https://faka.wawlp.com/category/cloud-drive): 全网实时比对百度网盘、夸克网盘、迅雷等月卡/年卡兑换码与直充最低价。
- [游戏点卡（287 组在售）](https://faka.wawlp.com/category/gaming): 实时监控主流游戏点卡、充值卡与兑换码多店库存和折扣。
- [音乐听书（282 组在售）](https://faka.wawlp.com/category/music): 对比 Spotify 家庭组/个人会员、网易云黑胶与喜马拉雅 VIP 实时底价。
- [学习阅读（372 组在售）](https://faka.wawlp.com/category/learning): 汇总多邻国 Super、微信读书与知乎盐选会员现货比价与质保标注。
- [云服务与流量卡（37 组在售）](https://faka.wawlp.com/category/cloud-esim): 对比境外漫游 eSIM、云服务器与代理流量卡实时可用库存与单日底价。

## 热门商品实时行情（含常规底价 / 质保直充价 / 多店中位价）

| 商品名称 | 分类 | 常规最低价 | 质保直充价 | 多店中位价 | 在售店数 | 详情比价页 |
| :--- | :--- | :---: | :---: | :---: | :---: | :--- |
| OpenAI Plus · 代充 · 30天 | AI 工具 | ¥37.00 | ¥37.00 | ¥116.00 | 259 家 | https://faka.wawlp.com/p/chatgpt-plus |
| OpenAI Pro 5x · 代充 · 30天 | AI 工具 | ¥573.00 | ¥573.00 | ¥649.77 | 218 家 | https://faka.wawlp.com/p/chatgpt-pro-5x |
| OpenAI Pro 200 · 代充 · 30天 | AI 工具 | ¥914.50 | ¥914.50 | ¥1029.16 | 168 家 | https://faka.wawlp.com/p/chatgpt-pro-200 |
| OpenAI Pro 50x · 代充 · 30天 | AI 工具 | ¥699.00 | ¥699.00 | ¥3150.39 | 87 家 | https://faka.wawlp.com/p/chatgpt-pro-50x |
| OpenAI Team · 卡密 · 按量 | AI 工具 | ¥1.88 | ¥5.50 | ¥21.20 | 138 家 | https://faka.wawlp.com/p/chatgpt-team |
| OpenAI Go · 代充 · 30天 | AI 工具 | ¥26.71 | ¥26.71 | ¥33.00 | 167 家 | https://faka.wawlp.com/p/chatgpt-go |
| OpenAI API · 代充 · 按量 | AI 工具 | ¥19.98 | — | ¥80.30 | 287 家 | https://faka.wawlp.com/p/openai-api |
| Claude Pro · 代充 · 30天 | AI 工具 | ¥128.00 | ¥134.87 | ¥162.75 | 141 家 | https://faka.wawlp.com/p/claude-pro |
| Claude Max · 独享成品号 | AI 工具 | ¥499.00 | ¥499.00 | ¥1265.00 | 33 家 | https://faka.wawlp.com/p/claude-max |
| Claude Max 5x · 代充 | AI 工具 | ¥630.00 | ¥630.00 | ¥899.50 | 224 家 | https://faka.wawlp.com/p/claude-max-5x |
| Claude Max 20x · 代充 | AI 工具 | ¥1365.00 | ¥1520.00 | ¥1850.00 | 198 家 | https://faka.wawlp.com/p/claude-max-20x |
| Google Gemini AI Pro · 卡密 | AI 工具 | ¥1.20 | ¥11.66 | ¥69.30 | 150 家 | https://faka.wawlp.com/p/gemini-pro |
| Google Gemini Ultra 20x · 代充 | AI 工具 | ¥668.00 | ¥668.00 | ¥1400.00 | 125 家 | https://faka.wawlp.com/p/gemini-ultra-20x |
| Google Gemini Ultra 5x · 代充 · 30天 | AI 工具 | ¥408.00 | ¥408.00 | ¥663.25 | 221 家 | https://faka.wawlp.com/p/gemini-ultra-5x |
| Cursor Pro · 卡密 · 30天 | AI 工具 | ¥50.00 | ¥210.00 | ¥76.70 | 70 家 | https://faka.wawlp.com/p/cursor-pro |
| Grok Plus · 代充 · 30天 | AI 工具 | ¥51.00 | ¥51.00 | ¥66.00 | 204 家 | https://faka.wawlp.com/p/grok-plus |
| Grok SuperGrok · 代充 · 30天 | AI 工具 | ¥31.00 | ¥31.00 | ¥720.50 | 130 家 | https://faka.wawlp.com/p/grok-supergrok |
| 即梦AI · 卡密 · 30天 | AI 工具 | ¥69.90 | ¥90.00 | ¥327.75 | 56 家 | https://faka.wawlp.com/p/jimeng-ai |

## 近 24 小时异常降价精选

1. **质保30天 Supergro Gro Premium**（其他数字商品）— 疑似新活动骤降 · 直降 ¥121.75 — https://faka.wawlp.com/p/ent_7d01b61ff30b13c0
2. **Canva · 卡密**（办公设计）— 单店异常骤降 · 直降 ¥11.17 — https://faka.wawlp.com/p/ent_27bbcdc6ae7df1f1
3. **Claude Pro · 卡密 · 30天**（AI 工具）— 单店异常骤降 · 直降 ¥115.20 — https://faka.wawlp.com/p/ent_9652daa590cbc8c0
4. **Google Gemini Antigravity · 独享成品号 · 30天**（AI 工具）— 多店新活动大促 · 直降 ¥79.80 — https://faka.wawlp.com/p/ent_68b0a2c7e5e20568
5. **OpenAI Plus · 卡密 · 3天**（AI 工具）— 多店新活动大促 · 直降 ¥17.62 — https://faka.wawlp.com/p/ent_78a3cd9a60fff3d6
6. **Facebook 账号 · 卡密 · 30天**（社媒邮箱）— 单店异常骤降 · 直降 ¥15.00 — https://faka.wawlp.com/p/ent_107d1ea0e073cb3e

## 近 24 小时热门刚补货

1. **OpenAI API · 代充 · 按量**（AI 工具）— 刚补货 — https://faka.wawlp.com/p/ent_ab4abde0d83217ab
2. **Muse · 独享成品号**（AI 工具）— 刚补货 — https://faka.wawlp.com/p/ent_71cb02b0fb931080
3. **Google Gemini Antigravity · 卡密**（AI 工具）— 刚补货 — https://faka.wawlp.com/p/ent_0d31e53a42fc2fc6
4. **OpenAI API · 卡密 · 按量**（AI 工具）— 刚补货 — https://faka.wawlp.com/p/ent_d642597149f407b5
5. **Claude Max 5x · 代充**（AI 工具）— 刚补货 — https://faka.wawlp.com/p/ent_80d11d72cd377c06
6. **Grok Plus · 代充 · 30天**（AI 工具）— 刚补货 — https://faka.wawlp.com/p/ent_7e36cb960eba598e

## 避坑与选型指南

- [ChatGPT Plus 购买避坑指南：为什么有的卖 ¥20 有的卖 ¥120？](https://faka.wawlp.com/guides/chatgpt-plus-buying-guide): 拆解拼车车位、低价区成品号与本人直充带质保三档价差原因，教你结合常规底价、质保直充价与多店中位价避免踩坑。
- [发卡网四种交付形态全解析：本人直充、独享成品号、卡密与拼车怎么选](https://faka.wawlp.com/guides/delivery-types-explained): 从封号风险、质保周期、是否保留个人对话记录与适用人群四个维度，横向对比数字商品常见交付方式。
- [AI 订阅高频报错速查手册：403 / 429 / TOS_VIOLATION / 绑卡被拒 / 掉车排查](https://faka.wawlp.com/guides/ai-error-codes): 汇总 OpenAI、Claude、Gemini、Cursor 常见风控与报错原因及买家应对方案，快速定位节点、额度与售后问题。
- [Google Gemini AI Pro / Ultra 5x / Ultra 20x 规格区别与比价攻略](https://faka.wawlp.com/guides/gemini-ultra-buying-guide): 理清 Google One AI 订阅不同档位权益、官方低价区汇率折算与发卡代充/成品号选购要点。
- [Claude Pro 与 Claude Max 稳定防封指南与合规直充比价](https://faka.wawlp.com/guides/claude-pro-max-guide): 解析 Anthropic 账号风控触发点、纯净住宅节点要求以及优先筛选标注全程质保的商家方法。
- [Netflix / Disney+ / YouTube / Spotify 合租拼车与发卡避坑要点](https://faka.wawlp.com/guides/streaming-sharing-guide): 对比合租家庭组车位与独享号优缺点，关注同住验证、掉车补拉时效与官方低价区参考基准。
- [肯德基 / 麦当劳 / 必胜客优惠券与代金券怎么买最便宜（2026 实时比价攻略）](https://faka.wawlp.com/guides/kfc-mcdonalds-coupon-guide): 拆解肯德基、麦当劳、必胜客电子代金券、代下单与官方大神卡价差，教你用多店中位价与实时核销规则买到真低价餐饮券。
- [美团外卖券与饿了么吃货卡省钱指南：电子卡券比价与核销避坑](https://faka.wawlp.com/guides/meituan-eleme-takeout-coupon-guide): 对比美团神券、美团外卖会员、饿了么超级吃货卡与直充红包到手价，理清通用券与限品类券的使用门槛。
- [瑞幸 / 霸王茶姬 / 星巴克 / 喜茶电子饮品券怎么买划算（全网实时比价）](https://faka.wawlp.com/guides/luckin-chagee-coffee-coupon-guide): 汇总瑞幸咖啡、霸王茶姬、星巴克与喜茶电子饮品券、面值卡与兑换码全网现货比价，帮高频喝咖啡茶饮用户省下 30%-50%。
- [腾讯视频 / 爱奇艺 / 优酷 / 芒果TV / B站会员比价指南（手机端与电视端区别）](https://faka.wawlp.com/guides/tencent-iqiyi-video-vip-guide): 理清国内五大视频平台普通 VIP 与超级影视/电视端 SVIP 差异，实时对比月卡、季卡、年卡官方直充与兑换码全网低价。
- [百度网盘 / 夸克网盘 / 迅雷 SVIP 与 WPS 超级会员兑换码及直充比价攻略](https://faka.wawlp.com/guides/netdisk-wps-vip-guide): 对比百度网盘 SVIP、夸克网盘、迅雷超级会员与 WPS 超级会员/大会员月卡与年卡现货底价，拆解扩容权益与激活注意事项。
- [Cursor Pro 与 AI 编程订阅怎么买更稳：直充、成品号与额度风控避坑](https://faka.wawlp.com/guides/cursor-pro-coding-ai-guide): 解析 Cursor Pro 快速请求额度、慢速队列、成品号风控与本人账号合规直充价格区间，帮开发者买到稳定省心的 AI 编程会员。
- [MCP 实时比价插件接入教程：让 Claude / Cursor / AI 助手自动查全网低价](https://faka.wawlp.com/guides/mcp-ai-agent-price-radar-guide): 手把手教你 1 分钟接入卡链通比价雷达只读 MCP 服务（https://faka.wawlp.com/mcp），让 AI 智能体自动查底价、质保价、24h 降价榜与黑店风控。
- [数字商品与会员直充买前 5 步验店自查清单：避开黑店与低价引流陷阱](https://faka.wawlp.com/guides/digital-goods-anti-scam-checklist): 总结购买 AI 会员、影视会员与电子卡券前最有效的 5 步核查方法，配合中位价偏离检测与公众号买前验店把翻车率降到最低。

## 官方交流与线报渠道

- 微信公众号：**AI线报测评官**（每日推送 AI 史低降价、稀缺补货与黑店预警）
- 小红书：**AI工具实测官**（AI 工具横向实测、订阅避坑与省钱攻略）

---

## 其他开放只读数据接口

1. **LLMs 索引**：[`https://faka.wawlp.com/llms.txt`](https://faka.wawlp.com/llms.txt) / [`https://faka.wawlp.com/llms-full.txt`](https://faka.wawlp.com/llms-full.txt)（本仓库备份见 [`docs/prices-full.md`](./docs/prices-full.md)）
2. **标准 `price-radar-v1` JSON 快照**：[`https://faka.wawlp.com/.well-known/price-radar.json`](https://faka.wawlp.com/.well-known/price-radar.json) -> [`https://faka.wawlp.com/data/latest.json`](https://faka.wawlp.com/data/latest.json)（本仓库备份见 [`data/snapshot.json`](./data/snapshot.json)）
3. **低 Token Markdown 内容协商**：任意商品页或 MCP 文档加 `.md` 后缀（如 [`https://faka.wawlp.com/p/chatgpt-plus.md`](https://faka.wawlp.com/p/chatgpt-plus.md)、[`https://faka.wawlp.com/mcp.md`](https://faka.wawlp.com/mcp.md)）或携带 `Accept: text/markdown` 请求头直出 Markdown 表格。

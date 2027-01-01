# 卡链通 · 比价雷达 (faka.wawlp.com)

> 卡链通比价雷达（https://faka.wawlp.com）是中立的中文全品类数字商品与发卡平台实时比价引擎，覆盖 AI 订阅（ChatGPT Plus/Pro/Team、Claude Pro/Max、Gemini Pro/Ultra、Cursor、Grok）、影视流媒体（Netflix、Disney+、YouTube）、海外邮箱（Gmail、Outlook）、办公网盘与游戏点卡。本站仅做客观比价、降价/补货监测与黑店避坑预警，不销售商品、不代收款。

- 实时数据规模：覆盖 **3946 家**独立发卡店铺、**9119 组**标准商品实体、**35376 条**在售报价（更新时间：2027-01-01 19:57 UTC）。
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
- [AI 工具（1546 组在售）](https://faka.wawlp.com/category/ai-tools): 全网对比 ChatGPT Plus、Claude Pro、Gemini Ultra、Cursor Pro 与 Grok 代充、独享成品号及卡密实时底价、质保价与中位参考价。
- [影视会员（608 组在售）](https://faka.wawlp.com/category/streaming): 实时追踪 Netflix 4K、Disney+、YouTube Premium、腾讯视频、爱奇艺、优酷、芒果TV与B站大会员发卡及拼车现货底价与库存。
- [生活外卖券（1011 组在售）](https://faka.wawlp.com/category/life-coupons): 实时聚合美团外卖、饿了么吃货卡、肯德基、麦当劳、瑞幸、星巴克、霸王茶姬、喜茶、滴滴打车与盒马京东卡券实时标价与现货比价。
- [社媒邮箱（846 组在售）](https://faka.wawlp.com/category/social-email): 汇总验活后的 Gmail、Outlook、Apple ID 与常见社媒账号现货价格，过滤非商品教程与黑名单店铺。
- [办公设计（541 组在售）](https://faka.wawlp.com/category/office-design): 对比 Office 365、WPS 超级会员、Notion、Figma 与 Canva 兑换码与代充渠道到手价。
- [网盘下载（111 组在售）](https://faka.wawlp.com/category/cloud-drive): 全网实时比对百度网盘、夸克网盘、迅雷等月卡/年卡兑换码与直充最低价。
- [游戏点卡（275 组在售）](https://faka.wawlp.com/category/gaming): 实时监控主流游戏点卡、充值卡与兑换码多店库存和折扣。
- [音乐听书（288 组在售）](https://faka.wawlp.com/category/music): 对比 Spotify 家庭组/个人会员、网易云黑胶与喜马拉雅 VIP 实时底价。
- [学习阅读（402 组在售）](https://faka.wawlp.com/category/learning): 汇总多邻国 Super、微信读书与知乎盐选会员现货比价与质保标注。
- [云服务与流量卡（39 组在售）](https://faka.wawlp.com/category/cloud-esim): 对比境外漫游 eSIM、云服务器与代理流量卡实时可用库存与单日底价。

## 热门商品实时行情（含常规底价 / 质保直充价 / 多店中位价）

| 商品名称 | 分类 | 常规最低价 | 质保直充价 | 多店中位价 | 在售店数 | 详情比价页 |
| :--- | :--- | :---: | :---: | :---: | :---: | :--- |
| OpenAI Plus · 代充 · 30天 | AI 工具 | ¥37.00 | ¥37.00 | ¥116.00 | 280 家 | https://faka.wawlp.com/p/chatgpt-plus |
| OpenAI Pro 5x · 代充 | AI 工具 | ¥477.00 | ¥580.00 | ¥655.00 | 237 家 | https://faka.wawlp.com/p/chatgpt-pro-5x |
| OpenAI Pro 200 · 代充 | AI 工具 | ¥165.08 | ¥962.76 | ¥1038.80 | 184 家 | https://faka.wawlp.com/p/chatgpt-pro-200 |
| OpenAI Pro 50x · 代充 · 30天 | AI 工具 | ¥699.00 | ¥699.00 | ¥3180.00 | 91 家 | https://faka.wawlp.com/p/chatgpt-pro-50x |
| OpenAI Team · 卡密 · 按量 | AI 工具 | ¥1.88 | ¥5.50 | ¥23.52 | 163 家 | https://faka.wawlp.com/p/chatgpt-team |
| OpenAI Go · 代充 · 30天 | AI 工具 | ¥26.65 | ¥26.65 | ¥33.00 | 176 家 | https://faka.wawlp.com/p/chatgpt-go |
| OpenAI API · 代充 · 按量 | AI 工具 | ¥19.40 | — | ¥80.30 | 304 家 | https://faka.wawlp.com/p/openai-api |
| Claude Pro · 代充 · 30天 | AI 工具 | ¥128.00 | ¥133.90 | ¥163.90 | 150 家 | https://faka.wawlp.com/p/claude-pro |
| Claude Max · 独享成品号 | AI 工具 | ¥499.00 | ¥499.00 | ¥1265.00 | 36 家 | https://faka.wawlp.com/p/claude-max |
| Claude Max 5x · 代充 | AI 工具 | ¥630.00 | ¥630.00 | ¥900.00 | 236 家 | https://faka.wawlp.com/p/claude-max-5x |
| Claude Max 20x · 代充 | AI 工具 | ¥1365.00 | ¥1520.00 | ¥1854.00 | 212 家 | https://faka.wawlp.com/p/claude-max-20x |
| Google Gemini AI Pro · 卡密 | AI 工具 | ¥1.20 | ¥10.60 | ¥69.30 | 150 家 | https://faka.wawlp.com/p/gemini-pro |
| Google Gemini Ultra 20x · 代充 | AI 工具 | ¥668.00 | ¥668.00 | ¥1400.00 | 134 家 | https://faka.wawlp.com/p/gemini-ultra-20x |
| Google Gemini Ultra 5x · 代充 · 30天 | AI 工具 | ¥208.46 | ¥408.00 | ¥660.00 | 228 家 | https://faka.wawlp.com/p/gemini-ultra-5x |
| Cursor Pro · 卡密 · 30天 | AI 工具 | ¥17.60 | ¥17.60 | ¥76.50 | 73 家 | https://faka.wawlp.com/p/cursor-pro |
| Grok Plus · 代充 · 30天 | AI 工具 | ¥51.00 | ¥51.00 | ¥66.00 | 205 家 | https://faka.wawlp.com/p/grok-plus |
| Grok SuperGrok · 代充 · 30天 | AI 工具 | ¥31.00 | ¥31.00 | ¥712.80 | 145 家 | https://faka.wawlp.com/p/grok-supergrok |
| 即梦AI · 卡密 · 30天 | AI 工具 | ¥69.90 | ¥90.00 | ¥327.75 | 56 家 | https://faka.wawlp.com/p/jimeng-ai |
| 可灵AI · 卡密 | AI 工具 | ¥288.00 | ¥288.00 | ¥345.60 | 38 家 | https://faka.wawlp.com/p/keling-ai |
| 通义千问 · 代充 · 360天 | AI 工具 | ¥157.89 | — | ¥901.12 | 3 家 | https://faka.wawlp.com/p/qwen-ai |
| Netflix 4K · 独享成品号 · 30天 | 影视会员 | ¥20.00 | ¥20.00 | ¥22.50 | 7 家 | https://faka.wawlp.com/p/netflix-4k |
| YouTube Premium · CDK · 30天 | 影视会员 | ¥25.00 | ¥25.00 | ¥25.30 | 11 家 | https://faka.wawlp.com/p/youtube-premium |
| Spotify Individual · 卡密 | 音乐听书 | ¥4.20 | — | ¥399.00 | 2 家 | https://faka.wawlp.com/p/spotify-premium |
| Microsoft 365 · 独享成品号 | 办公设计 | ¥2.13 | — | ¥2.40 | 42 家 | https://faka.wawlp.com/p/microsoft-365 |
| WPS 超级会员 · 代充 · 360天 | 办公设计 | ¥74.74 | — | ¥85.24 | 7 家 | https://faka.wawlp.com/p/wps-vip |
| 百度网盘 SVIP · 代充 · 90天 | 网盘下载 | ¥38.30 | — | ¥60.10 | 7 家 | https://faka.wawlp.com/p/baidu-netdisk |
| 夸克网盘 SVIP · 卡密 · 30天 | 网盘下载 | ¥10.89 | — | ¥10.89 | 11 家 | https://faka.wawlp.com/p/quark-netdisk |
| 迅雷 SVIP · 代充 · 360天 | 网盘下载 | ¥72.73 | — | ¥150.86 | 7 家 | https://faka.wawlp.com/p/xunlei-vip |
| 游戏加速器 奇游加速器 · 代充 | 游戏点卡 | ¥1.00 | — | ¥14.41 | 5 家 | https://faka.wawlp.com/p/game-accelerator |
| Steam 资格/普号 · 卡密 | 游戏点卡 | ¥1.10 | — | ¥1.20 | 20 家 | https://faka.wawlp.com/p/steam-card |
| Gmail · 独享成品号 · 按量 | 社媒邮箱 | ¥1.05 | ¥6.00 | ¥13.50 | 195 家 | https://faka.wawlp.com/p/gmail |
| Outlook · 卡密 | 社媒邮箱 | ¥1.00 | ¥1.00 | ¥2.09 | 35 家 | https://faka.wawlp.com/p/outlook |
| Apple ID · 代充 · 30天 | 社媒邮箱 | ¥985.00 | ¥985.00 | ¥1065.00 | 27 家 | https://faka.wawlp.com/p/apple-id |
| QQ会员 黄钻 · 代充 · 30天 | 社媒邮箱 | ¥9.57 | — | ¥11.30 | 6 家 | https://faka.wawlp.com/p/qq-vip |
| Duolingo Super · 卡密 · 30天 | 学习阅读 | ¥1.10 | ¥1.10 | ¥2.08 | 25 家 | https://faka.wawlp.com/p/duolingo-super |
| 知乎盐选 盐选会员 · 代充 · 90天 | 学习阅读 | ¥6.01 | — | ¥31.43 | 7 家 | https://faka.wawlp.com/p/zhihu-vip |
| Keep · 代充 · 360天 | 学习阅读 | ¥30.68 | — | ¥67.47 | 7 家 | https://faka.wawlp.com/p/keep-vip |
| 腾讯视频 VIP · 代充 · 30天 | 影视会员 | ¥16.25 | ¥20.94 | ¥20.23 | 7 家 | https://faka.wawlp.com/p/tencent-video |
| 爱奇艺 黄金VIP · 代充 · 30天 | 影视会员 | ¥14.59 | — | ¥15.70 | 7 家 | https://faka.wawlp.com/p/iqiyi-vip |
| 优酷 SVIP · 代充 · 90天 | 影视会员 | ¥28.43 | — | ¥40.82 | 7 家 | https://faka.wawlp.com/p/youku-vip |
| 芒果TV 全屏VIP · 代充 · 30天 | 影视会员 | ¥7.01 | — | ¥19.10 | 7 家 | https://faka.wawlp.com/p/mango-tv |
| B站 大会员 · 代充 · 90天 | 影视会员 | ¥35.44 | — | ¥42.33 | 8 家 | https://faka.wawlp.com/p/bilibili-vip |
| 京东 Plus会员 · 代充 · 360天 | 生活外卖券 | ¥70.08 | — | ¥71.45 | 5 家 | https://faka.wawlp.com/p/jd-vip |
| 网易云音乐 黑胶VIP · 代充 · 90天 | 音乐听书 | ¥14.21 | ¥22.47 | ¥22.19 | 7 家 | https://faka.wawlp.com/p/netease-music |
| QQ音乐 绿钻 · 代充 · 360天 | 音乐听书 | ¥64.53 | — | ¥145.15 | 9 家 | https://faka.wawlp.com/p/qq-music |
| 酷狗音乐 · 代充 · 360天 | 音乐听书 | ¥54.06 | — | ¥123.94 | 7 家 | https://faka.wawlp.com/p/kugou-music |
| 喜马拉雅 VIP · 代充 · 30天 | 音乐听书 | ¥9.72 | ¥15.46 | ¥12.17 | 7 家 | https://faka.wawlp.com/p/ximalaya-vip |
| 美团 代金券 · 代充 · 7天 | 生活外卖券 | ¥4.38 | — | ¥6.67 | 7 家 | https://faka.wawlp.com/p/meituan-coupon |
| 饿了么 超级吃货卡 · 代充 · 360天 | 生活外卖券 | ¥81.81 | — | ¥85.31 | 7 家 | https://faka.wawlp.com/p/eleme-coupon |
| 瑞幸 23元代金券 · 代充 | 生活外卖券 | ¥15.17 | — | ¥15.49 | 5 家 | https://faka.wawlp.com/p/luckin-coffee |
| 星巴克 饮品券 · 卡密 | 生活外卖券 | ¥7.32 | ¥19.71 | ¥25.15 | 7 家 | https://faka.wawlp.com/p/starbucks-coupon |
| 肯德基 餐饮券 · 代充 · 30天 | 生活外卖券 | ¥12.50 | — | ¥13.07 | 7 家 | https://faka.wawlp.com/p/kfc-coupon |
| 麦当劳 单品券 · 卡密 | 生活外卖券 | ¥5.35 | — | ¥17.55 | 4 家 | https://faka.wawlp.com/p/mcdonalds-coupon |
| 塔斯汀 单品券 · 卡密 | 生活外卖券 | ¥2.19 | ¥13.98 | ¥12.11 | 3 家 | https://faka.wawlp.com/p/tastien-coupon |
| 霸王茶姬 20元代金券 · 代充 | 生活外卖券 | ¥17.93 | — | ¥18.48 | 7 家 | https://faka.wawlp.com/p/chagee-coupon |
| 喜茶 10元代金券 · 代充 | 生活外卖券 | ¥8.89 | — | ¥9.47 | 5 家 | https://faka.wawlp.com/p/heytea-coupon |
| 必胜客 餐饮券 · 代充 · 360天 | 生活外卖券 | ¥27.78 | — | ¥28.79 | 6 家 | https://faka.wawlp.com/p/pizza-hut |
| 滴滴 20元出行券 · 代充 | 生活外卖券 | ¥14.64 | ¥14.74 | ¥16.36 | 6 家 | https://faka.wawlp.com/p/didi-coupon |
| 盒马 100元礼品卡 · 礼品卡 | 生活外卖券 | ¥97.30 | ¥104.05 | ¥101.54 | 5 家 | https://faka.wawlp.com/p/hema-card |
| 话费充值 10元 · 代充 | 生活外卖券 | ¥5.57 | — | ¥10.13 | 5 家 | https://faka.wawlp.com/p/phone-topup |
| OpenAI Pro 5x · 代充 · 30天 | AI 工具 | ¥573.00 | ¥573.00 | ¥650.00 | 231 家 | https://faka.wawlp.com/p/ent_8ec24688ff40e230 |
| OpenAI Plus · 独享成品号 · 30天 | AI 工具 | ¥1.08 | ¥31.90 | ¥80.00 | 222 家 | https://faka.wawlp.com/p/ent_b8223c501037691f |
| OpenAI Plus · 代充 · 30天 | AI 工具 | ¥37.00 | ¥37.00 | ¥119.00 | 185 家 | https://faka.wawlp.com/p/ent_3db9c13f8c42a6ce |
| OpenAI Pro 200 · 代充 · 30天 | AI 工具 | ¥37.00 | ¥37.00 | ¥1030.00 | 181 家 | https://faka.wawlp.com/p/ent_ccd103ffe420f5b2 |
| OpenAI Plus · 代充 · 30天 | AI 工具 | ¥116.10 | ¥116.10 | ¥136.50 | 159 家 | https://faka.wawlp.com/p/ent_42048554f02a0db3 |
| OpenAI Go · 代充 · 30天 | AI 工具 | ¥26.66 | ¥26.66 | ¥33.00 | 157 家 | https://faka.wawlp.com/p/ent_f3a066987142cac7 |
| Google Gemini AI Pro · 代充 · 30天 | AI 工具 | ¥49.00 | ¥95.00 | ¥125.00 | 130 家 | https://faka.wawlp.com/p/ent_e23f8a0536aab492 |
| Google Gemini 资格/普号 · 独享成品号 · 30天 | AI 工具 | ¥94.00 | ¥130.90 | ¥130.90 | 129 家 | https://faka.wawlp.com/p/ent_caa824c2587525c6 |
| Google Gemini Antigravity · 独享成品号 · 30天 | AI 工具 | ¥33.63 | ¥58.00 | ¥106.70 | 129 家 | https://faka.wawlp.com/p/ent_68b0a2c7e5e20568 |
| OpenAI Pro 200 · 代充 · 30天 | AI 工具 | ¥960.00 | ¥960.00 | ¥1055.00 | 113 家 | https://faka.wawlp.com/p/ent_b36e7365ec17b5ed |
| OpenAI Pro 5x · 代充 · 30天 | AI 工具 | ¥595.00 | ¥595.00 | ¥640.00 | 112 家 | https://faka.wawlp.com/p/ent_46079f80391f197f |
| Google Gemini AI Pro · 卡密 · 30天 | AI 工具 | ¥106.00 | ¥106.00 | ¥119.90 | 107 家 | https://faka.wawlp.com/p/ent_892cbd486a6756b4 |
| OpenAI Pro 10x · 代充 · 30天 | AI 工具 | ¥37.00 | ¥37.00 | ¥671.00 | 98 家 | https://faka.wawlp.com/p/ent_5882f102dabf9291 |
| OpenAI Pro 5x · 代充 · 30天 | AI 工具 | ¥610.00 | ¥610.00 | ¥672.00 | 98 家 | https://faka.wawlp.com/p/ent_17cd7ab5f1a6596f |
| Google Gemini Ultra 20x · 代充 · 30天 | AI 工具 | ¥535.00 | ¥588.00 | ¥1379.00 | 96 家 | https://faka.wawlp.com/p/ent_483af625a39063ad |
| OpenAI Plus · 卡密 · 30天 | AI 工具 | ¥29.00 | ¥60.50 | ¥120.00 | 95 家 | https://faka.wawlp.com/p/ent_0c75fe0064cc2acf |
| Google Gemini Ultra 20x · 独享成品号 · 30天 | AI 工具 | ¥377.42 | ¥377.42 | ¥1270.00 | 95 家 | https://faka.wawlp.com/p/ent_ec3eaf94db28a26a |
| Notion Plus · 卡密 · 90天 | 办公设计 | ¥5.00 | ¥5.30 | ¥6.00 | 95 家 | https://faka.wawlp.com/p/ent_03c3111e48dace8c |
| Grok SuperGrok · 卡密 · 30天 | AI 工具 | ¥59.00 | ¥64.50 | ¥248.75 | 94 家 | https://faka.wawlp.com/p/ent_c52e8c359853005a |
| Google Gemini Ultra 5x · 独享成品号 · 30天 | AI 工具 | ¥428.97 | ¥428.97 | ¥669.00 | 89 家 | https://faka.wawlp.com/p/ent_c72c31f089c1baf8 |
| Grok Plus · 卡密 · 30天 | AI 工具 | ¥49.81 | ¥57.20 | ¥71.50 | 86 家 | https://faka.wawlp.com/p/ent_0991d2c0f61da12d |
| OpenAI Pro 5x · 代充 · 30天 | AI 工具 | ¥579.00 | ¥579.00 | ¥623.86 | 81 家 | https://faka.wawlp.com/p/ent_ca635e91c98601c4 |
| Grok SuperGrok · 独享成品号 · 30天 | AI 工具 | ¥47.94 | ¥47.94 | ¥588.00 | 81 家 | https://faka.wawlp.com/p/ent_a5de12892a06850f |
| OpenAI Pro 5x · 卡密 · 30天 | AI 工具 | ¥400.00 | ¥400.00 | ¥660.00 | 80 家 | https://faka.wawlp.com/p/ent_96d36dd002d9ce36 |
| Google Gemini AI Pro · 独享成品号 · 90天 | AI 工具 | ¥29.00 | ¥29.90 | ¥53.90 | 76 家 | https://faka.wawlp.com/p/ent_60f1b1174ef6a859 |
| Grok Plus · 代充 · 30天 | AI 工具 | ¥51.00 | ¥51.00 | ¥61.20 | 76 家 | https://faka.wawlp.com/p/ent_d0881b2b8dd8cb50 |
| OpenAI Pro 200 · 代充 · 30天 | AI 工具 | ¥605.00 | ¥605.00 | ¥1376.10 | 75 家 | https://faka.wawlp.com/p/ent_a5c722853e8dfba0 |
| OpenAI Go · 代充 · 30天 | AI 工具 | ¥31.79 | ¥31.79 | ¥40.46 | 74 家 | https://faka.wawlp.com/p/ent_085c17daad589163 |
| Google Gemini Ultra 20x · 拼车车位 · 30天 | AI 工具 | ¥184.99 | — | ¥1089.00 | 74 家 | https://faka.wawlp.com/p/ent_bea61d2037413746 |
| OpenAI Team · 拼车车位 · 30天 | AI 工具 | ¥115.00 | — | ¥219.00 | 72 家 | https://faka.wawlp.com/p/ent_11497c6a0e8d5807 |
| Google Gemini AI Pro · 独享成品号 · 30天 | AI 工具 | ¥47.00 | ¥101.00 | ¥118.34 | 71 家 | https://faka.wawlp.com/p/ent_8807d7a86eeeca8c |
| OpenAI Pro 50x · 代充 · 30天 | AI 工具 | ¥2860.00 | ¥2860.00 | ¥3049.98 | 69 家 | https://faka.wawlp.com/p/ent_73edf15805c3ab4a |
| OpenAI Plus · 礼品卡 · 30天 | AI 工具 | ¥58.62 | ¥113.00 | ¥63.80 | 68 家 | https://faka.wawlp.com/p/ent_c388b28b0c351ce3 |
| OpenAI Plus · 卡密 · 30天 | AI 工具 | ¥58.00 | ¥58.00 | ¥120.00 | 66 家 | https://faka.wawlp.com/p/ent_8b7030e900e16eba |
| Google Gemini Ultra 5x · 拼车车位 · 30天 | AI 工具 | ¥195.00 | — | ¥667.80 | 65 家 | https://faka.wawlp.com/p/ent_fd58e503510e2797 |
| OpenAI Pro 200 · CDK · 30天 | AI 工具 | ¥960.00 | ¥960.00 | ¥1056.00 | 64 家 | https://faka.wawlp.com/p/ent_c40a5184ebd2889f |
| OpenAI Pro 10x · 代充 · 30天 | AI 工具 | ¥625.00 | ¥625.00 | ¥715.00 | 64 家 | https://faka.wawlp.com/p/ent_368ce0a47c2b32c1 |
| OpenAI Plus · 独享成品号 · 30天 | AI 工具 | ¥37.00 | ¥68.00 | ¥76.00 | 63 家 | https://faka.wawlp.com/p/ent_e13bb4c779d8b4b0 |
| OpenAI Pro 5x · CDK · 30天 | AI 工具 | ¥583.80 | ¥583.80 | ¥617.00 | 62 家 | https://faka.wawlp.com/p/ent_10e3e314c93f5a97 |
| Cursor Ultra · 独享成品号 · 30天 | AI 工具 | ¥879.00 | ¥879.00 | ¥1225.50 | 62 家 | https://faka.wawlp.com/p/ent_18f823d43ab48b1c |
| OpenAI Pro 5x · CDK · 30天 | AI 工具 | ¥589.80 | ¥589.80 | ¥650.00 | 58 家 | https://faka.wawlp.com/p/ent_14a43af9eedfa979 |
| Grok SuperGrok · 代充 · 30天 | AI 工具 | ¥56.10 | ¥56.10 | ¥2182.00 | 58 家 | https://faka.wawlp.com/p/ent_ab0f1002e162749b |
| OpenAI Plus · 独享成品号 · 30天 | AI 工具 | ¥60.00 | ¥60.00 | ¥69.19 | 57 家 | https://faka.wawlp.com/p/ent_8e3764de72928ebf |
| Adobe · 卡密 · 360天 | 办公设计 | ¥1.70 | ¥2.61 | ¥3.00 | 57 家 | https://faka.wawlp.com/p/ent_265bb6fc4ac0faa2 |
| Google Gemini Antigravity · 独享成品号 · 90天 | AI 工具 | ¥38.00 | ¥52.46 | ¥86.88 | 57 家 | https://faka.wawlp.com/p/ent_f9aaa808c40daabd |
| OpenAI Pro 200 · 卡密 · 30天 | AI 工具 | ¥989.93 | ¥989.93 | ¥1100.00 | 56 家 | https://faka.wawlp.com/p/ent_333e04e1d6ca086d |
| OpenAI Pro 10x · 代充 · 30天 | AI 工具 | ¥580.00 | ¥580.00 | ¥660.00 | 54 家 | https://faka.wawlp.com/p/ent_9a1e21a65d7b3889 |
| 剪映 · 独享成品号 · 30天 | 办公设计 | ¥11.93 | ¥11.93 | ¥24.07 | 54 家 | https://faka.wawlp.com/p/ent_60305734f60ec1da |
| Claude Max 5x · 代充 · 30天 | AI 工具 | ¥526.90 | ¥660.00 | ¥962.50 | 54 家 | https://faka.wawlp.com/p/ent_4eac1430071a3ad5 |
| Grok Plus · 独享成品号 · 30天 | AI 工具 | ¥25.00 | ¥34.38 | ¥40.57 | 54 家 | https://faka.wawlp.com/p/ent_0c750d1a194b0c56 |
| Google Gemini AI Pro · 拼车车位 · 30天 | AI 工具 | ¥60.44 | — | ¥140.00 | 50 家 | https://faka.wawlp.com/p/ent_fe1a141ebb42bc7a |

## 近 24 小时异常降价精选

1. **YouTube Premium · 独享成品号**（影视会员）— 疑似新活动骤降 · 直降 ¥21.25 — https://faka.wawlp.com/p/ent_5bc066ab91a0f7b0
2. **OpenAI API · 代充 · 按量**（AI 工具）— 多店新活动大促 · 直降 ¥56.62 — https://faka.wawlp.com/p/ent_ab4abde0d83217ab
3. **Canva · 卡密**（办公设计）— 单店异常骤降 · 直降 ¥11.17 — https://faka.wawlp.com/p/ent_27bbcdc6ae7df1f1
4. **Claude Pro · 卡密 · 30天**（AI 工具）— 单店异常骤降 · 直降 ¥115.20 — https://faka.wawlp.com/p/ent_9652daa590cbc8c0
5. **大善人AI · Mac mini 远程托管**（AI 工具）— 疑似新活动骤降 · 直降 ¥741.00 — https://faka.wawlp.com/p/ent_3d710f8c13960bb4
6. **OpenAI Plus · 卡密 · 3天**（AI 工具）— 多店新活动大促 · 直降 ¥17.62 — https://faka.wawlp.com/p/ent_78a3cd9a60fff3d6
7. **OpenAI Team · 拼车车位 · 7天**（AI 工具）— 单店异常骤降 · 直降 ¥37.00 — https://faka.wawlp.com/p/ent_72c93ea1b0696ced
8. **Google Gemini Antigravity · 独享成品号 · 730天**（AI 工具）— 多店新活动大促 · 直降 ¥22.81 — https://faka.wawlp.com/p/ent_93a28121084b7f55
9. **Claude 普号 · 卡密 · 30天**（AI 工具）— 疑似新活动骤降 · 直降 ¥138.10 — https://faka.wawlp.com/p/ent_f902f6881cacd264
10. **OpenAI Plus · 卡密**（AI 工具）— 多店新活动大促 · 直降 ¥102.30 — https://faka.wawlp.com/p/ent_0e9f5a51387719f3
11. **OpenAI Plus · 卡密 · 30天**（AI 工具）— 单店异常骤降 · 直降 ¥78.00 — https://faka.wawlp.com/p/ent_0c75fe0064cc2acf
12. **OpenAI Team · 独享成品号**（AI 工具）— 多店新活动大促 · 直降 ¥16.00 — https://faka.wawlp.com/p/ent_a5a630e100d47ae1

## 近 24 小时热门刚补货

1. **OpenAI API · 代充 · 按量**（AI 工具）— 刚补货 — https://faka.wawlp.com/p/ent_ab4abde0d83217ab
2. **Google Gemini Antigravity · 卡密**（AI 工具）— 刚补货 — https://faka.wawlp.com/p/ent_0d31e53a42fc2fc6
3. **Muse · 独享成品号**（AI 工具）— 刚补货 — https://faka.wawlp.com/p/ent_71cb02b0fb931080
4. **OpenAI API · 卡密 · 按量**（AI 工具）— 刚补货 — https://faka.wawlp.com/p/ent_d642597149f407b5
5. **Claude Max 5x · 代充**（AI 工具）— 刚补货 — https://faka.wawlp.com/p/ent_80d11d72cd377c06
6. **Google Gemini Ultra 5x · 代充 · 30天**（AI 工具）— 刚补货 — https://faka.wawlp.com/p/ent_5e6e8628b89a9d28
7. **OpenAI Plus · 独享成品号 · 30天**（AI 工具）— 刚补货 — https://faka.wawlp.com/p/ent_b8223c501037691f
8. **Claude Max 20x · 代充**（AI 工具）— 刚补货 — https://faka.wawlp.com/p/ent_7a3e0bbf333d37eb
9. **OpenAI Plus · 独享成品号**（AI 工具）— 刚补货 — https://faka.wawlp.com/p/ent_a8f38e9694b5e9d9
10. **OpenAI Plus · 代充 · 30天**（AI 工具）— 刚补货 — https://faka.wawlp.com/p/ent_3db9c13f8c42a6ce
11. **OpenAI Pro 200 · 代充**（AI 工具）— 刚补货 — https://faka.wawlp.com/p/ent_ad12583e8b88cae3
12. **OpenAI Team · 卡密 · 按量**（AI 工具）— 刚补货 — https://faka.wawlp.com/p/ent_470136e1b8abcd12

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

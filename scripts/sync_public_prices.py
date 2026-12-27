from __future__ import annotations

import json
from datetime import datetime, timezone
from pathlib import Path
import httpx

SITE = "https://faka.wawlp.com"
ROOT = Path(__file__).resolve().parents[1]


def main() -> int:
    with httpx.Client(timeout=30.0, follow_redirects=True, headers={"User-Agent": "FakaPriceRadarPublicSync/1.0"}) as c:
        llms_compact = c.get(f"{SITE}/llms.txt").text.strip()
        llms_full = c.get(f"{SITE}/llms-full.txt").text.strip()
        latest = c.get(f"{SITE}/data/latest.json").json()
        snap = c.get(f"{SITE}/data/snapshot.json").json()

    # Safety assertion: never publish internal fields
    raw_snap = json.dumps(snap, ensure_ascii=False)
    for bad in ("source_key", "engine_type", "\"go_url\"", "linked_fingerprint"):
        if bad in raw_snap:
            raise RuntimeError(f"Refusing to publish sensitive token: {bad}")

    (ROOT / "docs" / "prices-full.md").write_text(llms_full + "\n", encoding="utf-8")
    (ROOT / "data" / "latest.json").write_text(json.dumps(latest, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    (ROOT / "data" / "snapshot.json").write_text(json.dumps(snap, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")

    updated = datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M UTC")
    readme = f"""# 卡链通 · 比价雷达（faka.wawlp.com）— 2026 全网发卡平台与 AI 订阅实时比价公开数据与 MCP 服务

[![在线实时比价](https://img.shields.io/badge/在线比价-faka.wawlp.com-2563eb?style=flat-square)](https://faka.wawlp.com/)
[![MCP 在线接入](https://img.shields.io/badge/MCP-Streamable%20HTTP-0f172a?style=flat-square)](https://faka.wawlp.com/mcp)
[![价格协议](https://img.shields.io/badge/协议-price--radar--v1-10b981?style=flat-square)](https://faka.wawlp.com/.well-known/price-radar.json)
[![AI Agent 索引](https://img.shields.io/badge/Agent-llms.txt-6366f1?style=flat-square)](https://faka.wawlp.com/llms.txt)

> 本仓库每 6 小时自动从 **[卡链通 · 比价雷达 (https://faka.wawlp.com)](https://faka.wawlp.com/)** 同步公开脱敏行情汇总与 `price-radar-v1` 快照，并提供免密钥只读 **MCP Server（Streamable HTTP + Python stdio 桥接）** 供搜索引擎、开发者与 AI Agent 免费检索。本站只做中立客观比价与黑店避坑，不销售商品、不代收款。
>
> 最近同步时间：`{updated}` · 覆盖活跃店铺：**{snap.get('active_shop_count', 0)} 家** · 公开摘要标准品：**{snap.get('product_count', 0)} 组**

---

## 快速接入只读 MCP Server（登录领个人密钥 · 7 工具 + 4 资源 + 2 提示模板）

- **网站比价免登录浏览；调用 MCP 协议需先访问 [`https://faka.wawlp.com/mcp`](https://faka.wawlp.com/mcp) 免费注册/登录账号，系统将自动签发个人专属密钥（`fk_mcp_...`）并填充下方配置**
- **远程端点（Streamable HTTP `2025-03-26` & `2024-11-05`）**：[`https://faka.wawlp.com/mcp`](https://faka.wawlp.com/mcp)
- **发现清单**：[`https://faka.wawlp.com/.well-known/mcp.json`](https://faka.wawlp.com/.well-known/mcp.json) · MCP Registry 元数据见 [`server.json`](./server.json)

### 1. Cursor / Windsurf / Antigravity / VS Code（Streamable HTTP + Bearer 密钥）

```json
{{
  "mcpServers": {{
    "faka-compare-radar": {{
      "url": "https://faka.wawlp.com/mcp",
      "headers": {{
        "Authorization": "Bearer <YOUR_FAKA_MCP_KEY>"
      }}
    }}
  }}
}}
```

### 2. Claude Code CLI

```bash
claude mcp add --transport http faka-compare-radar https://faka.wawlp.com/mcp --header "Authorization: Bearer <YOUR_FAKA_MCP_KEY>"
```

### 3. Claude Desktop（`mcp-remote` 或零依赖 Python stdio 桥接）

```json
{{
  "mcpServers": {{
    "faka-compare-radar": {{
      "command": "npx",
      "args": ["-y", "mcp-remote", "https://faka.wawlp.com/mcp", "--header", "Authorization: Bearer <YOUR_FAKA_MCP_KEY>"]
    }}
  }}
}}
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
- **Resources**：`faka://overview`、`faka://llms`、`faka://price-radar`、`faka://guides/errors`、`faka://product/{{slug}}`
- **Prompts**：`compare_buying_advisor`、`daily_deals_briefing`

---

{llms_compact}

---

## 其他开放只读数据接口

1. **LLMs 索引**：[`https://faka.wawlp.com/llms.txt`](https://faka.wawlp.com/llms.txt) / [`https://faka.wawlp.com/llms-full.txt`](https://faka.wawlp.com/llms-full.txt)（本仓库备份见 [`docs/prices-full.md`](./docs/prices-full.md)）
2. **标准 `price-radar-v1` JSON 快照**：[`https://faka.wawlp.com/.well-known/price-radar.json`](https://faka.wawlp.com/.well-known/price-radar.json) -> [`https://faka.wawlp.com/data/latest.json`](https://faka.wawlp.com/data/latest.json)（本仓库备份见 [`data/snapshot.json`](./data/snapshot.json)）
3. **低 Token Markdown 内容协商**：任意商品页或 MCP 文档加 `.md` 后缀（如 [`https://faka.wawlp.com/p/chatgpt-plus.md`](https://faka.wawlp.com/p/chatgpt-plus.md)、[`https://faka.wawlp.com/mcp.md`](https://faka.wawlp.com/mcp.md)）或携带 `Accept: text/markdown` 请求头直出 Markdown 表格。
"""
    (ROOT / "README.md").write_text(readme, encoding="utf-8")
    print(f"SYNCED_PUBLIC_REPO shops={snap.get('active_shop_count')} products={snap.get('product_count')} readme_bytes={len(readme)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

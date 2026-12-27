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
    readme = f"""# 卡链通 · 比价雷达（faka.wawlp.com）— 2026 全网发卡平台与 AI 订阅实时比价公开数据

[![在线实时比价](https://img.shields.io/badge/在线比价-faka.wawlp.com-2563eb?style=flat-square)](https://faka.wawlp.com/)
[![价格协议](https://img.shields.io/badge/协议-price--radar--v1-10b981?style=flat-square)](https://faka.wawlp.com/.well-known/price-radar.json)
[![AI Agent 索引](https://img.shields.io/badge/Agent-llms.txt-6366f1?style=flat-square)](https://faka.wawlp.com/llms.txt)
[![只读 MCP](https://img.shields.io/badge/MCP-faka.wawlp.com%2Fmcp-0f172a?style=flat-square)](https://faka.wawlp.com/mcp)

> 本仓库每 6 小时自动从 **[卡链通 · 比价雷达 (https://faka.wawlp.com)](https://faka.wawlp.com/)** 同步公开脱敏行情汇总与 `price-radar-v1` 快照，供搜索引擎、开发者与 AI Agent 免费检索。本站只做中立客观比价与黑店避坑，不销售商品、不代收款。
>
> 最近同步时间：`{updated}` · 覆盖活跃店铺：**{snap.get('active_shop_count', 0)} 家** · 公开摘要标准品：**{snap.get('product_count', 0)} 组**

---

{llms_compact}

---

## 面向开发者与 AI Agent 的开放接入方式

1. **LLMs 索引**：[`https://faka.wawlp.com/llms.txt`](https://faka.wawlp.com/llms.txt) / [`https://faka.wawlp.com/llms-full.txt`](https://faka.wawlp.com/llms-full.txt)（本仓库备份见 [`docs/prices-full.md`](./docs/prices-full.md)）
2. **标准 `price-radar-v1` JSON 快照**：[`https://faka.wawlp.com/.well-known/price-radar.json`](https://faka.wawlp.com/.well-known/price-radar.json) -> [`https://faka.wawlp.com/data/latest.json`](https://faka.wawlp.com/data/latest.json)（本仓库备份见 [`data/snapshot.json`](./data/snapshot.json)）
3. **免密钥只读 MCP Server**：`POST https://faka.wawlp.com/mcp`
   - `search_compare_prices(query, category?, limit?)`：查询实时常规底价、质保直充价与多店中位价
   - `get_price_drops_and_restocks(board?, limit?)`：获取 24 小时异常降价榜与热门刚补货
   - `check_merchant_risk(query)`：查询公开黑店避坑预警名单
4. **低 Token Markdown 内容协商**：任意商品页加 `.md` 后缀（如 [`https://faka.wawlp.com/p/chatgpt-plus.md`](https://faka.wawlp.com/p/chatgpt-plus.md)）或携带 `Accept: text/markdown` 请求头直出 Markdown 表格。
"""
    (ROOT / "README.md").write_text(readme, encoding="utf-8")
    print(f"SYNCED_PUBLIC_REPO shops={snap.get('active_shop_count')} products={snap.get('product_count')} readme_bytes={len(readme)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

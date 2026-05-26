#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Optional: fetch Feishu/Lark IM messages via Open API into lark_export/.

Requires env:
  FEISHU_APP_ID, FEISHU_APP_SECRET, FEISHU_USER_ACCESS_TOKEN
  FEISHU_CHAT_IDS (comma-separated chat_id list)
  LARK_EXPORT_DIR (default ./lark_export)

Does NOT print secrets. User must comply with company policy and law.
"""

from __future__ import annotations

import json
import os
import sys
from datetime import datetime
from pathlib import Path

try:
    import requests
except ImportError:
    print("请先安装: pip install -r requirements.txt", file=sys.stderr)
    sys.exit(1)

BASE = "https://open.feishu.cn/open-apis"


def env(name: str, required: bool = True) -> str:
    v = os.environ.get(name, "").strip()
    if required and not v:
        print(f"[错误] 缺少环境变量 {name}，参见 lark-collect.md", file=sys.stderr)
        sys.exit(1)
    return v


def tenant_token(app_id: str, app_secret: str) -> str:
    r = requests.post(
        f"{BASE}/auth/v3/tenant_access_token/internal",
        json={"app_id": app_id, "app_secret": app_secret},
        timeout=30,
    )
    r.raise_for_status()
    data = r.json()
    if data.get("code") != 0:
        raise RuntimeError(data.get("msg", "tenant token failed"))
    return data["tenant_access_token"]


def list_messages(user_token: str, chat_id: str, page_size: int = 50) -> list[dict]:
    items: list[dict] = []
    page_token = None
    headers = {"Authorization": f"Bearer {user_token}"}
    while True:
        params: dict = {"container_id_type": "chat", "container_id": chat_id, "page_size": page_size}
        if page_token:
            params["page_token"] = page_token
        r = requests.get(f"{BASE}/im/v1/messages", headers=headers, params=params, timeout=30)
        r.raise_for_status()
        body = r.json()
        if body.get("code") != 0:
            raise RuntimeError(body.get("msg", "list messages failed"))
        data = body.get("data") or {}
        items.extend(data.get("items") or [])
        if not data.get("has_more"):
            break
        page_token = data.get("page_token")
    return items


def message_text(msg: dict) -> str:
    try:
        content = json.loads(msg.get("body", {}).get("content") or "{}")
        return content.get("text") or content.get("content") or str(content)
    except (json.JSONDecodeError, TypeError):
        return str(msg.get("body", ""))


def main() -> int:
    app_id = env("FEISHU_APP_ID")
    app_secret = env("FEISHU_APP_SECRET")
    user_token = env("FEISHU_USER_ACCESS_TOKEN")
    chat_ids = [c.strip() for c in env("FEISHU_CHAT_IDS").split(",") if c.strip()]
    out_dir = Path(env("LARK_EXPORT_DIR", required=False) or "./lark_export").expanduser()
    out_dir.mkdir(parents=True, exist_ok=True)

    # Validate app creds (tenant token); messages use user token per Feishu docs
    _ = tenant_token(app_id, app_secret)

    stamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    for chat_id in chat_ids:
        safe = chat_id.replace("/", "_")[:40]
        out_file = out_dir / f"api_chat_{safe}_{stamp}.json"
        messages = list_messages(user_token, chat_id)
        rows = []
        for m in messages:
            rows.append(
                {
                    "message_id": m.get("message_id"),
                    "create_time": m.get("create_time"),
                    "sender": m.get("sender", {}).get("id"),
                    "text": message_text(m),
                }
            )
        out_file.write_text(json.dumps(rows, ensure_ascii=False, indent=2), encoding="utf-8")
        print(f"已导出 {len(rows)} 条消息 -> {out_file}")

    print("请继续运行: python lark_evidence.py --dir", out_dir)
    return 0


if __name__ == "__main__":
    try:
        sys.exit(main())
    except requests.HTTPError as e:
        print(f"[HTTP 错误] {e}", file=sys.stderr)
        sys.exit(1)
    except Exception as e:
        print(f"[错误] {e}", file=sys.stderr)
        sys.exit(1)

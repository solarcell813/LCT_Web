"""News 頁：content/news.md → docs/data/news.js（只有文字，沒有照片）"""

from __future__ import annotations

import re

from .common import CONTENT, DATA, Notes, fmt_date, inline_html, parse_tables, write_js

MD = CONTENT / "news.md"
AREA = "news"

# 標籤 → CSS class（沒列到的標籤用預設的 rose 色）
TAG_CLASS = {"publication": "pub", "award": "award", "media": "event", "event": "event"}


def build(notes: Notes, force: bool = False) -> None:
    if not MD.exists():
        notes.add(AREA, "找不到 content/news.md，News 頁不會更新")
        return
    tables = parse_tables(MD)
    for h in tables:
        if h != "News":
            notes.add(AREA, f"news.md 的「## {h}」不會被讀取（只讀「## News」）")

    items = []
    for i, r in enumerate(tables.get("News", [])):
        title, date, link = r.get("標題", ""), r.get("日期", ""), r.get("連結", "")
        if not title:
            notes.add(AREA, "news.md 有一列沒有標題，已跳過")
            continue
        if not re.fullmatch(r"\d{4}(-\d{1,2})?(-\d{1,2})?", date):
            notes.add(AREA, f"「{title}」的日期「{date}」格式不對（要寫 YYYY-MM），排序可能不正確")
        if link and not link.startswith(("http://", "https://")):
            notes.add(AREA, f"「{title}」的連結「{link}」不是 http(s) 開頭，已忽略")
            link = ""
        tag = r.get("標籤", "")
        d = fmt_date(date)
        item = {"date": d["short"], "key": d["key"], "order": i,
                "tag": tag, "tagClass": TAG_CLASS.get(tag.lower(), ""),
                "title": inline_html(title), "link": link, "body": inline_html(r.get("內文", ""))}
        # 中文版（選填；留空 = 中文版也顯示英文）
        for col, k in (("中文標題", "title"), ("中文內文", "body")):
            if r.get(col):
                item[f"{k}_zh"] = inline_html(r[col])
        items.append(item)

    # 由新到舊；同一個月份維持表格順序（key 留著給中文版排日期格式用）
    items.sort(key=lambda x: x["order"])
    items.sort(key=lambda x: x["key"], reverse=True)
    for x in items:
        del x["order"]

    wrote = write_js(DATA / "news.js", "NEWS", items)
    print(f"news: {len(items)} 則{'，更新 news.js' if wrote else ''}")

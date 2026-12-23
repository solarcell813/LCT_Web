"""Publications 頁：content/publications.md → docs/data/publications.js（只有文字）

依年份由新到舊分組；同一年維持表格順序；編號由上到下連續。
"""

from __future__ import annotations

import re

from .common import CONTENT, DATA, Notes, inline_html, parse_tables, write_js

MD = CONTENT / "publications.md"
AREA = "publications"


def build(notes: Notes, force: bool = False) -> None:
    if not MD.exists():
        notes.add(AREA, "找不到 content/publications.md，Publications 頁不會更新")
        return
    tables = parse_tables(MD)
    for h in tables:
        if h != "Publications":
            notes.add(AREA, f"publications.md 的「## {h}」不會被讀取（只讀「## Publications」）")

    years: dict[str, list[dict]] = {}
    for r in tables.get("Publications", []):
        title, year, link = r.get("標題", ""), r.get("年份", ""), r.get("連結", "")
        if not title:
            notes.add(AREA, "publications.md 有一列沒有標題，已跳過")
            continue
        if not re.fullmatch(r"\d{4}", year):
            notes.add(AREA, f"「{title[:40]}」的年份「{year}」格式不對（要寫 4 位數年份），已跳過")
            continue
        if link and not link.startswith(("http://", "https://")):
            notes.add(AREA, f"「{title[:40]}」的連結「{link}」不是 http(s) 開頭，已忽略")
            link = ""
        years.setdefault(year, []).append(
            {"title": inline_html(title), "journal": inline_html(r.get("期刊", "")), "link": link})

    out, n = [], 0
    for y in sorted(years, reverse=True):
        for it in years[y]:
            n += 1
            it["num"] = n
        out.append({"year": y, "items": years[y]})

    wrote = write_js(DATA / "publications.js", "PUBLICATIONS", out)
    print(f"publications: {n} 篇{'，更新 publications.js' if wrote else ''}")

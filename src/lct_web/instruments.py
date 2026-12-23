"""Instruments 頁：content/instruments.md + raw_pic/instrument/ → docs/data/instruments.js、docs/images/instrument/*.webp

- 「## 分區」表：代號、標題、簡稱、顏色
- 「## 儀器」表：照片欄（逗號分隔）的照片輸出 800／1600；封面留空 = 第一張照片
- 詳細說明留空 = 卡片不能點開
"""

from __future__ import annotations

import re

from .common import CONTENT, DATA, IMAGES, RAW, Notes, convert, inline_html, parse_tables, photos_in, prune, slug, web_path, write_js

MD = CONTENT / "instruments.md"
SRC = RAW / "instrument"
OUT = IMAGES / "instrument"
SIZES = (800, 1600)
AREA = "instruments"
PREFER = [".jpg", ".jpeg", ".png", ".webp", ".tif", ".tiff"]
COLORS = {"rose", "teal", "tuscany", "navy"}
MODAL_PHOTOS = 3


def _split(s: str, sep: str) -> list[str]:
    return [x.strip() for x in re.split(sep, s) if x.strip()]


def build(notes: Notes, force: bool = False) -> None:
    if not MD.exists():
        notes.add(AREA, "找不到 content/instruments.md，Instruments 頁不會更新")
        return
    tables = parse_tables(MD)
    for h in tables:
        if h not in ("分區", "儀器"):
            notes.add(AREA, f"instruments.md 的「## {h}」不會被讀取（只讀「## 分區」「## 儀器」）")

    raw = photos_in(SRC)
    made: dict[str, str] = {}          # 原檔名（stem）→ 網站路徑基底
    used_slugs: dict[str, str] = {}    # slug → stem

    def photo(stem: str, who: str) -> str | None:
        if stem in made:
            return made[stem]
        files = raw.get(stem)
        if not files:
            notes.add(AREA, f"「{who}」的照片「{stem}」在 raw_pic/instrument/ 找不到")
            return None
        files.sort(key=lambda p: PREFER.index(p.suffix.lower()) if p.suffix.lower() in PREFER else 99)
        if len(files) > 1:
            notes.add(AREA, f"「{stem}」有多個副檔名（{'、'.join(p.name for p in files)}），只用 {files[0].name}")
        s = slug(stem)
        if s in used_slugs:
            notes.add(AREA, f"{stem} 和 {used_slugs[s]} 轉成同一個檔名「{s}」，請改其中一個檔名")
            return None
        used_slugs[s] = stem
        base = OUT / s
        convert(files[0], base, SIZES, force)
        made[stem] = web_path(base)
        return made[stem]

    parts = []
    part_ids = set()
    for r in tables.get("分區", []):
        pid = r.get("代號", "")
        if not pid:
            notes.add(AREA, "「分區」表有一列沒有代號，已跳過")
            continue
        color = r.get("顏色", "").lower() or "rose"
        if color not in COLORS:
            notes.add(AREA, f"分區「{pid}」的顏色「{color}」不認得，改用 rose（可用：{'、'.join(sorted(COLORS))}）")
            color = "rose"
        part_ids.add(pid)
        part = {"id": pid, "title": inline_html(r.get("標題", "")), "short": r.get("簡稱", ""),
                "color": color, "items": []}
        if r.get("中文標題"):                       # 中文版（選填）
            part["title_zh"] = inline_html(r["中文標題"])
        parts.append(part)

    n = 0
    for r in tables.get("儀器", []):
        name = r.get("名稱", "")
        if not name:
            notes.add(AREA, "「儀器」表有一列沒有名稱，已跳過")
            continue
        pid = r.get("分區", "")
        part = next((p for p in parts if p["id"] == pid), None)
        if part is None:
            notes.add(AREA, f"「{name}」的分區「{pid}」不在「分區」表裡，不會顯示")
            continue
        photos = [p for p in (photo(s, name) for s in _split(r.get("照片", ""), r"[,，]")) if p]
        cover_stem = r.get("封面", "")
        cover = photo(cover_stem, name) if cover_stem else (photos[0] if photos else None)
        if not cover:
            notes.add(AREA, f"「{name}」沒有封面照片（封面、照片欄都是空的或找不到）")
        detail = r.get("詳細說明", "")
        specs = []
        for sp in _split(r.get("規格", ""), r"[;；]"):
            label, sep, value = sp.partition(":") if ":" in sp else sp.partition("：")
            if not sep:
                notes.add(AREA, f"「{name}」的規格「{sp}」缺少冒號（要寫 項目: 內容），已跳過")
                continue
            specs.append({"label": inline_html(label.strip()), "value": inline_html(value.strip())})
        if len(photos) > MODAL_PHOTOS:
            notes.add(AREA, f"「{name}」有 {len(photos)} 張照片，彈出視窗只顯示前 {MODAL_PHOTOS} 張")
        n += 1
        part["items"].append({
            "id": f"i{n}", "name": inline_html(name), "alt": re.sub(r"[~^*]", "", name),
            "model": inline_html(r.get("型號", "")),
            "tags": [inline_html(t) for t in _split(r.get("標籤", ""), r"[,，]")],
            "summary": inline_html(r.get("簡介", "")),
            "cover": cover, "photos": photos[:MODAL_PHOTOS],
            "detail": inline_html(detail), "specs": specs,
        })
        # 中文版（選填；留空 = 中文版也顯示英文）。標籤、型號、規格維持英文
        for col, key in (("中文名稱", "name"), ("中文簡介", "summary"), ("中文詳細說明", "detail")):
            if r.get(col):
                part["items"][-1][f"{key}_zh"] = inline_html(r[col])

    keep = {OUT / p.rsplit("/", 1)[1] for p in made.values()}
    removed = prune(OUT, keep)
    for stem, files in raw.items():
        if stem not in made and stem not in {u for u in used_slugs.values()}:
            notes.add(AREA, f"{files[0].name} 在 raw_pic/instrument/ 但 instruments.md 沒有用到（不會放上網站）")

    wrote = write_js(DATA / "instruments.js", "INSTRUMENTS", parts)
    print(f"instruments: {n} 台、{len(keep)} 張照片{'，更新 instruments.js' if wrote else ''}"
          f"{f'，清掉 {removed} 個舊檔' if removed else ''}")

"""Activities 頁：content/activities.md + raw_pic/ → docs/images/activities/ + docs/data/activities.js"""

from __future__ import annotations

import re
from pathlib import Path

from .common import (CONTENT, DATA, IMAGES, RAW, Notes, convert, fmt_date, nfc, parse_tables, photos_in, prune,
                     slug, web_path, write_js)

MD = CONTENT / "activities.md"
OUT = IMAGES / "activities"
SIZES = (800, 1600)
AREA = "activities"

DIRS = {
    "Outings": RAW / "Outings & Gatherings",
    "Exchange": RAW / "International Student Exchange",
    "Visits": RAW / "International Visits",
    "Conferences": RAW / "Conferences & Symposia",
}
COVER_PREFIX = "封面_"


class _Ctx:
    def __init__(self, notes: Notes, force: bool) -> None:
        self.notes = notes
        self.force = force
        self.keep: set[Path] = set()
        self.count = 0

    def photo(self, src: Path, out_dir: Path, taken: set[str]) -> dict:
        s = slug(src.stem)
        while s in taken:
            s += "x"
        taken.add(s)
        base = out_dir / s
        w, h = convert(src, base, SIZES, self.force)
        self.keep.add(base)
        self.count += 1
        return {"img": web_path(base), "w": w, "h": h}


def _zh(item: dict, row: dict, *pairs: tuple[str, str]) -> None:
    """中文版（選填）：說明檔的「中文…」欄有填，就輸出 <欄位>_zh；留空 = 中文版也顯示英文。"""
    for col, key in pairs:
        if row.get(col):
            item[f"{key}_zh"] = row[col]


def _rel(p: Path) -> str:
    return p.relative_to(RAW.parent).as_posix()


def _flat_unused(ctx: _Ctx, section: str, photos: dict[str, list[Path]], used: set[str]) -> None:
    for stem, files in photos.items():
        if stem not in used:
            ctx.notes.add(AREA, f"{_rel(files[0])} 沒有寫進 activities.md 的「{section}」（不會放上網站）")


def _pick(ctx: _Ctx, section: str, photos: dict[str, list[Path]], stem: str, label: str) -> Path | None:
    files = photos.get(stem)
    if not files:
        ctx.notes.add(AREA, f"activities.md「{section}」的「{stem}」（{label}）在 {_rel(DIRS[section])} 找不到對應的照片檔")
        return None
    if len(files) > 1:
        ctx.notes.add(AREA, f"{_rel(DIRS[section])} 有多個「{stem}」（{'、'.join(f.name for f in files)}），使用 {files[0].name}")
    return files[0]


def _outings(ctx: _Ctx, rows: list[dict]) -> list[dict]:
    photos = photos_in(DIRS["Outings"])
    used: set[str] = set()
    taken: set[str] = set()
    out = []
    for r in rows:
        stem, title = r.get("檔名", ""), r.get("標題", "")
        layout = r.get("版型", "").lower()
        if layout not in ("", "tall", "wide"):
            ctx.notes.add(AREA, f"Outings「{title}」的版型「{layout}」無效（只能留空、tall、wide），當成一般")
            layout = ""
        src = _pick(ctx, "Outings", photos, stem, title)
        if not src:
            continue
        used.add(stem)
        item = {"title": title, "date": fmt_date(r.get("日期", "")), "layout": layout,
                **ctx.photo(src, OUT / "outings", taken)}
        _zh(item, r, ("中文標題", "title"))
        out.append(item)
    _flat_unused(ctx, "Outings", photos, used)
    return out


def _conferences(ctx: _Ctx, rows: list[dict]) -> list[dict]:
    photos = photos_in(DIRS["Conferences"])
    used: set[str] = set()
    taken: set[str] = set()
    out = []
    for r in rows:
        title = r.get("會議名稱", "")
        imgs = []
        for stem in [s.strip() for s in r.get("檔名", "").split(",") if s.strip()]:
            src = _pick(ctx, "Conferences", photos, stem, title)
            if src:
                used.add(stem)
                imgs.append(ctx.photo(src, OUT / "conferences", taken))
        if not r.get("日期"):
            ctx.notes.add(AREA, f"Conferences「{title}」沒有填日期")
        item = {"title": title, "place": r.get("地點", ""), "date": fmt_date(r.get("日期", "")),
                "tags": [t.strip() for t in r.get("標籤", "").split(",") if t.strip()],
                "desc": r.get("說明", ""), "photos": imgs}
        _zh(item, r, ("中文說明", "desc"))
        out.append(item)
    _flat_unused(ctx, "Conferences", photos, used)
    return out


def _albums(ctx: _Ctx, section: str, rows: list[dict]) -> list[dict]:
    """Exchange／Visits：一筆 = 一個資料夾，資料夾內照片全收；封面_ 開頭的當封面。"""
    root = DIRS[section]
    sub = section.lower()
    listed: set[str] = set()
    ids: set[str] = set()
    out = []
    for r in rows:
        folder = r.get("資料夾", "")
        name = r.get("姓名") or r.get("機構") or folder
        if not folder:
            ctx.notes.add(AREA, f"{section}「{name}」沒有填資料夾，已跳過")
            continue
        listed.add(folder)
        photos = photos_in(root / folder)
        if not photos:
            ctx.notes.add(AREA, f"{section}「{name}」的資料夾 {_rel(root / folder)}/ 不存在或沒有照片，已跳過")
            continue
        stems = sorted(photos, key=lambda s: (not s.startswith(COVER_PREFIX), s.lower()))
        for st in stems:
            if len(photos[st]) > 1:
                ctx.notes.add(AREA, f"{_rel(root / folder)} 有多個「{st}」，使用 {photos[st][0].name}")

        aid = slug(folder)
        while aid in ids:
            aid += "x"
        ids.add(aid)
        taken: set[str] = set()
        imgs = [ctx.photo(photos[st][0], OUT / sub / aid, taken) for st in stems]

        date = r.get("日期", "")
        if not date and section == "Visits":
            m = re.match(r"(\d{4}-\d{2})", folder)
            date = m.group(1) if m else ""
        if not date:
            ctx.notes.add(AREA, f"{section}「{name}」沒有填日期（網站上不會顯示日期）")

        item = {"id": f"{sub}-{aid}", "date": fmt_date(date) if date else None, "photos": imgs}
        if section == "Exchange":
            item.update(name=name, frm=r.get("來自", ""), desc=r.get("說明", ""))
            _zh(item, r, ("中文說明", "desc"))
        else:
            item.update(name=name, frm=r.get("城市", ""))
        out.append(item)

    if root.is_dir():
        for d in sorted(root.iterdir()):
            if d.is_dir() and nfc(d.name) not in listed:
                ctx.notes.add(AREA, f"{_rel(d)}/ 沒有寫進 activities.md 的「{section}」（不會放上網站）")
        for stem, files in photos_in(root).items():
            ctx.notes.add(AREA, f"{_rel(files[0])} 直接放在 {_rel(root)}/ 底下，要放進子資料夾才會被處理")
    return out


def _newest_first(items: list[dict]) -> list[dict]:
    """依日期由新到舊（2026-12-10 起）。同日期維持表格順序；沒填日期的放最上面（通常是剛新增、還沒補日期）。"""
    return sorted(items, key=lambda x: (x.get("date") or {}).get("key") or "9999", reverse=True)


def build(notes: Notes, force: bool = False) -> None:
    if not MD.exists():
        notes.add(AREA, "找不到 content/activities.md，Activities 頁不會更新")
        return
    tables = parse_tables(MD)
    for h in tables:
        if h not in DIRS:
            notes.add(AREA, f"activities.md 的「## {h}」不是可用的區塊（可用：{'、'.join(DIRS)}），這一段不會放上網站")

    ctx = _Ctx(notes, force)
    data = {
        "outings": _newest_first(_outings(ctx, tables.get("Outings", []))),
        "exchange": _newest_first(_albums(ctx, "Exchange", tables.get("Exchange", []))),
        "visits": _newest_first(_albums(ctx, "Visits", tables.get("Visits", []))),
        "conferences": _newest_first(_conferences(ctx, tables.get("Conferences", []))),
    }
    for o in data["outings"][-3:]:
        if o["layout"] == "tall":
            notes.add(AREA, f"Outings「{o['title']}」是直的（tall）但排在最後三張，旁邊會留空白，建議改成一般")
    removed = prune(OUT, ctx.keep)
    wrote = write_js(DATA / "activities.js", "ACTIVITIES", data)
    print(f"activities: {ctx.count} 張照片（Outings {len(data['outings'])}、Exchange {len(data['exchange'])}、"
          f"Visits {len(data['visits'])}、Conferences {len(data['conferences'])}）"
          f"{'，更新 activities.js' if wrote else ''}{f'，清除 {removed} 個舊檔' if removed else ''}")

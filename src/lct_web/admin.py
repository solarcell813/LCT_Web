"""網頁版更新工具（本機）：uv run lct-web admin

- 只綁 127.0.0.1，別台電腦連不進來
- 介面在 admin_static/index.html；網站預覽在 /site/（就是 docs/）
- 寫入說明檔前先備份到 .cache/backups/；刪掉的照片搬到 .cache/trash/（不會真的刪除）
- 每次儲存都會自動跑 optimize；「發布」= git add content docs → commit → pull --rebase → push
"""

from __future__ import annotations

import contextlib
import hashlib
import io
import json
import mimetypes
import re
import shutil
import subprocess
import threading
import time
import traceback
import webbrowser
from datetime import datetime
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.parse import parse_qs, unquote, urlparse

from PIL import Image, ImageOps

from .common import CONTENT, DOCS, PHOTO_EXTS, RAW, ROOT, RawMissing, _cells, check_raw, nfc, photos_in

HOST, PORT = "127.0.0.1", 8765
STATIC = Path(__file__).parent / "admin_static"
CACHE = ROOT / ".cache"
TRASH = CACHE / "trash"
BACKUPS = CACHE / "backups"
THUMBS = CACHE / "thumbs"
COVER_PREFIX = "封面_"

for ext, typ in {".js": "text/javascript", ".css": "text/css", ".webp": "image/webp",
                 ".svg": "image/svg+xml", ".json": "application/json"}.items():
    mimetypes.add_type(typ, ext)

LOCK = threading.RLock()
CHANGES: list[str] = []          # 這次開啟後做過的修改（發布時當作預設說明）
PULL_RESULT = {"ok": None, "behind": 0, "msg": "正在同步最新版本…"}


# ── 類別定義（介面和讀寫都照這裡） ─────────────────────────────────

def F(col, label, kind="text", **kw):
    return {"col": col, "label": label, "kind": kind, **kw}


DATE_HELP = "寫 YYYY-MM（例 2026-03），只知道年份就寫 YYYY"
ZH_HELP = "網站切到中文時顯示；留空 = 中文版也顯示英文"
MEMBER_SECTIONS = ["Principal Investigator", "PhD", "Master", "Undergraduate", "Past Members"]

TYPES: dict[str, dict] = {
    "member": dict(
        label="成員", page="Team", md="members.md", sections=MEMBER_SECTIONS, section_label="分類",
        section_names={"Principal Investigator": "PI 教授", "PhD": "博士生 Ph.D.", "Master": "碩士生 Master",
                       "Undergraduate": "大學部 Undergraduate", "Past Members": "已畢業 Past Members"},
        folder=lambda sec: "member" if sec == "Principal Investigator" else f"member/{sec}",
        title="姓名", sub="職稱", thumb="檔名",
        fields=[F("姓名", "姓名", required=True, help="網站上顯示的英文名字，例 Yi-Sheng Lin"),
                F("職稱", "職稱", help="通常留空：會依分類自動顯示（Ph.D. Student、Master Student…）"),
                F("檔名", "大頭照", "photo", help="建議直式照片（3:4），會自動裁切壓縮")]),
    "outing": dict(
        label="出遊與聚會", page="Activities", md="activities.md", sections=["Outings"], sort="date",
        folder=lambda sec: "Outings & Gatherings", title="標題", sub="日期", thumb="檔名",
        fields=[F("標題", "標題", required=True, help="例 Teachers' Day、Lab Tour — Tainan"),
                F("中文標題", "中文標題（選填）", help=ZH_HELP + "。例 教師節、實驗室旅遊 — 台南"),
                F("日期", "日期", "date", required=True, help=DATE_HELP),
                F("版型", "版型", "select", options=[["", "一般"], ["tall", "直的，佔兩列"], ["wide", "橫的，佔兩欄"]],
                  help="「直的」排在最後三張時，旁邊會留空白；舊照片建議用一般"),
                F("檔名", "照片", "photo", required=True)]),
    "exchange": dict(
        label="交換學生", page="Activities", md="activities.md", sections=["Exchange"], sort="date",
        folder=lambda sec: "International Student Exchange", title="姓名", sub="來自", thumb="資料夾",
        fields=[F("姓名", "姓名", required=True, help="例 Liza、Esra & Kevin"),
                F("來自", "來自", help="學校或機構"),
                F("日期", "日期", "date", help=DATE_HELP),
                F("說明", "說明", "textarea"),
                F("中文說明", "中文說明（選填）", "textarea", help=ZH_HELP),
                F("資料夾", "相簿照片", "album", help="可以放多張；按「設為封面」選卡片上顯示的那張")]),
    "visit": dict(
        label="出訪國外", page="Activities", md="activities.md", sections=["Visits"], sort="date",
        folder=lambda sec: "International Visits", title="機構", sub="城市", thumb="資料夾",
        fields=[F("機構", "機構", required=True, help="例 UCL Department of Chemistry"),
                F("城市", "城市, 國家", help="例 London, UK"),
                F("日期", "日期", "date", help="寫 YYYY-MM（例 2026-09）；留空 = 用相簿資料夾名稱開頭的年月"),
                F("資料夾", "相簿照片", "album", help="可以放多張；按「設為封面」選卡片上顯示的那張")]),
    "conference": dict(
        label="研討會", page="Activities", md="activities.md", sections=["Conferences"], sort="date",
        folder=lambda sec: "Conferences & Symposia", title="會議名稱", sub="地點", thumb="檔名",
        fields=[F("會議名稱", "會議名稱", required=True),
                F("地點", "地點", help="例 Tokyo, Japan"),
                F("日期", "日期", "date", required=True, help=DATE_HELP),
                F("標籤", "標籤", help="多個用逗號分開，例 Perovskite, Organic PV"),
                F("說明", "說明", "textarea"),
                F("中文說明", "中文說明（選填）", "textarea", help=ZH_HELP),
                F("檔名", "照片", "photos", help="可以放多張，第一張是卡片封面")]),
    "news": dict(
        label="新聞", page="News", md="news.md", sections=["News"], title="標題", sub="日期",
        fields=[F("日期", "日期", "date", required=True, help="寫 YYYY-MM；網站會自動由新到舊排列"),
                F("標籤", "標籤", "combo", options=["Publication", "Award", "Media", "Event"],
                  help="Publication 深藍、Award 金、Media／Event 淺藍；也可以自己打"),
                F("標題", "標題", "textarea", required=True, help="可用 *斜體*、**粗體**"),
                F("連結", "連結", help="有填，標題就可以點（要 https:// 開頭）"),
                F("內文", "內文", "textarea", help="可用 *斜體*、**粗體**、[文字](https://網址)"),
                F("中文標題", "中文標題（選填）", "textarea", help=ZH_HELP + "。論文標題通常不用翻"),
                F("中文內文", "中文內文（選填）", "textarea", help=ZH_HELP)]),
    "instrument": dict(
        label="儀器", page="Instruments", md="instruments.md", sections=["儀器"],
        folder=lambda sec: "instrument", title="名稱", sub="型號", thumb="照片", cover="封面",
        fields=[F("分區", "分區", "select", required=True, options="instrument_parts"),
                F("名稱", "名稱", required=True, help="例 Solar Simulator"),
                F("型號", "型號／副標", help="卡片和彈出視窗上的小字"),
                F("標籤", "標籤", help="多個用逗號分開"),
                F("簡介", "卡片簡介", "textarea", help="卡片上的 1–2 句；下標寫 ~sc~（J~sc~ → Jsc）"),
                F("照片", "照片", "photos", help="點開後最多顯示前 3 張；第一張也是卡片照片"),
                F("封面", "卡片照片（選填）", "photo", help="想讓卡片用不同的照片才需要放；留空 = 用上面第一張"),
                F("詳細說明", "詳細說明", "textarea", help="點開卡片後的完整說明；留空 = 卡片不能點開"),
                F("規格", "規格", "specs", help="彈出視窗下方的規格表"),
                F("中文名稱", "中文名稱（選填）", help=ZH_HELP + "。例 太陽光模擬器"),
                F("中文簡介", "中文卡片簡介（選填）", "textarea", help=ZH_HELP),
                F("中文詳細說明", "中文詳細說明（選填）", "textarea", help=ZH_HELP)]),
    "publication": dict(
        label="論文", page="Publications", md="publications.md", sections=["Publications"],
        title="標題", sub="期刊", insert="by_year",
        fields=[F("年份", "年份", "year", required=True),
                F("標題", "標題", "textarea", required=True),
                F("期刊", "期刊（卷期、頁碼）", help="例 Advanced Materials 36 (2), 2306860"),
                F("連結", "連結", help="有填，標題就可以點（要 https:// 開頭）")]),
}


class UserError(Exception):
    """要顯示給使用者看的錯誤。"""


# ── 說明檔讀寫 ───────────────────────────────────────────────────

def _md_path(t: dict) -> Path:
    return CONTENT / t["md"]


def _ver(path: Path) -> str:
    return str(path.stat().st_mtime_ns) if path.exists() else "0"


def _find_table(lines: list[str], section: str):
    """回傳 (表頭列 index, 欄名, 第一列 index, 結束 index)；找不到該段回傳 None。"""
    h = next((i for i, l in enumerate(lines) if l.strip() == f"## {section}"), None)
    if h is None:
        return None
    i = h + 1
    while i < len(lines) and not lines[i].strip().startswith("## "):
        s = lines[i].strip()
        if s.startswith("|") and _cells(s)[:1] == ["#"]:
            cols = _cells(s)[1:]
            start = i + 2
            end = start
            while end < len(lines) and lines[end].strip().startswith("|"):
                end += 1
            return i, cols, start, end
        i += 1
    return h, None, h + 1, h + 1


def read_rows(t: dict, section: str) -> tuple[list[str], list[dict]]:
    path = _md_path(t)
    lines = path.read_text(encoding="utf-8").splitlines()
    found = _find_table(lines, section)
    if not found or found[1] is None:
        return [f["col"] for f in t["fields"]], []
    _, cols, start, end = found
    rows = []
    for l in lines[start:end]:
        cells = _cells(l)
        if not cells or not cells[0].isdigit():
            continue
        rows.append({c: (cells[i + 1] if i + 1 < len(cells) else "") for i, c in enumerate(cols)})
    return cols, rows


def _cell(v: str) -> str:
    return re.sub(r"\s*[\r\n]+\s*", " ", str(v or "")).replace("|", "｜").strip()


def write_rows(t: dict, section: str, rows: list[dict]) -> None:
    path = _md_path(t)
    text = path.read_text(encoding="utf-8")
    lines = text.splitlines()
    want = [f["col"] for f in t["fields"]]
    found = _find_table(lines, section)
    if found is None:                                 # 沒有這一段：加在檔案最後
        lines += ["", f"## {section}", ""]
        found = (len(lines), None, len(lines), len(lines))
    hdr, cols, start, end = found
    old_cols = list(cols or [])
    cols = old_cols + [c for c in want if c not in old_cols]
    sep = "|---|" + "|".join("-" * (len(c) * 2 + 2) for c in cols) + "|"
    if found[1] is not None and cols == old_cols:                  # 欄位沒變：保留原本的表頭與分隔列
        table = lines[hdr:hdr + 2]
    else:
        table = ["| # | " + " | ".join(cols) + " |", sep]
    for i, r in enumerate(rows, 1):
        table.append(f"| {i} | " + " | ".join(_cell(r.get(c, "")) for c in cols) + " |")
    if found[1] is None:
        lines[hdr:hdr] = table
    else:
        lines[hdr:end] = table
    _backup(path)
    tmp = path.with_suffix(".tmp")
    nl = "\r\n" if b"\r\n" in path.read_bytes() else "\n"          # 維持原本的換行格式
    tmp.write_bytes((nl.join(lines) + nl).encode("utf-8"))
    tmp.replace(path)


def _backup(path: Path) -> None:
    BACKUPS.mkdir(parents=True, exist_ok=True)
    shutil.copy2(path, BACKUPS / f"{path.stem}-{datetime.now():%Y%m%d-%H%M%S}.md")
    olds = sorted(BACKUPS.glob(f"{path.stem}-*.md"))
    for p in olds[:-50]:
        p.unlink()


def instrument_parts() -> list[list[str]]:
    _, rows = read_rows({"md": "instruments.md", "fields": []}, "分區")
    return [[r.get("代號", ""), f"{r.get('代號', '')}｜{r.get('標題', '')}"] for r in rows if r.get("代號")]


# ── 照片 ─────────────────────────────────────────────────────────

def _folder(t: dict, section: str) -> Path:
    return RAW / t["folder"](section)


def _rel(p: Path) -> str:
    return p.relative_to(RAW).as_posix()


def _safe_raw(rel: str) -> Path:
    p = (RAW / rel).resolve()
    if RAW.resolve() not in p.parents:
        raise UserError("路徑不在 raw_pic 裡")
    return p


def _split(v: str) -> list[str]:
    return [s.strip() for s in re.split(r"[,，]", v or "") if s.strip()]


def _photo_info(folder: Path, stems: list[str]) -> list[dict]:
    have = photos_in(folder)
    return [{"stem": s, "rel": _rel(have[s][0]) if s in have else None} for s in stems]


def _album_info(folder: Path) -> list[dict]:
    have = photos_in(folder)
    stems = sorted(have, key=lambda s: (not s.startswith(COVER_PREFIX), s.lower()))
    return [{"stem": s, "rel": _rel(have[s][0]), "cover": s.startswith(COVER_PREFIX)} for s in stems]


def _unique_name(folder: Path, name: str) -> Path:
    stem, ext = Path(name).stem, Path(name).suffix.lower()
    taken = set(photos_in(folder))
    cand, n = stem, 2
    while cand in taken or (folder / f"{cand}{ext}").exists():
        cand, n = f"{stem} ({n})", n + 1
    return folder / f"{cand}{ext}"


def _to_trash(p: Path) -> None:
    if not p.exists():
        return
    dest = TRASH / datetime.now().strftime("%Y%m%d-%H%M%S") / p.relative_to(RAW)
    dest.parent.mkdir(parents=True, exist_ok=True)
    shutil.move(str(p), str(dest))


def _trash_stems(folder: Path, stems: set[str]) -> None:
    have = photos_in(folder)
    for s in stems:
        for f in have.get(s, []):
            _to_trash(f)


def _photo_cols(t: dict) -> list[str]:
    return [f["col"] for f in t["fields"] if f["kind"] in ("photo", "photos")]


def _album_col(t: dict) -> str | None:
    return next((f["col"] for f in t["fields"] if f["kind"] == "album"), None)


def _stems_of(t: dict, row: dict) -> set[str]:
    return {s for c in _photo_cols(t) for s in _split(row.get(c, ""))}


def _safe_folder_name(s: str) -> str:
    s = nfc(re.sub(r'[\\/:*?"<>|]+', " ", s)).strip().strip(".")
    return re.sub(r"\s+", " ", s)[:80] or "album"


# ── API 動作 ─────────────────────────────────────────────────────

def api_schema() -> dict:
    out = {}
    for k, t in TYPES.items():
        fields = []
        for f in t["fields"]:
            f = dict(f)
            if f.get("options") == "instrument_parts":
                f["options"] = instrument_parts()
            fields.append(f)
        out[k] = {kk: v for kk, v in t.items() if kk not in ("folder", "fields")} | {"fields": fields}
    return {"types": out}


def api_items(tkey: str) -> dict:
    t = TYPES[tkey]
    album = _album_col(t)
    items = []
    for sec in t["sections"]:
        folder = _folder(t, sec) if "folder" in t else None
        _, rows = read_rows(t, sec)
        for i, r in enumerate(rows):
            it = {"section": sec, "idx": i, "values": r, "photos": {}}
            for c in _photo_cols(t):
                it["photos"][c] = _photo_info(folder, _split(r.get(c, "")))
            if album and r.get(album):
                it["album"] = _album_info(folder / r[album])
            items.append(it)
    return {"items": items, "ver": _ver(_md_path(t))}


def _check_ver(t: dict, ver: str | None) -> None:
    if ver and ver != _ver(_md_path(t)):
        raise UserError("說明檔剛剛被別的地方改過了，請重新整理頁面再操作一次")


def _validate(t: dict, v: dict) -> None:
    for f in t["fields"]:
        val = (v.get(f["col"]) or "").strip()
        if f.get("required") and not val and f["kind"] != "album":
            raise UserError(f"「{f['label']}」必填")
        if f["kind"] == "date" and val and not re.fullmatch(r"\d{4}(-\d{1,2})?", val):
            raise UserError(f"「{f['label']}」格式要寫 YYYY-MM 或 YYYY，例如 2026-03")
        if f["kind"] == "year" and val and not re.fullmatch(r"\d{4}", val):
            raise UserError(f"「{f['label']}」要寫 4 位數年份，例如 2026")
        if f["col"] == "連結" and val and not val.startswith(("http://", "https://")):
            raise UserError("「連結」要 http:// 或 https:// 開頭")


def _date_key(row: dict) -> str:
    """活動的排序鍵：日期；出訪沒填日期就用資料夾開頭的 YYYY-MM；都沒有 = 最上面。"""
    d = row.get("日期", "").strip()
    if not d:
        m = re.match(r"(\d{4}-\d{2})", row.get("資料夾", ""))
        d = m.group(1) if m else "9999"
    m = re.fullmatch(r"(\d{4})(?:-(\d{1,2}))?", d)
    return f"{m.group(1)}-{int(m.group(2)):02d}" if m and m.group(2) else (m.group(1) if m else d)


def _sorted(t: dict, rows: list[dict]) -> list[dict]:
    """sort="date" 的類別：由新到舊（同日期維持原順序），和網站一致。"""
    return sorted(rows, key=_date_key, reverse=True) if t.get("sort") == "date" else rows


def _gather_photos(t: dict, sec: str, values: dict) -> None:
    """照片不在目標分類的資料夾時，從其他分類的資料夾搬過來（成員換分類、先放照片才改分類）。"""
    target = _folder(t, sec)
    here = photos_in(target)
    for s in _stems_of(t, values) - set(here):
        for other in t["sections"]:
            if other == sec:
                continue
            files = photos_in(_folder(t, other)).get(s)
            if not files:
                continue
            target.mkdir(parents=True, exist_ok=True)
            for f in files:
                dest = target / f.name
                if dest.exists():
                    dest = _unique_name(target, f.name)
                    for c in _photo_cols(t):
                        values[c] = ", ".join(nfc(dest.stem) if x == s else x for x in _split(values.get(c, "")))
                shutil.move(str(f), str(dest))
            break


def api_save(body: dict) -> dict:
    t = TYPES[body["type"]]
    _check_ver(t, body.get("ver"))
    sec = body["section"]
    if sec not in t["sections"]:
        raise UserError("分類不對")
    values = {k: nfc(str(v)).strip() for k, v in body["values"].items()}
    _validate(t, values)
    idx, old_sec = body.get("idx"), body.get("orig_section") or sec
    title = values.get(t["title"], "")

    if "folder" in t and len(t["sections"]) > 1:
        _gather_photos(t, sec, values)
    cols, rows = read_rows(t, sec)
    if idx is None:                                            # 新增
        if t.get("insert") == "by_year":
            y = values.get("年份", "")
            pos = next((i for i, r in enumerate(rows) if r.get("年份", "") <= y), len(rows))
            rows.insert(pos, values)
        elif body["type"] == "instrument":
            last = max((i for i, r in enumerate(rows) if r.get("分區") == values.get("分區")), default=len(rows) - 1)
            rows.insert(last + 1, values)
        elif t.get("sort") == "date":
            rows.insert(0, values)                              # 同日期時，新的在上面
        else:
            rows.append(values)
        write_rows(t, sec, _sorted(t, rows))
        CHANGES.append(f"新增{t['label']}「{title}」")
    elif old_sec != sec:                                        # 換分類（成員升級／畢業）
        _, old_rows = read_rows(t, old_sec)
        old = old_rows.pop(idx)
        _gather_photos(t, sec, values)
        _trash_stems(_folder(t, old_sec), _stems_of(t, old) - _stems_of(t, values))
        write_rows(t, old_sec, old_rows)
        rows.append(values)
        write_rows(t, sec, rows)
        CHANGES.append(f"{t['label']}「{title}」移到 {sec}")
    else:                                                       # 修改
        old = rows[idx]
        rows[idx] = {**old, **values}
        write_rows(t, sec, _sorted(t, rows))
        if "folder" in t:                                       # 換掉的照片搬到回收區
            others = set().union(set(), *(_stems_of(t, r) for j, r in enumerate(rows) if j != idx))
            _trash_stems(_folder(t, sec), _stems_of(t, old) - _stems_of(t, values) - others)
        CHANGES.append(f"修改{t['label']}「{title}」")
    return run_optimize()


def api_delete(body: dict) -> dict:
    t = TYPES[body["type"]]
    _check_ver(t, body.get("ver"))
    sec, idx = body["section"], body["idx"]
    _, rows = read_rows(t, sec)
    row = rows.pop(idx)
    write_rows(t, sec, rows)
    if "folder" in t:
        folder = _folder(t, sec)
        others = set().union(set(), *(_stems_of(t, r) for r in rows))
        _trash_stems(folder, _stems_of(t, row) - others)
        album = _album_col(t)
        if album and row.get(album) and (folder / row[album]).is_dir():
            _to_trash(folder / row[album])
    CHANGES.append(f"刪除{t['label']}「{row.get(t['title'], '')}」")
    return run_optimize()


def api_move(body: dict) -> dict:
    t = TYPES[body["type"]]
    _check_ver(t, body.get("ver"))
    sec, idx, d = body["section"], body["idx"], body["dir"]
    _, rows = read_rows(t, sec)
    j = idx + d
    if not 0 <= j < len(rows):
        return {"ok": True, "notes": [], "log": ""}
    rows[idx], rows[j] = rows[j], rows[idx]
    write_rows(t, sec, rows)
    if not any("調整" in c and t["label"] in c for c in CHANGES):
        CHANGES.append(f"調整{t['label']}順序")
    return run_optimize()


def _need_raw() -> None:
    try:
        check_raw()
    except RawMissing as e:
        raise UserError(f"現在不能放照片：{e}")


def api_upload(q: dict, data: bytes, filename: str) -> dict:
    _need_raw()
    t = TYPES[q["type"]]
    folder = _folder(t, q.get("section") or t["sections"][0])
    if q.get("album"):
        folder = folder / _safe_folder_name(q["album"])
    name = nfc(Path(filename.replace("\\", "/")).name)
    if Path(name).suffix.lower() not in PHOTO_EXTS:
        raise UserError(f"「{name}」不是支援的照片格式（jpg、png、heic、webp、tif）")
    if q.get("album") and q.get("cover") == "1":
        name = COVER_PREFIX + name
    folder.mkdir(parents=True, exist_ok=True)
    dest = _unique_name(folder, name)
    dest.write_bytes(data)
    try:
        with Image.open(dest) as im:
            im.verify()
    except Exception:
        dest.unlink()
        raise UserError(f"「{name}」打不開，可能不是照片或檔案損壞")
    return {"stem": nfc(dest.stem), "rel": _rel(dest)}


def api_album_folder(body: dict) -> dict:
    """新的相簿：依日期＋名稱建資料夾（Visits 用 YYYY-MM-機構；Exchange 用名字）。"""
    _need_raw()
    t = TYPES[body["type"]]
    v = body.get("values", {})
    if body["type"] == "visit":
        base = "-".join(x for x in [v.get("日期", ""), v.get("機構", "")] if x)
    else:
        base = v.get("姓名", "")
    if not base.strip():
        raise UserError(f"請先填「{t['fields'][0]['label']}」，再放照片")
    root = _folder(t, t["sections"][0])
    name, n = _safe_folder_name(base), 2
    while (root / name).exists():
        name, n = f"{_safe_folder_name(base)} ({n})", n + 1
    (root / name).mkdir(parents=True)
    return {"folder": name}


def api_album_cover(body: dict) -> dict:
    t = TYPES[body["type"]]
    folder = _folder(t, t["sections"][0]) / _safe_folder_name(body["folder"])
    have = photos_in(folder)
    for s, files in have.items():
        f = files[0]
        if s.startswith(COVER_PREFIX) and s != body["stem"]:
            f.rename(_unique_name(folder, f.name[len(COVER_PREFIX):]))
    f = have[body["stem"]][0]
    if not body["stem"].startswith(COVER_PREFIX):
        f.rename(_unique_name(folder, COVER_PREFIX + f.name))
    return {"album": _album_info(folder)}


def api_trash_file(body: dict) -> dict:
    for rel in body.get("rels", []):
        p = _safe_raw(rel)
        if p.is_file():
            _to_trash(p)
    alb = body.get("rmdir_album")                    # 取消新增時：移除空的相簿資料夾
    if alb:
        t = TYPES[alb["type"]]
        d = _folder(t, t["sections"][0]) / _safe_folder_name(alb["folder"])
        if d.is_dir() and not any(d.iterdir()):
            d.rmdir()
    return {"ok": True}


# ── optimize、git ────────────────────────────────────────────────

def run_optimize(force: bool = False) -> dict:
    from . import optimize
    buf = io.StringIO()
    try:
        with contextlib.redirect_stdout(buf):
            notes = optimize(force=force, quiet=True)
    except RawMissing as e:
        raise UserError(f"說明檔已經儲存，但網站沒有更新：{e}")
    return {"ok": True, "notes": notes.items, "log": buf.getvalue()}


MISSING_MARKS = ("找不到", "不存在或沒有照片")


def _missing(notes: list[str]) -> list[str]:
    return [n for n in notes if any(m in n for m in MISSING_MARKS)]


def git(*args: str, timeout: int = 120) -> subprocess.CompletedProcess:
    return subprocess.run(["git", *args], cwd=ROOT, capture_output=True, text=True,
                          encoding="utf-8", errors="replace", timeout=timeout)


def _git_ok() -> bool:
    try:
        return git("rev-parse", "--is-inside-work-tree").returncode == 0
    except (OSError, subprocess.TimeoutExpired):
        return False


def _dirty() -> list[str]:
    """content／docs 裡還沒 commit 的修改。"""
    r = git("status", "--porcelain", "--", "content", "docs")
    return [l for l in r.stdout.splitlines() if l.strip()]


def _count(rng: str) -> int:
    r = git("rev-list", "--count", rng)
    return int(r.stdout.strip() or 0) if r.returncode == 0 else 0


def _head() -> str:
    return git("rev-parse", "HEAD").stdout.strip()


SYNC = {"last": 0.0, "rev": ""}


def sync(force: bool = False) -> None:
    """從 GitHub 下載最新版本（只在這台電腦沒有未發布的修改時才自動合併，避免打架）。

    - 每 60 秒最多檢查一次（force=True 時立刻檢查）
    - 有未發布的修改 → 只記錄「GitHub 上有新版本」，等發布時一起合併
    """
    if not force and time.time() - SYNC["last"] < 60:
        return
    SYNC["last"] = time.time()
    if not _git_ok():
        PULL_RESULT.update(ok=False, msg="這台電腦找不到 git，無法同步")
        return
    try:
        f = git("fetch", "--quiet", timeout=60)
        if f.returncode:
            PULL_RESULT.update(ok=False, msg="無法連到 GitHub（檢查網路）：" + (f.stdout + f.stderr).strip()[-300:])
            return
        behind, ahead = _count("HEAD..@{u}"), _count("@{u}..HEAD")
        if behind and not ahead and not _dirty():
            r = git("merge", "--ff-only", "@{u}")
            if r.returncode:
                PULL_RESULT.update(ok=False, msg="下載最新版本失敗：" + (r.stdout + r.stderr).strip()[-300:])
                return
            behind = 0
        PULL_RESULT.update(ok=True, behind=behind,
                           msg="GitHub 上有另一台電腦的新修改，會在發布時一起合併" if behind else "已同步最新版本")
    except subprocess.TimeoutExpired:
        PULL_RESULT.update(ok=False, msg="連線 GitHub 逾時（檢查網路）")
    finally:
        SYNC["rev"] = _head() if _git_ok() else ""


def api_status() -> dict:
    if not _git_ok():
        return {"git": False, "pending": 0, "changes": CHANGES, "pull": PULL_RESULT, "rev": ""}
    with LOCK:
        sync()
        pending = len(_dirty()) + _count("@{u}..HEAD")
    try:
        check_raw(); raw_ok, raw_msg = True, str(RAW)
    except RawMissing as e:
        raw_ok, raw_msg = False, str(e)
    return {"git": True, "pending": pending, "changes": CHANGES, "pull": PULL_RESULT, "rev": SYNC["rev"],
            "raw": {"ok": raw_ok, "msg": raw_msg}}


def api_publish(body: dict) -> dict:
    steps = []

    def step(name, *args, show=True):
        r = git(*args)
        if show:
            steps.append({"name": name, "ok": r.returncode == 0, "out": (r.stdout + r.stderr).strip()[-2000:]})
        return r

    def fail(msg):
        steps.append({"name": "說明", "ok": False, "out": msg})
        return {"ok": False, "steps": steps}

    def need_confirm(notes, when):
        miss = _missing(notes)
        if miss and not body.get("force"):
            return {"ok": False, "need_confirm": True, "missing": miss, "raw": str(RAW), "when": when, "steps": steps}
        return None

    msg = (body.get("message") or "").strip() or ("網站更新：" + "；".join(CHANGES[:8]) if CHANGES else "網站更新")
    # 先用這台電腦的原圖重新產生一次：確保網站檔案和說明檔一致（也會補回之前因為原圖還沒同步而少掉的照片）
    stop = need_confirm(run_optimize()["notes"], "before")
    if stop:
        return stop
    step("加入修改", "add", "-A", "--", "content", "docs", show=False)
    if git("diff", "--cached", "--quiet").returncode:
        if step("建立版本（commit）", "commit", "-m", msg).returncode:
            return {"ok": False, "steps": steps}

    for attempt in range(2):                       # push 被拒（剛好另一台也發布）時再試一次
        if step("檢查 GitHub", "fetch").returncode:
            return fail("連不到 GitHub，請檢查網路。修改已經存在這台電腦上，網路恢復後再按一次「發布」。")
        if _count("HEAD..@{u}"):
            r = step("合併另一台電腦的修改", "-c", "core.editor=true", "rebase", "--autostash", "@{u}")
            while r.returncode:
                conflicts = git("diff", "--name-only", "--diff-filter=U").stdout.split()
                if not conflicts:
                    break
                if not all(c.startswith("docs/") for c in conflicts):
                    git("rebase", "--abort")
                    return fail("兩台電腦改到了同一份說明檔的同一段（"
                                + "、".join(c for c in conflicts if not c.startswith("docs/"))
                                + "），需要人工合併。這台電腦的修改沒有遺失，請截圖給負責網站的人。")
                # 只有產生出來的網站檔案衝突：先用 GitHub 上的版本，合併完再重新產生
                git("checkout", "--ours", "--", *conflicts)
                git("add", "--", *conflicts)
                r = git("-c", "core.editor=true", "rebase", "--continue")
            if r.returncode and git("rev-parse", "-q", "--verify", "REBASE_HEAD").returncode == 0:
                git("rebase", "--abort")
                return fail("合併失敗：" + (r.stdout + r.stderr).strip()[-500:])
            res = run_optimize()                   # 合併後一律重新產生，確保網站檔案和說明檔一致
            stop = need_confirm(res["notes"], "after_merge")
            if stop:                               # 另一台電腦新增的照片還沒同步過來：先不要上傳
                git("checkout", "--", "docs")
                git("clean", "-fdq", "--", "docs")
                return stop
            step("整理", "add", "-A", "--", "content", "docs", show=False)
            if git("diff", "--cached", "--quiet").returncode:
                step("重新產生網站檔案", "commit", "-m", "重新產生網站檔案（合併另一台電腦的修改）")
        r = step("上傳到 GitHub（push）", "push")
        if r.returncode == 0:
            CHANGES.clear()
            SYNC["rev"] = _head()
            PULL_RESULT.update(ok=True, behind=0, msg="已同步最新版本")
            return {"ok": True, "steps": steps}
        if attempt == 0 and ("rejected" in r.stderr or "fetch first" in r.stderr):
            steps[-1]["out"] = "GitHub 上剛好有新的修改，重新合併一次…"
            continue
        break
    return fail("上傳失敗。修改已經存在這台電腦上，可以稍後再按一次「發布」；一直失敗的話請截圖給負責網站的人。")


# ── 縮圖 ────────────────────────────────────────────────────────

def thumb(rel: str, size: int) -> Path:
    src = _safe_raw(rel)
    st = src.stat()
    key = hashlib.sha1(f"{rel}|{st.st_mtime_ns}|{st.st_size}|{size}".encode()).hexdigest()
    out = THUMBS / f"{key}.jpg"
    if not out.exists():
        THUMBS.mkdir(parents=True, exist_ok=True)
        with Image.open(src) as im:
            im = ImageOps.exif_transpose(im)
            im.thumbnail((size, size))
            im.convert("RGB").save(out, "JPEG", quality=82)
    return out


# ── HTTP ────────────────────────────────────────────────────────

POST_ROUTES = {
    "/api/save": api_save, "/api/delete": api_delete, "/api/move": api_move,
    "/api/album-folder": api_album_folder, "/api/album-cover": api_album_cover,
    "/api/trash-file": api_trash_file, "/api/publish": api_publish,
    "/api/optimize": lambda b: run_optimize(force=bool(b.get("force"))),
}


class Handler(BaseHTTPRequestHandler):
    def log_message(self, fmt, *args):  # 安靜一點
        pass

    def _send(self, code: int, body: bytes, ctype: str, cache: str = "no-store") -> None:
        self.send_response(code)
        self.send_header("Content-Type", ctype)
        self.send_header("Content-Length", str(len(body)))
        self.send_header("Cache-Control", cache)
        self.end_headers()
        self.wfile.write(body)

    def _json(self, data, code: int = 200) -> None:
        self._send(code, json.dumps(data, ensure_ascii=False).encode("utf-8"), "application/json; charset=utf-8")

    def _file(self, base: Path, rel: str) -> None:
        p = (base / unquote(rel)).resolve()
        if p.is_dir():
            p = p / "index.html"
        if base.resolve() not in p.parents and p != base.resolve() or not p.is_file():
            return self._send(404, b"not found", "text/plain")
        ctype = mimetypes.guess_type(p.name)[0] or "application/octet-stream"
        if ctype.startswith("text/") or ctype.endswith("javascript"):
            ctype += "; charset=utf-8"
        self._send(200, p.read_bytes(), ctype)

    def do_GET(self):
        u = urlparse(self.path)
        q = {k: v[0] for k, v in parse_qs(u.query).items()}
        try:
            if u.path == "/":
                return self._file(STATIC, "index.html")
            if u.path.startswith("/static/"):
                return self._file(STATIC, u.path[len("/static/"):])
            if u.path == "/site" or u.path.startswith("/site/"):
                return self._file(DOCS, u.path[len("/site/"):] or "index.html")
            if u.path == "/api/schema":
                return self._json(api_schema())
            if u.path == "/api/items":
                return self._json(api_items(q["type"]))
            if u.path == "/api/status":
                return self._json(api_status())
            if u.path == "/api/thumb":
                p = thumb(q["rel"], 1400 if q.get("s") == "l" else 360)
                return self._send(200, p.read_bytes(), "image/jpeg", "max-age=86400")
            self._send(404, b"not found", "text/plain")
        except UserError as e:
            self._json({"ok": False, "error": str(e)}, 400)
        except Exception as e:  # noqa: BLE001
            traceback.print_exc()
            self._json({"ok": False, "error": f"程式錯誤：{e}"}, 500)

    def do_POST(self):
        u = urlparse(self.path)
        if self.headers.get("X-LCT") != "1":        # 擋掉其他網站送來的請求
            return self._send(403, b"forbidden", "text/plain")
        q = {k: v[0] for k, v in parse_qs(u.query).items()}
        n = int(self.headers.get("Content-Length") or 0)
        data = self.rfile.read(n) if n else b""
        try:
            with LOCK:
                if u.path == "/api/upload":
                    return self._json(api_upload(q, data, unquote(self.headers.get("X-Filename", "photo.jpg"))))
                fn = POST_ROUTES.get(u.path)
                if not fn:
                    return self._send(404, b"not found", "text/plain")
                return self._json(fn(json.loads(data or b"{}")))
        except UserError as e:
            self._json({"ok": False, "error": str(e)}, 400)
        except Exception as e:  # noqa: BLE001
            traceback.print_exc()
            self._json({"ok": False, "error": f"程式錯誤：{e}"}, 500)


def serve(open_browser: bool = True) -> None:
    url = f"http://{HOST}:{PORT}/"
    try:
        httpd = ThreadingHTTPServer((HOST, PORT), Handler)
    except OSError:
        print(f"更新工具已經開著了，直接打開 {url}")
        webbrowser.open(url)
        return
    print("正在從 GitHub 下載最新版本…")
    with LOCK:
        sync(force=True)
    print(PULL_RESULT["msg"])
    if _git_ok() and (_dirty() or _count("@{u}..HEAD")):
        print("注意：這台電腦有上次還沒發布的修改，建議先按「發布」。")
    print(f"LCT 網站更新工具：{url}\n（用完直接關掉這個視窗，或按 Ctrl+C）")
    if open_browser:
        threading.Timer(0.6, lambda: webbrowser.open(url)).start()
    try:
        httpd.serve_forever()
    except KeyboardInterrupt:
        print("\n已關閉")

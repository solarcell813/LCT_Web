"""共用工具：路徑、說明檔解析、照片轉檔、清理、提醒清單。"""

from __future__ import annotations

import calendar
import html
import io
import json
import re
import unicodedata
import zlib
from pathlib import Path

from PIL import Image, ImageCms, ImageOps

try:  # iPhone 的 HEIC 照片
    from pillow_heif import register_heif_opener
    register_heif_opener()
except ImportError:  # pragma: no cover
    pass

ROOT = Path(__file__).resolve().parents[2]
LOCAL_SETTINGS = ROOT / "local_settings.json"   # 每台電腦自己的設定（gitignore）


def _raw_path() -> Path:
    """原圖資料夾的位置：環境變數 LCT_RAW_PIC ＞ local_settings.json 的 raw_pic ＞ 專案裡的 raw_pic/。

    兩台電腦都要編輯時，raw_pic 放在 Synology（Synology Drive 雙向同步；Google Drive 等也可以），
    用 `uv run lct-web raw "<同步資料夾>"` 設定位置。
    """
    import os
    p = os.environ.get("LCT_RAW_PIC")
    if not p and LOCAL_SETTINGS.exists():
        try:
            p = json.loads(LOCAL_SETTINGS.read_text(encoding="utf-8")).get("raw_pic")
        except (OSError, ValueError):
            p = None
    return Path(p).expanduser() if p else ROOT / "raw_pic"


RAW = _raw_path()               # 原圖（不進 git，永遠不修改）
RAW_SUBDIRS = ("member", "instrument", "Outings & Gatherings")   # 用來確認 RAW 位置是對的


class RawMissing(Exception):
    """找不到原圖資料夾：停止 optimize，避免把網站照片當成「原圖被刪了」而清掉。"""


def check_raw() -> None:
    if not RAW.is_dir():
        raise RawMissing(f"找不到原圖資料夾 {RAW}。如果原圖放在 Synology，請確認 Synology Drive 已經開啟、連上 NAS、同步完成。"
                         "（為了安全，這次沒有更新任何網站照片）")
    if not any((RAW / d).is_dir() for d in RAW_SUBDIRS):
        raise RawMissing(f"原圖資料夾 {RAW} 裡面沒有 member、instrument 等資料夾，位置可能設錯了。"
                         "（為了安全，這次沒有更新任何網站照片）")


CONTENT = ROOT / "content"      # 說明檔（人寫）
DOCS = ROOT / "docs"            # 網站（GitHub Pages 部署這個資料夾）
IMAGES = DOCS / "images"        # 產生的 WebP
DATA = DOCS / "data"            # 產生的資料檔

PHOTO_EXTS = {".jpg", ".jpeg", ".png", ".tif", ".tiff", ".webp", ".heic", ".heif"}


def nfc(s: str) -> str:
    """統一 Unicode 組合方式：Mac 的中文／重音檔名是 NFD，說明檔裡打的是 NFC，不統一會「看起來一樣卻找不到」。"""
    return unicodedata.normalize("NFC", s)

# 壓縮規格（見 setting.md）
WEBP_QUALITY = 88
RESAMPLE = Image.Resampling.BICUBIC   # Lanczos 會過度銳化

_SRGB = ImageCms.createProfile("sRGB")


class Notes:
    """收集 [提醒]，不中斷流程，最後統一印出。"""

    def __init__(self) -> None:
        self.items: list[str] = []

    def add(self, area: str, msg: str) -> None:
        self.items.append(f"{area}: {msg}")

    def print(self) -> None:
        if not self.items:
            print("\n沒有需要處理的提醒。")
            return
        print("\n[提醒]")
        for it in self.items:
            print(f" - {it}")


# ── 說明檔 ─────────────────────────────────────────────

def _cells(line: str) -> list[str]:
    parts = line.strip().strip("|").split("|")
    return [nfc(p.strip()) for p in parts]


def parse_tables(md: Path) -> dict[str, list[dict[str, str]]]:
    """讀 "## 標題" 底下的表格，回傳 {標題: [ {欄名: 值}, ... ]}。

    - 只讀第一格是數字的列（表頭、分隔列跳過），順序 = 網站順序
    - 欄名由表頭那一列決定（第一格是 "#" 的列）
    - 空白或 "/" 都當成空白
    - 不在任何 "## " 底下的表格（例如檔案開頭的規則說明）會被忽略
    """
    sections: dict[str, list[dict[str, str]]] = {}
    current: str | None = None
    header: list[str] = []
    for line in md.read_text(encoding="utf-8").splitlines():
        s = line.strip()
        if s.startswith("## "):
            current = s[3:].strip()
            sections.setdefault(current, [])
            header = []
            continue
        if current is None or not s.startswith("|"):
            continue
        cells = _cells(s)
        if cells and cells[0] == "#":
            header = cells
            continue
        if not cells or not cells[0].isdigit() or not header:
            continue
        row = {}
        for i, name in enumerate(header[1:], start=1):
            v = cells[i] if i < len(cells) else ""
            row[name] = "" if v == "/" else v
        sections[current].append(row)
    return sections


# ── 照片 ───────────────────────────────────────────────

def slug(stem: str) -> str:
    s = re.sub(r"[^a-z0-9]+", "-", stem.lower()).strip("-")
    return s or "p" + format(zlib.crc32(stem.encode("utf-8")), "08x")


def photos_in(folder: Path) -> dict[str, list[Path]]:
    """資料夾內（不含子資料夾）的照片，依檔名（不含副檔名）分組。"""
    out: dict[str, list[Path]] = {}
    if folder.is_dir():
        for p in sorted(folder.iterdir()):
            if p.is_file() and p.suffix.lower() in PHOTO_EXTS:
                out.setdefault(nfc(p.stem), []).append(p)
    return out


def _oriented_size(im: Image.Image) -> tuple[int, int]:
    w, h = im.size
    if im.getexif().get(0x0112, 1) in (5, 6, 7, 8):
        w, h = h, w
    return w, h


def _to_srgb_rgb(im: Image.Image) -> Image.Image:
    icc = im.info.get("icc_profile")
    if im.mode not in ("RGB", "RGBA"):
        im = im.convert("RGBA" if "A" in im.getbands() or "transparency" in im.info else "RGB")
    if icc:
        try:
            src = ImageCms.ImageCmsProfile(io.BytesIO(icc))
            if "srgb" not in ImageCms.getProfileDescription(src).lower():
                im = ImageCms.profileToProfile(im, src, _SRGB, outputMode=im.mode)
        except (OSError, ImageCms.PyCMSError):
            pass
    if im.mode == "RGBA":
        bg = Image.new("RGB", im.size, (255, 255, 255))
        bg.paste(im, mask=im.getchannel("A"))
        im = bg
    return im


def convert(src: Path, out_base: Path, sizes: tuple[int, ...], force: bool = False) -> tuple[int, int]:
    """輸出 <out_base>-<長邊>.webp，回傳轉正後的原圖尺寸 (w, h)。

    - 不放大；依 EXIF 轉正；Display P3 等描述檔轉成 sRGB
    - 存檔不帶 EXIF（拿掉 GPS 等所有 metadata）
    - 所有輸出檔都比原圖新就跳過（增量處理）
    """
    outs = [out_base.with_name(f"{out_base.name}-{s}.webp") for s in sizes]
    src_m = src.stat().st_mtime
    if not force and all(o.exists() and o.stat().st_mtime >= src_m for o in outs):
        with Image.open(src) as im:
            return _oriented_size(im)

    out_base.parent.mkdir(parents=True, exist_ok=True)
    with Image.open(src) as im:
        im = ImageOps.exif_transpose(im)
        im = _to_srgb_rgb(im)
        w, h = im.size
        for s, o in zip(sizes, outs):
            scale = min(1.0, s / max(w, h))
            size = (max(1, round(w * scale)), max(1, round(h * scale)))
            r = im if scale == 1.0 else im.resize(size, RESAMPLE)
            r.save(o, "WEBP", quality=WEBP_QUALITY, method=6)
    return w, h


def prune(root: Path, keep: set[Path]) -> int:
    """刪掉 root 底下不在 keep（不含 -尺寸.webp 的基底路徑）的 webp，以及空資料夾。"""
    n = 0
    if not root.exists():
        return 0
    for p in root.rglob("*.webp"):
        base = p.with_name(p.stem.rsplit("-", 1)[0])
        if base not in keep:
            p.unlink()
            n += 1
    for d in sorted((d for d in root.rglob("*") if d.is_dir()), reverse=True):
        if not any(d.iterdir()):
            d.rmdir()
    return n


# ── 資料檔 ─────────────────────────────────────────────

def write_js(path: Path, var: str, data) -> bool:
    """寫出 window.<var> = {...};，內容沒變就不寫。回傳是否有寫入。"""
    text = (
        "// 由 `uv run lct-web optimize` 產生，請勿手動修改\n"
        f"window.{var} = {json.dumps(data, ensure_ascii=False, indent=1)};\n"
    )
    path.parent.mkdir(parents=True, exist_ok=True)
    if path.exists() and path.read_text(encoding="utf-8") == text:
        return False
    path.write_text(text, encoding="utf-8")
    return True


def web_path(p: Path) -> str:
    """docs 底下的相對網址（正斜線）。"""
    return p.relative_to(DOCS).as_posix()


# ── 文字 ───────────────────────────────────────────────

def fmt_date(s: str) -> dict:
    """'2023-02' → {ym: '2023/02', long: 'February 2023', short: 'Feb 2023', year: '2023', key: '2023-02'}"""
    m = re.fullmatch(r"(\d{4})(?:[-/](\d{1,2}))?(?:[-/]\d{1,2})?", s.strip())
    if not m:
        return {"ym": s, "long": s, "short": s, "year": s[:4], "key": s}
    y, mo = m.group(1), m.group(2)
    if not mo or not 1 <= int(mo) <= 12:
        return {"ym": y, "long": y, "short": y, "year": y, "key": y}
    n = int(mo)
    return {"ym": f"{y}/{n:02d}", "long": f"{calendar.month_name[n]} {y}",
            "short": f"{calendar.month_abbr[n]} {y}", "year": y, "key": f"{y}-{n:02d}"}


def inline_html(text: str) -> str:
    """說明檔文字 → HTML：先跳脫 & < >，再處理 [文字](網址)、**粗體**、*斜體*、~下標~、^上標^。"""
    s = html.escape(text, quote=False)
    s = re.sub(r"~([^~\s]+)~", r"<sub>\1</sub>", s)
    s = re.sub(r"\^([^\^\s]+)\^", r"<sup>\1</sup>", s)
    s = re.sub(r"\[([^\]]+)\]\((https?://[^)\s]+)\)",
               lambda m: f'<a href="{m.group(2).replace(chr(34), "%22")}" target="_blank" rel="noopener">{m.group(1)}</a>', s)
    s = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", s)
    s = re.sub(r"(?<![*\w])\*(?!\s)(.+?)(?<!\s)\*(?![*\w])", r"<em>\1</em>", s)
    return s

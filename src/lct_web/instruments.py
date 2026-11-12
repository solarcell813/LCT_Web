"""Instruments 頁：raw_pic/instrument/ → docs/images/instrument/*.webp

版面和文字仍寫在 docs/instruments.html（不做說明檔），這裡只負責照片：
- raw_pic/instrument/ 的每張照片都轉成 <slug>-800.webp、<slug>-1600.webp
- 檢查 instruments.html 引用的照片是否存在、有沒有照片沒被用到
"""

from __future__ import annotations

import re

from .common import DOCS, IMAGES, RAW, Notes, convert, photos_in, prune, slug, web_path

SRC = RAW / "instrument"
OUT = IMAGES / "instrument"
HTML = DOCS / "instruments.html"
SIZES = (800, 1600)
AREA = "instruments"
PREFER = [".jpg", ".jpeg", ".png", ".webp", ".tif", ".tiff"]


def build(notes: Notes, force: bool = False) -> None:
    if not SRC.is_dir():
        notes.add(AREA, "找不到 raw_pic/instrument/，Instruments 照片不會更新")
        return

    keep: set = set()
    made: dict[str, str] = {}          # slug → 原檔名
    for stem, files in photos_in(SRC).items():
        files.sort(key=lambda p: PREFER.index(p.suffix.lower()) if p.suffix.lower() in PREFER else 99)
        src = files[0]
        if len(files) > 1:
            notes.add(AREA, f"「{stem}」有多個副檔名（{'、'.join(p.name for p in files)}），只用 {src.name}")
        s = slug(stem)
        if s in made:
            notes.add(AREA, f"{src.name} 和 {made[s]} 轉成同一個檔名「{s}」，請改其中一個檔名")
            continue
        made[s] = src.name
        base = OUT / s
        convert(src, base, SIZES, force)
        keep.add(base)
    removed = prune(OUT, keep)

    # 檢查 HTML 引用
    if HTML.exists():
        prefix = web_path(OUT) + "/"
        used = set(re.findall(re.escape(prefix) + r"([a-z0-9-]+?)-(?:800|1600)\.webp", HTML.read_text(encoding="utf-8")))
        for s in sorted(used - made.keys()):
            notes.add(AREA, f"instruments.html 用到 {prefix}{s}，但 raw_pic/instrument/ 沒有這張照片")
        for s in sorted(made.keys() - used):
            notes.add(AREA, f"raw_pic/instrument/{made[s]} 沒有被 instruments.html 用到")

    print(f"instruments: {len(keep)} 張照片{f'，清掉 {removed} 個舊檔' if removed else ''}")

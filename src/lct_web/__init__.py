"""LCT Lab 網站更新工具。

    uv run lct-web admin              打開網頁版更新工具（新增／修改／刪除、發布）
    uv run lct-web optimize           照說明檔更新網站照片與資料檔
    uv run lct-web optimize --force   全部照片重新壓縮（改了壓縮規格時用）
    uv run lct-web raw                顯示原圖資料夾（raw_pic）的位置
    uv run lct-web raw "<資料夾>"      設定原圖資料夾的位置（例如 Synology Drive 同步的資料夾）
    uv run lct-web raw "<資料夾>" --copy   設定位置，並把專案裡現有的 raw_pic/ 複製過去
"""

from __future__ import annotations

import sys


def optimize(force: bool = False, quiet: bool = False):
    """執行全部頁面的更新，回傳 Notes（[提醒] 清單）。quiet=True 時不印結尾的提醒。

    找不到原圖資料夾時丟出 RawMissing，什麼都不改。
    """
    from . import activities, instruments, members, news, publications
    from .common import Notes, check_raw

    check_raw()
    notes = Notes()
    members.build(notes, force)
    activities.build(notes, force)
    news.build(notes, force)
    instruments.build(notes, force)
    publications.build(notes, force)
    if not quiet:
        notes.print()
    return notes


def set_raw(args: list[str]) -> None:
    import json
    import shutil
    from pathlib import Path

    from .common import LOCAL_SETTINGS, RAW, ROOT, RAW_SUBDIRS

    if not args:
        ok = RAW.is_dir() and any((RAW / d).is_dir() for d in RAW_SUBDIRS)
        print(f"原圖資料夾：{RAW}\n狀態：{'正常' if ok else '⚠ 找不到，或裡面沒有 member、instrument 等資料夾'}")
        return
    target = Path(args[0]).expanduser()
    if not target.is_dir():
        print(f"找不到資料夾：{target}\n請先建立這個資料夾（例如 Synology Drive 同步資料夾裡的 LCT_raw_pic），確認路徑後再執行一次。")
        sys.exit(1)
    if "--copy" in args:
        src = ROOT / "raw_pic"
        if not src.is_dir():
            print(f"專案裡沒有 raw_pic/ 可以複製（{src}）")
            sys.exit(1)
        print(f"複製 {src} → {target}（檔案多的話要等一下）…")
        shutil.copytree(src, target, dirs_exist_ok=True, copy_function=shutil.copy2)
    if not any((target / d).is_dir() for d in RAW_SUBDIRS):
        print(f"⚠ {target} 裡面沒有 member、instrument 等資料夾。\n"
              "如果是第一次設定，可以加上 --copy 把現有的 raw_pic/ 複製過去；"
              "如果是另一台電腦，請等 Synology 同步完成再執行一次。")
        sys.exit(1)
    data = {}
    if LOCAL_SETTINGS.exists():
        try:
            data = json.loads(LOCAL_SETTINGS.read_text(encoding="utf-8"))
        except ValueError:
            data = {}
    data["raw_pic"] = str(target)
    LOCAL_SETTINGS.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(f"已設定原圖資料夾：{target}\n（記在 local_settings.json，只對這台電腦有效）")


def main() -> None:
    sys.stdout.reconfigure(encoding="utf-8")
    args = sys.argv[1:]
    cmd = args[0] if args and not args[0].startswith("-") else "optimize"
    if cmd == "optimize":
        from .common import RawMissing
        try:
            optimize(force="--force" in args)
        except RawMissing as e:
            print(f"\n[停止] {e}")
            sys.exit(1)
    elif cmd == "admin":
        from .admin import serve
        serve(open_browser="--no-browser" not in args)
    elif cmd == "raw":
        set_raw(args[1:])
    else:
        print(__doc__)
        sys.exit(1)

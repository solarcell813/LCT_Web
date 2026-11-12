"""LCT Lab 網站更新工具。

    uv run lct-web optimize           照說明檔更新網站照片與資料檔
    uv run lct-web optimize --force   全部照片重新壓縮（改了壓縮規格時用）
"""

from __future__ import annotations

import sys


def optimize(force: bool = False) -> None:
    from . import activities, instruments, members, news
    from .common import Notes

    notes = Notes()
    members.build(notes, force)
    activities.build(notes, force)
    news.build(notes, force)
    instruments.build(notes, force)
    notes.print()


def main() -> None:
    sys.stdout.reconfigure(encoding="utf-8")
    args = sys.argv[1:]
    cmd = args[0] if args and not args[0].startswith("-") else "optimize"
    if cmd == "optimize":
        optimize(force="--force" in args)
    else:
        print(__doc__)
        sys.exit(1)

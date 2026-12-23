"""Team 頁：content/members.md + raw_pic/member/ → docs/images/member/ + docs/data/members.js"""

from __future__ import annotations

from .common import CONTENT, DATA, IMAGES, RAW, Notes, convert, nfc, parse_tables, photos_in, prune, slug, web_path, write_js

MD = CONTENT / "members.md"
SRC = RAW / "member"
OUT = IMAGES / "member"
SIZES = (400, 800)

# members.md 的 "## 標題" → (raw_pic/member 底下的資料夾, 分組, 預設職稱, 徽章)
SECTIONS = {
    "Principal Investigator": ("", "pi", "", ""),
    "PhD": ("PhD", "phd", "Ph.D. Student", "Ph.D."),
    "Master": ("Master", "ms", "Master Student", "M.S."),
    "Undergraduate": ("Undergraduate", "ug", "Undergraduate Student", "Undergrad"),
    "Past Members": ("Past Members", "alumni", "Past Member", ""),
}

AREA = "members"


def build(notes: Notes, force: bool = False) -> None:
    if not MD.exists():
        notes.add(AREA, "找不到 content/members.md，Team 頁不會更新")
        return

    tables = parse_tables(MD)
    data: dict = {"pi": None, "current": [], "alumni": []}
    keep = set()
    done = 0

    for heading in tables:
        if heading not in SECTIONS:
            notes.add(AREA, f"members.md 的「## {heading}」不是可用的分類"
                            f"（可用：{'、'.join(SECTIONS)}），這一段不會放上網站")

    for heading, (folder, group, default_role, badge) in SECTIONS.items():
        rows = tables.get(heading, [])
        src_dir = SRC / folder if folder else SRC
        out_dir = OUT / slug(folder) if folder else OUT
        photos = photos_in(src_dir)
        used: set[str] = set()
        names: set[str] = set()

        for row in rows:
            name = row.get("姓名", "")
            stem = row.get("檔名", "")
            if not name:
                notes.add(AREA, f"{heading} 有一列沒有填姓名，已跳過")
                continue
            m = {"name": name, "role": row.get("職稱", "") or default_role,
                 "group": group, "badge": badge, "img": ""}

            if stem:
                files = photos.get(stem)
                if not files:
                    notes.add(AREA, f"members.md 的「{stem}」（{name}）在 raw_pic/member/{folder} "
                                    f"找不到對應的照片檔，網站會顯示空白頭像")
                else:
                    if len(files) > 1:
                        notes.add(AREA, f"raw_pic/member/{folder} 有多個「{stem}」"
                                        f"（{'、'.join(f.name for f in files)}），使用 {files[0].name}")
                    used.add(stem)
                    s = slug(stem)
                    while s in names:
                        s += "x"
                    names.add(s)
                    base = out_dir / s
                    w, h = convert(files[0], base, SIZES, force)
                    keep.add(base)
                    m.update(img=web_path(base), w=w, h=h)
                    done += 1

            if group == "pi":
                data["pi"] = m
            elif group == "alumni":
                data["alumni"].append(m)
            else:
                data["current"].append(m)

        for stem, files in photos.items():
            if stem not in used:
                where = f"raw_pic/member/{folder}" if folder else "raw_pic/member"
                notes.add(AREA, f"{where}/{files[0].name} 沒有寫進 members.md 的「{heading}」（不會放上網站）")

    if SRC.is_dir():
        known = {f for f, *_ in SECTIONS.values() if f}
        for d in sorted(SRC.iterdir()):
            if d.is_dir() and nfc(d.name) not in known:
                notes.add(AREA, f"raw_pic/member/{d.name}/ 不是可用的分類資料夾，裡面的照片不會被處理")

    removed = prune(OUT, keep)
    wrote = write_js(DATA / "members.js", "MEMBERS", data)
    print(f"members: {done} 張照片，{len(data['current'])} 位成員、{len(data['alumni'])} 位 Past Members"
          f"{'，更新 members.js' if wrote else ''}{f'，清除 {removed} 個舊檔' if removed else ''}")

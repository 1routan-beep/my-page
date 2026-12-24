"""memo.md の最後の三行を、index.html の「さいきんの覚え書き」に写す道具。

使い方:
    python3 tools/recent.py
    (Windows: python tools\\recent.py)

memo.md は読むだけ。index.html の目印の間だけを書きかえる。
"""

import html
import pathlib

HERE = pathlib.Path(__file__).resolve().parent.parent
MEMO = HERE / "memo.md"
INDEX = HERE / "index.html"

START = "<!-- recent:start -->"
END = "<!-- recent:end -->"


def main():
    lines = []
    if MEMO.exists():
        lines = [l.strip() for l in MEMO.read_text(encoding="utf-8").splitlines() if l.strip()]
    last = lines[-3:]

    items = "\n".join(
        f"    <li>{html.escape(l[2:] if l.startswith('- ') else l)}</li>" for l in last
    ) or "    <li>まだ何もない</li>"
    block = f"{START}\n  <ul>\n{items}\n  </ul>\n  {END}"

    page = INDEX.read_text(encoding="utf-8")
    if START in page and END in page:
        before = page.split(START)[0]
        after = page.split(END, 1)[1]
        page = before + block + after
    else:
        section = f"  <h2>さいきんの覚え書き</h2>\n  {block}\n"
        page = page.replace("</body>", section + "</body>", 1)

    INDEX.write_text(page, encoding="utf-8", newline="\n")
    print(f"index.html に {len(last)} 行写しました")


if __name__ == "__main__":
    main()

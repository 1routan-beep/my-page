"""memo.md の末尾に、今日の日付つきで一行足す道具。

使い方:
    python3 tools/memo.py 今日はねこが三回あくびをした
    (Windows: python tools\\memo.py 今日はねこが三回あくびをした)
"""

import datetime
import pathlib
import sys

# memo.md はこの道具の一つ上の場所（my-page）に置く
MEMO = pathlib.Path(__file__).resolve().parent.parent / "memo.md"


def main():
    text = " ".join(sys.argv[1:]).strip()
    if not text:
        print("使い方: python3 tools/memo.py 書きたい一行の文", file=sys.stderr)
        sys.exit(1)

    # 改行が混じっても一行にまとめる
    text = " ".join(text.splitlines())
    line = f"- {datetime.date.today().isoformat()} {text}\n"

    # 最後の行が改行で終わっていなければ、先に改行を足す
    prefix = ""
    if MEMO.exists() and MEMO.stat().st_size > 0:
        with MEMO.open("rb") as f:
            f.seek(-1, 2)
            if f.read(1) not in (b"\n", b"\r"):
                prefix = "\n"

    with MEMO.open("a", encoding="utf-8", newline="\n") as f:
        f.write(prefix + line)

    print("足しました: " + line.rstrip())


if __name__ == "__main__":
    main()

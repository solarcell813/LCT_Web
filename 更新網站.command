#!/bin/bash
# LCT 網站更新工具（Mac）：雙擊打開。第一次要按右鍵 →「打開」。
cd "$(dirname "$0")" || exit 1
export PATH="$HOME/.local/bin:$HOME/.cargo/bin:/opt/homebrew/bin:/usr/local/bin:$PATH"

if ! command -v uv >/dev/null 2>&1; then
  echo "找不到 uv。請照 README.md「第一次安裝」的步驟安裝後再試一次。"
  read -n 1 -s -r -p "按任意鍵關閉…"
  exit 1
fi

uv run lct-web admin

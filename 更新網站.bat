@echo off
rem LCT 網站更新工具（Windows）：雙擊打開
chcp 65001 >nul
cd /d "%~dp0"
where uv >nul 2>nul || (
  echo 找不到 uv。請照 README.md「第一次安裝」的步驟安裝後再試一次。
  pause
  exit /b 1
)
uv run lct-web admin
pause

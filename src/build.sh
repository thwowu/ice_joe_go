#!/bin/sh
# 從 Google Sheet 重建 ../index.html。用法: sh build.sh
cd "$(dirname "$0")" && export PYTHONPATH="${AGENTSKILLS_BIN:?請在 Claude Code 裡執行}" &&
python3 map4.py && python3 -I cmpx.py >/dev/null && sleep 35 && python3 side2.py && echo 完成
rm -f map.js side.js

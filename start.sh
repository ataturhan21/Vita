#!/usr/bin/env bash
# 1-command start: opens the app at http://localhost:8501.
#   ./start.sh           start the app (Ctrl+C stops it)
#   ./start.sh --check   start the app, wait until it answers, run demo.py, then stop it
# Needs uv (https://docs.astral.sh/uv/), which fetches Python and the pinned packages itself.
set -euo pipefail
cd "$(dirname "$0")"
command -v uv >/dev/null || { echo "Install uv first: https://docs.astral.sh/uv/getting-started/installation/" >&2; exit 1; }

run=(uv run --no-project --python 3.11 --with streamlit==1.40.2 --with pillow==9.5.0 --with numpy==1.26.4 --with pyarrow==17.0.0
  --with moviepy==1.0.3 --with textblob==0.17.1 --with pytube==15.0.0 --with removebg==0.4 python)
port="${PORT:-8501}"
app=("${run[@]}" -m streamlit run "vita/👋 Welcome.py" --server.address localhost --server.port "$port"
  --browser.gatherUsageStats false)
[ "${1:-}" = --check ] || exec "${app[@]}"

"${app[@]}" --server.headless true &
server=$!
trap 'kill "$server" 2>/dev/null || true' EXIT
for _ in $(seq 1 90); do
  if [ "$(curl -s "http://localhost:$port/_stcore/health" || true)" = ok ]; then
    "${run[@]}" demo.py
    kill "$server"
    wait "$server" 2>/dev/null || true
    echo "OK: the app answered on http://localhost:$port"
    exit 0
  fi
  sleep 1
done
echo "FAILED: the app did not answer within 90 seconds" >&2
exit 1

#!/bin/bash
set -euo pipefail

SCRIPT_DIRECTORY="$(cd "$(dirname "$0")" && pwd)"
MUSEUM_DIRECTORY="$SCRIPT_DIRECTORY/outputs/web-design-museum"
MUSEUM_URL="http://127.0.0.1:8765/#components"

if [[ ! -f "$MUSEUM_DIRECTORY/index.html" ]]; then
  echo "Could not find the museum at: $MUSEUM_DIRECTORY"
  read -r -p "Press Return to close..." _
  exit 1
fi

if ! command -v python3 >/dev/null 2>&1; then
  echo "Python 3 is required. Install it from https://www.python.org/downloads/macos/ and try again."
  read -r -p "Press Return to close..." _
  exit 1
fi

if command -v lsof >/dev/null 2>&1 && lsof -nP -iTCP:8765 -sTCP:LISTEN >/dev/null 2>&1; then
  open "$MUSEUM_URL"
  echo "Port 8765 is already in use, so the existing local site was opened."
  exit 0
fi

cd "$MUSEUM_DIRECTORY"
python3 -m http.server 8765 --bind 127.0.0.1 &
SERVER_PID=$!

stop_server() {
  if kill -0 "$SERVER_PID" >/dev/null 2>&1; then
    kill "$SERVER_PID" >/dev/null 2>&1 || true
  fi
}
trap stop_server EXIT INT TERM

sleep 1
if ! kill -0 "$SERVER_PID" >/dev/null 2>&1; then
  echo "The local server could not start. Check whether port 8765 is available."
  exit 1
fi

open "$MUSEUM_URL"
echo "Web Design Museum is running at $MUSEUM_URL"
echo "Keep this Terminal window open. Press Control+C to stop."
wait "$SERVER_PID"

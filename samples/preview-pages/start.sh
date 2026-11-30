#!/usr/bin/env bash
set -euo pipefail

root="$(cd "$(dirname "${BASH_SOURCE[0]}")/../.." && pwd)"
port=0
url=""

if command -v python3 >/dev/null 2>&1; then
  python=(python3)
elif command -v python >/dev/null 2>&1; then
  python=(python)
elif command -v py >/dev/null 2>&1; then
  python=(py -3)
else
  echo "Python was not found. Install Python and try again." >&2
  exit 1
fi

for ((candidate = 9193; candidate >= 9000; candidate--)); do
  if (exec 3<>/dev/tcp/127.0.0.1/$candidate) 2>/dev/null; then
    exec 3<&-
    exec 3>&-
  else
    port=$candidate
    url="http://localhost:$port/samples/preview-pages/"
    break
  fi
done

if ((port == 0)); then
  echo "Ports 9000 through 9193 are all in use. Stop one of the local servers and try again." >&2
  exit 1
fi

"${python[@]}" -m http.server "$port" --bind 127.0.0.1 --directory "$root" >/dev/null 2>&1 &
server_pid=$!

cleanup() {
  kill "$server_pid" 2>/dev/null || true
  wait "$server_pid" 2>/dev/null || true
}
trap cleanup EXIT INT TERM

sleep 0.5
if ! kill -0 "$server_pid" 2>/dev/null; then
  echo "The local server exited before the browser opened." >&2
  exit 1
fi

if command -v open >/dev/null 2>&1; then
  open "$url"
elif command -v xdg-open >/dev/null 2>&1; then
  xdg-open "$url"
elif command -v cmd.exe >/dev/null 2>&1; then
  cmd.exe /c start "" "$url"
else
  echo "Open this URL manually: $url"
fi

echo "Preview: $url"
read -r -p "Press Enter to stop the server..." _

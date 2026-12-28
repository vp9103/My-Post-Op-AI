#!/usr/bin/env bash
# fetch.sh URL OUTFILE [note]  - polite single fetch; appends to fetch_log.csv (timestamp,url,http,bytes,sha256,outfile,note)
LOG="$(dirname "$0")/../01_log/fetch_log.csv"
[ -f "$LOG" ] || echo "utc,url,http_status,bytes,sha256,local_file,note" > "$LOG"
code=$(curl -sS -L --max-time "${T:-120}" --retry 2 -o "$2" -w '%{http_code}' "$1" 2>/dev/null)
b=$(stat -c %s "$2" 2>/dev/null || echo 0); h=$(sha256sum "$2" 2>/dev/null | cut -c1-64)
echo "$(date -u +%FT%TZ),\"$1\",$code,$b,$h,$(basename "$2"),\"${3:-}\"" >> "$LOG"
echo "$code $b $2"

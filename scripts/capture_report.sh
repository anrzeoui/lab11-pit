#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")/.."
kind="${1:-}"
case "$kind" in
  jacoco-start) urlpath="$PWD/target/site/jacoco/index.html"; outfile="$PWD/screenshots/jacoco-start.png" ;;
  pit-final)
    urlpath="$(find "$PWD/target/pit-reports" -name index.html -type f -printf '%T@ %p\n' | sort -rn | head -1 | cut -d' ' -f2-)"
    outfile="$PWD/screenshots/pit-final.png" ;;
  *) echo 'Usage: capture_report.sh jacoco-start | pit-final' >&2; exit 2;;
esac
command=""
for c in google-chrome google-chrome-stable chromium chromium-browser; do
 if command -v "$c" >/dev/null 2>&1; then command="$c";break;fi
done
if [[ ! -f "$urlpath" ]]; then echo 'Report HTML not present' >&2; exit 1;fi
mkdir -p screenshots
if [[ -n "$command" ]]; then
 "$command" --headless --disable-gpu --hide-scrollbars --window-size=1600,1000 \
   --screenshot="$outfile" "file://$urlpath" >/dev/null 2>&1 || true
fi
if [[ -s "$outfile" ]]; then echo "Captured real report HTML screenshot: $outfile"; else
 echo "Screenshot not captured. Open actual report in browser and save screenshot: $urlpath -> $outfile";fi

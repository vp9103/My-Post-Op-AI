#!/usr/bin/env bash
# ocr_pdf.sh PDF OUTDIR LANGS FIRST LAST [DPI] [JOBS]  -> OUTDIR/p####.txt  (skips finished pages)
pdf="$1"; out="$2"; lang="$3"; a="$4"; b="$5"; dpi="${6:-200}"; jobs="${7:-4}"; mkdir -p "$out"
export pdf out lang dpi
one(){ n=$(printf %04d "$1"); [ -s "$out/p$n.txt" ] && exit 0
 pdftoppm -r "$dpi" -f "$1" -l "$1" -gray -png -singlefile "$pdf" "$out/_$n" 2>/dev/null
 OMP_THREAD_LIMIT=1 tesseract "$out/_$n.png" "$out/p$n" -l "$lang" --psm 4 >/dev/null 2>&1; rm -f "$out/_$n.png"; }
export -f one; seq "$a" "$b" | xargs -P "$jobs" -I{} bash -c 'one {}'
echo "OCR done: $(ls "$out" | grep -c '\.txt')"

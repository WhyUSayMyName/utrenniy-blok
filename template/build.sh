#!/bin/bash
# Сборка «Утреннего блока»: шрифты -> графики -> PDF -> PNG-превью полос.
# Запуск: bash build.sh <рабочая папка с issue.html и charts.py> <дата YYYY-MM-DD>
set -e
D="${1:-.}"; DATE="${2:-$(date +%F)}"; cd "$D"
mkdir -p ~/.fonts; B=https://raw.githubusercontent.com/google/fonts/main/ofl
for f in oldstandardtt/OldStandard-Regular.ttf oldstandardtt/OldStandard-Bold.ttf oldstandardtt/OldStandard-Italic.ttf "literata/Literata%5Bopsz,wght%5D.ttf" "literata/Literata-Italic%5Bopsz,wght%5D.ttf" "jetbrainsmono/JetBrainsMono%5Bwght%5D.ttf" ptserif/PT_Serif-Web-Regular.ttf ptserif/PT_Serif-Web-Bold.ttf ptsansnarrow/PT_Sans-Narrow-Web-Bold.ttf ptsansnarrow/PT_Sans-Narrow-Web-Regular.ttf; do
  n=$(basename "$f" | sed 's/%5B/[/;s/%5D/]/'); [ -f ~/.fonts/"$n" ] || curl -sSfL -o ~/.fonts/"$n" "$B/$f"; done
fc-cache -f >/dev/null
python3 charts.py 2>&1 | grep -v findfont || true
google-chrome --headless=new --no-sandbox --disable-gpu --no-pdf-header-footer --print-to-pdf="utrenniy-blok-$DATE.pdf" "file://$PWD/issue.html" 2>/dev/null
pdfinfo "utrenniy-blok-$DATE.pdf" | grep Pages
rm -f page-*.png; pdftoppm -r 110 -png "utrenniy-blok-$DATE.pdf" page
ls page-*.png

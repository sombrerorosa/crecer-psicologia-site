#!/bin/bash
# Regenera las imágenes de vista previa (og-*.png) y las de 1080x1350 a partir de _fuentes/.
# Necesita Google Chrome y conexión a internet (tipografías de Google Fonts). Correr build.py antes.
cd "$(dirname "$0")"
C="/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"
for s in instituto patricia-ramirez; do
  "$C" --headless=new --disable-gpu --hide-scrollbars --virtual-time-budget=8000 --window-size=1200,630 \
    --screenshot=../site/public/tarjeta/assets/og-$s.png "file://$PWD/_fuentes/og-$s.html"
  "$C" --headless=new --disable-gpu --hide-scrollbars --virtual-time-budget=8000 --window-size=1080,1350 \
    --screenshot=imagenes-para-compartir/tarjeta-$s-1080x1350.png "file://$PWD/_fuentes/compartir-$s.html"
done

#!/bin/sh
# Копирует сайт из этой папки на тест ivis.md/tst. Запускается хостингом по расписанию.
# Только копирует новые файлы; ничего не удаляет. anglia.md здесь не трогается.
SRC=/home/ivismd/repositories/anglia-md-site
DST=/home/ivismd/public_html/tst
cd "$SRC" || exit 1
mkdir -p "$DST/img"
cp -u index.html site.webmanifest favicon.ico favicon-32.png apple-touch-icon.png icon-192.png icon-512.png "$DST/"
cp -u img/*.jpg "$DST/img/"

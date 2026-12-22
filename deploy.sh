#!/bin/sh
# Копирует сайт из этой папки на хостинг. Запускается хостингом по расписанию.
# 1) ТЕСТ ivis.md/tst — всегда самая свежая версия.
# 2) ОСНОВНОЙ anglia.md — только та версия, номер которой записан в файле live.txt
#    (её ставят после того, как владелец проверил тест и сказал «публикуем»).
# Только копирует; ничего не удаляет. Папка anglia.md/old не трогается.
# Перед заменой главной страницы старая сохраняется в /home/ivismd/site-backups.
SRC=/home/ivismd/repositories/anglia-md-site
DST=/home/ivismd/public_html/tst
LIVE=/home/ivismd/public_html/anglia.md
BAK=/home/ivismd/site-backups
FILES="site.webmanifest favicon.ico favicon-32.png apple-touch-icon.png icon-192.png icon-512.png"
cd "$SRC" || exit 1
mkdir -p "$DST/img"
cp -u index.html $FILES "$DST/"
cp -u img/*.jpg "$DST/img/"
# Отдельные страницы городов (папка pages) — пока только на тест.
[ -d pages ] && cp -ru pages/. "$DST/"

[ -f live.txt ] && [ -d "$LIVE" ] || exit 0
H=$(tr -d ' \r\n' < live.txt)
[ -n "$H" ] || exit 0
[ "$H" = "$(cat "$LIVE/.live-version" 2>/dev/null)" ] && exit 0
git cat-file -e "$H:index.html" 2>/dev/null || exit 0
git show "$H:index.html" > "$LIVE/index.html.new" || exit 0
[ -s "$LIVE/index.html.new" ] || exit 0
mkdir -p "$BAK"
[ -f "$LIVE/index.html" ] && cp -p "$LIVE/index.html" "$BAK/index-before-$H.html"
mkdir -p "$LIVE/img/nav"
cp -u $FILES "$LIVE/"
cp -u img/*.jpg "$LIVE/img/"
cp -u "$DST"/img/nav/* "$LIVE/img/nav/" 2>/dev/null
mv -f "$LIVE/index.html.new" "$LIVE/index.html"
echo "$H" > "$LIVE/.live-version"

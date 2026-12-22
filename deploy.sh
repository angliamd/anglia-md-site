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
# Страницы городов и каталог (папка pages) — пока только на тест.
if [ -d pages ]; then
  cp -ru pages/. "$DST/"
  # Тест закрыт от Google: на тестовых страницах ставим noindex. На основной сайт это не переносится.
  grep -rl --include=index.html -- '<!--ROBOTS-->' "$DST" 2>/dev/null | xargs -r sed -i 's#<!--ROBOTS-->#<meta name="robots" content="noindex,nofollow">#'
fi
[ -f sitemap.xml ] && cp -u sitemap.xml "$DST/"
# Вся тестовая папка закрыта от поисковиков заголовком (файл создаётся один раз, если его нет).
[ -f "$DST/.htaccess" ] || printf '%s\n' '<IfModule mod_headers.c>' 'Header set X-Robots-Tag "noindex, nofollow"' '</IfModule>' > "$DST/.htaccess"

[ -f live.txt ] && [ -d "$LIVE" ] || exit 0
H=$(tr -d ' \r\n' < live.txt)
[ -n "$H" ] || exit 0
[ "$H" = "$(cat "$LIVE/.live-version" 2>/dev/null)" ] && exit 0
git cat-file -e "$H:index.html" 2>/dev/null || exit 0
git show "$H:index.html" > "$LIVE/index.html.new" || exit 0
[ -s "$LIVE/index.html.new" ] || exit 0
mkdir -p "$BAK"
# Полная копия основного сайта перед каждой заменой (папку old — старый WordPress — не трогаем и не копируем).
tar --exclude=./old --exclude=./index.html.new -czf "$BAK/site-before-$H.tar.gz" -C "$LIVE" . 2>/dev/null
[ -f "$LIVE/index.html" ] && cp -p "$LIVE/index.html" "$BAK/index-before-$H.html"
mkdir -p "$LIVE/img/nav"
cp -u $FILES "$LIVE/"
cp -u img/*.jpg "$LIVE/img/"
cp -u "$DST"/img/nav/* "$LIVE/img/nav/" 2>/dev/null
# Страницы городов и карта сайта идут на основной сайт ТОЛЬКО если в папке есть файл pages-live.txt
# (его добавляют после слов владельца «публикуем города»). Пока файла нет — на anglia.md их нет.
if [ -f pages-live.txt ] && [ -d pages ]; then
  [ -f "$LIVE/sitemap.xml" ] && cp -p "$LIVE/sitemap.xml" "$BAK/sitemap-before-$H.xml"
  cp -r pages/. "$LIVE/"
  [ -f sitemap.xml ] && cp sitemap.xml "$LIVE/sitemap.xml"
fi
mv -f "$LIVE/index.html.new" "$LIVE/index.html"
echo "$H" > "$LIVE/.live-version"
# Отчёт после выкладки: не попал ли запрет для Google (noindex) на основной сайт. Читается по адресу ivis.md/tst/live-check.txt
{
  echo "version $H"; date
  echo "html files with noindex on anglia.md: $(grep -rli --include='*.html' --exclude-dir=old 'noindex' "$LIVE" 2>/dev/null | wc -l)"
  for u in / /orase/ /colete-chelmsford/ /ru/posylki-romford/ /en/parcels-london/ /sitemap.xml; do
    echo "== $u"; curl -sI -m 15 "https://anglia.md$u" 2>&1 | grep -i -E '^HTTP|x-robots|^location'
  done
} > "$DST/live-check.txt" 2>&1

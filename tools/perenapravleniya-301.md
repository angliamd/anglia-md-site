# ANGLIA.MD — перенаправления со старых адресов (301)

Состояние: 22 декабря 2026. ЧЕРНОВИК, на хостинг не установлен.
Сейчас все старые адреса ведут на главную. Нужно: старая страница города → новая страница того же города на том же языке.

## 1. Города, куда ездим: старая страница → новая страница города

| Старый адрес (найден в поиске) | Язык | Новый адрес |
|---|---|---|
| /transport-pasageri-si-colete-moldova-braintree/ | RO | /colete-braintree/ |
| /transport-pasazhirov-i-posylok-moldova-chelmsford | RU | /ru/posylki-chelmsford/ |
| /transport-pasazhirov-i-posylok-moldova-crawley | RU | /ru/posylki-crawley/ |
| /transport-pasazhiriv-i-posylok-moldova-bishops-stortford | RU | /ru/posylki-bishops-stortford/ |
| /transportirovka-pasazhiriv-i-posylok-iz-moldovy-v-london/ | RU | /ru/posylki-london/ |
| /passenger-and-parcel-transport-moldova-chelmsford/ | EN | /en/parcels-chelmsford/ |
| /passenger-and-parcel-transport-moldova-guildford/ | EN | /en/parcels-guildford/ |
| /passenger-and-parcel-transport-moldova-braintree/ | EN | /en/parcels-braintree/ |
| /parcel-and-passenger-transport-from-moldova-to-london/ | EN | /en/parcels-london/ |

Точных адресов ещё не видел (страницы были, но адрес неизвестен): Londra, Chelmsford, Colchester, Bishop's Stortford, Crawley, Guildford на румынском; Colchester, Guildford, Braintree на русском; Colchester, Crawley, Bishop's Stortford на английском. Правило ниже ловит их по словам в адресе, но перед установкой их надо сверить со списком из Search Console.

## 2. Города, куда НЕ ездим: старая страница → каталог городов на том же языке

| Старый адрес (найден в поиске) | Язык | Новый адрес |
|---|---|---|
| /transport-pasageri-si-colete-moldova-cambridge/ | RO | /orase/ |
| /transport-passazhirov-i-posylok-moldova-lester | RU | /ru/goroda/ |
| /transport-passazhirov-i-posylok-moldova-eastbourne | RU | /ru/goroda/ |
| /transport-passazhirov-i-posylok-moldova-daventry/ | RU | /ru/goroda/ |
| /transport-passazhirov-i-posylok-moldova-corby/ | RU | /ru/goroda/ |
| /passazhirskie-perevozki-dostavka-posylok-moldova-luton | RU | /ru/goroda/ |
| /passenger-and-parcel-transport-moldova-milton-keynes/ | EN | /en/towns/ |
| /passengers-and-parcel-delivery-moldova-coventry/ | EN | /en/towns/ |
| /passenger-and-parcel-delivery-moldova-daventry/ | EN | /en/towns/ |
| /passenger-and-parcel-delivery-moldova-corby/ | EN | /en/towns/ |
| /passenger-and-parcel-delivery-moldova-eastbourne | EN | /en/towns/ |

Туда же пойдут остальные старые страницы этих городов: Birmingham, Leicester, Oxford, Hastings, Cambridge, Coventry, Luton, Milton Keynes, Corby, Daventry, Eastbourne (на всех трёх языках).

## 3. Старые главные на русском и английском

| Старый адрес | Новый адрес | Примечание |
|---|---|---|
| /ru/ | /ru/goroda/ | временно (302), пока нет отдельной главной на русском |
| /en/ | /en/towns/ | временно (302), пока нет отдельной главной на английском |

## 4. Остальное

Страницы «Colete», «Цены», «О нас», «Новости», «Контакты» старого сайта: точные адреса неизвестны. Сейчас они ведут на главную, это остаётся как есть, пока не увидим их список.

## Чего не хватает, чтобы поставить

1. Нынешний файл .htaccess с хостинга (в нём уже стоит правило «всё на главную»; новые правила должны идти раньше него).
2. Полный список старых адресов: Google Search Console → «Страницы», либо база старого WordPress.

#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Строит отдельные страницы городов (RO / RU / EN) в папку pages/.
Запуск:  python3 tools/build_pages.py
Тексты и факты — те же, что на главной странице (index.html). Ничего не выдумывать:
день, время, телефон водителя и цены брать из главной."""
import os, re, json, html

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "pages")
SITE = "https://anglia.md"
WA_MAIN = "37378686058"
CHANNEL = "https://whatsapp.com/channel/0029Vb95NDM1HspyfpuMqN3R"
HUB = dict(ro="orase", ru="ru/goroda", en="en/towns")

src = open(os.path.join(ROOT, "index.html"), encoding="utf-8").read()
m = re.search(r'<svg class="lg-a"[\s\S]*?</svg>', src)
LOGO = m.group(0)

ICON = {
 "cal": '<svg viewBox="0 0 24 24"><rect x="4" y="5" width="16" height="15" rx="2.5"/><path d="M4 10h16M8 3v4M16 3v4"/></svg>',
 "clock": '<svg viewBox="0 0 24 24"><circle cx="12" cy="12" r="8.5"/><path d="M12 7.5V12l3 2"/></svg>',
 "home": '<svg viewBox="0 0 24 24"><path d="M4 11.5 12 5l8 6.5"/><path d="M6.5 10v9h11v-9"/><path d="M10 19v-5h4v5"/></svg>',
 "tag": '<svg viewBox="0 0 24 24"><path d="M4 12.6V5h7.6l8.4 8.4-7.6 7.6z"/><circle cx="8.3" cy="9.3" r="1.3"/></svg>',
 "phone": '<svg viewBox="0 0 24 24"><path d="M6.5 4h3l1.5 4-2 1.5a11 11 0 0 0 5.5 5.5l1.5-2 4 1.5v3a2 2 0 0 1-2.2 2A16 16 0 0 1 4.500 6.2 2 2 0 0 1 6.5 4z"/></svg>',
 "pin": '<svg viewBox="0 0 24 24"><path d="M12 21s-6.5-5.6-6.5-10.5a6.5 6.5 0 0 1 13 0C18.5 15.400 12 21 12 21z"/><circle cx="12" cy="10.5" r="2.3"/></svg>',
 "pause": '<svg viewBox="0 0 24 24"><circle cx="12" cy="12" r="8.5"/><path d="M10 9v6M14 9v6"/></svg>',
 "chev": '<svg viewBox="0 0 24 24"><path d="m9 6 6 6-6 6"/></svg>',
 "wa": '<svg viewBox="0 0 32 32" class="fill"><path d="M16 4a12 12 0 0 0-10.4 18l-1.6 6 6.2-1.6A12 12 0 1 0 16 4zm0 21.8a9.800 9.800 0 0 1-5-1.4l-.4-.2-3.7 1 1-3.6-.2-.4A9.800 9.800 0 1 1 16 25.8zm5.400-7.3c-.3-.1-1.700-.9-2-1s-.5-.1-.7.2-.8 1-1 1.200-.4.2-.6.1a8 8 0 0 1-4-3.500c-.3-.5.3-.5.9-1.600.1-.2 0-.4 0-.5l-.9-2.200c-.2-.6-.5-.5-.7-.5h-.6a1.100 1.100 0 0 0-.8.4 3.400 3.400 0 0 0-1 2.500 5.900 5.900 0 0 0 1.200 3.100 13.400 13.400 0 0 0 5.200 4.600c1.900.8 2.700.9 3.600.7a3 3 0 0 0 2-1.400 2.500 2.500 0 0 0 .2-1.400c-.1-.2-.3-.2-.6-.4z"/></svg>',
}

# ---------- общие тексты (как на главной) ----------
T = {
"ro": dict(
  lang="ro", home="Pagina principală", kicker="Transport de colete", pill="Din 2014 · În fiecare sâmbătă",
  order="Comandă colectarea", wa="WhatsApp", call="Sună",
  facts="Pe scurt",
  f_day="Ziua", f_day_v="Sâmbătă, în fiecare săptămână",
  f_time="Ora orientativă", f_time_s="Ora este orientativă: șoferul o confirmă prin telefon. Orele de sosire le anunțăm pe canalul nostru de WhatsApp.",
  f_where="De unde luăm coletul", f_where_v="De la adresa dumneavoastră", f_where_s="Colectarea de la adresă este inclusă în preț.",
  f_price="Preț", f_price_v="£20 până la 13 kg", f_price_s="Peste 13 kg — £1.50 pentru fiecare kilogram. De exemplu, 20 kg costă £30.",
  f_drv="Șoferul din zona dumneavoastră", f_drv_s="Disponibil de vineri seara și tot weekendul.",
  hol_t="Pauză de sărbători", hol_p="Nu colectăm pe 2 și 9 ianuarie. Reluăm sâmbătă, 16 ianuarie.",
  route="Localități pe același traseu", route_s="Deservim și satele și localitățile mici de pe traseu.",
  check="Verificați codul poștal",
  to_md="Din {gen} în Moldova",
  s1="Scrieți adresa sau codul poștal", s1p="Vedeți pe loc dacă venim în zona dumneavoastră.",
  s2="Alegeți ziua", s2p="Vă arătăm zilele în care venim la dumneavoastră.",
  s3="Trimiteți comanda", s3p="Numele și telefonul — și gata. Comanda ajunge la noi pe WhatsApp, scrisă deja.",
  to_md_p="În Moldova, coletele din Anglia le eliberăm miercuri, între 10:00 și 18:00, la punctul nostru din Chișinău, str. Ismail 101. În raioane ajung prin șoferii noștri regionali. Livrarea la o adresă din Chișinău: +£10 la tariful de transport.",
  from_md="Din Moldova în {acc}",
  from_md_p="Coletele pentru Anglia le primim marți, între 10:00 și 18:00, la punctul nostru din Chișinău, str. Ismail 101, sau prin șoferii noștri din raioane. În {prep} le livrăm la adresă {when}, pe același traseu. Ora este orientativă și se confirmă prin telefon.",
  point="Punct de primire și eliberare colete", point_a="Chișinău, str. Ismail 101",
  faq="Întrebări frecvente",
  q1="La ce oră ajunge șoferul?", a1="Pe fiecare traseu lucrează un singur șofer, cu 50 de opriri sau chiar mai multe. De aceea ora este orientativă și se poate decala cu câteva ore. Dacă sunteți acasă doar la o anumită oră, spuneți-ne din timp.",
  q2="Nu sunt acasă în ziua colectării. Ce fac?", a2="Un vecin, o rudă sau cineva cu care locuiți poate preda ori primi coletul în locul dumneavoastră. Scrieți-ne cine îl predă.",
  q3="Cât costă obiectele mari?", a3="Frigiderele, mașinile de spălat, televizoarele, bicicletele, saltelele și mobila au tarife separate. Le găsiți în calculator.", a3l="Deschide calculatorul",
  q4="Cum ambalez coletul?", a4="Ambalajul este responsabilitatea expeditorului. Avem un ghid cu fotografii.", a4l="Vezi cum se ambalează",
  more="Mai multe pe site", l_prices="Prețuri", l_calc="Calculator", l_prog="Program", l_zones="Zone în Anglia", l_pack="Ambalare", l_cont="Contacte",
  foot="ANGLIA.MD — transport de colete între Anglia și Moldova, din 2014.",
  wa_text="Bună ziua! Am un colet din {city} pentru Moldova.",
  pill_week="Din 2014 · În fiecare săptămână",
  day_lon="Sâmbătă; în unele zone — duminică", time_lon="Depinde de codul poștal",
  time_lon_s="Graficul orientativ îl găsiți în program. Șoferul confirmă ora prin telefon; orele de sosire le anunțăm pe canalul nostru de WhatsApp.",
  time_mid="De obicei la mijlocul zilei",
  where_meet="Unde ne întâlnim", where_meet_v="Parcarea Volkswagen, CO4 5XB", where_meet_s="Din Colchester nu colectăm de la adresă. Excepții doar după confirmare pe WhatsApp: adresă în orașul Colchester (+£10) sau volume mari (300–400 kg).",
  drv2="Șoferii din Londra", drv_w="Vest (Londra, Crawley, Guildford, Slough)", drv_e="Est (Ilford, Essex, Colchester, Harlow)",
  hol_lon="Nu colectăm pe 2–3 și 9–10 ianuarie. Reluăm pe 16–17 ianuarie.",
  lead_addr="Colectăm coletele de la adresa dumneavoastră din {prep} și le ducem în Moldova. Pe același traseu livrăm la adresă coletele sosite din Moldova.",
  lead_meet="În Colchester ne întâlnim în parcarea Volkswagen, CO4 5XB: predați coletele pentru Moldova și ridicați coletele sosite din Moldova.",
  lead_lon="Colectăm și livrăm colete la adresă în toată Londra, în interiorul M25, în fiecare săptămână.",
  from_meet="Coletele pentru Anglia le primim marți, între 10:00 și 18:00, la punctul nostru din Chișinău, str. Ismail 101, sau prin șoferii noștri din raioane. În Colchester destinatarul ridică coletul din parcarea Volkswagen, CO4 5XB (loc de întâlnire). Ora o anunțăm pe canalul nostru de WhatsApp.",
  from_lon="Coletele pentru Anglia le primim marți, între 10:00 și 18:00, la punctul nostru din Chișinău, str. Ismail 101, sau prin șoferii noștri din raioane. În Londra le livrăm la adresă sâmbăta, iar în unele zone duminica. Ora este orientativă și se confirmă prin telefon.",
  q2_meet="Nu pot veni sâmbătă. Ce fac?",
  title="Transport colete {name} – Moldova | ANGLIA.MD",
  desc_addr="Colete din {name} în Moldova și din Moldova în {name}. Colectăm de la adresă {every}. Colet până la 13 kg: £20. ANGLIA.MD, din 2014.",
  desc_meet="Colete din Colchester în Moldova și din Moldova în Colchester. Loc de întâlnire sâmbăta: parcarea Volkswagen, CO4 5XB. Colet până la 13 kg: £20. ANGLIA.MD, din 2014.",
  desc_lon="Colete din Londra în Moldova și din Moldova în Londra. Colectăm și livrăm la adresă în tot orașul, în fiecare săptămână. Colet până la 13 kg: £20. ANGLIA.MD, din 2014.",
  route_lon="Zone din Londra", others="Alte orașe", md="Moldova",
  pc="Coduri poștale", sat_l="Sâmbătă", sun_l="Duminică",
  chan="Deschide canalul ANGLIA.MD", rt="Traseu", zone_lon="Zona Londra", all_t="Toate orașele",
  rts=dict(a127="Londra → Basildon", a12="Londra → Chelmsford → Colchester", a120="Colchester → Braintree → Stansted", m11="Stansted → Harlow → Londra", a23="Londra → Crawley → Horsham", a3="Guildford, Slough, Windsor"),
  m1="Scrieți codul poștal", m1p="Site-ul vă arată locul de întâlnire din Colchester.",
  m2="Alegeți sâmbăta", m2p="Vă arătăm sâmbetele în care venim la Colchester.",
  m3="Trimiteți comanda", m3p="Numele și telefonul — și gata. Comanda ajunge la noi pe WhatsApp, scrisă deja.",
  m4="Veniți la parcarea Volkswagen, CO4 5XB", m4p="La ora anunțată pe canalul nostru de WhatsApp. Predați coletul șoferului.",
  hub_h="Orașe deservite în Anglia", hub_title="Orașe deservite în Anglia — colete Anglia ↔ Moldova | ANGLIA.MD",
  hub_desc="Lista orașelor din Anglia din care ANGLIA.MD colectează și în care livrează colete pentru Moldova: Londra, Essex, Surrey, Berkshire. Ziua și ora orientativă pentru fiecare oraș.",
  hub_lead="Alegeți orașul și vedeți ziua, ora orientativă și șoferul din zona dumneavoastră.",
  hub_e="Est și nord-est", hub_w="Sud și vest", hub_ask="Orașul dumneavoastră nu e în listă? Trimiteți-ne codul poștal pe WhatsApp și vă spunem dacă ajungem.", hub_ask_b="Întreabă pe WhatsApp",
  meet_l="loc de întâlnire", by_pc="după codul poștal", order_meet="Anunță predarea coletului",
  pill_sun="Din 2014 · În fiecare duminică", pill_ss="Din 2014 · În fiecare weekend",
  day_sun="Duminică, în fiecare săptămână", day_ss="Sâmbătă seara și duminică dimineața",
  hol_sun="Nu colectăm pe 3 și 10 ianuarie. Reluăm duminică, 17 ianuarie.",
  when=dict(sat="sâmbăta", sun="duminica", ss="sâmbăta seara sau duminica dimineața"),
  every=dict(sat="în fiecare sâmbătă", sun="în fiecare duminică", ss="în fiecare weekend"),
),
"ru": dict(
  lang="ru", home="Главная страница", kicker="Перевозка посылок", pill="С 2014 года · Каждую субботу",
  order="Заказать забор", wa="WhatsApp", call="Позвонить",
  facts="Коротко",
  f_day="День", f_day_v="Суббота, каждую неделю",
  f_time="Примерное время", f_time_s="Время примерное: водитель подтверждает его по телефону. Время приезда сообщаем в нашем WhatsApp-канале.",
  f_where="Откуда забираем", f_where_v="С вашего адреса", f_where_s="Забор с адреса входит в цену.",
  f_price="Цена", f_price_v="£20 до 13 кг", f_price_s="Свыше 13 кг — £1.50 за каждый килограмм. Например, 20 кг стоят £30.",
  f_drv="Водитель вашей зоны", f_drv_s="На связи с вечера пятницы и все выходные.",
  hol_t="Праздничная пауза", hol_p="2 и 9 января не забираем. Возобновляем в субботу, 16 января.",
  route="Населённые пункты на этом маршруте", route_s="Обслуживаем также сёла и небольшие населённые пункты на маршруте.",
  check="Проверить почтовый индекс",
  to_md="Из {gen} в Молдову",
  s1="Напишите адрес или почтовый индекс", s1p="Сразу видно, приезжаем ли мы в вашу зону.",
  s2="Выберите день", s2p="Покажем дни, когда мы приезжаем к вам.",
  s3="Отправьте заявку", s3p="Имя и телефон — и всё. Заявка приходит нам в WhatsApp уже написанной.",
  to_md_p="В Молдове посылки из Англии выдаём в среду, с 10:00 до 18:00, в нашем пункте в Кишинёве, ул. Измаил 101. В районы они едут с нашими региональными водителями. Доставка на адрес в Кишинёве: +£10 к тарифу.",
  from_md="Из Молдовы в {acc}",
  from_md_p="Посылки для Англии принимаем во вторник, с 10:00 до 18:00, в нашем пункте в Кишинёве, ул. Измаил 101, или через наших водителей в районах. В {prep} доставляем на адрес {when}, тем же маршрутом. Время примерное и подтверждается по телефону.",
  point="Пункт приёма и выдачи посылок", point_a="Кишинёв, ул. Измаил 101",
  faq="Частые вопросы",
  q1="Во сколько приедет водитель?", a1="На каждом маршруте работает один водитель, у него 50 остановок и больше. Поэтому время примерное и может сдвинуться на несколько часов. Если вы дома только в определённое время, скажите нам заранее.",
  q2="Меня не будет дома в день забора. Что делать?", a2="Сосед, родственник или тот, с кем вы живёте, может сдать или принять посылку вместо вас. Напишите нам, кто её сдаёт.",
  q3="Сколько стоят крупные вещи?", a3="На холодильники, стиральные машины, телевизоры, велосипеды, матрасы и мебель отдельные тарифы. Они есть в калькуляторе.", a3l="Открыть калькулятор",
  q4="Как упаковать посылку?", a4="За упаковку отвечает отправитель. У нас есть памятка с фотографиями.", a4l="Как упаковать",
  more="Ещё на сайте", l_prices="Цены", l_calc="Калькулятор", l_prog="График", l_zones="Зоны в Англии", l_pack="Упаковка", l_cont="Контакты",
  foot="ANGLIA.MD — перевозка посылок между Англией и Молдовой, с 2014 года.",
  wa_text="Здравствуйте! У меня посылка из {gen} в Молдову.",
  pill_week="С 2014 года · Каждую неделю",
  day_lon="Суббота; в некоторых районах — воскресенье", time_lon="Зависит от почтового индекса",
  time_lon_s="Примерный график есть в разделе «График». Водитель подтверждает время по телефону; время приезда сообщаем в нашем WhatsApp-канале.",
  time_mid="Обычно в середине дня",
  where_meet="Где встречаемся", where_meet_v="Парковка Volkswagen, CO4 5XB", where_meet_s="В Колчестере по адресу не забираем. Исключения только после подтверждения в WhatsApp: адрес в самом Колчестере (+£10) или большой объём (300–400 кг).",
  drv2="Водители в Лондоне", drv_w="Запад (Лондон, Crawley, Guildford, Slough)", drv_e="Восток (Ilford, Essex, Colchester, Harlow)",
  hol_lon="2–3 и 9–10 января не забираем. Возобновляем 16–17 января.",
  lead_addr="Забираем посылки с вашего адреса в {prep}{lat} и везём в Молдову. Тем же маршрутом доставляем на адрес посылки, пришедшие из Молдовы.",
  lead_meet="В Колчестере (Colchester) встречаемся на парковке Volkswagen, CO4 5XB: вы сдаёте посылки в Молдову и забираете посылки, пришедшие из Молдовы.",
  lead_lon="Забираем и доставляем посылки по адресу по всему Лондону (London), внутри M25, каждую неделю.",
  from_meet="Посылки для Англии принимаем во вторник, с 10:00 до 18:00, в нашем пункте в Кишинёве, ул. Измаил 101, или через наших водителей в районах. В Колчестере получатель забирает посылку на парковке Volkswagen, CO4 5XB (место встречи). Время сообщаем в нашем WhatsApp-канале.",
  from_lon="Посылки для Англии принимаем во вторник, с 10:00 до 18:00, в нашем пункте в Кишинёве, ул. Измаил 101, или через наших водителей в районах. В Лондоне доставляем на адрес в субботу, а в некоторых районах — в воскресенье. Время примерное и подтверждается по телефону.",
  q2_meet="Я не смогу приехать в субботу. Что делать?",
  title="Посылки {name}{lat} – Молдова | ANGLIA.MD",
  desc_addr="Посылки из {gen}{lat} в Молдову и из Молдовы в {acc}. Забираем с адреса {every}. Посылка до 13 кг: £20. ANGLIA.MD, с 2014 года.",
  desc_meet="Посылки из Колчестера (Colchester) в Молдову и из Молдовы в Колчестер. Место встречи по субботам: парковка Volkswagen, CO4 5XB. Посылка до 13 кг: £20. ANGLIA.MD, с 2014 года.",
  desc_lon="Посылки из Лондона (London) в Молдову и из Молдовы в Лондон. Забираем и доставляем по адресу по всему городу, каждую неделю. Посылка до 13 кг: £20. ANGLIA.MD, с 2014 года.",
  route_lon="Районы Лондона", others="Другие города", md="Молдова",
  pc="Почтовые индексы", sat_l="Суббота", sun_l="Воскресенье",
  chan="Открыть канал ANGLIA.MD", rt="Маршрут", zone_lon="Зона Лондона", all_t="Все города",
  rts=dict(a127="Лондон → Basildon", a12="Лондон → Chelmsford → Colchester", a120="Colchester → Braintree → Stansted", m11="Stansted → Harlow → Лондон", a23="Лондон → Crawley → Horsham", a3="Guildford, Slough, Windsor"),
  m1="Напишите почтовый индекс", m1p="Сайт покажет место встречи в Колчестере.",
  m2="Выберите субботу", m2p="Покажем субботы, когда мы приезжаем в Колчестер.",
  m3="Отправьте заявку", m3p="Имя и телефон — и всё. Заявка приходит нам в WhatsApp уже написанной.",
  m4="Приезжайте на парковку Volkswagen, CO4 5XB", m4p="Ко времени, которое мы сообщаем в нашем WhatsApp-канале. Посылку сдаёте водителю.",
  hub_h="Города в Англии, куда мы ездим", hub_title="Города в Англии — посылки Англия ↔ Молдова | ANGLIA.MD",
  hub_desc="Список городов Англии, где ANGLIA.MD забирает и куда доставляет посылки для Молдовы: Лондон, Essex, Surrey, Berkshire. День и примерное время для каждого города.",
  hub_lead="Выберите город и посмотрите день, примерное время и водителя вашей зоны.",
  hub_e="Восток и северо-восток", hub_w="Юг и запад", hub_ask="Вашего города нет в списке? Пришлите нам почтовый индекс в WhatsApp, и мы скажем, доезжаем ли.", hub_ask_b="Спросить в WhatsApp",
  meet_l="место встречи", by_pc="по почтовому индексу", order_meet="Записаться на сдачу посылки",
  pill_sun="С 2014 года · Каждое воскресенье", pill_ss="С 2014 года · Каждые выходные",
  day_sun="Воскресенье, каждую неделю", day_ss="Суббота вечером и воскресенье утром",
  hol_sun="3 и 10 января не забираем. Возобновляем в воскресенье, 17 января.",
  when=dict(sat="в субботу", sun="в воскресенье", ss="в субботу вечером или в воскресенье утром"),
  every=dict(sat="каждую субботу", sun="каждое воскресенье", ss="каждые выходные"),
),
"en": dict(
  lang="en", home="Home page", kicker="Parcel delivery", pill="Since 2014 · Every Saturday",
  order="Book a collection", wa="WhatsApp", call="Call",
  facts="At a glance",
  f_day="Day", f_day_v="Saturday, every week",
  f_time="Approximate time", f_time_s="The time is approximate: the driver confirms it by phone. We post arrival times on our WhatsApp channel.",
  f_where="Where we collect", f_where_v="From your address", f_where_s="Collection from your address is included in the price.",
  f_price="Price", f_price_v="£20 up to 13 kg", f_price_s="Over 13 kg — £1.50 for every kilogram. For example, 20 kg costs £30.",
  f_drv="The driver for your area", f_drv_s="Available from Friday evening and all weekend.",
  hol_t="Holiday break", hol_p="No collections on 2 and 9 January. We resume on Saturday, 16 January.",
  route="Towns on the same route", route_s="We also serve the villages and small places along the route.",
  check="Check your postcode",
  to_md="From {gen} to Moldova",
  s1="Type your address or postcode", s1p="You see straight away whether we come to your area.",
  s2="Choose the day", s2p="We show you the days we come to you.",
  s3="Send the booking", s3p="Your name and phone — that is all. The booking reaches us on WhatsApp, already written.",
  to_md_p="In Moldova, parcels from England are handed out on Wednesday, 10:00–18:00, at our point in Chișinău, 101 Ismail Street. In the districts they travel with our regional drivers. Delivery to an address in Chișinău: +£10 on top of the transport rate.",
  from_md="From Moldova to {acc}",
  from_md_p="Parcels for England are received on Tuesday, 10:00–18:00, at our point in Chișinău, 101 Ismail Street, or through our drivers in the districts. In {prep} we deliver them to the address {when}, on the same route. The time is approximate and is confirmed by phone.",
  point="Parcel drop-off and pick-up point", point_a="Chișinău, 101 Ismail Street",
  faq="Frequently asked questions",
  q1="What time does the driver arrive?", a1="Each route has one driver with 50 stops or more. That is why the time is approximate and can move by a few hours. If you are home only at a certain time, tell us in advance.",
  q2="I am not home on collection day. What can I do?", a2="A neighbour, a relative or someone you live with can hand over or receive the parcel for you. Just tell us who hands it over.",
  q3="How much do large items cost?", a3="Fridges, washing machines, TVs, bicycles, mattresses and furniture have separate rates. You will find them in the calculator.", a3l="Open the calculator",
  q4="How do I pack the parcel?", a4="Packing is the sender's responsibility. We have a guide with photos.", a4l="See how to pack",
  more="More on the site", l_prices="Prices", l_calc="Calculator", l_prog="Schedule", l_zones="Areas in England", l_pack="Packing", l_cont="Contacts",
  foot="ANGLIA.MD — parcel delivery between England and Moldova, since 2014.",
  wa_text="Hello! I have a parcel from {city} for Moldova.",
  pill_week="Since 2014 · Every week",
  day_lon="Saturday; Sunday in some areas", time_lon="Depends on your postcode",
  time_lon_s="You will find the approximate times in the schedule. The driver confirms the time by phone; we post arrival times on our WhatsApp channel.",
  time_mid="Usually around midday",
  where_meet="Where we meet", where_meet_v="Volkswagen car park, CO4 5XB", where_meet_s="We do not collect from addresses in Colchester. Exceptions only after confirmation on WhatsApp: an address in Colchester town (+£10) or large loads (300–400 kg).",
  drv2="The drivers in London", drv_w="West (London, Crawley, Guildford, Slough)", drv_e="East (Ilford, Essex, Colchester, Harlow)",
  hol_lon="No collections on 2–3 and 9–10 January. We resume on 16–17 January.",
  lead_addr="We collect parcels from your address in {prep} and take them to Moldova. On the same route we deliver parcels arriving from Moldova to the address.",
  lead_meet="In Colchester we meet at the Volkswagen car park, CO4 5XB: you hand over parcels for Moldova and pick up parcels that arrived from Moldova.",
  lead_lon="We collect and deliver parcels to the address all over London, inside the M25, every week.",
  from_meet="Parcels for England are received on Tuesday, 10:00–18:00, at our point in Chișinău, 101 Ismail Street, or through our drivers in the districts. In Colchester the recipient picks the parcel up at the Volkswagen car park, CO4 5XB (meeting point). We post the time on our WhatsApp channel.",
  from_lon="Parcels for England are received on Tuesday, 10:00–18:00, at our point in Chișinău, 101 Ismail Street, or through our drivers in the districts. In London we deliver them to the address on Saturday, and on Sunday in some areas. The time is approximate and is confirmed by phone.",
  q2_meet="I cannot come on Saturday. What can I do?",
  title="Parcels {name} – Moldova | ANGLIA.MD",
  desc_addr="Parcels from {name} to Moldova and from Moldova to {name}. Collected from your address {every}. Parcel up to 13 kg: £20. ANGLIA.MD, since 2014.",
  desc_meet="Parcels from Colchester to Moldova and from Moldova to Colchester. Saturday meeting point: Volkswagen car park, CO4 5XB. Parcel up to 13 kg: £20. ANGLIA.MD, since 2014.",
  desc_lon="Parcels from London to Moldova and from Moldova to London. Collected and delivered to the address all over the city, every week. Parcel up to 13 kg: £20. ANGLIA.MD, since 2014.",
  route_lon="London areas", others="Other towns", md="Moldova",
  pc="Postcodes", sat_l="Saturday", sun_l="Sunday",
  chan="Open the ANGLIA.MD channel", rt="Route", zone_lon="London area", all_t="All towns",
  rts=dict(a127="London → Basildon", a12="London → Chelmsford → Colchester", a120="Colchester → Braintree → Stansted", m11="Stansted → Harlow → London", a23="London → Crawley → Horsham", a3="Guildford, Slough, Windsor"),
  m1="Type your postcode", m1p="The site shows you the meeting point in Colchester.",
  m2="Choose the Saturday", m2p="We show you the Saturdays we come to Colchester.",
  m3="Send the booking", m3p="Your name and phone — that is all. The booking reaches us on WhatsApp, already written.",
  m4="Come to the Volkswagen car park, CO4 5XB", m4p="At the time we post on our WhatsApp channel. You hand the parcel to the driver.",
  hub_h="Towns we serve in England", hub_title="Towns we serve in England — parcels England ↔ Moldova | ANGLIA.MD",
  hub_desc="The towns in England where ANGLIA.MD collects and delivers parcels for Moldova: London, Essex, Surrey, Berkshire. Day and approximate time for each town.",
  hub_lead="Choose your town to see the day, the approximate time and the driver for your area.",
  hub_e="East and north-east", hub_w="South and west", hub_ask="Is your town not on the list? Send us your postcode on WhatsApp and we will tell you if we reach it.", hub_ask_b="Ask on WhatsApp",
  meet_l="meeting point", by_pc="by postcode", order_meet="Book a drop-off",
  pill_sun="Since 2014 · Every Sunday", pill_ss="Since 2014 · Every weekend",
  day_sun="Sunday, every week", day_ss="Saturday evening and Sunday morning",
  hol_sun="No collections on 3 and 10 January. We resume on Sunday, 17 January.",
  when=dict(sat="on Saturday", sun="on Sunday", ss="on Saturday evening or Sunday morning"),
  every=dict(sat="every Saturday", sun="every Sunday", ss="every weekend"),
),
}

# ---------- города ----------
# Только места, куда реально ездим. День, время и водитель — из главной страницы (таблицы Z, HRS, DRIVERS).
# kind: addr — забираем с адреса; meet — место встречи (Colchester); lon — весь Лондон.
# days: sat — суббота; sun — воскресенье; ss — суббота вечером и воскресенье утром.
E = "+447414758130"   # водитель «Восток»
W = "+447701338333"   # водитель «Запад»
R_A127 = ["Basildon", "Laindon", "Billericay", "Grays"]
R_A12 = ["Brentwood", "Shenfield", "Ingatestone", "Chelmsford", "Hatfield Peverel", "Witham", "Kelvedon", "Marks Tey", "Colchester"]
R_A120 = ["Coggeshall", "Braintree", "Great Dunmow", "Takeley", "Stansted"]
R_M11 = ["Bishop's Stortford", "Sawbridgeworth", "Harlow", "Epping", "Waltham Abbey", "Cheshunt", "Waltham Cross", "Enfield", "Potters Bar"]
R_A23 = ["Redhill", "Reigate", "Horley", "Gatwick", "Crawley", "Horsham"]
R_A3 = ["Guildford", "Woking", "Slough", "Windsor"]
R_EL = ["Ilford", "Barking", "Dagenham", "Romford", "Hornchurch"]
R_SL = ["Croydon", "Sutton", "Kingston", "Twickenham"]
R_NW = ["Ealing", "Uxbridge", "Harrow", "Wembley", "Watford"]
R_SE = ["Bromley", "Dartford"]
ROAD = {id(R_A127): ("A127", "a127"), id(R_A12): ("A12", "a12"), id(R_A120): ("A120", "a120"), id(R_M11): ("M11", "m11"), id(R_A23): ("A23", "a23"), id(R_A3): ("A3 · M4", "a3")}
def C(en, ru, gen, prep, pc, days, time, drv, towns, kind="addr", ro=None, grp="e"):
    slug = en.lower().replace("'", "").replace(" ", "-")
    ro = ro or en
    return dict(key=slug, kind=kind, days=days, grp=grp, pc=pc, time=time, driver=drv, road=ROAD.get(id(towns)),
                slug=dict(ro="colete-" + ro.lower().replace("'", "").replace(" ", "-"), ru="ru/posylki-" + slug, en="en/parcels-" + slug),
                name=dict(ro=ro, ru=ru, en=en), lat="" if ru == en else f" ({en})",
                gen=dict(ro=ro, ru=gen, en=en), acc=dict(ro=ro, ru=ru, en=en), prep=dict(ro=ro, ru=prep, en=en), towns=towns)
CITIES = [
 C("London", "Лондон", "Лондона", "Лондоне", "", "lon", "", W, R_EL + R_SL + R_NW + R_SE + ["Enfield"], kind="lon", ro="Londra", grp="all"),
 # Восток
 C("Ilford", "Илфорд", "Илфорда", "Илфорде", "IG1–IG6", "ss", "", E, R_EL),
 C("Romford", "Ромфорд", "Ромфорда", "Ромфорде", "RM1–RM7", "ss", "", E, R_EL),
 C("Barking", "Баркинг", "Баркинга", "Баркинге", "IG11", "ss", "", E, R_EL),
 C("Dagenham", "Дагенем", "Дагенема", "Дагенеме", "RM8–RM10", "ss", "", E, R_EL),
 C("Basildon", "Базилдон", "Базилдона", "Базилдоне", "SS13–SS16", "sat", "09:00–11:00", E, R_A127),
 C("Brentwood", "Брентвуд", "Брентвуда", "Брентвуде", "CM13–CM15", "sat", "10:00–12:00", E, R_A12),
 C("Chelmsford", "Челмсфорд", "Челмсфорда", "Челмсфорде", "CM1–CM3", "sat", "10:00–12:00", E, R_A12),
 C("Colchester", "Колчестер", "Колчестера", "Колчестере", "", "sat", "", E, R_A12, kind="meet"),
 C("Braintree", "Брейнтри", "Брейнтри", "Брейнтри", "CM7, CM77", "sat", "12:30–14:00", E, R_A120),
 C("Bishop's Stortford", "Бишопс-Стортфорд", "Бишопс-Стортфорда", "Бишопс-Стортфорде", "CM23", "sat", "13:00–15:00", E, R_M11),
 C("Harlow", "Харлоу", "Харлоу", "Харлоу", "CM17–CM20", "sat", "14:00–16:00", E, R_M11),
 C("Epping", "Эппинг", "Эппинга", "Эппинге", "CM16", "sat", "14:00–16:00", E, R_M11),
 C("Enfield", "Энфилд", "Энфилда", "Энфилде", "EN1–EN3", "sat", "16:00–19:00", E, R_M11),
 # Запад и юг
 C("Crawley", "Кроули", "Кроули", "Кроули", "RH10–RH11", "sat", "09:00–12:00", W, R_A23, grp="w"),
 C("Horley", "Хорли", "Хорли", "Хорли", "RH6", "sat", "09:00–12:00", W, R_A23, grp="w"),
 C("Redhill", "Редхилл", "Редхилла", "Редхилле", "RH1", "sat", "09:00–12:00", W, R_A23, grp="w"),
 C("Croydon", "Кройдон", "Кройдона", "Кройдоне", "CR0, CR2", "sat", "12:30–16:00", W, R_SL, grp="w"),
 C("Sutton", "Саттон", "Саттона", "Саттоне", "SM1–SM3", "sat", "12:30–16:00", W, R_SL, grp="w"),
 C("Kingston", "Кингстон", "Кингстона", "Кингстоне", "KT1–KT2", "sat", "15:00–17:00", W, R_SL, grp="w"),
 C("Twickenham", "Твикенем", "Твикенема", "Твикенеме", "TW1–TW2", "sat", "16:00–18:00", W, R_SL, grp="w"),
 C("Guildford", "Гилфорд", "Гилфорда", "Гилфорде", "GU1–GU5", "sat", "16:00–18:00", W, R_A3, grp="w"),
 C("Woking", "Уокинг", "Уокинга", "Уокинге", "GU21–GU22", "sat", "16:00–18:00", W, R_A3, grp="w"),
 C("Slough", "Слау", "Слау", "Слау", "SL1–SL3", "sat", "18:00–20:00", W, R_A3, grp="w"),
 C("Windsor", "Виндзор", "Виндзора", "Виндзоре", "SL4", "sat", "18:00–20:00", W, R_A3, grp="w"),
 C("Uxbridge", "Аксбридж", "Аксбриджа", "Аксбридже", "UB8, UB10", "sat", "18:00–20:00", W, R_NW, grp="w"),
 C("Harrow", "Харроу", "Харроу", "Харроу", "HA1–HA3", "sat", "20:00–22:00", W, R_NW, grp="w"),
 C("Wembley", "Уэмбли", "Уэмбли", "Уэмбли", "HA0, HA9", "sat", "20:00–22:00", W, R_NW, grp="w"),
 C("Watford", "Уотфорд", "Уотфорда", "Уотфорде", "WD17–WD19, WD24–WD25", "sat", "20:00–22:00", W, R_NW, grp="w"),
 C("Bromley", "Бромли", "Бромли", "Бромли", "BR1–BR2", "sun", "07:00–12:00", W, R_SE, grp="w"),
 C("Dartford", "Дартфорд", "Дартфорда", "Дартфорде", "DA1–DA2", "sun", "07:00–12:00", W, R_SE, grp="w"),
]
BY_EN = {c["name"]["en"]: c for c in CITIES}
def fmt_tel(t): return re.sub(r"^\+44(\d{4})(\d{3})(\d+)$", r"+44 \1 \2 \3", t)

CSS = """
*{box-sizing:border-box}html{-webkit-text-size-adjust:100%}
body{margin:0;background:#f4f6fb;color:#0b1f4d;font:400 16px/1.55 "Onest","Segoe UI",Roboto,"Helvetica Neue",Arial,sans-serif}
a{color:#1648c0}
svg{fill:none;stroke:currentColor;stroke-width:1.9;stroke-linecap:round;stroke-linejoin:round}
svg.fill{fill:currentColor;stroke:none}
.wrap{max-width:760px;margin:0 auto;padding:0 20px}
.top{background:#071a3a;color:#fff}
.top .wrap{display:flex;align-items:center;justify-content:space-between;min-height:60px}
.brand{display:flex;align-items:center;gap:10px;color:#fff;text-decoration:none;font-weight:700;font-size:1.12rem;letter-spacing:.01em}
.brand svg{width:34px;height:26px;stroke:none}.brand b{color:#ff4b52;font-weight:700}
.lang{display:flex;gap:4px}
.lang a{min-width:44px;min-height:38px;display:grid;place-items:center;border-radius:10px;color:#c9d6f2;text-decoration:none;font-weight:600;font-size:.9rem}
.lang a[aria-current]{background:#fff;color:#071a3a}
.hero{background:linear-gradient(180deg,#fff 0%,#eef2fa 100%);text-align:center;padding:26px 0 26px}
.kick{display:block;font-weight:700;font-size:.8rem;letter-spacing:.2em;text-transform:uppercase;color:#1648c0}
h1{margin:6px 0 0;font-weight:700;font-size:clamp(1.9rem,8.6vw,3rem);line-height:1.05;letter-spacing:-.03em;color:#0b1f4d}
h1 .ar{color:#1648c0;font-weight:400}h1 .nb{white-space:nowrap}
.pill{display:inline-flex;align-items:center;gap:8px;margin:12px 0 0;color:#51607c;font-weight:600;font-size:.93rem}
.pill svg{width:18px;height:18px}
.lead{margin:14px auto 0;max-width:560px;color:#33415f;font-size:1.02rem}
.cta{display:grid;grid-template-columns:1fr 1fr;gap:10px;margin:20px auto 0;max-width:520px}
.btn{display:flex;align-items:center;justify-content:center;gap:8px;min-height:54px;padding:0 14px;border-radius:14px;font-weight:700;font-size:1rem;text-decoration:none;border:1.5px solid #1648c0;background:#fff;color:#1648c0}
.btn svg{width:22px;height:22px;flex:none}
.btn{text-align:center;line-height:1.2}
@media (max-width:479px){.cta{grid-template-columns:1fr}}
.btn.pri{background:#1648c0;color:#fff;box-shadow:0 6px 16px rgba(22,72,192,.22)}
.btn.wa{border-color:#12a150;color:#0b7a3b}
main .wrap{padding-top:18px;padding-bottom:8px}
.card{background:#fff;border:1.5px solid #dfe5f0;border-radius:18px;padding:18px;margin:0 0 14px;box-shadow:0 1px 3px rgba(10,31,77,.05)}
h2{margin:0 0 12px;font-weight:700;font-size:1.22rem;line-height:1.2;letter-spacing:-.01em;color:#0b1f4d}
.row{display:flex;gap:14px;padding:13px 0;border-top:1px solid #e8ecf4}
.row:first-of-type{border-top:0;padding-top:2px}.row:last-child{padding-bottom:2px}
.ic{flex:none;width:40px;height:40px;border-radius:12px;background:#eef2fb;color:#1648c0;display:grid;place-items:center}
.ic svg{width:22px;height:22px}
.row small{display:block;color:#51607c;font-size:.84rem;font-weight:600}
.row strong{display:block;font-size:1.06rem;font-weight:700;line-height:1.3}
.row p{margin:3px 0 0;color:#51607c;font-size:.93rem;line-height:1.45}
.mini{display:flex;gap:8px;margin-top:10px}
.mini a{flex:1;display:flex;align-items:center;justify-content:center;gap:6px;min-height:44px;border-radius:12px;border:1.5px solid #c9d3e6;background:#fff;color:#0b1f4d;text-decoration:none;font-weight:700;font-size:.93rem}
.mini a svg{width:18px;height:18px}.mini a.w{border-color:#12a150;color:#0b7a3b}
.hol{display:flex;gap:12px;align-items:flex-start;background:#fff6f5;border:1.5px solid #f2c7c4;border-radius:16px;padding:14px 16px;margin:0 0 14px}
.hol svg{flex:none;width:24px;height:24px;color:#d92d20;margin-top:1px}
.hol[hidden]{display:none}
.hol b{display:block;font-size:1rem}.hol span{color:#33415f;font-size:.95rem}
.chips{list-style:none;margin:0;padding:0;display:flex;flex-wrap:wrap;gap:8px}
.chips li{padding:7px 12px;border-radius:999px;background:#eef2fb;border:1px solid #d7dff0;font-weight:600;font-size:.93rem}
.chips li a{color:#0b1f4d;text-decoration:none}
.chips li:has(a){background:#fff;border-color:#c9d3e6}
.rb{flex:1;min-width:0}.tel{color:inherit;text-decoration:none}
.chan{display:flex;align-items:center;justify-content:center;gap:8px;min-height:44px;margin-top:10px;padding:0 12px;border-radius:12px;border:1.5px solid #12a150;background:#fff;color:#0b7a3b;text-decoration:none;font-weight:700;font-size:.93rem}
.chan svg{width:18px;height:18px;flex:none}
.road{display:inline-block;margin-right:8px;padding:1px 8px;border-radius:6px;background:#0b1f4d;color:#fff;font-size:.8rem;font-weight:700;vertical-align:2px}
.hub a.hr{display:flex;align-items:center;gap:12px;padding:12px 0;border-top:1px solid #e8ecf4;color:#0b1f4d;text-decoration:none}
.hub a.hr:first-of-type{border-top:0}
.hub a.hr b{display:block;font-size:1.04rem}.hub a.hr small{display:block;color:#51607c;font-size:.88rem}
.hub a.hr>span{flex:1;min-width:0}.hub a.hr svg{flex:none;width:20px;height:20px;color:#7f8bab}
.chips li.me{background:#0b1f4d;border-color:#0b1f4d;color:#fff}
.note{margin:12px 0 0;color:#51607c;font-size:.93rem}
.lnk{display:inline-flex;align-items:center;gap:4px;margin-top:10px;font-weight:700;text-decoration:none}
.lnk svg{width:18px;height:18px}
ol.steps{list-style:none;margin:0 0 4px;padding:0;counter-reset:s}
ol.steps li{position:relative;padding:0 0 14px 46px;counter-increment:s}
ol.steps li::before{content:counter(s);position:absolute;left:0;top:0;width:32px;height:32px;border-radius:50%;background:#1648c0;color:#fff;font-weight:700;display:grid;place-items:center;font-size:.95rem}
ol.steps b{display:block;font-size:1.02rem}ol.steps span{color:#51607c;font-size:.93rem}
.txt{margin:0;color:#33415f;font-size:.98rem}
.pt{display:flex;gap:12px;align-items:center;margin-top:14px;padding:12px 14px;border-radius:14px;background:#f4f6fb;border:1px solid #e1e7f2}
.pt svg{flex:none;width:22px;height:22px;color:#1648c0}.pt small{display:block;color:#51607c;font-size:.82rem;font-weight:600}.pt b{font-size:.98rem}
details{border-top:1px solid #e8ecf4}details:first-of-type{border-top:0}
summary{list-style:none;cursor:pointer;display:flex;align-items:center;justify-content:space-between;gap:12px;min-height:52px;font-weight:700;font-size:1rem}
summary::-webkit-details-marker{display:none}
summary svg{flex:none;width:20px;height:20px;color:#7f8bab;transition:transform .2s}
details[open] summary svg{transform:rotate(90deg)}
details p{margin:0 0 14px;color:#33415f;font-size:.96rem}
.grid{display:grid;grid-template-columns:1fr 1fr;gap:8px}
.grid a{display:flex;align-items:center;justify-content:space-between;min-height:48px;padding:0 12px 0 14px;border-radius:12px;border:1.5px solid #dfe5f0;background:#fff;color:#0b1f4d;text-decoration:none;font-weight:600;font-size:.95rem}
.grid a svg{width:18px;height:18px;color:#7f8bab}
body{padding-bottom:calc(84px + env(safe-area-inset-bottom))}
.bar{position:fixed;left:0;right:0;bottom:0;z-index:50;background:#fff;border-top:1px solid #d5def0;box-shadow:0 -4px 16px rgba(10,31,77,.1);padding:10px 12px calc(10px + env(safe-area-inset-bottom))}
.bar div{display:grid;grid-template-columns:1fr 1.25fr;gap:9px;max-width:560px;margin:0 auto}
.bar a{display:flex;align-items:center;justify-content:center;gap:7px;text-align:center;min-height:54px;padding:6px 10px;border-radius:15px;font-weight:700;font-size:.97rem;line-height:1.2;text-decoration:none;border:1.5px solid #0b1f4d;color:#0b1f4d;background:#fff}
.bar a svg{flex:none;width:21px;height:21px}
.bar a+a{background:#0b1f4d;color:#fff}
.end{margin:6px 0 0}.end .cta{margin-top:0;max-width:none}
footer{padding:22px 0 34px;text-align:center;color:#51607c;font-size:.9rem}
footer a{font-weight:700;text-decoration:none}
@media (min-width:700px){.hero{padding:40px 0 36px}main .wrap{padding-top:26px}.card{padding:24px}.grid{grid-template-columns:repeat(3,1fr)}}
"""

def esc(s): return html.escape(s, quote=True)

def build(city, lang):
    t = T[lang]; slug = city["slug"][lang]; kind = city["kind"]; days = city["days"]
    up = "../" * (slug.count("/") + 1)
    name = city["name"][lang]
    url = lambda c, l: f'{SITE}/{c["slug"][l]}/'
    rel = lambda c, l: up + c["slug"][l] + "/"
    def f(x):
        x = x.replace("{gen}", city["gen"][lang]).replace("{acc}", city["acc"][lang]).replace("{prep}", city["prep"][lang])
        x = x.replace("{name}", name).replace("{lat}", city["lat"] if lang == "ru" else "")
        if days in t["when"]: x = x.replace("{when}", t["when"][days]).replace("{every}", t["every"][days])
        return x
    title = f(t["title"])
    desc = f(t["desc_" + kind])
    lead = f(t["lead_" + kind])
    pill = {"sat": t["pill"], "sun": t["pill_sun"], "ss": t["pill_ss"], "lon": t["pill_week"]}[days]
    day_v = {"sat": t["f_day_v"], "sun": t["day_sun"], "ss": t["day_ss"], "lon": t["day_lon"]}[days]
    hol = {"sat": t["hol_p"], "sun": t["hol_sun"], "ss": t["hol_lon"], "lon": t["hol_lon"]}[days]
    if kind == "lon": time_v, time_s = t["time_lon"], t["time_lon_s"]
    elif kind == "meet": time_v, time_s = t["time_mid"], t["f_time_s"]
    elif days == "ss": time_v, time_s = f'{t["sat_l"]} 18:00–24:00<br>{t["sun_l"]} 08:00–12:00', t["f_time_s"]
    else: time_v, time_s = city["time"], t["f_time_s"]
    from_p = f(t["from_meet"] if kind == "meet" else t["from_lon"] if kind == "lon" else t["from_md_p"])
    wa_main = f'https://api.whatsapp.com/send?phone={WA_MAIN}&text=' + esc(t["wa_text"].replace("{city}", name).replace("{gen}", city["gen"][lang])).replace(" ", "%20")
    langs = "".join(f'<a href="{rel(city, l)}" data-l="{l}" hreflang="{l}"{" aria-current=\"page\"" if l == lang else ""}>{l.upper()}</a>' for l in ("ro", "ru", "en"))
    alts = "".join(f'<link rel="alternate" hreflang="{l}" href="{url(city, l)}">\n' for l in ("ro", "ru", "en")) + f'<link rel="alternate" hreflang="x-default" href="{url(city, "ro")}">\n'
    def chip(x):
        c = BY_EN.get(x)
        if x == city["name"]["en"]: return f'<li class="me">{esc(c["name"][lang])}</li>'
        if c: return f'<li><a href="{rel(c, lang)}">{esc(c["name"][lang])}</a></li>'
        return f'<li>{esc(x)}</li>'
    chips = "".join(chip(x) for x in city["towns"])
    oth = [c for c in CITIES if c is not city and (kind == "lon" or c["kind"] == "lon" or c["grp"] == city["grp"]) and c["name"]["en"] not in city["towns"]]
    others = "".join(f'<li><a href="{rel(c, lang)}">{esc(c["name"][lang])}</a></li>' for c in oth)
    ld = {"@context": "https://schema.org", "@type": "Service", "serviceType": t["kicker"],
          "name": title.split(" | ")[0], "description": desc, "url": url(city, lang), "inLanguage": lang,
          "areaServed": [{"@type": "City", "name": city["name"]["en"], "containedInPlace": {"@type": "Country", "name": "United Kingdom"}}, {"@type": "Country", "name": "Moldova"}],
          "provider": {"@type": "MovingCompany", "name": "ANGLIA.MD", "url": SITE + "/", "telephone": "+37367370887", "foundingDate": "2014",
                       "address": {"@type": "PostalAddress", "streetAddress": "str. Ismail 101", "addressLocality": "Chișinău", "addressCountry": "MD"}},
          "offers": {"@type": "Offer", "price": "20", "priceCurrency": "GBP", "description": t["f_price_v"]}}
    bc = {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
          {"@type": "ListItem", "position": 1, "name": "ANGLIA.MD", "item": SITE + "/"},
          {"@type": "ListItem", "position": 2, "name": name, "item": url(city, lang)}]}
    def row(ic, small, strong, p="", extra=""):
        return f'<div class="row"><span class="ic">{ICON[ic]}</span><div class="rb"><small>{esc(small)}</small><strong>{strong}</strong>{f"<p>{esc(p)}</p>" if p else ""}{extra}</div></div>'
    def mini(tel):
        return f'<div class="mini"><a href="tel:{tel}">{ICON["phone"]}{esc(t["call"])}</a><a class="w" href="https://api.whatsapp.com/send?phone={tel.lstrip("+")}" rel="noopener">{ICON["wa"]}WhatsApp</a></div>'
    tel_a = lambda tel: f'<a class="tel" href="tel:{tel}">{fmt_tel(tel)}</a>'
    chan = f'<a class="chan" href="{CHANNEL}" rel="noopener">{ICON["wa"]}{esc(t["chan"])}</a>'
    rows = [row("cal", t["f_day"], esc(day_v)), row("clock", t["f_time"], time_v, time_s, chan)]
    if kind == "meet": rows.append(row("pin", t["where_meet"], esc(t["where_meet_v"]), t["where_meet_s"]))
    else: rows.append(row("home", t["f_where"], esc(t["f_where_v"]), t["f_where_s"]))
    if city["road"]: rows.append(row("pin", t["rt"], f'<span class="road">{city["road"][0]}</span>{esc(t["rts"][city["road"][1]])}'))
    elif kind == "addr": rows.append(row("pin", t["rt"], esc(t["zone_lon"])))
    if city["pc"]: rows.append(row("tag", t["pc"], esc(city["pc"])))
    rows.append(row("tag", t["f_price"], esc(t["f_price_v"]), t["f_price_s"]))
    if kind == "lon":
        rows.append(row("phone", t["drv2"], tel_a(W), t["drv_w"], mini(W)))
        rows.append(row("phone", t["drv2"], tel_a(E), t["drv_e"], mini(E)))
    else:
        rows.append(row("phone", t["f_drv"], tel_a(city["driver"]), t["f_drv_s"], mini(city["driver"])))
    q2 = t["q2_meet"] if kind == "meet" else t["q2"]
    st = [("m1", "m1p"), ("m2", "m2p"), ("m3", "m3p"), ("m4", "m4p")] if kind == "meet" else [("s1", "s1p"), ("s2", "s2p"), ("s3", "s3p")]
    steps = "".join(f'<li><b>{esc(t[a])}</b><span>{esc(t[b])}</span></li>' for a, b in st)
    hub_rel = up + HUB[lang] + "/"
    order = t["order_meet"] if kind == "meet" else t["order"]
    H = up
    page = f"""<!DOCTYPE html>
<html lang="{lang}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{esc(title)}</title>
<meta name="description" content="{esc(desc)}">
<!--ROBOTS-->
<link rel="canonical" href="{url(city, lang)}">
{alts}<meta name="theme-color" content="#071a3a">
<meta property="og:type" content="website">
<meta property="og:site_name" content="ANGLIA.MD">
<meta property="og:title" content="{esc(title)}">
<meta property="og:description" content="{esc(desc)}">
<meta property="og:url" content="{url(city, lang)}">
<meta property="og:image" content="{SITE}/img/og-image.jpg">
<link rel="icon" href="{up}favicon.ico" sizes="any">
<link rel="apple-touch-icon" href="{up}apple-touch-icon.png">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Onest:wght@400;500;600;700&display=swap" rel="stylesheet">
<style>{CSS}</style>
<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script>
<script type="application/ld+json">{json.dumps(bc, ensure_ascii=False)}</script>
</head>
<body>
<header class="top"><div class="wrap">
  <a class="brand" href="{H}" data-home aria-label="ANGLIA.MD — {esc(t["home"])}">{LOGO}<span>ANGLIA<b>.MD</b></span></a>
  <nav class="lang" aria-label="Limba / Язык / Language">{langs}</nav>
</div></header>

<div class="hero"><div class="wrap">
  <h1><span class="kick">{esc(t["kicker"])}</span> <span class="nb">{esc(name)}</span> <span class="ar" aria-hidden="true">↔</span> <span class="nb">{esc(t["md"])}</span></h1>
  <p class="pill">{ICON["cal"]}<span>{esc(pill)}</span></p>
  <p class="lead">{esc(lead)}</p>
  <div class="cta">
    <a class="btn pri" href="{H}#comanda" data-home>{esc(order)}</a>
    <a class="btn wa" href="{wa_main}" rel="noopener">{ICON["wa"]}{esc(t["wa"])}</a>
  </div>
</div></div>

<main><div class="wrap">
  <div class="hol" id="hol" role="note">{ICON["pause"]}<div><b>{esc(t["hol_t"])}</b><span>{esc(hol)}</span></div></div>

  <section class="card">
    <h2>{esc(t["facts"])}</h2>
    {"".join(rows)}
  </section>

  <section class="card">
    <h2>{esc(f(t["to_md"]))}</h2>
    <ol class="steps">{steps}</ol>
    <p class="txt">{esc(t["to_md_p"])}</p>
  </section>

  <section class="card">
    <h2>{esc(f(t["from_md"]))}</h2>
    <p class="txt">{esc(from_p)}</p>
    <div class="pt">{ICON["pin"]}<div><small>{esc(t["point"])}</small><b>{esc(t["point_a"])}</b></div></div>
  </section>

  <section class="card">
    <h2>{esc(t["route_lon"] if kind == "lon" else t["route"])}</h2>
    <ul class="chips">{chips}</ul>
    <p class="note">{esc(t["route_s"])}</p>
    <a class="lnk" href="{H}" data-home>{esc(t["check"])}{ICON["chev"]}</a>
  </section>

  <section class="card">
    <h2>{esc(t["faq"])}</h2>
    <details><summary>{esc(t["q1"])}{ICON["chev"]}</summary><p>{esc(t["a1"])}</p></details>
    <details><summary>{esc(q2)}{ICON["chev"]}</summary><p>{esc(t["a2"])}</p></details>
    <details><summary>{esc(t["q3"])}{ICON["chev"]}</summary><p>{esc(t["a3"])} <a href="{H}#calculator" data-home>{esc(t["a3l"])}</a></p></details>
    <details><summary>{esc(t["q4"])}{ICON["chev"]}</summary><p>{esc(t["a4"])} <a href="{H}#ambalare" data-home>{esc(t["a4l"])}</a></p></details>
  </section>

  <section class="card">
    <h2>{esc(t["others"])}</h2>
    <ul class="chips">{others}</ul>
    <a class="lnk" href="{hub_rel}">{esc(t["all_t"])}{ICON["chev"]}</a>
  </section>

  <section class="card">
    <h2>{esc(t["more"])}</h2>
    <div class="grid">
      <a href="{H}#preturi" data-home>{esc(t["l_prices"])}{ICON["chev"]}</a>
      <a href="{H}#calculator" data-home>{esc(t["l_calc"])}{ICON["chev"]}</a>
      <a href="{H}#program" data-home>{esc(t["l_prog"])}{ICON["chev"]}</a>
      <a href="{H}#orase" data-home>{esc(t["l_zones"])}{ICON["chev"]}</a>
      <a href="{H}#ambalare" data-home>{esc(t["l_pack"])}{ICON["chev"]}</a>
      <a href="{H}#contacte" data-home>{esc(t["l_cont"])}{ICON["chev"]}</a>
    </div>
  </section>

  <div class="end"><div class="cta">
    <a class="btn pri" href="{H}#comanda" data-home>{esc(order)}</a>
    <a class="btn wa" href="{wa_main}" rel="noopener">{ICON["wa"]}{esc(t["wa"])}</a>
  </div></div>
</div></main>

<footer><div class="wrap">{esc(t["foot"])}<br><a href="{H}" data-home>anglia.md</a></div></footer>
<nav class="bar"><div><a href="{H}" data-home>{ICON["home"]}{esc(t["home"])}</a><a href="{H}#comanda" data-home>{esc(t["order"])}</a></div></nav>
<script>
(function(){{
  var L="{lang}";
  function set(l){{try{{localStorage.setItem("anglia-lang",l);}}catch(e){{}}}}
  try{{if(!localStorage.getItem("anglia-lang"))set(L);}}catch(e){{}}
  [].forEach.call(document.querySelectorAll("[data-home]"),function(a){{a.addEventListener("click",function(){{set(L);}});}});
  /* пауза на праздники: с 16 января 2027 плашка сама исчезает */
  if(Date.now()>=Date.UTC(2027,0,16)){{var h=document.getElementById("hol");if(h)h.hidden=true;}}
}})();
</script>
</body>
</html>
"""
    return slug, page

def day_short(c, t):
    if c["kind"] == "lon": return t["day_lon"] + " · " + t["by_pc"]
    if c["kind"] == "meet": return t["sat_l"] + " · " + t["meet_l"] + " · CO4 5XB"
    if c["days"] == "ss": return t["day_ss"] + " · " + c["pc"]
    return (t["sat_l"] if c["days"] == "sat" else t["sun_l"]) + " · " + c["time"] + " · " + c["pc"]

def build_hub(lang):
    t = T[lang]; slug = HUB[lang]; up = "../" * (slug.count("/") + 1)
    url = lambda l: f"{SITE}/{HUB[l]}/"
    langs = "".join(f'<a href="{up}{HUB[l]}/" data-l="{l}" hreflang="{l}"{" aria-current=\"page\"" if l == lang else ""}>{l.upper()}</a>' for l in ("ro", "ru", "en"))
    alts = "".join(f'<link rel="alternate" hreflang="{l}" href="{url(l)}">\n' for l in ("ro", "ru", "en")) + f'<link rel="alternate" hreflang="x-default" href="{url("ro")}">\n'
    def rows(cs): return "".join(f'<a class="hr" href="{up}{c["slug"][lang]}/"><span><b>{esc(c["name"][lang])}</b><small>{esc(day_short(c, t))}</small></span>{ICON["chev"]}</a>' for c in cs)
    lon = [c for c in CITIES if c["kind"] == "lon"]; east = [c for c in CITIES if c["grp"] == "e"]; west = [c for c in CITIES if c["grp"] == "w"]
    wa = f"https://api.whatsapp.com/send?phone={WA_MAIN}"
    ld = {"@context": "https://schema.org", "@type": "ItemList", "name": t["hub_h"], "itemListElement": [
          {"@type": "ListItem", "position": i + 1, "name": c["name"][lang], "url": f'{SITE}/{c["slug"][lang]}/'} for i, c in enumerate(CITIES)]}
    page = f"""<!DOCTYPE html>
<html lang="{lang}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{esc(t["hub_title"])}</title>
<meta name="description" content="{esc(t["hub_desc"])}">
<!--ROBOTS-->
<link rel="canonical" href="{url(lang)}">
{alts}<meta name="theme-color" content="#071a3a">
<meta property="og:type" content="website">
<meta property="og:site_name" content="ANGLIA.MD">
<meta property="og:title" content="{esc(t["hub_title"])}">
<meta property="og:description" content="{esc(t["hub_desc"])}">
<meta property="og:url" content="{url(lang)}">
<meta property="og:image" content="{SITE}/img/og-image.jpg">
<link rel="icon" href="{up}favicon.ico" sizes="any">
<link rel="apple-touch-icon" href="{up}apple-touch-icon.png">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Onest:wght@400;500;600;700&display=swap" rel="stylesheet">
<style>{CSS}</style>
<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script>
</head>
<body>
<header class="top"><div class="wrap">
  <a class="brand" href="{up}" data-home aria-label="ANGLIA.MD — {esc(t["home"])}">{LOGO}<span>ANGLIA<b>.MD</b></span></a>
  <nav class="lang" aria-label="Limba / Язык / Language">{langs}</nav>
</div></header>
<div class="hero"><div class="wrap">
  <h1 style="font-size:clamp(1.6rem,7vw,2.6rem)"><span class="kick">{esc(t["kicker"])}</span> {esc(t["hub_h"])}</h1>
  <p class="lead">{esc(t["hub_lead"])}</p>
</div></div>
<main><div class="wrap">
  <section class="card hub">{rows(lon)}</section>
  <section class="card hub"><h2>{esc(t["hub_e"])}</h2>{rows(east)}</section>
  <section class="card hub"><h2>{esc(t["hub_w"])}</h2>{rows(west)}</section>
  <section class="card">
    <p class="txt">{esc(t["hub_ask"])}</p>
    <a class="chan" href="{wa}" rel="noopener">{ICON["wa"]}{esc(t["hub_ask_b"])}</a>
  </section>
  <div class="end"><div class="cta">
    <a class="btn pri" href="{up}#comanda" data-home>{esc(t["order"])}</a>
    <a class="btn wa" href="{CHANNEL}" rel="noopener">{ICON["wa"]}{esc(t["chan"])}</a>
  </div></div>
</div></main>
<footer><div class="wrap">{esc(t["foot"])}<br><a href="{up}" data-home>anglia.md</a></div></footer>
<nav class="bar"><div><a href="{up}" data-home>{ICON["home"]}{esc(t["home"])}</a><a href="{up}#comanda" data-home>{esc(t["order"])}</a></div></nav>
<script>
(function(){{var L="{lang}";function set(l){{try{{localStorage.setItem("anglia-lang",l);}}catch(e){{}}}}
try{{if(!localStorage.getItem("anglia-lang"))set(L);}}catch(e){{}}
[].forEach.call(document.querySelectorAll("[data-home]"),function(a){{a.addEventListener("click",function(){{set(L);}});}});}})();
</script>
</body>
</html>
"""
    return slug, page

def sitemap(today):
    def entry(loc, alts=None, pr="0.8"):
        x = f"  <url><loc>{loc}</loc>"
        for l, h in (alts or []): x += f'<xhtml:link rel="alternate" hreflang="{l}" href="{h}"/>'
        return x + f"<lastmod>{today}</lastmod><changefreq>weekly</changefreq><priority>{pr}</priority></url>\n"
    out = '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:xhtml="http://www.w3.org/1999/xhtml">\n'
    out += entry(SITE + "/", pr="1.0")
    hubs = [(l, f"{SITE}/{HUB[l]}/") for l in ("ro", "ru", "en")]
    for l, h in hubs: out += entry(h, hubs, "0.9")
    for c in CITIES:
        al = [(l, f'{SITE}/{c["slug"][l]}/') for l in ("ro", "ru", "en")]
        for l, h in al: out += entry(h, al)
    return out + "</urlset>\n"

def main():
    import shutil
    if os.path.isdir(OUT): shutil.rmtree(OUT)
    n = 0; urls = []
    for c in CITIES:
        for lang in ("ro", "ru", "en"):
            slug, page = build(c, lang)
            assert "{" not in re.sub(r"<(style|script)[\s\S]*?</\1>", "", page), slug
            d = os.path.join(OUT, slug); os.makedirs(d, exist_ok=True)
            open(os.path.join(d, "index.html"), "w", encoding="utf-8").write(page)
            urls.append(f"{SITE}/{slug}/"); n += 1
    for lang in ("ro", "ru", "en"):
        slug, page = build_hub(lang)
        d = os.path.join(OUT, slug); os.makedirs(d, exist_ok=True)
        open(os.path.join(d, "index.html"), "w", encoding="utf-8").write(page)
        urls.append(f"{SITE}/{slug}/")
    # Старые главные /ru/ и /en/: без своей страницы хостинг показал бы там список файлов. Ведём в каталог городов.
    for lang, title in (("ru", "Города, куда ездим"), ("en", "Towns we serve")):
        top, sub = HUB[lang].split("/")
        open(os.path.join(OUT, top, "index.html"), "w", encoding="utf-8").write(
            f'<!doctype html>\n<html lang="{lang}">\n<head>\n<meta charset="utf-8">\n<!--ROBOTS-->\n'
            f'<meta name="viewport" content="width=device-width, initial-scale=1">\n<title>{title} | ANGLIA.MD</title>\n'
            f'<link rel="canonical" href="{SITE}/{HUB[lang]}/">\n<meta http-equiv="refresh" content="0; url={sub}/">\n'
            f'</head>\n<body><p><a href="{sub}/">{title}</a></p></body>\n</html>\n')
    import datetime
    today = os.environ.get("BUILD_DATE") or datetime.date.today().isoformat()
    open(os.path.join(ROOT, "sitemap.xml"), "w", encoding="utf-8").write(sitemap(today))
    open(os.path.join(ROOT, "tools", "pages-list.txt"), "w", encoding="utf-8").write("\n".join(urls) + "\n")
    print(n, "pages for", len(CITIES), "towns")

if __name__ == "__main__":
    main()

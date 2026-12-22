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
  f_time="Ora orientativă", f_time_s="Ora exactă o anunțăm pe canalul nostru de WhatsApp și se confirmă prin telefon.",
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
  from_md_p="Coletele pentru Anglia le primim marți, între 10:00 și 18:00, la punctul nostru din Chișinău, str. Ismail 101, sau prin șoferii noștri din raioane. În {prep} le livrăm la adresă sâmbăta, pe același traseu. Ora este orientativă și se confirmă prin telefon.",
  point="Punct de primire și eliberare colete", point_a="Chișinău, str. Ismail 101",
  faq="Întrebări frecvente",
  q1="La ce oră ajunge șoferul?", a1="Pe fiecare traseu lucrează un singur șofer, cu 50 de opriri sau chiar mai multe. De aceea ora este orientativă și se poate decala cu câteva ore. Dacă sunteți acasă doar la o anumită oră, spuneți-ne din timp.",
  q2="Nu sunt acasă sâmbătă. Ce fac?", a2="Un vecin, o rudă sau cineva cu care locuiți poate preda ori primi coletul în locul dumneavoastră. Scrieți-ne cine îl predă.",
  q3="Cât costă obiectele mari?", a3="Frigiderele, mașinile de spălat, televizoarele, bicicletele, saltelele și mobila au tarife separate. Le găsiți în calculator.", a3l="Deschide calculatorul",
  q4="Cum ambalez coletul?", a4="Ambalajul este responsabilitatea expeditorului. Avem un ghid cu fotografii.", a4l="Vezi cum se ambalează",
  more="Mai multe pe site", l_prices="Prețuri", l_calc="Calculator", l_prog="Program", l_zones="Zone în Anglia", l_pack="Ambalare", l_cont="Contacte",
  foot="ANGLIA.MD — transport de colete între Anglia și Moldova, din 2014.",
  wa_text="Bună ziua! Am un colet din {city} pentru Moldova.",
),
"ru": dict(
  lang="ru", home="Главная страница", kicker="Перевозка посылок", pill="С 2014 года · Каждую субботу",
  order="Заказать забор", wa="WhatsApp", call="Позвонить",
  facts="Коротко",
  f_day="День", f_day_v="Суббота, каждую неделю",
  f_time="Примерное время", f_time_s="Точное время сообщаем в нашем WhatsApp-канале и подтверждаем по телефону.",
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
  from_md_p="Посылки для Англии принимаем во вторник, с 10:00 до 18:00, в нашем пункте в Кишинёве, ул. Измаил 101, или через наших водителей в районах. В {prep} доставляем на адрес в субботу, тем же маршрутом. Время примерное и подтверждается по телефону.",
  point="Пункт приёма и выдачи посылок", point_a="Кишинёв, ул. Измаил 101",
  faq="Частые вопросы",
  q1="Во сколько приедет водитель?", a1="На каждом маршруте работает один водитель, у него 50 остановок и больше. Поэтому время примерное и может сдвинуться на несколько часов. Если вы дома только в определённое время, скажите нам заранее.",
  q2="Меня не будет дома в субботу. Что делать?", a2="Сосед, родственник или тот, с кем вы живёте, может сдать или принять посылку вместо вас. Напишите нам, кто её сдаёт.",
  q3="Сколько стоят крупные вещи?", a3="На холодильники, стиральные машины, телевизоры, велосипеды, матрасы и мебель отдельные тарифы. Они есть в калькуляторе.", a3l="Открыть калькулятор",
  q4="Как упаковать посылку?", a4="За упаковку отвечает отправитель. У нас есть памятка с фотографиями.", a4l="Как упаковать",
  more="Ещё на сайте", l_prices="Цены", l_calc="Калькулятор", l_prog="График", l_zones="Зоны в Англии", l_pack="Упаковка", l_cont="Контакты",
  foot="ANGLIA.MD — перевозка посылок между Англией и Молдовой, с 2014 года.",
  wa_text="Здравствуйте! У меня посылка из {city} в Молдову.",
),
"en": dict(
  lang="en", home="Home page", kicker="Parcel delivery", pill="Since 2014 · Every Saturday",
  order="Book a collection", wa="WhatsApp", call="Call",
  facts="At a glance",
  f_day="Day", f_day_v="Saturday, every week",
  f_time="Approximate time", f_time_s="We post the exact time on our WhatsApp channel and confirm it by phone.",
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
  from_md_p="Parcels for England are received on Tuesday, 10:00–18:00, at our point in Chișinău, 101 Ismail Street, or through our drivers in the districts. In {prep} we deliver them to the address on Saturday, on the same route. The time is approximate and is confirmed by phone.",
  point="Parcel drop-off and pick-up point", point_a="Chișinău, 101 Ismail Street",
  faq="Frequently asked questions",
  q1="What time does the driver arrive?", a1="Each route has one driver with 50 stops or more. That is why the time is approximate and can move by a few hours. If you are home only at a certain time, tell us in advance.",
  q2="I am not home on Saturday. What can I do?", a2="A neighbour, a relative or someone you live with can hand over or receive the parcel for you. Just tell us who hands it over.",
  q3="How much do large items cost?", a3="Fridges, washing machines, TVs, bicycles, mattresses and furniture have separate rates. You will find them in the calculator.", a3l="Open the calculator",
  q4="How do I pack the parcel?", a4="Packing is the sender's responsibility. We have a guide with photos.", a4l="See how to pack",
  more="More on the site", l_prices="Prices", l_calc="Calculator", l_prog="Schedule", l_zones="Areas in England", l_pack="Packing", l_cont="Contacts",
  foot="ANGLIA.MD — parcel delivery between England and Moldova, since 2014.",
  wa_text="Hello! I have a parcel from {city} for Moldova.",
),
}

# ---------- города ----------
# time и driver — из главной страницы (таблица часов и DRIVERS). Только зоны, куда реально ездим.
CITIES = [
 dict(key="chelmsford",
      slug=dict(ro="colete-chelmsford", ru="ru/posylki-chelmsford", en="en/parcels-chelmsford"),
      name=dict(ro="Chelmsford", ru="Челмсфорд", en="Chelmsford"),
      # падежи для русского: из Челмсфорда / в Челмсфорд / в Челмсфорде
      gen=dict(ro="Chelmsford", ru="Челмсфорда", en="Chelmsford"),
      acc=dict(ro="Chelmsford", ru="Челмсфорд", en="Chelmsford"),
      prep=dict(ro="Chelmsford", ru="Челмсфорде", en="Chelmsford"),
      time="10:00–12:00", driver="+447414758130", driver_fmt="+44 7414 758 130",
      towns=["Brentwood", "Shenfield", "Ingatestone", "Chelmsford", "Hatfield Peverel", "Witham"],
      title=dict(ro="Transport colete Chelmsford – Moldova | ANGLIA.MD",
                 ru="Посылки Челмсфорд (Chelmsford) – Молдова | ANGLIA.MD",
                 en="Parcels Chelmsford – Moldova | ANGLIA.MD"),
      desc=dict(ro="Colete din Chelmsford în Moldova și din Moldova în Chelmsford. Colectăm de la adresă în fiecare sâmbătă. Colet până la 13 kg: £20. ANGLIA.MD, din 2014.",
                ru="Посылки из Челмсфорда (Chelmsford) в Молдову и из Молдовы в Челмсфорд. Забираем с адреса каждую субботу. Посылка до 13 кг: £20. ANGLIA.MD, с 2014 года.",
                en="Parcels from Chelmsford to Moldova and from Moldova to Chelmsford. Collected from your address every Saturday. Parcel up to 13 kg: £20. ANGLIA.MD, since 2014."),
      lead=dict(ro="Colectăm coletele de la adresa dumneavoastră din Chelmsford și le ducem în Moldova. Pe același traseu livrăm la adresă coletele sosite din Moldova.",
                ru="Забираем посылки с вашего адреса в Челмсфорде (Chelmsford) и везём в Молдову. Тем же маршрутом доставляем на адрес посылки, пришедшие из Молдовы.",
                en="We collect parcels from your address in Chelmsford and take them to Moldova. On the same route we deliver parcels arriving from Moldova to the address."),
 ),
]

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
.end{margin:6px 0 0}.end .cta{margin-top:0;max-width:none}
footer{padding:22px 0 34px;text-align:center;color:#51607c;font-size:.9rem}
footer a{font-weight:700;text-decoration:none}
@media (min-width:700px){.hero{padding:40px 0 36px}main .wrap{padding-top:26px}.card{padding:24px}.grid{grid-template-columns:repeat(3,1fr)}}
"""

def esc(s): return html.escape(s, quote=True)

def build(city, lang):
    t = T[lang]; slug = city["slug"][lang]
    depth = slug.count("/") + 1
    up = "../" * depth
    name = city["name"][lang]
    url = lambda l: f'{SITE}/{city["slug"][l]}/'
    rel = lambda l: up + city["slug"][l] + "/"
    f = lambda k: t[k].replace("{gen}", city["gen"][lang]).replace("{acc}", city["acc"][lang]).replace("{prep}", city["prep"][lang])
    wa_main = f'https://api.whatsapp.com/send?phone={WA_MAIN}&text=' + esc(t["wa_text"].replace("{city}", city["name"]["en"] if lang == "en" else name)).replace(" ", "%20")
    wa_drv = "https://api.whatsapp.com/send?phone=" + city["driver"].lstrip("+")
    langs = "".join(f'<a href="{rel(l)}" data-l="{l}" hreflang="{l}"{" aria-current=\"page\"" if l == lang else ""}>{l.upper()}</a>' for l in ("ro", "ru", "en"))
    alts = "".join(f'<link rel="alternate" hreflang="{l}" href="{url(l)}">\n' for l in ("ro", "ru", "en")) + f'<link rel="alternate" hreflang="x-default" href="{url("ro")}">\n'
    chips = "".join(f'<li{" class=\"me\"" if x == city["name"]["en"] else ""}>{esc(x)}</li>' for x in city["towns"])
    ld = {"@context": "https://schema.org", "@type": "Service", "serviceType": T[lang]["kicker"],
          "name": city["title"][lang].split(" | ")[0], "description": city["desc"][lang], "url": url(lang), "inLanguage": lang,
          "areaServed": [{"@type": "City", "name": city["name"]["en"], "containedInPlace": {"@type": "Country", "name": "United Kingdom"}}, {"@type": "Country", "name": "Moldova"}],
          "provider": {"@type": "MovingCompany", "name": "ANGLIA.MD", "url": SITE + "/", "telephone": "+37367370887", "foundingDate": "2014",
                       "address": {"@type": "PostalAddress", "streetAddress": "str. Ismail 101", "addressLocality": "Chișinău", "addressCountry": "MD"}},
          "offers": {"@type": "Offer", "price": "20", "priceCurrency": "GBP", "description": t["f_price_v"]}}
    bc = {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
          {"@type": "ListItem", "position": 1, "name": "ANGLIA.MD", "item": SITE + "/"},
          {"@type": "ListItem", "position": 2, "name": name, "item": url(lang)}]}
    def row(ic, small, strong, p="", extra=""):
        return f'<div class="row"><span class="ic">{ICON[ic]}</span><div style="flex:1;min-width:0"><small>{esc(small)}</small><strong>{strong}</strong>{f"<p>{esc(p)}</p>" if p else ""}{extra}</div></div>'
    drv_extra = f'<div class="mini"><a href="tel:{city["driver"]}">{ICON["phone"]}{esc(t["call"])}</a><a class="w" href="{wa_drv}" rel="noopener">{ICON["wa"]}WhatsApp</a></div>'
    H = up  # главная
    page = f"""<!DOCTYPE html>
<html lang="{lang}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{esc(city["title"][lang])}</title>
<meta name="description" content="{esc(city["desc"][lang])}">
<link rel="canonical" href="{url(lang)}">
{alts}<meta name="theme-color" content="#071a3a">
<meta property="og:type" content="website">
<meta property="og:site_name" content="ANGLIA.MD">
<meta property="og:title" content="{esc(city["title"][lang])}">
<meta property="og:description" content="{esc(city["desc"][lang])}">
<meta property="og:url" content="{url(lang)}">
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
  <h1><span class="kick">{esc(t["kicker"])}</span> <span class="nb">{esc(name)}</span> <span class="ar" aria-hidden="true">↔</span> <span class="nb">{esc({"ro":"Moldova","ru":"Молдова","en":"Moldova"}[lang])}</span></h1>
  <p class="pill">{ICON["cal"]}<span>{esc(t["pill"])}</span></p>
  <p class="lead">{esc(city["lead"][lang])}</p>
  <div class="cta">
    <a class="btn pri" href="{H}#cerere" data-home>{esc(t["order"])}</a>
    <a class="btn wa" href="{wa_main}" rel="noopener">{ICON["wa"]}{esc(t["wa"])}</a>
  </div>
</div></div>

<main><div class="wrap">
  <div class="hol" id="hol" role="note">{ICON["pause"]}<div><b>{esc(t["hol_t"])}</b><span>{esc(t["hol_p"])}</span></div></div>

  <section class="card">
    <h2>{esc(t["facts"])}</h2>
    {row("cal", t["f_day"], esc(t["f_day_v"]))}
    {row("clock", t["f_time"], esc(city["time"]), t["f_time_s"])}
    {row("home", t["f_where"], esc(t["f_where_v"]), t["f_where_s"])}
    {row("tag", t["f_price"], esc(t["f_price_v"]), t["f_price_s"])}
    {row("phone", t["f_drv"], f'<a href="tel:{city["driver"]}" style="color:inherit;text-decoration:none">{city["driver_fmt"]}</a>', t["f_drv_s"], drv_extra)}
  </section>

  <section class="card">
    <h2>{esc(f("to_md"))}</h2>
    <ol class="steps">
      <li><b>{esc(t["s1"])}</b><span>{esc(t["s1p"])}</span></li>
      <li><b>{esc(t["s2"])}</b><span>{esc(t["s2p"])}</span></li>
      <li><b>{esc(t["s3"])}</b><span>{esc(t["s3p"])}</span></li>
    </ol>
    <p class="txt">{esc(t["to_md_p"])}</p>
  </section>

  <section class="card">
    <h2>{esc(f("from_md"))}</h2>
    <p class="txt">{esc(f("from_md_p"))}</p>
    <div class="pt">{ICON["pin"]}<div><small>{esc(t["point"])}</small><b>{esc(t["point_a"])}</b></div></div>
  </section>

  <section class="card">
    <h2>{esc(t["route"])}</h2>
    <ul class="chips">{chips}</ul>
    <p class="note">{esc(t["route_s"])}</p>
    <a class="lnk" href="{H}" data-home>{esc(t["check"])}{ICON["chev"]}</a>
  </section>

  <section class="card">
    <h2>{esc(t["faq"])}</h2>
    <details><summary>{esc(t["q1"])}{ICON["chev"]}</summary><p>{esc(t["a1"])}</p></details>
    <details><summary>{esc(t["q2"])}{ICON["chev"]}</summary><p>{esc(t["a2"])}</p></details>
    <details><summary>{esc(t["q3"])}{ICON["chev"]}</summary><p>{esc(t["a3"])} <a href="{H}#calculator" data-home>{esc(t["a3l"])}</a></p></details>
    <details><summary>{esc(t["q4"])}{ICON["chev"]}</summary><p>{esc(t["a4"])} <a href="{H}#ambalare" data-home>{esc(t["a4l"])}</a></p></details>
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
    <a class="btn pri" href="{H}#cerere" data-home>{esc(t["order"])}</a>
    <a class="btn wa" href="{wa_main}" rel="noopener">{ICON["wa"]}{esc(t["wa"])}</a>
  </div></div>
</div></main>

<footer><div class="wrap">{esc(t["foot"])}<br><a href="{H}" data-home>anglia.md</a></div></footer>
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

def main():
    n = 0
    for c in CITIES:
        for lang in ("ro", "ru", "en"):
            slug, page = build(c, lang)
            d = os.path.join(OUT, slug); os.makedirs(d, exist_ok=True)
            open(os.path.join(d, "index.html"), "w", encoding="utf-8").write(page)
            n += 1; print("ok", slug, len(page))
    print(n, "pages")

if __name__ == "__main__":
    main()

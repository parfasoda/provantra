# -*- coding: utf-8 -*-
"""Генератор статического сайта PROVANTRA (RU / KK / EN).
Запуск: python3 build.py  → папка site/ готова к заливке на GitHub Pages.
"""
import json, os, shutil, html as _html
from content import *
from pages import PAGES, HOME_SERVICES
from services import FEATURE, NEW_T, EAEU_SERVICE, ORDER as SVC_ORDER
from icons import sprite, icon

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'site')
ASSETS = '/assets/v2'
VER = '20261207'
# фавиконки из корня сайта (как вы подключили их на главной) — теперь на всех страницах
FAVICONS = '''<link rel="icon" href="/favicon.ico?v=3" sizes="any">
<link rel="icon" type="image/png" sizes="48x48" href="/favicon-48x48.png?v=3">
<link rel="icon" type="image/png" sizes="32x32" href="/favicon-32x32.png?v=3">
<link rel="icon" type="image/png" sizes="16x16" href="/favicon-16x16.png?v=3">
<link rel="icon" type="image/png" sizes="192x192" href="/favicon-192x192.png?v=3">
<link rel="apple-touch-icon" sizes="180x180" href="/apple-touch-icon.png?v=3">
<link rel="manifest" href="/site.webmanifest?v=3">'''
EAEU_PATH = 'services/eaeu-certification/'
EAEU_MENU_SUB = T('Подбор техрегламента, испытания, запись в реестре', 'Регламентті анықтау, сынақтар, тізілімге енгізу', 'Regulation check, testing, register entry')
SVC_DESC = T('От поиска производителя до сертификатов ЕАЭС и доставки готовой партии.',
             'Өндірушіні іздеуден ЕАЭО сертификаттары мен дайын партияны жеткізуге дейін.',
             'From finding a manufacturer to EAEU certificates and delivery of the finished batch.')


def art_svg(t, uid='a'):
    """Иллюстрация «сертификат + декларация» для новой услуги (без реальных номеров и гербов)."""
    f = 'font-family="Montserrat,Arial,sans-serif"'
    return f'''<svg viewBox="0 0 360 300" role="img" aria-label="{e(t(FEATURE["title"]))}">
<defs><linearGradient id="ab-{uid}" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#2563eb"/><stop offset="1" stop-color="#1e3a8a"/></linearGradient>
<filter id="as-{uid}" x="-20%" y="-20%" width="140%" height="140%"><feDropShadow dx="0" dy="14" stdDeviation="14" flood-color="#0d1b33" flood-opacity=".16"/></filter></defs>
<g transform="rotate(6 232 128)"><rect x="128" y="10" width="208" height="236" rx="18" fill="#eef3fe" stroke="#c9d7f8"/>
<text x="150" y="40" {f} font-size="14" font-weight="800" fill="#1e40af">{e(t(FEATURE["art_decl"]))}</text>
<rect x="252" y="62" width="64" height="8" rx="4" fill="#d5e0fb"/><rect x="252" y="80" width="48" height="8" rx="4" fill="#d5e0fb"/><rect x="252" y="98" width="62" height="8" rx="4" fill="#d5e0fb"/><rect x="252" y="116" width="40" height="8" rx="4" fill="#d5e0fb"/><rect x="252" y="134" width="56" height="8" rx="4" fill="#d5e0fb"/></g>
<g filter="url(#as-{uid})"><rect x="30" y="54" width="210" height="232" rx="18" fill="#fff" stroke="#dbe3f0"/>
<path d="M48 54h174a18 18 0 0 1 18 18v40H30V72a18 18 0 0 1 18-18z" fill="url(#ab-{uid})"/>
<text x="50" y="80" {f} font-size="10" font-weight="700" letter-spacing="1.6" fill="#fff" fill-opacity=".78">{e(t(FEATURE["art_head"]))}</text>
<text x="50" y="101" {f} font-size="17" font-weight="800" fill="#fff">{e(t(FEATURE["art_cert"]))}</text>
<rect x="50" y="132" width="150" height="8" rx="4" fill="#e6ebf3"/><rect x="50" y="150" width="118" height="8" rx="4" fill="#e6ebf3"/><rect x="50" y="168" width="166" height="8" rx="4" fill="#e6ebf3"/><rect x="50" y="186" width="96" height="8" rx="4" fill="#e6ebf3"/>
<circle cx="196" cy="240" r="27" fill="#eef3fe" stroke="#1d4ed8" stroke-width="2" stroke-dasharray="3 4"/><circle cx="196" cy="240" r="18" fill="#1d4ed8"/><path d="m188 240 6 6 10-11" fill="none" stroke="#fff" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"/></g>
<g><rect x="12" y="232" width="78" height="46" rx="13" fill="#0d1b33"/><text x="51" y="262" text-anchor="middle" {f} font-size="20" font-weight="800" letter-spacing="1" fill="#fff">EAC</text></g>
<g><rect x="230" y="190" width="122" height="34" rx="17" fill="#fff" stroke="#bbf7d0"/><circle cx="249" cy="207" r="9" fill="#dcfce7"/><path d="m245 207 3 3 5-6" fill="none" stroke="#15803d" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"/>
<text x="264" y="211.5" {f} font-size="12" font-weight="700" fill="#15803d">{e(t(FEATURE["art_reg"]))}</text></g>
</svg>'''


def e(s):
    return _html.escape(str(s), quote=True)


def R(obj, lang):
    """Выбрать язык во вложенной структуре T(...)."""
    if isinstance(obj, dict):
        if set(obj.keys()) == {'ru', 'kk', 'en'}:
            return obj[lang]
        return {k: R(v, lang) for k, v in obj.items()}
    if isinstance(obj, (list, tuple)):
        return type(obj)(R(x, lang) for x in obj)
    return obj


def url(lang, path):
    if path.startswith('#'):
        return PREFIX[lang] + '/' + path
    if path.startswith('http'):
        return path
    return PREFIX[lang] + '/' + path


# дополнительные тексты главной
HOME = {
    'trust': T(['Образцы до основной партии', 'Проверка качества в Китае', 'Доставка по всему Казахстану'],
               ['Негізгі партияға дейін үлгілер', 'Қытайда сапаны тексеру', 'Бүкіл Қазақстан бойынша жеткізу'],
               ['Samples before the main batch', 'Quality checks in China', 'Delivery across Kazakhstan']),
    'facts': [
        (T('6', '6', '6'), H('stat_1'), False),  # 5 направлений + сертификация ЕАЭС
        (T('6', '6', '6'), T('этапов от заявки до доставки', 'өтінімнен жеткізуге дейінгі кезең', 'stages from request to delivery'), True),
        (H('stat_3_v'), H('stat_3'), False),
        (H('stat_4_v'), H('stat_4'), True),
    ],
    'aud_title': T('Для кого мы работаем', 'Кімдермен жұмыс істейміз', 'Who we work with'),
    'svc_cta_t': T('Не нашли свою задачу?', 'Өз тапсырмаңызды таппадыңыз ба?', "Didn't find your task?"),
    'svc_cta_p': T('Опишите, что нужно поставить, — подберём решение под ваш запрос.',
                   'Не жеткізу керек екенін сипаттаңыз — сұранысыңызға сай шешім іріктейміз.',
                   'Describe what you need to supply — we will find a solution for your request.'),
    'faq_aside': T('Не нашли ответ? Напишите нам — ответим на вопросы по вашей задаче.',
                   'Жауап таппадыңыз ба? Бізге жазыңыз — тапсырмаңыз бойынша сұрақтарға жауап береміз.',
                   "Didn't find the answer? Message us — we'll answer questions about your task."),
    'form_title': T('Оставить заявку', 'Өтінім қалдыру', 'Send a request'),
}
NAV_SHORT = {  # короткие подписи для шапки на компьютере
    'services/oem-private-label/': T('OEM / СТМ', 'OEM', 'OEM'),
    'how-it-works/': T('Как работаем', 'Жұмыс тәртібі', 'How it works'),
    'about/': T('О нас', 'Біз туралы', 'About'),
}
MAP = {
    'title': T('Маршрут доставки: Китай → КПП Хоргос → Казахстан', 'Жеткізу бағыты: Қытай → Қорғас өткізу пункті → Қазақстан', 'Delivery route: China → Khorgos checkpoint → Kazakhstan'),
    'cn': T('КИТАЙ', 'ҚЫТАЙ', 'CHINA'), 'kz': T('КАЗАХСТАН', 'ҚАЗАҚСТАН', 'KAZAKHSTAN'),
    'p1a': T('Отправка · Китай', 'Жөнелту · Қытай', 'Dispatch · China'), 'p1b': H('map_p1_b'), 'p1c': H('map_p1_c'),
    'p2a': H('map_p2_a'), 'p2b': H('map_p2_b'), 'p2c': H('map_p2_c'),
    'p3a': T('Назначение · РК', 'Межелі жер · ҚР', 'Destination · Kazakhstan'),
    'p3b': T('Алматы и регионы', 'Алматы және өңірлер', 'Almaty and regions'),
    'p3c': T('Доставка по Казахстану', 'Қазақстан бойынша жеткізу', 'Delivery across Kazakhstan'),
    'm1b': T('Китай', 'Қытай', 'China'), 'm1s': T('производители', 'өндірушілер', 'manufacturers'),
    'm2b': T('КПП Хоргос', 'Қорғас', 'Khorgos'), 'm2s': T('таможня РК', 'өткізу пункті', 'border checkpoint'),
    'm3b': T('Алматы', 'Алматы', 'Almaty'), 'm3s': T('и регионы РК', 'және ҚР өңірлері', 'and regions of KZ'),
}
ADV_ICONS = ['layers', 'target', 'route', 'badge', 'briefcase', 'pin']
NOTE_ICONS = ['handshake', 'file', 'pin', 'calculator']
MERCH_ICONS = ['backpack', 'speaker', 'gift', 'megaphone', 'tag']


class Page:
    def __init__(self, p, lang):
        self.p, self.lang = p, lang
        self.faq = []

    def t(self, obj):
        return R(obj, self.lang)

    def u(self, path):
        return url(self.lang, path)

    # ---------------------------------------------------------------- куски
    def btn_rfq(self, label=None, service='', cls='btn btn--gold', ico=True):
        label = label or self.t(UI['cta'])
        return (f'<button type="button" class="{cls}" data-rfq="{e(service)}">'
                f'{e(label)}{icon("arrow") if ico else ""}</button>')

    def btn_wa(self, label=None, cls='btn btn--wa'):
        label = label or self.t(UI['whatsapp'])
        return (f'<a class="{cls}" href="{e(WA(self.lang))}" target="_blank" rel="noopener">'
                f'<svg class="i" aria-hidden="true"><use href="#i-wa"/></svg>{e(label)}</a>')

    def shead(self, title, eyebrow=None, lead=None, center=False, h='h2'):
        out = [f'<div class="shead{" shead--center" if center else ""} rv">']
        if eyebrow:
            out.append(f'<p class="eyebrow">{e(self.t(eyebrow))}</p>')
        out.append(f'<{h} class="h2">{e(self.t(title))}</{h}>')
        if lead:
            out.append(f'<p class="lead">{e(self.t(lead))}</p>')
        out.append('</div>')
        return ''.join(out)

    def card(self, ic, title, text, href=None, extra=''):
        tag = 'a' if href else 'div'
        attr = f' href="{e(href)}"' if href else ''
        arrow = f'<span class="arrow">{icon("arrow")}</span>' if href else ''
        return (f'<{tag} class="card card--row{" card--link" if href else ""} rv"{attr}>{arrow}'
                f'<span class="ico">{icon(ic)}</span><h3>{e(title)}</h3><p>{e(text)}</p>{extra}</{tag}>')

    # ---------------------------------------------------------------- секции
    def s_hero_home(self, s):
        L = self.lang
        trust = ''.join(f'<li>{icon("check-circle")}{e(x)}</li>' for x in self.t(HOME['trust']))
        facts = ''.join(f'<div><b class="{"g" if g else ""}">{e(self.t(v))}</b><span>{e(self.t(k))}</span></div>'
                        for v, k, g in HOME['facts'])
        steps = [('search', 'card1', ''), ('shield', 'card2', ' pstep--on'), ('truck', 'card3', ' pstep--ok')]
        psteps = ''.join(f'<div class="pstep{c}"><span class="ico ico--sm">{icon(ic)}</span>'
                         f'<div><b>{e(self.t(H(k + "_t")))}</b><span>{e(self.t(H(k + "_d")))}</span></div></div>'
                         for ic, k, c in steps)
        news = (f'<a class="news" href="{self.u(EAEU_PATH)}"><em class="new">{e(self.t(NEW_T))}</em>'
                f'<span>{e(self.t(FEATURE["title"]))}</span>{icon("arrow")}</a>')
        return f'''<section class="hero"><div class="wrap"><div class="hero__grid">
<div>
{news}
<h1>{e(self.t(H("hero_title_1")))} <span class="gold">{e(self.t(H("hero_title_2")))}</span></h1>
<p class="lead">{e(self.t(H("hero_desc")))} {e(self.t(H("hero_desc2")))}</p>
<div class="btns">{self.btn_rfq(cls="btn btn--gold btn--lg")}{self.btn_wa(self.t(UI["write_wa"]), "btn btn--ghost btn--lg")}</div>
<ul class="trust">{trust}</ul>
</div>
<div class="pcard" aria-label="{e(self.t(H("card_title")))}">
<div class="pcard__head"><b><span class="dot"></span>{e(self.t(H("card_title")))}</b><span class="tagm">{e(self.t(H("card_badge")))}</span></div>
{psteps}
<div class="pcard__foot"><span>{e(self.t(H("card_f1")))}</span><b>{e(self.t(H("card_f2")))}</b></div>
</div>
</div>
<div class="facts">{facts}</div>
</div></section>'''

    def s_hero(self, s):
        p = self.p
        crumbs = [f'<a href="{self.u("")}">{e(self.t(UI["home"]))}</a>']
        for path, lab in p.get('crumbs', []):
            crumbs.append('<span aria-hidden="true">/</span>')
            if path:
                crumbs.append(f'<a href="{self.u(path)}">{e(self.t(lab))}</a>')
            else:
                crumbs.append(f'<span aria-current="page">{e(self.t(lab))}</span>')
        chips = ''
        if s.get('chips'):
            chips = '<ul class="chips">' + ''.join(f'<li>{e(c)}</li>' for c in self.t(s['chips'])) + '</ul>'
        h1 = e(self.t(s['h1']))
        if s.get('h1_gold'):
            h1 += f' <span class="gold">{e(self.t(s["h1_gold"]))}</span>'
        cta_label = self.t(s['cta_label']) if s.get('cta_label') else None
        service = self.t(s.get('cta_service', s['h1']))
        aside = ''
        if s.get('art'):
            aside = f'<div class="hero__art" aria-hidden="true">{art_svg(self.t, "h")}</div>'
        elif not s.get('no_aside'):
            aside = f'''<aside class="aside">
<span class="ico">{icon("calculator")}</span>
<h2 style="margin-top:16px">{e(self.t(UI["aside_t"]))}</h2>
<p>{e(self.t(UI["aside_p"]))}</p>
{self.btn_rfq(None, service)}
{self.btn_wa(self.t(UI["write_wa"]), "btn btn--ghost")}
<a class="aside__tel" href="tel:{PHONE}">{icon("phone")}{PHONE_H}</a>
</aside>'''
        grid_cls = 'hero__grid' if aside else ''
        eyebrow = f'<p class="eyebrow">{e(self.t(s["eyebrow"]))}</p>'
        if s.get('new'):
            eyebrow = f'<div class="hero__top">{eyebrow}<em class="new">{e(self.t(NEW_T))}</em></div>'
        facts = ''
        if s.get('facts'):
            facts = '<div class="facts">' + ''.join(
                f'<div><b class="{"g" if g else ""}">{e(self.t(v))}</b><span>{e(self.t(k))}</span></div>' for v, k, g in s['facts']) + '</div>'
        return f'''<section class="hero hero--inner"><div class="wrap">
<nav class="crumbs" aria-label="breadcrumbs">{"".join(crumbs)}</nav>
<div class="{grid_cls}"><div>
{eyebrow}
<h1>{h1}</h1>
<p class="lead">{e(self.t(s["lead"]))}</p>
{chips}
<div class="btns">{self.btn_rfq(cta_label, service, "btn btn--gold btn--lg")}{self.btn_wa(None, "btn btn--ghost btn--lg")}</div>
</div>{aside}</div>{facts}
</div></section>'''

    def s_cards(self, s):
        cols = {2: 'g2', 3: 'g3', 4: 'g4'}[s.get('cols', 3)]
        items = []
        for it in s['items']:
            ic, title, text = it[0], it[1], it[2]
            href = self.u(it[3]) if len(it) > 3 else None
            items.append(self.card(ic, self.t(title), self.t(text), href))
        note = ''
        if s.get('note'):
            note = f'<p class="note rv">{icon("file")}<span>{e(self.t(s["note"]))}</span></p>'
        if s.get('note_link'):
            pre, lab, href, post = s['note_link']
            note = (f'<p class="note rv">{icon("route")}<span>{e(self.t(pre))} '
                    f'<a href="{self.u(href)}">{e(self.t(lab))}</a> {e(self.t(post))}</span></p>')
        if s.get('callout'):
            note += self.callout(s['callout'])
        return f'''<section class="section"><div class="wrap">{self.shead(s["title"], s.get("eyebrow"), s.get("lead"))}
<div class="grid {cols}">{"".join(items)}</div>{note}</div></section>'''

    # ---------------------------------------------------------------- новая услуга и раздел «Услуги»
    def feature_card(self, uid='f'):
        F = FEATURE
        ticks = ''.join(f'<li>{icon("check-circle")}{e(x)}</li>' for x in self.t(F['ticks']))
        return f'''<article class="feat rv"><div class="feat__body">
<p class="feat__tag"><em class="new">{e(self.t(F["tag"]))}</em></p>
<h3>{e(self.t(F["title"]))}</h3><p class="t">{e(self.t(F["text"]))}</p>
<ul class="inl">{ticks}</ul>
<div class="btns"><a class="btn btn--gold" href="{self.u(EAEU_PATH)}">{e(self.t(UI["more"]))}{icon("arrow")}</a>{self.btn_rfq(self.t(F["price"]), self.t(EAEU_SERVICE), "btn btn--ghost", False)}</div>
</div><div class="feat__art" aria-hidden="true">{art_svg(self.t, uid)}</div></article>'''

    def s_feature(self, s):
        return f'<section class="section section--tight" style="padding-top:0"><div class="wrap">{self.feature_card()}</div></section>'

    def s_svc_grid(self, s):
        out = []
        for ic, name, text, path, new in s['items']:
            badge = f' <em class="new">{e(self.t(NEW_T))}</em>' if new else ''
            out.append(f'<a class="card card--row card--link svc-card{" svc-card--new" if new else ""} rv" href="{self.u(path)}">'
                       f'<span class="arrow">{icon("arrow")}</span><span class="ico">{icon(ic)}</span>'
                       f'<h3>{e(self.t(name))}{badge}</h3><p>{e(self.t(text))}</p></a>')
        return f'''<section class="section" id="all"><div class="wrap">{self.shead(s["title"])}
<div class="grid g3">{"".join(out)}</div></div></section>'''

    def s_docs(self, s):
        cards = []
        for d in s['items']:
            rows = ''.join(f'<div><dt>{e(self.t(k))}</dt><dd>{e(self.t(v))}</dd></div>' for k, v in d['rows'])
            cards.append(f'<article class="doc{d["cls"]} rv"><div class="doc__head"><span class="ico">{icon(d["icon"])}</span>'
                         f'<h3>{e(self.t(d["title"]))}</h3></div><p>{e(self.t(d["text"]))}</p><dl>{rows}</dl></article>')
        return f'''<section class="section"><div class="wrap">{self.shead(s["title"], None, s.get("lead"))}
<div class="docs">{"".join(cards)}</div></div></section>'''

    def s_formats(self, s):
        cards = ''.join(f'<div class="card fmt rv"><span class="ico ico--sm">{icon(ic)}</span><h3>{e(self.t(t))}</h3><p>{e(self.t(d))}</p></div>'
                        for ic, (t, d) in zip(s['icons'], s['items']))
        note = f'<p class="note rv">{icon("layers")}<span>{e(self.t(s["note"]))}</span></p>' if s.get('note') else ''
        return f'''<section class="section"><div class="wrap">{self.shead(s["title"])}
<div class="grid g3">{cards}</div>{note}</div></section>'''

    def s_numlist(self, s):
        items = ''.join(f'<li class="rv"><b class="n">{i:02d}</b><div><h3>{e(self.t(t))}</h3><p>{e(self.t(d))}</p></div></li>'
                        for i, (t, d) in enumerate(s['items'], 1))
        return f'''<section class="section"><div class="wrap">{self.shead(s["title"])}
<ol class="nlist" role="list">{items}</ol></div></section>'''

    def callout(self, s):
        href, lab = s['link']
        return (f'<div class="callout rv"><span class="ico">{icon(s["icon"])}</span><p><b>{e(self.t(s["title"]))}</b> {e(self.t(s["text"]))}</p>'
                f'<a class="btn btn--ghost" href="{self.u(href)}">{e(self.t(lab))}{icon("arrow")}</a></div>')

    def s_callout(self, s):
        return f'<section class="section section--tight" style="padding-top:0"><div class="wrap">{self.callout(s)}</div></section>'

    def s_applicant(self, s):
        who = ''.join(f'<li>{icon("check")}{e(x)}</li>' for x in self.t(s['who']))
        need = ''.join(f'<li>{icon("check")}{e(x)}</li>' for x in self.t(s['need']))
        return f'''<section class="section"><div class="wrap"><div class="split" style="align-items:start">
<div class="rv"><h2 class="h2">{e(self.t(s["title"]))}</h2><div class="prose" style="margin-top:20px"><p>{e(self.t(s["p1"]))}</p></div>
<ul class="ticks" style="margin-top:20px">{who}</ul><div class="prose" style="margin-top:20px"><p>{e(self.t(s["p2"]))}</p></div></div>
<div class="qcbox rv"><h3 class="qcbox__t">{e(self.t(s["need_t"]))}</h3><ul class="ticks">{need}</ul>
<div class="btns" style="margin-top:20px">{self.btn_rfq(self.t(s["btn"]), self.t(EAEU_SERVICE), "btn btn--gold btn--block")}</div></div>
</div>{self.callout(s["callout"]) if s.get("callout") else ""}</div></section>'''

    def s_audiences(self, s):
        items = ''.join(
            f'<a class="card card--row card--link aud rv" href="{self.u(path)}"><span class="arrow">{icon("arrow")}</span>'
            f'<span class="ico">{icon(ic)}</span><h3>{e(self.t(t))}</h3><p>{e(self.t(d))}</p></a>'
            for path, t, d, ic in CLIENTS)
        return f'''<section class="section section--tight"><div class="wrap">{self.shead(HOME["aud_title"], UI["nav_clients"])}
<div class="grid g3">{items}</div></div></section>'''

    def s_services(self, s):
        items = []
        for i, (ic, k, path) in enumerate(HOME_SERVICES, 1):
            t = self.t(H(k + '_t'))
            items.append(f'''<article class="card svc rv"><div class="card__top"><span class="ico">{icon(ic)}</span><span class="num">0{i}</span></div>
<h3>{e(t)}</h3><p>{e(self.t(H(k + "_d")))}</p>
<div class="card__foot">{self.btn_rfq(None, t, "btn btn--ghost btn--sm", False)}<a class="link" href="{self.u(path)}">{e(self.t(UI["more"]))}{icon("arrow")}</a></div></article>''')
        items.append(f'''<article class="card svc svc--cta rv"><h3>{e(self.t(HOME["svc_cta_t"]))}</h3><p>{e(self.t(HOME["svc_cta_p"]))}</p>
<div class="card__foot">{self.btn_rfq(None, "", "btn btn--gold")}</div></article>''')
        note = f'<p class="note rv">{icon("shield")}<span>{e(self.t(H("qc_1")))}</span></p>'
        return f'''<section class="section section--alt" id="services"><div class="wrap">{self.shead(H("tabs_title"), H("tabs_subtitle"), SVC_DESC)}
<div class="grid g3">{self.feature_card()}{"".join(items)}</div>{note}</div></section>'''

    def s_oem(self, s):
        ticks = ''.join(f'<li>{icon("check")}{e(x)}</li>' for x in self.t(OEM['list']))
        return f'''<section class="section"><div class="wrap"><div class="panel rv"><div class="panel__grid">
<div><p class="eyebrow">{e(self.t(OEM["eyebrow"]))}</p><h2 class="h2">{e(self.t(OEM["title"]))}</h2>
<p class="t">{e(self.t(OEM["text"]))}</p>
<div class="btns"><a class="btn btn--gold" href="{self.u("services/oem-private-label/")}">{e(self.t(UI["oem_more"]))}{icon("arrow")}</a>{self.btn_rfq(None, "OEM / Private Label", "btn btn--ghost", False)}</div></div>
<ul class="ticks ticks--2">{ticks}</ul>
</div></div></div></section>'''

    def _steps(self, items, six=False, four=False):
        out = []
        for i, (ic, t, d) in enumerate(items, 1):
            out.append(f'<li class="step rv"><div class="step__n"><b>{i}</b>{icon(ic)}</div>'
                       f'<h3>{e(self.t(t))}</h3><p>{e(self.t(d))}</p></li>')
        mod = ' steps--6' if six else (' steps--4' if four else '')
        return f'<ol class="steps{mod}" role="list">{"".join(out)}</ol>'

    def s_steps(self, s):
        title = s.get('title', STEPS_TITLE)
        lead = None if s.get('big') else STEPS_LEAD
        compact = s.get('compact') or self.p.get('home')
        link = ''
        if s.get('link') or s.get('compact'):
            if self.p['path'] != 'how-it-works/':
                link = f'<div class="steps__foot rv"><a class="link" href="{self.u("how-it-works/")}">{e(self.t(UI["how_more"]))}{icon("arrow")}</a></div>'
        alt = ' section--alt' if not s.get('big') else ''
        return f'''<section class="section{alt}"><div class="wrap">{self.shead(title, None, lead)}
{self._steps(STEPS, six=bool(compact))}{link}</div></section>'''

    def s_numbered(self, s):
        return f'''<section class="section section--alt"><div class="wrap">{self.shead(s["title"], None, s.get("lead"))}
{self._steps(s["items"], four=s.get("four", False))}</div></section>'''

    def s_qc(self, s):
        pts = ''.join(f'<li>{icon("check")}{e(x)}</li>' for x in self.t(QC_CHINA['points']))
        return f'''<section class="section" id="quality"><div class="wrap"><div class="split">
<div class="rv"><p class="eyebrow">{e(self.t(QC_CHINA["eyebrow"]))}</p><h2 class="h2">{e(self.t(QC_CHINA["title"]))}</h2>
<div class="prose" style="margin-top:20px"><p>{e(self.t(QC_CHINA["p1"]))}</p><p>{e(self.t(QC_CHINA["p2"]))}</p></div></div>
<div class="qcbox rv"><div class="qcbox__flag"><span class="ico">{icon("shield")}</span><div><b>PROVANTRA · China</b><span>{e(self.t(QC_CHINA["eyebrow"]))}</span></div></div>
<ul class="ticks">{pts}</ul>
<div class="btns" style="margin-top:20px">{self.btn_rfq(None, self.t(QC_CHINA["eyebrow"]), "btn btn--gold btn--block")}</div></div>
</div></div></section>'''

    def s_route(self, s):
        import geo
        t = self.t
        P = geo.P
        sx, sy = P(*geo.START); kx, ky = P(*geo.KHORGOS); ax, ay = P(*geo.ALMATY)
        route_d = geo.smooth(geo.ROUTE)
        # общие фигуры: один раз на страницу, используются обеими версиями карты
        defs = f"""<svg width="0" height="0" style="position:absolute" aria-hidden="true" focusable="false"><defs>
<pattern id="gp-cn" width="8" height="8" patternUnits="userSpaceOnUse"><circle cx="4" cy="4" r="1.6" fill="#cfa76e" fill-opacity=".42"/></pattern>
<pattern id="gp-kz" width="8" height="8" patternUnits="userSpaceOnUse"><circle cx="4" cy="4" r="1.7" fill="#34d399" fill-opacity=".55"/></pattern>
<linearGradient id="g-rt" gradientUnits="userSpaceOnUse" x1="{sx}" y1="0" x2="{ax}" y2="0"><stop offset="0" stop-color="#e8cd9e"/><stop offset=".72" stop-color="#cfa76e"/><stop offset="1" stop-color="#10b981"/></linearGradient>
<radialGradient id="g-glow"><stop offset="0" stop-color="#cfa76e" stop-opacity=".35"/><stop offset="1" stop-color="#cfa76e" stop-opacity="0"/></radialGradient>
<path id="g-cn" d="{geo.poly(geo.CN)} {geo.poly(geo.HAINAN)}"/>
<path id="g-kz" d="{geo.poly(geo.KZ)}"/>
<path id="g-route" d="{route_d}"/>
</defs></svg>"""
        city_names = {
            'astana': T('Астана', 'Астана', 'Astana'), 'shymkent': T('Шымкент', 'Шымкент', 'Shymkent'),
            'aktobe': T('Актобе', 'Ақтөбе', 'Aktobe'), 'atyrau': T('Атырау', 'Атырау', 'Atyrau'),
            'karaganda': T('Караганда', 'Қарағанды', 'Karaganda'), 'oskemen': T('Усть-Каменогорск', 'Өскемен', 'Oskemen')}
        label_pos = {'astana': ('middle', 0, -10), 'shymkent': ('end', -8, 4), 'aktobe': ('middle', 0, -10),
                     'atyrau': ('middle', 0, 18), 'karaganda': ('start', 8, 4), 'oskemen': ('middle', 0, -10)}

        def regions(with_names):
            out = []
            for k, ll in geo.REGIONS.items():
                x, y = P(*ll)
                mx, my = (ax + x) / 2, (ay + y) / 2 - abs(x - ax) * 0.12 - 8
                out.append(f'<path d="M{ax},{ay} Q{mx:.1f},{my:.1f} {x},{y}" fill="none" stroke="#34d399" stroke-opacity=".55" stroke-width="1.4" stroke-dasharray="3 5"/>'
                           f'<circle cx="{x}" cy="{y}" r="4" fill="#0b0c10" stroke="#34d399" stroke-width="2"/>')
                if with_names:
                    a, dx, dy = label_pos[k]
                    out.append(f'<text x="{x + dx}" y="{y + dy}" text-anchor="{a}" class="gm-city">{e(t(city_names[k]))}</text>')
            return ''.join(out)

        def markers(r=1.0):
            return (f'<circle cx="{sx}" cy="{sy}" r="{34*r}" fill="url(#g-glow)"/>'
                    f'<circle cx="{sx}" cy="{sy}" r="{9*r}" fill="#14161b" stroke="#e8cd9e" stroke-width="{3.5*r}"/><circle cx="{sx}" cy="{sy}" r="{3.5*r}" fill="#e8cd9e"/>'
                    f'<circle cx="{kx}" cy="{ky}" r="{30*r}" fill="url(#g-glow)"/>'
                    f'<rect x="{kx-9*r}" y="{ky-9*r}" width="{18*r}" height="{18*r}" rx="{4*r}" transform="rotate(45 {kx} {ky})" fill="#14161b" stroke="#cfa76e" stroke-width="{3*r}"/>'
                    f'<circle cx="{ax}" cy="{ay}" r="{11*r}" fill="#0b0c10" stroke="#10b981" stroke-width="{3.5*r}"/><circle cx="{ax}" cy="{ay}" r="{4.5*r}" fill="#10b981"/>')

        def layer(r=1.0, names=True):
            return (f'<use href="#g-cn" fill="rgba(207,167,110,.05)" stroke="#cfa76e" stroke-opacity=".28" stroke-width="1"/>'
                    f'<use href="#g-cn" fill="url(#gp-cn)"/>'
                    f'<use href="#g-kz" fill="rgba(16,185,129,.07)" stroke="#34d399" stroke-opacity=".45" stroke-width="1.2"/>'
                    f'<use href="#g-kz" fill="url(#gp-kz)"/>'
                    + regions(names) +
                    f'<use href="#g-route" fill="none" stroke="rgba(255,255,255,.14)" stroke-width="{7*r}" stroke-linecap="round"/>'
                    f'<use href="#g-route" fill="none" stroke="url(#g-rt)" stroke-width="{4*r}" stroke-linecap="round" class="route-line"/>'
                    + markers(r) +
                    f'<g><circle r="{6*r}" fill="#fff"><animate attributeName="opacity" values="1;.6;1" dur="1.2s" repeatCount="indefinite"/></circle>'
                    f'<animateMotion dur="7s" repeatCount="indefinite" rotate="0"><mpath href="#g-route"/></animateMotion></g>')

        aria = e(t(MAP['title']))
        cn_n, kz_n = e(t(MAP['cn'])), e(t(MAP['kz']))
        X, Y = P(92.0, 33.0); KX_, KY_ = P(65.8, 45.9)
        lead = (f'<g stroke="#cfa76e" stroke-opacity=".6" stroke-width="1.2" fill="none">'
                f'<path d="M{sx},{sy + 11} L{sx},{sy + 24}"/>'
                f'<path d="M{kx + 9},{ky - 9} L{kx + 95},{ky - 24}"/>'
                f'<path d="M{ax - 8},{ay + 9} L{ax - 14},{ay + 26}" stroke="#34d399"/></g>')
        svg_d = (f'<svg viewBox="0 0 {geo.W} {geo.H}" role="img" aria-label="{aria}">'
                 f'<text x="{X}" y="{Y}" class="gm-country gm-country--cn" text-anchor="middle">{cn_n}</text>'
                 f'<text x="{KX_}" y="{KY_}" class="gm-country gm-country--kz" text-anchor="middle">{kz_n}</text>'
                 + layer() + lead + '</svg>')

        def lab(n, x, y, tr, cls=''):
            left, top = x / geo.W * 100, y / geo.H * 100
            return (f'<div class="mlabel{cls}" style="left:{left:.2f}%;top:{top:.2f}%;transform:{tr}">'
                    f'<small>0{n} · {e(t(MAP[f"p{n}a"]))}</small><b>{e(t(MAP[f"p{n}b"]))}</b><span>{e(t(MAP[f"p{n}c"]))}</span></div>')
        labels = (lab(1, sx, sy + 24, 'translate(-50%,0)') +
                  lab(2, kx + 95, ky - 20, 'translate(0,-100%)') +
                  lab(3, ax - 14, ay + 26, 'translate(-100%,0)', ' mlabel--end'))

        # телефон: увеличенный фрагмент, подписи внутри карты
        vx, vy, vw, vh = 250, 70, 620, 380
        def badge(x, y, n):
            return (f'<circle cx="{x}" cy="{y}" r="14" fill="{"#10b981" if n == 3 else "#cfa76e"}" stroke="#08090c" stroke-width="3"/>'
                    f'<text x="{x}" y="{y + 6}" text-anchor="middle" class="gm-num">{n}</text>')
        def mt(x, y, big, small, anchor='middle'):
            return (f'<text x="{x}" y="{y}" text-anchor="{anchor}" class="gm-big">{e(big)}</text>'
                    f'<text x="{x}" y="{y + 22}" text-anchor="{anchor}" class="gm-small">{e(small)}</text>')
        svg_m = (f'<svg viewBox="{vx} {vy} {vw} {vh}" role="img" aria-label="{aria}">'
                 f'<text x="{P(95,34)[0]}" y="{P(95,34)[1]}" class="gm-country gm-country--cn gm-country--m" text-anchor="middle">{cn_n}</text>'
                 f'<text x="{P(76.5,49.3)[0]}" y="{P(76.5,49.3)[1]}" class="gm-country gm-country--kz gm-country--m" text-anchor="middle">{kz_n}</text>'
                 + layer(1.3, names=False)
                 + badge(sx + 18, sy - 22, 1) + mt(sx - 22, sy + 8, t(MAP['m1b']), t(MAP['m1s']), 'end')
                 + badge(kx + 6, ky - 30, 2) + mt(kx + 28, ky - 34, t(MAP['m2b']), t(MAP['m2s']), 'start')
                 + badge(ax - 24, ay - 22, 3) + mt(ax - 10, ay + 46, t(MAP['m3b']), t(MAP['m3s']))
                 + '</svg>')
        mile = ''.join(f'<div><b>{e(self.t(H(f"map_t{i}_h")))}</b><p>{e(self.t(H(f"map_t{i}_p")))}</p></div>' for i in (1, 2, 3))
        notes = ''.join(
            f'<div class="card card--row rv"><span class="ico">{icon(NOTE_ICONS[i-1])}</span><h3>{e(self.t(H(f"n{i}_h")))}</h3><p>{e(self.t(H(f"n{i}_p")))}</p></div>'
            for i in (1, 2, 3, 4))
        return f'''<section class="section section--alt" id="route"><div class="wrap">{self.shead(MAP["title"], H("route_subtitle"), H("map_desc"))}
{defs}<div class="rv"><div class="gmap gmap--d">{svg_d}{labels}</div><div class="gmap gmap--m">{svg_m}</div><div class="mile">{mile}</div></div>
<div class="grid g4" style="margin-top:20px">{notes}</div>
</div></section>'''

    def s_merch(self, s):
        cats = ''.join(f'<li><span class="ico ico--sm">{icon(MERCH_ICONS[i-1])}</span>{e(self.t(H(f"mc{i}")))}</li>' for i in range(1, 6))
        return f'''<section class="section" id="merch"><div class="wrap"><div class="split">
<div class="rv"><p class="eyebrow">{e(self.t(H("mc_badge")))}</p><h2 class="h2">{e(self.t(H("mc_title")))}</h2>
<div class="prose" style="margin-top:20px"><p>{e(self.t(H("mc_p1")))}</p><p>{e(self.t(H("mc_p2")))}</p><p>{e(self.t(H("mc_p3")))}</p></div>
<div class="btns" style="margin-top:28px">{self.btn_rfq(self.t(H("mc_btn")), self.t(H("mc_title")), "btn btn--gold")}<a class="btn btn--ghost" href="{self.u("services/corporate-gifts/")}">{e(self.t(SERVICES[3][1]))}</a></div></div>
<div class="qcbox rv"><p class="eyebrow">{e(self.t(H("mc_cats")))}</p><ul class="cats">{cats}</ul></div>
</div></div></section>'''

    def s_industries(self, s):
        items = []
        for ind in INDUSTRIES:
            items.append(self.card(ind['icon'], self.t(ind['name']), self.t(ind['products']), self.u(f"industries/{ind['slug']}/")))
        foot = ''
        if not s.get('big'):
            foot = f'<div class="steps__foot rv"><a class="link" href="{self.u("industries/")}">{e(self.t(UI["all_industries"]))}{icon("arrow")}</a></div>'
        return f'''<section class="section{" section--alt" if not s.get("big") else ""}"><div class="wrap">{self.shead(s["title"], UI["nav_industries"] if not s.get("big") else None)}
<div class="grid g3">{"".join(items)}</div>{foot}</div></section>'''

    def s_why_home(self, s):
        items = ''.join(self.card(ADV_ICONS[i-1], self.t(H(f"a{i}_h")), self.t(H(f"a{i}_p"))) for i in range(1, 7))
        return f'''<section class="section"><div class="wrap">{self.shead(H("adv_title"), H("adv_subtitle"))}
<div class="grid g3">{items}</div></div></section>'''

    def s_why(self, s):
        items = ''.join(self.card(ic, self.t(t), self.t(d)) for ic, t, d in WHY)
        return f'''<section class="section section--alt"><div class="wrap">{self.shead(T("Почему PROVANTRA", "Неге PROVANTRA", "Why PROVANTRA"))}
<div class="grid g3">{items}</div></div></section>'''

    def s_checklist(self, s):
        ticks = ''.join(f'<li>{icon("check")}{e(x)}</li>' for x in self.t(s['items']))
        return f'''<section class="section"><div class="wrap">{self.shead(s["title"])}<ul class="ticks ticks--2 rv">{ticks}</ul></div></section>'''

    def s_statement(self, s):
        return f'<section class="section section--tight"><div class="wrap"><p class="statement rv">{e(self.t(s["text"]))}</p></div></section>'

    def s_prose(self, s):
        paras = ''.join(f'<p>{e(self.t(x))}</p>' for x in s['paras'])
        link = ''
        if s.get('link'):
            href, lab = s['link']
            link = f'<p style="margin-top:20px"><a class="link" href="{self.u(href)}">{e(self.t(lab))}{icon("arrow")}</a></p>'
        alt = ' section--alt' if s.get('alt') else ''
        return f'''<section class="section{alt}"><div class="wrap"><div class="rv" style="max-width:860px"><h2 class="h2">{e(self.t(s["title"]))}</h2>
<div class="prose" style="margin-top:20px">{paras}</div>{link}</div></div></section>'''

    def s_faq(self, s):
        items = [(self.t(q), self.t(a)) for q, a in s['items']]
        self.faq = items
        acc = ''.join(f'<details><summary>{e(q)}{icon("plus")}</summary><div class="ans">{e(a)}</div></details>' for q, a in items)
        return f'''<section class="section section--alt" id="faq"><div class="wrap"><div class="faq">
<div class="faq__aside rv"><p class="eyebrow">FAQ</p><h2 class="h2">{e(self.t(UI["faq"]))}</h2><p>{e(self.t(HOME["faq_aside"]))}</p>
<div class="btns">{self.btn_wa(self.t(UI["write_wa"]))}</div></div>
<div class="acc rv">{acc}</div>
</div></div></section>'''

    def form(self, place, modal=False, title=None):
        F = {k: self.t(v) for k, v in FORM.items()}
        pre = 'm-' if modal else place + '-'
        head = ''
        if title:
            head = f'<h3>{e(title)}</h3>'
        req = '<em aria-hidden="true">*</em>'
        return f'''<form class="form rfq-form{"" if modal else " form--card"}" novalidate data-place="{e(place)}" data-sending="{e(F["sending"])}" data-error="{e(F["error"])}">
{head}
<div class="row2"><div class="field"><label for="{pre}name">{e(F["name"])} {req}</label><input id="{pre}name" name="name" type="text" autocomplete="name" required placeholder="{e(F["name_ph"])}"{" data-autofocus" if modal else ""}></div>
<div class="field"><label for="{pre}company">{e(F["company"])} <i>({e(F["optional"])})</i></label><input id="{pre}company" name="company" type="text" autocomplete="organization" placeholder="{e(F["company_ph"])}"></div></div>
<div class="row2"><div class="field"><label for="{pre}phone">{e(F["phone"])} {req}</label><input id="{pre}phone" name="phone" type="tel" inputmode="tel" autocomplete="tel" required placeholder="+7 (707) 000-00-00"></div>
<div class="field"><label for="{pre}email">{e(F["email"])} {req}</label><input id="{pre}email" name="email" type="email" inputmode="email" autocomplete="email" required placeholder="info@company.kz"></div></div>
<div class="row2"><div class="field"><label for="{pre}product">{e(F["product"])}</label><input id="{pre}product" name="product" type="text" placeholder="{e(F["product_ph"])}"></div>
<div class="field"><label for="{pre}quantity">{e(F["qty"])}</label><input id="{pre}quantity" name="quantity" type="text" placeholder="{e(F["qty_ph"])}"></div></div>
<div class="field"><label for="{pre}comment">{e(F["comment"])}</label><textarea id="{pre}comment" name="comment" rows="3" placeholder="{e(F["comment_ph"])}"></textarea></div>
<label class="consent"><input type="checkbox" name="consent" required><span>{e(F["consent_a"])}<a href="#privacy" data-privacy>{e(F["consent_link"])}</a>{e(F["consent_b"])} *</span></label>
<p class="form__err" role="alert" aria-live="polite" hidden></p>
<button type="submit" class="btn btn--gold btn--lg btn--block"><span>{e(F["submit"])}</span></button>
<p class="form__alt">{e(F["or_wa"])}: <a href="{e(WA(self.lang))}" target="_blank" rel="noopener">{PHONE_H}</a></p>
</form>'''

    def contact_list(self):
        return f'''<div class="clist">
<a href="tel:{PHONE}"><span class="ico ico--sm">{icon("phone")}</span><span><small>{e(self.t(UI["phone_wa"]))}</small>{PHONE_H}</span></a>
<a href="mailto:{EMAIL}"><span class="ico ico--sm">{icon("mail")}</span><span><small>{e(self.t(UI["email"]))}</small>{EMAIL}</span></a>
<div><span class="ico ico--sm">{icon("clock")}</span><span><small>{e(self.t(UI["hours_t"]))}</small>{e(self.t(UI["hours_1"]))}</span></div>
</div>'''

    def s_cta(self, s):
        if s.get('form'):
            ct, cp = self.t(s.get('t', UI['cta_band_t'])), self.t(s.get('p', UI['cta_band_p']))
            return f'''<section class="section" id="request"><div class="wrap"><div class="cta rv"><div class="cta__grid">
<div><p class="eyebrow">PROVANTRA B2B</p><h2 class="h2">{e(ct)}</h2><p class="lead">{e(cp)}</p>{self.contact_list()}</div>
{self.form("cta-" + (self.p["path"].strip("/") or "home"))}
</div></div></div></section>'''
        return f'''<section class="section"><div class="wrap"><div class="cta cta--plain rv"><div class="cta__grid">
<div><h2 class="h2">{e(self.t(UI["cta_band_t"]))}</h2><p class="lead">{e(self.t(UI["cta_band_p"]))}</p></div>
<div class="btns">{self.btn_rfq(None, "", "btn btn--gold btn--lg")}{self.btn_wa(self.t(UI["write_wa"]), "btn btn--wa btn--lg")}</div>
</div></div></div></section>'''

    def s_contacts(self, s):
        cards = f'''<a class="ccard" href="tel:{PHONE}"><span class="ico">{icon("phone")}</span><span><small>{e(self.t(UI["phone_wa"]))}</small><b>{PHONE_H}</b></span></a>
<a class="ccard" href="{e(WA(self.lang))}" target="_blank" rel="noopener"><span class="ico ico--wa"><svg class="i" aria-hidden="true"><use href="#i-wa"/></svg></span><span><small>WhatsApp</small><b>{PHONE_H}</b><span>{e(self.t(UI["write_wa"]))}</span></span></a>
<a class="ccard ccard--wide" href="mailto:{EMAIL}"><span class="ico">{icon("mail")}</span><span><small>{e(self.t(UI["email"]))}</small><b>{EMAIL}</b></span></a>
<div class="ccard"><span class="ico">{icon("clock")}</span><span><small>{e(self.t(UI["hours_t"]))}</small><b>{e(self.t(UI["hours_1"]))}</b><span>{e(self.t(UI["hours_2"]))}</span></span></div>
<div class="ccard"><span class="ico">{icon("pin")}</span><span><small>{e(self.t(UI["city_t"]))}</small><b>{e(self.t(UI["city"]))}</b><span>{e(self.t(UI["legal"]))}</span></span></div>'''
        return f'''<section class="section" style="padding-top:8px"><div class="wrap"><div class="split" style="align-items:start">
<div><h2 class="h2 rv">{e(self.t(T("Как с нами связаться", "Бізбен қалай байланысуға болады", "How to contact us")))}</h2><div class="cgrid rv" style="margin-top:24px">{cards}</div></div>
<div class="rv">{self.form("contacts", title=self.t(HOME["form_title"]))}</div>
</div></div></section>'''

    def s_see_also(self, s):
        links = ''.join(f'<a href="{self.u(p)}">{e(self.t(l))}{icon("arrow")}</a>' for p, l in s['links'])
        return f'<section class="section section--tight" style="padding-top:0"><div class="wrap"><nav class="also" aria-label="{e(self.t(UI["see_also"]))}"><b>{e(self.t(UI["see_also"]))}</b>{links}</nav></div></section>'

    # ---------------------------------------------------------------- каркас
    def header(self):
        cur = self.p['path']
        def nav_a(path, lab, cls=''):
            ac = ' aria-current="page"' if path == cur else ''
            return f'<a href="{self.u(path)}"{ac}{cls}>{e(self.t(lab))}</a>'
        dd = ''.join(f'<a href="{self.u(p)}"{" aria-current=\"page\"" if p == cur else ""}><span class="ico ico--sm">{icon(ic)}</span><span><b>{e(self.t(t))}</b><span>{e(self.t(d))}</span></span></a>'
                     for p, t, d, ic in CLIENTS)
        # «Услуги»: ссылка на раздел + выпадающее меню со всеми услугами, новая — сверху
        cur_attr = lambda p: ' aria-current="page"' if p == cur else ''
        svc_feat = (f'<a class="svcm__feat" href="{self.u(EAEU_PATH)}"{cur_attr(EAEU_PATH)}><span class="ico ico--sm">{icon(SVC_ICON[NEW_SVC])}</span>'
                    f'<span><b>{e(self.t(SVC[NEW_SVC]))} <em class="new">{e(self.t(NEW_T))}</em></b><span>{e(self.t(EAEU_MENU_SUB))}</span></span></a>')
        svc_items = ''.join(f'<a href="{self.u("services/" + s + "/")}"{cur_attr("services/" + s + "/")}><span class="ico ico--sm">{icon(SVC_ICON[s])}</span><b>{e(self.t(SVC[s]))}</b></a>'
                            for s in SVC_ORDER)
        svc_menu = (f'<div class="nav__menu nav__menu--svc">{svc_feat}<div class="svcm">{svc_items}</div>'
                    f'<a class="svcm__all" href="{self.u("services/")}">{e(self.t(UI["all_services"]))}{icon("arrow")}</a></div>')
        def nav_item(p, l):
            if p == 'services/':
                return (f'<div class="nav__dd"><a href="{self.u(p)}"{cur_attr(p)} aria-haspopup="true">{e(self.t(l))}{icon("chevron")}</a>{svc_menu}</div>')
            return nav_a(p, NAV_SHORT.get(p, l))
        nav = (f'<div class="nav__dd"><button type="button" aria-haspopup="true">{e(self.t(UI["nav_clients"]))}{icon("chevron")}</button><div class="nav__menu">{dd}</div></div>'
               + ''.join(nav_item(p, l) for p, l in MAIN_NAV))
        langs = ''.join(
            f'<a href="{url(L, cur)}" hreflang="{L}" lang="{L}"{" aria-current=\"true\"" if L == self.lang else ""} title="{LANG_NAME[L]}">{LANG_LABEL[L]}</a>'
            for L in LANGS)
        def mlinks(items):
            out = []
            for p, l in items:
                out.append(f'<a class="mlink" href="{self.u(p)}"{" aria-current=\"page\"" if p == cur else ""}>{e(self.t(l))}{icon("arrow")}</a>')
                if p == 'services/':  # новая услуга сразу под «Услугами»
                    out.append(f'<a class="mlink mlink--new" href="{self.u(EAEU_PATH)}"{" aria-current=\"page\"" if EAEU_PATH == cur else ""}>'
                               f'<span>{e(self.t(SVC[NEW_SVC]))} <em class="new">{e(self.t(NEW_T))}</em></span>{icon("arrow")}</a>')
            return ''.join(out)
        clients = [(p, t) for p, t, d, ic in CLIENTS]
        return f'''<a class="skip" href="#main">{e(self.t(UI["skip"]))}</a>
<header class="hdr"><div class="wrap hdr__in">
<a class="brand" href="{self.u("")}" aria-label="PROVANTRA — {e(self.t(UI["home"]))}"><img src="{ASSETS}/logo.png" width="53" height="34" alt="PROVANTRA"><span class="brand__name"><b>PROVANTRA</b><small>{e(self.t(UI["brand_tag"]))}</small></span></a>
<nav class="nav" aria-label="{e(self.t(UI["menu"]))}">{nav}</nav>
<nav class="langs" aria-label="{e(self.t(UI["lang_switch"]))}">{langs}</nav>
{self.btn_rfq(None, "", "btn btn--gold btn--sm hdr__cta", False)}
<button class="burger" id="burger" type="button" aria-expanded="false" aria-controls="mmenu" aria-label="{e(self.t(UI["menu"]))}"><svg class="i" aria-hidden="true"><use href="#i-menu"/></svg></button>
</div></header>
<div class="mmenu" id="mmenu" hidden>
<div class="mmenu__group"><p class="mmenu__label">{e(self.t(UI["nav_clients"]))}</p>{mlinks(clients)}</div>
<div class="mmenu__group"><p class="mmenu__label">{e(self.t(UI["nav_company"]))}</p>{mlinks(MAIN_NAV)}</div>
<div class="mmenu__actions">{self.btn_rfq(None, "", "btn btn--gold btn--lg")}{self.btn_wa(self.t(UI["write_wa"]), "btn btn--wa btn--lg")}</div>
<div class="mmenu__contact"><a href="tel:{PHONE}">{PHONE_H}</a><a href="mailto:{EMAIL}">{EMAIL}</a><span>{e(self.t(UI["hours_1"]))}</span></div>
</div>'''

    def footer(self):
        new_badge = f' <em class="new new--sm">{e(self.t(NEW_T))}</em>'
        col = lambda title, items: (f'<div><h2>{e(self.t(title))}</h2><ul>' +
                                    ''.join(f'<li><a href="{self.u(p)}">{e(self.t(l))}</a>{new_badge if p == EAEU_PATH else ""}</li>' for p, l in items) + '</ul></div>')
        clients = [(p, t) for p, t, d, ic in CLIENTS]
        services = [('services/' + s + '/', n) for s, n in SERVICES]
        inds = [(f"industries/{i['slug']}/", i.get('short', i['name'])) for i in INDUSTRIES]
        company = [MAIN_NAV[3], MAIN_NAV[4], MAIN_NAV[5], ('china-supply-kazakhstan/', T('Поставки из Китая в Казахстан', 'Қытайдан Қазақстанға жеткізілім', 'Supply from China to Kazakhstan'))]
        return f'''<footer class="ftr"><div class="wrap">
<div class="ftr__top">
<div class="ftr__brand"><a class="brand" href="{self.u("")}"><img src="{ASSETS}/logo.png" width="53" height="34" alt="PROVANTRA" loading="lazy"><span class="brand__name"><b>PROVANTRA</b><small>{e(self.t(UI["brand_tag"]))}</small></span></a>
<p>{e(self.t(UI["f_about"]))} {e(self.t(UI["f_geo"]))}</p>
<div class="ftr__contact"><a href="tel:{PHONE}">{icon("phone")}{PHONE_H}</a><a class="wa" href="{e(WA(self.lang))}" target="_blank" rel="noopener"><svg class="i" aria-hidden="true"><use href="#i-wa"/></svg>WhatsApp</a><a href="mailto:{EMAIL}">{icon("mail")}{EMAIL}</a></div>
<p style="margin-top:16px;font-size:.85rem">{e(self.t(UI["hours_1"]))}<br>{e(self.t(UI["hours_2"]))}</p>
</div>
<div class="ftr__cols">{col(UI["nav_clients"], clients)}{col(UI["nav_services"], services)}{col(UI["nav_industries"], inds)}{col(UI["nav_company"], company)}</div>
</div>
{self.partners()}
<div class="ftr__bot"><span>{e(self.t(UI["copyright"]))} {e(self.t(UI["legal"]))}</span><a href="#privacy" data-privacy>{e(self.t(UI["privacy"]))}</a></div>
</div></footer>
<a class="fab" href="{e(WA(self.lang))}" target="_blank" rel="noopener" aria-label="WhatsApp"><svg aria-hidden="true"><use href="#i-wa"/></svg></a>
<nav class="mbar" aria-label="{e(self.t(UI["nav_contacts"]))}"><a class="btn btn--ghost" href="tel:{PHONE}">{icon("phone")}{e(self.t(UI["call"]))}</a>{self.btn_wa(None)}{self.btn_rfq(self.t(UI["cta_short"]), "", "btn btn--gold", False)}</nav>'''

    def partners(self):
        """Компании-партнёры: вариант «Чистые карточки» (выбран 07.12.2026)."""
        cards = []
        for pt in PARTNERS:
            cards.append(f'<a class="partner" href="{e(pt["url"])}" target="_blank" rel="noopener">'
                         f'<span class="partner__top"><img src="{ASSETS}/{pt["logo"]}" width="{pt["w"]}" height="{pt["h"]}" alt="{e(pt["name"])}" loading="lazy">'
                         f'<span class="partner__go">{icon("ext")}</span></span>'
                         f'<span class="partner__d">{e(self.t(pt["desc"]))}</span><span class="partner__h">{e(pt["host"])}</span></a>')
        return (f'<div class="partners"><h2>{e(self.t(PARTNERS_T))}</h2>'
                f'<div class="partners__grid">{"".join(cards)}</div></div>')

    def modals(self):
        F = {k: self.t(v) for k, v in FORM.items()}
        pol = []
        for b in self.t(POLICY['blocks']):
            if b[0] == 'h':
                pol.append(f'<h3>{e(b[1])}</h3>')
            elif b[0] == 'p':
                txt = e(b[2]).replace('{email}', f'<a href="mailto:{EMAIL}">{EMAIL}</a>').replace('{phone}', f'<a href="tel:{PHONE}">{PHONE}</a>')
                pol.append(f'<p>{"<b>" + e(b[1]) + "</b> " if b[1] else ""}{txt}</p>')
            else:
                pol.append('<ul>' + ''.join(f'<li>{e(x)}</li>' for x in b[1]) + '</ul>')
        note = self.t(POLICY['note'])
        meta = e(self.t(POLICY['meta'])) + (f'<br>{e(note)}' if note else '')
        close = e(self.t(UI['close']))
        return f'''<div class="modal" id="rfq" role="dialog" aria-modal="true" aria-labelledby="rfq-t" aria-hidden="true"><div class="modal__card">
<button class="modal__x" type="button" data-close aria-label="{close}">{icon("x")}</button>
<div class="modal__head"><small>PROVANTRA B2B</small><h2 id="rfq-t">{e(F["title"])}</h2><p>{e(F["sub"])}</p></div>
{self.form("modal", modal=True)}
</div></div>
<div class="modal" id="rfq-ok" role="dialog" aria-modal="true" aria-labelledby="ok-t" aria-hidden="true"><div class="modal__card okbox" style="max-width:440px">
<div class="okring">{icon("check")}</div><h2 id="ok-t">{e(F["ok_t"])}</h2><p class="g">{e(F["ok_thanks"])}</p><p>{e(F["ok_p"])}</p>
<button class="btn btn--gold" type="button" data-close data-autofocus>{e(F["ok_btn"])}</button>
</div></div>
<div class="modal modal--policy" id="privacy" role="dialog" aria-modal="true" aria-labelledby="pol-t" aria-hidden="true"><div class="modal__card">
<button class="modal__x" type="button" data-close aria-label="{close}">{icon("x")}</button>
<div class="policy__head"><h2 id="pol-t">{e(self.t(POLICY["title"]))}</h2><p>{meta}</p></div>
<div class="policy__body" tabindex="0">{"".join(pol)}</div>
</div></div>'''

    def jsonld(self, crumbs_names):
        L = self.lang
        page_url = SITE + url(L, self.p['path'])
        org = {"@type": "Organization", "@id": SITE + "/#organization", "name": "PROVANTRA B2B", "alternateName": "PROVANTRA",
               "legalName": "ТОО «PROVANTRA»", "url": SITE + url(L, ''), "logo": SITE + ASSETS + "/logo-square.png",
               "email": EMAIL, "telephone": PHONE,
               "address": {"@type": "PostalAddress", "addressLocality": "Almaty", "addressCountry": "KZ"},
               "areaServed": {"@type": "Country", "name": "Kazakhstan"},
               "description": self.t(self.p['desc'])}
        graph = [org]
        if self.p.get('home'):
            graph.append({"@type": "WebSite", "@id": SITE + "/#website", "url": SITE + "/", "name": "PROVANTRA",
                          "inLanguage": ["ru", "kk", "en"], "publisher": {"@id": SITE + "/#organization"}})
        else:
            items = [{"@type": "ListItem", "position": 1, "name": self.t(UI['home']), "item": SITE + url(L, '')}]
            for i, (path, name) in enumerate(crumbs_names, 2):
                items.append({"@type": "ListItem", "position": i, "name": name, "item": SITE + url(L, path or self.p['path'])})
            graph.append({"@type": "BreadcrumbList", "itemListElement": items})
        graph.append({"@type": "WebPage", "@id": page_url + "#webpage", "url": page_url, "name": self.t(self.p['title']),
                      "description": self.t(self.p['desc']), "inLanguage": L, "about": {"@id": SITE + "/#organization"}})
        if self.p.get('service'):
            h1 = next(s for s in self.p['sections'] if s['type'] == 'hero')['h1']
            graph.append({"@type": "Service", "name": self.t(h1), "description": self.t(self.p['desc']), "url": page_url,
                          "provider": {"@id": SITE + "/#organization"}, "areaServed": {"@type": "Country", "name": "Kazakhstan"}})
        if self.faq:
            graph.append({"@type": "FAQPage", "mainEntity": [
                {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in self.faq]})
        return json.dumps({"@context": "https://schema.org", "@graph": graph}, ensure_ascii=False, indent=1).replace('</', '<\\/')

    def render(self):
        L, p = self.lang, self.p
        body = []
        for s in p['sections']:
            fn = getattr(self, 's_' + s['type'])
            body.append(fn(s))
        crumbs_names = [(path, self.t(lab)) for path, lab in p.get('crumbs', [])]
        title = self.t(p['title']); desc = self.t(p['desc'])
        canon = SITE + url(L, p['path'])
        alts = ''.join(f'<link rel="alternate" hreflang="{x}" href="{SITE + url(x, p["path"])}">' for x in LANGS)
        alts += f'<link rel="alternate" hreflang="x-default" href="{SITE + url("ru", p["path"])}">'
        og_alt = ''.join(f'<meta property="og:locale:alternate" content="{OG_LOCALE[x]}">' for x in LANGS if x != L)
        hdr, ftr, mdl = self.header(), self.footer(), self.modals()
        import re as _re
        used = set(_re.findall(r'#i-([a-z-]+)', hdr + ''.join(body) + ftr + mdl)) | {'menu', 'x'}
        return f'''<!DOCTYPE html>
<html lang="{HTML_LANG[L]}" data-api="{RFQ_API_URL}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
{FAVICONS}
<title>{e(title)}</title>
<meta name="description" content="{e(desc)}">
<link rel="canonical" href="{canon}">
{alts}
<meta name="theme-color" content="#ffffff">
<meta property="og:type" content="website"><meta property="og:site_name" content="PROVANTRA"><meta property="og:locale" content="{OG_LOCALE[L]}">{og_alt}
<meta property="og:url" content="{canon}"><meta property="og:title" content="{e(title)}"><meta property="og:description" content="{e(desc)}">
<meta property="og:image" content="{SITE}{ASSETS}/og-{L}.png"><meta property="og:image:width" content="1200"><meta property="og:image:height" content="630">
<meta name="twitter:card" content="summary_large_image">
<script>document.documentElement.classList.add('js');window.addEventListener('load',function(){{if(!window.PV_OK)document.documentElement.classList.remove('js')}});</script>
<script async src="https://www.googletagmanager.com/gtag/js?id={GA_ID}"></script>
<script>window.dataLayer=window.dataLayer||[];function gtag(){{dataLayer.push(arguments);}}gtag('js',new Date());gtag('config','{GA_ID}');</script>
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Montserrat:wght@400;500;600;700;800&display=swap">
<link rel="stylesheet" href="{ASSETS}/pv.css?v={VER}">
<script type="application/ld+json">{self.jsonld(crumbs_names)}</script>
</head>
<body>
{sprite(used)}
{hdr}
<main id="main">
{"".join(body)}
</main>
{ftr}
{mdl}
<script src="{ASSETS}/pv.js?v={VER}" defer></script>
</body>
</html>
'''


def not_found():
    """404.html для GitHub Pages: язык выбирается по адресу."""
    pg = Page({'path': '', 'title': UI['not_found_t'], 'desc': UI['not_found_p'], 'sections': []}, 'ru')
    blocks = ''.join(
        f'<div lang="{L}" data-l="{L}"{" hidden" if L != "ru" else ""}><h1 class="gold">404</h1><h2 class="h2" style="margin-top:8px">{e(R(UI["not_found_t"], L))}</h2>'
        f'<p class="lead" style="margin:14px auto 28px;max-width:520px">{e(R(UI["not_found_p"], L))}</p>'
        f'<div class="btns" style="justify-content:center"><a class="btn btn--gold btn--lg" href="{url(L, "")}">{e(R(UI["to_home"], L))}</a>'
        f'<a class="btn btn--wa btn--lg" href="{e(WA(L))}" target="_blank" rel="noopener"><svg class="i" aria-hidden="true"><use href="#i-wa"/></svg>WhatsApp</a></div></div>'
        for L in LANGS)
    return f'''<!DOCTYPE html>
<html lang="ru"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>404 — PROVANTRA</title><meta name="robots" content="noindex">
{FAVICONS}
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Montserrat:wght@400;600;700;800&display=swap">
<link rel="stylesheet" href="{ASSETS}/pv.css?v={VER}"></head>
<body style="padding-bottom:0">{sprite()}
<header class="hdr"><div class="wrap hdr__in"><a class="brand" href="/"><img src="{ASSETS}/logo.png" width="53" height="34" alt="PROVANTRA"><span class="brand__name"><b>PROVANTRA</b><small>B2B Sourcing &amp; Supply</small></span></a></div></header>
<main class="section nf"><div class="wrap">{blocks}</div></main>
<script>(function(){{var m=location.pathname.match(/^\\/(kk|en)(\\/|$)/),l=m?m[1]:'ru';document.documentElement.lang=l;document.querySelectorAll('[data-l]').forEach(function(x){{x.hidden=x.getAttribute('data-l')!==l}});}})();</script>
</body></html>
'''


def sitemap():
    paths = [p['path'] for p in PAGES]
    assert len(paths) == len(set(paths)), 'повтор адреса страницы'
    out = ['<?xml version="1.0" encoding="UTF-8"?>',
           '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:xhtml="http://www.w3.org/1999/xhtml">']
    for path in paths:
        for L in LANGS:
            out.append(f'<url><loc>{SITE + url(L, path)}</loc>' +
                       ''.join(f'<xhtml:link rel="alternate" hreflang="{x}" href="{SITE + url(x, path)}"/>' for x in LANGS) +
                       f'<xhtml:link rel="alternate" hreflang="x-default" href="{SITE + url("ru", path)}"/></url>')
    out.append('</urlset>')
    return '\n'.join(out) + '\n'


def main():
    if os.path.exists(OUT):
        shutil.rmtree(OUT)
    os.makedirs(OUT + ASSETS)
    for f in ('pv.css', 'pv.js'):
        shutil.copy(os.path.join('static', f), OUT + ASSETS + '/' + f)
    for f in os.listdir('img'):
        shutil.copy(os.path.join('img', f), OUT + ASSETS + '/' + f)
    n = 0
    for p in PAGES:
        for L in LANGS:
            html = Page(p, L).render()
            d = OUT + url(L, p['path'])
            os.makedirs(d, exist_ok=True)
            open(os.path.join(d, 'index.html'), 'w', encoding='utf-8').write(html)
            n += 1
    open(os.path.join(OUT, '404.html'), 'w', encoding='utf-8').write(not_found())
    open(os.path.join(OUT, 'sitemap.xml'), 'w', encoding='utf-8').write(sitemap())
    open(os.path.join(OUT, 'robots.txt'), 'w').write('User-agent: *\nAllow: /\n\nSitemap: ' + SITE + '/sitemap.xml\n')
    open(os.path.join(OUT, 'CNAME'), 'w').write('provantrab2b.kz\n')
    print('pages:', n)


if __name__ == '__main__':
    os.chdir(os.path.dirname(os.path.abspath(__file__)))
    main()

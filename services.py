# -*- coding: utf-8 -*-
"""Раздел «Услуги»: хаб, 8 страниц услуг (тексты перенесены со старого сайта без изменений,
см. services_old.json и old_import.py) и новая услуга «Сертификаты и декларации ЕАЭС»."""
import json, os
from content import *

OLD = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'services_old.json'), encoding='utf-8'))
ORDER = ['china-sourcing', 'wholesale-supply', 'oem-private-label', 'corporate-gifts', 'branded-products',
         'china-logistics', 'quality-control', 'customs-certification']

# ---------------------------------------------------------------- общие тексты новой услуги
NEW_T = T('Новое', 'Жаңа', 'New')
EAEU_SERVICE = T('Сертификация ЕАЭС', 'ЕАЭО сертификаттау', 'EAEU certification')   # подставляется в поле «товар» заявки
FEATURE = {
    'tag': T('Новая услуга', 'Жаңа қызмет', 'New service'),
    'title': SVC['eaeu-certification'],
    'text': T('Оформляем документы о соответствии ТР ТС / ЕАЭС для товаров из Китая и продукции казахстанских компаний — от подбора техрегламента до записи в едином реестре.',
              'Қытайдан келетін тауарлар мен қазақстандық компаниялардың өнімі үшін КО ТР / ЕАЭО сәйкестік құжаттарын рәсімдейміз — техникалық регламентті анықтаудан бірыңғай тізілімге енгізуге дейін.',
              'We arrange TR CU / EAEU conformity documents for goods from China and products of Kazakh companies — from choosing the regulation to the entry in the unified register.'),
    'ticks': T(['Сертификат соответствия', 'Декларация о соответствии', 'Маркировка EAC', 'Запись в едином реестре'],
               ['Сәйкестік сертификаты', 'Сәйкестік декларациясы', 'EAC таңбасы', 'Бірыңғай тізілімге енгізу'],
               ['Certificate of conformity', 'Declaration of conformity', 'EAC marking', 'Entry in the unified register']),
    'price': T('Узнать стоимость', 'Құнын білу', 'Get a price'),
    # подписи на иллюстрации
    'art_cert': T('Сертификат', 'Сертификат', 'Certificate'),
    'art_decl': T('Декларация', 'Декларация', 'Declaration'),
    'art_head': T('ЕАЭС · ТР ТС', 'ЕАЭО · КО ТР', 'EAEU · TR CU'),
    'art_reg': T('В реестре', 'Тізілімде', 'Registered'),
}
# короткое описание для карточки в разделе «Все направления»
EAEU_CARD = T('Оформляем сертификаты и декларации о соответствии ТР ТС / ЕАЭС: от подбора техрегламента до записи в реестре.',
              'КО ТР / ЕАЭО сәйкестік сертификаттары мен декларацияларын рәсімдейміз: техникалық регламентті анықтаудан тізілімге енгізуге дейін.',
              'We arrange TR CU / EAEU certificates and declarations of conformity: from choosing the regulation to the register entry.')

# иконки карточек на страницах услуг (по порядку карточек старой страницы)
CARD_ICONS = {
    'china-sourcing': ['search', 'scale', 'eye', 'cart', 'box', 'truck'],
    'wholesale-supply': ['factory', 'clipboard', 'shield', 'truck'],
    'corporate-gifts': ['gift', 'box', 'clipboard-check', 'badge'],
    'branded-products': ['pen', 'palette', 'clipboard-check', 'shield'],
    'china-logistics': ['box', 'route', 'bell', 'pin'],
    'quality-control': ['box', 'factory', 'clipboard-check', 'file'],
    'customs-certification': ['handshake', 'clipboard', 'award'],
}


def _also(sec, self_path, extra=()):
    links = list(extra)
    for href, lab in sec['links']:
        p = href['ru'].lstrip('/')
        if p != self_path and p not in [x[0] for x in links]:
            links.append((p, lab))
    return {'type': 'see_also', 'links': links}


def _crumbs(d):
    return [('services/', UI['nav_services']), (None, d['crumb'])]


def _hero(d, **kw):
    s = {'type': 'hero', 'eyebrow': d['eyebrow'], 'h1': d['h1'], 'lead': d['lead']}
    s.update(kw)
    return s


def _cards(sec, icons, cols=None):
    items = [(icons[i], it['t'], it['p']) for i, it in enumerate(sec['items'])]
    n = len(items)
    s = {'type': 'cards', 'title': sec['title'], 'items': items, 'cols': cols or (4 if n == 4 else 3)}
    for note in sec.get('notes', []):
        if 'link' in note:
            href = note['href']['ru'] if isinstance(note['href'], dict) else note['href']
            s['note_link'] = (note['pre'], note['link'], href.lstrip('/'), note['post'])
        else:
            s['note'] = note['text']
    return s


# ---------------------------------------------------------------- обычная страница услуги
def service_page(slug):
    d = OLD[slug]
    path = f'services/{slug}/'
    secs = [_hero(d)]
    for sec in d['sections']:
        k = sec['kind']
        if k == 'cards':
            secs.append(_cards(sec, CARD_ICONS[slug]))
            if slug == 'customs-certification':
                secs[-1]['callout'] = ({'icon': 'award',
                             'title': T('Нужен сертификат или декларация ЕАЭС?', 'ЕАЭО сертификаты немесе декларациясы керек пе?', 'Need an EAEU certificate or declaration?'),
                             'text': T('Оформляем их под ключ — это отдельная услуга: подбор техрегламента, испытания, регистрация и маркировка EAC.',
                                       'Оларды толық циклмен рәсімдейміз — бұл жеке қызмет: техникалық регламентті анықтау, сынақтар, тіркеу және EAC таңбасы.',
                                       'We arrange them end to end as a separate service: choosing the regulation, testing, registration and EAC marking.'),
                             'link': ('services/eaeu-certification/', UI['more'])})
        elif k == 'oem':
            secs.append({'type': 'oem'})
        elif k == 'faq':
            secs.append({'type': 'faq', 'items': [(q, a) for q, a in sec['items']]})
            secs.append({'type': 'cta'})
        elif k == 'also':
            extra = [('services/eaeu-certification/', SVC['eaeu-certification'])] if slug == 'customs-certification' else []
            secs.append(_also(sec, path, extra))
    return {'path': path, 'title': d['title'], 'desc': d['desc'], 'service': True, 'crumbs': _crumbs(d), 'sections': secs}


# ---------------------------------------------------------------- OEM и СТМ
def oem_page():
    slug = 'oem-private-label'
    d = OLD[slug]
    path = f'services/{slug}/'
    cards = [s for s in d['sections'] if s['kind'] == 'cards']
    fmt, incl, work, whom = cards
    faq = next(s for s in d['sections'] if s['kind'] == 'faq')
    also = next(s for s in d['sections'] if s['kind'] == 'also')
    strip = lambda t: {L: (v.split('. ', 1)[1] if v[:1].isdigit() and '. ' in v else v) for L, v in t.items()}
    secs = [
        _hero(d),
        {'type': 'formats', 'title': fmt['title'], 'icons': ['clipboard', 'tag', 'layers'],
         'items': [(it['t'], it['p']) for it in fmt['items']], 'note': fmt['notes'][0]['text']},
        {'type': 'numlist', 'title': incl['title'], 'items': [(it['t'], it['p']) for it in incl['items']]},
        {'type': 'numbered', 'title': work['title'], 'four': True,
         'items': [(ic, strip(it['t']), it['p']) for ic, it in zip(['inbox', 'factory', 'shield', 'truck'], work['items'])]},
        {'type': 'cards', 'title': whom['title'], 'cols': 3,
         'items': [(ic, it['t'], it['p']) for ic, it in zip(['store', 'factory', 'landmark'], whom['items'])]},
        {'type': 'faq', 'items': [(q, a) for q, a in faq['items']]},
        {'type': 'cta', 'form': True},
        _also(also, path),
    ]
    return {'path': path, 'title': d['title'], 'desc': d['desc'], 'service': True, 'crumbs': _crumbs(d), 'sections': secs}


# ---------------------------------------------------------------- хаб «Услуги»
def hub_page():
    d = OLD['hub']
    items = []
    for slug in ORDER + ['eaeu-certification']:
        text = EAEU_CARD if slug == 'eaeu-certification' else OLD[slug]['lead']
        items.append((SVC_ICON[slug], SVC[slug], text, f'services/{slug}/', slug == NEW_SVC))
    desc = {L: d['desc'][L].rstrip('.') + {'ru': ', сертификаты и декларации ЕАЭС.', 'kk': ', ЕАЭО сертификаттары мен декларациялары.',
                                           'en': ', EAEU certificates and declarations.'}[L] for L in LANGS}
    return {'path': 'services/', 'title': d['title'], 'desc': desc,
            'crumbs': [(None, d['crumb'])],
            'sections': [
                _hero(d, cta_service=''),
                {'type': 'feature'},
                {'type': 'svc_grid', 'title': OLD['hub']['sections'][0]['title'], 'items': items},
                {'type': 'oem'},
                {'type': 'steps', 'compact': True, 'link': True},
                {'type': 'cta', 'form': True},
            ]}


# ---------------------------------------------------------------- новая услуга: ЕАЭС
def eaeu_page():
    h1 = T('Сертификаты и декларации ЕАЭС', 'ЕАЭО сертификаттары мен декларациялары', 'EAEU certificates and declarations')
    valid = T('Серийный выпуск — до 5 лет; документ на партию действует для этой партии',
              'Сериялық шығарылым — 5 жылға дейін; партияға арналған құжат сол партияға ғана жарамды',
              'Serial production — up to 5 years; a batch document covers that batch only')
    return {
        'path': 'services/eaeu-certification/', 'service': True,
        'title': T('Сертификаты и декларации ЕАЭС (ТР ТС) — оформление под ключ | PROVANTRA',
                   'ЕАЭО (КО ТР) сертификаттары мен декларациялары — толық циклмен рәсімдеу | PROVANTRA',
                   'EAEU (TR CU) certificates and declarations — end-to-end service | PROVANTRA'),
        'desc': T('Оформляем сертификаты и декларации о соответствии ЕАЭС (ТР ТС) для товаров из Китая и продукции казахстанских компаний: подбор техрегламента, испытания, регистрация, маркировка EAC.',
                  'Қытайдан келетін тауарлар мен қазақстандық компаниялардың өнімі үшін ЕАЭО (КО ТР) сәйкестік сертификаттары мен декларацияларын рәсімдейміз: техникалық регламентті анықтау, сынақтар, тіркеу, EAC таңбасы.',
                  'We arrange EAEU (TR CU) certificates and declarations of conformity for goods from China and products of Kazakh companies: choosing the regulation, testing, registration, EAC marking.'),
        'crumbs': [('services/', UI['nav_services']), (None, h1)],
        'sections': [
            {'type': 'hero', 'new': True,
             'eyebrow': T('Сертификация · ТР ТС / ЕАЭС', 'Сертификаттау · КО ТР / ЕАЭО', 'Certification · TR CU / EAEU'),
             'h1': h1,
             'lead': T('Оформляем документы о соответствии техническим регламентам ЕАЭС для товаров из Китая и продукции казахстанских компаний: определяем требования, организуем испытания в аккредитованной лаборатории, готовим пакет документов и сопровождаем до записи в едином реестре.',
                       'Қытайдан келетін тауарлар мен қазақстандық компаниялардың өнімі үшін ЕАЭО техникалық регламенттеріне сәйкестік құжаттарын рәсімдейміз: талаптарды анықтаймыз, аккредиттелген зертханада сынақтарды ұйымдастырамыз, құжаттар топтамасын дайындап, бірыңғай тізілімге енгізілгенге дейін сүйемелдейміз.',
                       'We arrange documents of conformity with EAEU technical regulations for goods from China and products of Kazakh companies: we determine the requirements, arrange testing in an accredited laboratory, prepare the document package and see it through to the entry in the unified register.'),
             'chips': T(['Сертификат соответствия', 'Декларация о соответствии', 'Маркировка EAC', 'Отдельно или вместе с поставкой'],
                        ['Сәйкестік сертификаты', 'Сәйкестік декларациясы', 'EAC таңбасы', 'Бөлек немесе жеткізіліммен бірге'],
                        ['Certificate of conformity', 'Declaration of conformity', 'EAC marking', 'Separately or with supply']),
             'cta_label': T('Узнать стоимость оформления', 'Рәсімдеу құнын білу', 'Get a price for certification'),
             'cta_service': EAEU_SERVICE, 'art': True,
             'facts': [(T('1 документ', '1 құжат', '1 document'), T('для всех стран ЕАЭС', 'ЕАЭО-ның барлық елдері үшін', 'for all EAEU countries'), False),
                       (T('до 5 лет', '5 жылға дейін', 'up to 5 years'), T('срок для серийного выпуска', 'сериялық шығарылым үшін мерзім', 'validity for serial production'), True),
                       (T('EAC', 'EAC', 'EAC'), T('маркировка после оформления', 'рәсімдегеннен кейінгі таңба', 'marking after certification'), False),
                       (T('Реестр', 'Тізілім', 'Register'), T('проверка документа по номеру', 'құжатты нөмірі бойынша тексеру', 'check a document by its number'), True)]},
            {'type': 'docs',
             'title': T('Какие документы оформляем', 'Қандай құжаттарды рәсімдейміз', 'Documents we arrange'),
             'lead': T('Какой документ нужен, определяет технический регламент на ваш товар. Мы подскажем это ещё до начала работ.',
                       'Қандай құжат қажет екенін тауарыңызға қатысты техникалық регламент анықтайды. Біз мұны жұмыс басталмас бұрын айтамыз.',
                       'The technical regulation for your product determines which document you need. We will tell you before any work begins.'),
             'items': [
                 {'icon': 'award', 'cls': '',
                  'title': T('Сертификат соответствия ЕАЭС', 'ЕАЭО сәйкестік сертификаты', 'EAEU certificate of conformity'),
                  'text': T('Выдаёт аккредитованный орган по сертификации по результатам испытаний продукции и анализа документов. Обязателен для товаров, которые техрегламент относит к сертификации, — например, игрушек, многих детских товаров, части бытовой электротехники и средств индивидуальной защиты.',
                            'Өнімді сынау және құжаттарды талдау нәтижелері бойынша аккредиттелген сертификаттау органы береді. Техникалық регламент сертификаттауға жатқызатын тауарлар үшін міндетті — мысалы, ойыншықтар, балаларға арналған көптеген тауарлар, тұрмыстық электр техникасының және жеке қорғану құралдарының бір бөлігі.',
                            "Issued by an accredited certification body based on product testing and a review of documents. Mandatory for products the technical regulation assigns to certification — for example toys, many children's products, some household electrical appliances and personal protective equipment."),
                  'rows': [(T('Кто выдаёт', 'Кім береді', 'Issued by'), T('Аккредитованный орган по сертификации', 'Аккредиттелген сертификаттау органы', 'An accredited certification body')),
                           (T('Основание', 'Негіз', 'Basis'), T('Испытания в аккредитованной лаборатории, для серийного выпуска — также анализ производства',
                                                                 'Аккредиттелген зертханадағы сынақтар, сериялық шығарылым үшін — өндірісті талдау да',
                                                                 'Tests in an accredited laboratory; for serial production also a production assessment')),
                           (T('Срок действия', 'Қолданылу мерзімі', 'Validity'), valid)]},
                 {'icon': 'file', 'cls': ' doc--b',
                  'title': T('Декларация о соответствии ЕАЭС', 'ЕАЭО сәйкестік декларациясы', 'EAEU declaration of conformity'),
                  'text': T('Принимает сам заявитель на основании протоколов испытаний аккредитованной лаборатории и технической документации, а регистрирует аккредитованный орган. Применяется, когда техрегламент допускает декларирование, — это самый распространённый вид документа.',
                            'Оны аккредиттелген зертхананың сынақ хаттамалары мен техникалық құжаттама негізінде өтініш берушінің өзі қабылдайды, ал аккредиттелген орган тіркейді. Техникалық регламент декларациялауға рұқсат берсе қолданылады — бұл құжаттың ең көп таралған түрі.',
                            'Adopted by the applicant on the basis of test reports from an accredited laboratory and technical documentation, and registered by an accredited body. Used when the technical regulation allows declaration — it is the most common type of document.'),
                  'rows': [(T('Кто принимает', 'Кім қабылдайды', 'Adopted by'), T('Заявитель — компания или ИП, зарегистрированные в ЕАЭС', 'Өтініш беруші — ЕАЭО-да тіркелген компания немесе ЖК', 'The applicant: a company or sole proprietor registered in the EAEU')),
                           (T('Регистрация', 'Тіркеу', 'Registration'), T('Аккредитованный орган, сведения вносятся в единый реестр', 'Аккредиттелген орган, мәліметтер бірыңғай тізілімге енгізіледі', 'An accredited body; details are entered into the unified register')),
                           (T('Срок действия', 'Қолданылу мерзімі', 'Validity'), valid)]},
             ]},
            {'type': 'cards', 'title': T('Что входит в услугу', 'Қызметке не кіреді', 'What the service includes'), 'cols': 3,
             'items': [
                 ('search', T('Подбор техрегламента', 'Техникалық регламентті анықтау', 'Choosing the regulation'),
                  T('По описанию товара и коду ТН ВЭД определяем, какие ТР ТС / ТР ЕАЭС к нему применяются и какой документ нужен.',
                    'Тауардың сипаттамасы мен СЭҚ ТН коды бойынша оған қандай КО ТР / ЕАЭО ТР қолданылатынын және қандай құжат керек екенін анықтаймыз.',
                    'From the product description and HS code we determine which TR CU / TR EAEU apply and which document is required.')),
                 ('clipboard', T('Пакет документов', 'Құжаттар топтамасы', 'Document package'),
                  T('Готовим заявку и доказательные материалы: техническое описание, инструкции, контракт или инвойс, фото продукции и маркировки.',
                    'Өтінім мен дәлелдеме материалдарын дайындаймыз: техникалық сипаттама, нұсқаулықтар, келісімшарт немесе инвойс, өнім мен таңбалаудың фотосуреттері.',
                    'We prepare the application and supporting materials: technical description, instructions, contract or invoice, photos of the product and labelling.')),
                 ('flask', T('Испытания', 'Сынақтар', 'Testing'),
                  T('Организуем испытания образцов в аккредитованной лаборатории и получение протоколов.',
                    'Үлгілерді аккредиттелген зертханада сынауды және хаттамаларды алуды ұйымдастырамыз.',
                    'We arrange sample testing in an accredited laboratory and obtain the test reports.')),
                 ('award', T('Оформление и регистрация', 'Рәсімдеу және тіркеу', 'Issue and registration'),
                  T('Сертификат выдаёт орган по сертификации, декларация регистрируется — сведения попадают в единый реестр ЕАЭС.',
                    'Сертификатты сертификаттау органы береді, декларация тіркеледі — мәліметтер ЕАЭО-ның бірыңғай тізіліміне түседі.',
                    'The certificate is issued by a certification body and the declaration is registered — the details go into the unified EAEU register.')),
                 ('tag', T('Маркировка EAC', 'EAC таңбасы', 'EAC marking'),
                  T('Проверяем маркировку и сопроводительные документы: знак EAC, данные изготовителя, информация на русском и казахском языках.',
                    'Таңбалау мен ілеспе құжаттарды тексереміз: EAC белгісі, өндіруші туралы деректер, қазақ және орыс тілдеріндегі ақпарат.',
                    'We check labelling and accompanying documents: the EAC mark, manufacturer details, information in Russian and Kazakh.')),
                 ('factory', T('Связь с заводом в Китае', 'Қытайдағы зауытпен байланыс', 'Liaison with the factory in China'),
                  T('Если товар производится в Китае, сами запросим у производителя технические данные, фото маркировки и образцы.',
                    'Тауар Қытайда өндірілсе, өндірушіден техникалық деректерді, таңбалау фотосын және үлгілерді өзіміз сұратамыз.',
                    'If the product is made in China, we request technical data, labelling photos and samples from the manufacturer ourselves.')),
             ]},
            {'type': 'numbered', 'four': True, 'title': T('Как проходит оформление', 'Рәсімдеу қалай өтеді', 'How the process works'),
             'items': [
                 ('inbox', T('Заявка и анализ', 'Өтінім және талдау', 'Request and review'),
                  T('Присылаете описание и фото товара — определяем регламент, вид документа и схему, называем стоимость и сроки.',
                    'Тауардың сипаттамасы мен фотосын жібересіз — регламентті, құжат түрін және сызбаны анықтап, құны мен мерзімін айтамыз.',
                    'You send a description and photos — we determine the regulation, document type and scheme and quote the price and timeline.')),
                 ('clipboard', T('Документы и образцы', 'Құжаттар мен үлгілер', 'Documents and samples'),
                  T('Готовим пакет документов, при необходимости организуем отбор и передачу образцов.',
                    'Құжаттар топтамасын дайындаймыз, қажет болса үлгілерді іріктеу мен жеткізуді ұйымдастырамыз.',
                    'We prepare the document package and, if needed, arrange sample selection and delivery.')),
                 ('flask', T('Испытания', 'Сынақтар', 'Testing'),
                  T('Аккредитованная лаборатория проводит испытания и выдаёт протоколы.',
                    'Аккредиттелген зертхана сынақ жүргізіп, хаттамалар береді.',
                    'An accredited laboratory tests the product and issues reports.')),
                 ('award', T('Документ в реестре', 'Құжат тізілімде', 'Document in the register'),
                  T('Получаете сертификат или зарегистрированную декларацию — проверить их можно по номеру в реестре.',
                    'Сертификатты немесе тіркелген декларацияны аласыз — оларды тізілімнен нөмірі бойынша тексеруге болады.',
                    'You receive the certificate or registered declaration — both can be checked by number in the register.')),
             ]},
            {'type': 'applicant',
             'title': T('Кто может быть заявителем', 'Кім өтініш беруші бола алады', 'Who can be the applicant'),
             'p1': T('Заявитель — компания или ИП, зарегистрированные в Казахстане или другой стране ЕАЭС. Иностранный завод оформить документ на себя напрямую не может.',
                     'Өтініш беруші — Қазақстанда немесе ЕАЭО-ның басқа елінде тіркелген компания немесе ЖК. Шетелдік зауыт құжатты өз атына тікелей рәсімдей алмайды.',
                     'The applicant must be a company or sole proprietor registered in Kazakhstan or another EAEU country. A foreign factory cannot obtain the document in its own name directly.'),
             'who': T(['Изготовитель', 'Уполномоченное изготовителем лицо — по договору с заводом', 'Импортёр или продавец — для документа на партию'],
                      ['Өндіруші', 'Өндіруші уәкілеттік берген тұлға — зауытпен шарт бойынша', 'Импорттаушы немесе сатушы — партияға арналған құжат үшін'],
                      ['The manufacturer', 'A person authorised by the manufacturer — under a contract with the factory', 'An importer or seller — for a batch document']),
             'p2': T('При разовых поставках обычно удобнее документ на партию, при регулярных — на серийный выпуск: он действует до 5 лет.',
                     'Бір реттік жеткізілімде әдетте партияға арналған құжат ыңғайлы, тұрақты жеткізілімде — сериялық шығарылымға арналған құжат: ол 5 жылға дейін жарамды.',
                     'For one-off shipments a batch document is usually more convenient; for regular supply, a serial production document valid for up to 5 years.'),
             'need_t': T('Что понадобится от вас', 'Сізден не қажет', 'What we need from you'),
             'need': T(['Реквизиты компании-заявителя', 'Название, модель или артикул, код ТН ВЭД — если есть', 'Техническое описание, паспорт или инструкция',
                        'Фото товара, упаковки и маркировки', 'Контракт или инвойс — для документа на партию', 'Образцы — если нужны испытания'],
                       ['Өтініш беруші компанияның деректемелері', 'Атауы, моделі немесе артикулы, СЭҚ ТН коды — болса', 'Техникалық сипаттама, төлқұжат немесе нұсқаулық',
                        'Тауардың, қаптаманың және таңбалаудың фотосы', 'Келісімшарт немесе инвойс — партияға арналған құжат үшін', 'Үлгілер — сынақ қажет болса'],
                       ['Details of the applicant company', 'Name, model or SKU, HS code — if available', 'Technical description, passport or manual',
                        'Photos of the product, packaging and labelling', 'Contract or invoice — for a batch document', 'Samples — if testing is required']),
             'btn': T('Отправить запрос', 'Сұраныс жіберу', 'Send a request'),
             'callout': {'icon': 'truck',
             'title': T('Закупаете товар в Китае через PROVANTRA?', 'Тауарды Қытайдан PROVANTRA арқылы сатып аласыз ба?', 'Buying goods in China through PROVANTRA?'),
             'text': T('Оформление можно начать ещё на этапе производства — чтобы документы были готовы к таможенному оформлению. Услугу можно заказать и отдельно от поставки.',
                       'Рәсімдеуді өндіріс кезеңінде-ақ бастауға болады — құжаттар кедендік ресімдеуге дайын болуы үшін. Қызметке жеткізілімнен бөлек те тапсырыс беруге болады.',
                       'Certification can start while the goods are still in production, so the documents are ready for customs clearance. The service can also be ordered separately from supply.'),
             'link': ('china-supply-kazakhstan/', T('Поставки из Китая', 'Қытайдан жеткізілім', 'Supply from China'))}},
            {'type': 'faq', 'items': [
                (T('Чем сертификат отличается от декларации?', 'Сертификат декларациядан несімен ерекшеленеді?', 'What is the difference between a certificate and a declaration?'),
                 T('Сертификат выдаёт аккредитованный орган по сертификации после испытаний и анализа документов. Декларацию принимает сам заявитель на основании протоколов испытаний и документов, а регистрирует её аккредитованный орган. Какой документ нужен, определяет технический регламент на товар.',
                   'Сертификатты сынақтар мен құжаттарды талдаудан кейін аккредиттелген сертификаттау органы береді. Декларацияны сынақ хаттамалары мен құжаттар негізінде өтініш берушінің өзі қабылдайды, ал оны аккредиттелген орган тіркейді. Қандай құжат қажет екенін тауарға қатысты техникалық регламент анықтайды.',
                   'A certificate is issued by an accredited certification body after testing and a document review. A declaration is adopted by the applicant on the basis of test reports and documents and then registered by an accredited body. The technical regulation for the product determines which one you need.')),
                (T('Сколько действует документ?', 'Құжат қанша уақыт жарамды?', 'How long is the document valid?'),
                 T('На серийный выпуск — до 5 лет. Документ на партию действует для конкретной партии товара.',
                   'Сериялық шығарылымға — 5 жылға дейін. Партияға арналған құжат нақты тауар партиясына жарамды.',
                   'For serial production — up to 5 years. A batch document applies to that specific batch of goods.')),
                (T('Можно оформить документ до прибытия товара?', 'Құжатты тауар келгенге дейін рәсімдеуге бола ма?', 'Can the document be obtained before the goods arrive?'),
                 T('Как правило, да: оформление можно начать ещё на этапе производства, чтобы документ был готов к таможенному оформлению. Схему подберём под график поставки.',
                   'Әдетте, иә: құжат кедендік ресімдеуге дайын болуы үшін рәсімдеуді өндіріс кезеңінде-ақ бастауға болады. Сызбаны жеткізу кестесіне қарай таңдаймыз.',
                   'Usually yes: the process can start while the goods are still in production so that the document is ready for customs clearance. We will choose the scheme to fit your delivery schedule.')),
                (T('Документ действует в России и других странах ЕАЭС?', 'Құжат Ресейде және ЕАЭО-ның басқа елдерінде жарамды ма?', 'Is the document valid in Russia and other EAEU countries?'),
                 T('Да. Сертификаты и декларации по техническим регламентам ЕАЭС (ТР ТС) действуют на всей территории союза, сведения о них вносятся в единый реестр.',
                   'Иә. ЕАЭО техникалық регламенттері (КО ТР) бойынша сертификаттар мен декларациялар одақтың бүкіл аумағында жарамды, олар туралы мәліметтер бірыңғай тізілімге енгізіледі.',
                   'Yes. Certificates and declarations under EAEU technical regulations (TR CU) are valid throughout the union, and their details are entered into the unified register.')),
                (T('Кто может быть заявителем?', 'Кім өтініш беруші бола алады?', 'Who can be the applicant?'),
                 T('Компания или ИП, зарегистрированные в Казахстане или другой стране ЕАЭС: изготовитель, уполномоченное им лицо, а для партии — также импортёр или продавец. Иностранный завод напрямую заявителем быть не может.',
                   'Қазақстанда немесе ЕАЭО-ның басқа елінде тіркелген компания немесе ЖК: өндіруші, ол уәкілеттік берген тұлға, ал партия үшін — импорттаушы немесе сатушы да. Шетелдік зауыт тікелей өтініш беруші бола алмайды.',
                   'A company or sole proprietor registered in Kazakhstan or another EAEU country: the manufacturer, a person it authorises, and for a batch also the importer or seller. A foreign factory cannot be the applicant directly.')),
                (T('Можно заказать только оформление документов, без поставки?', 'Тек құжат рәсімдеуге, жеткізілімсіз тапсырыс беруге бола ма?', 'Can I order only the documents, without supply?'),
                 T('Да, услугу можно заказать отдельно — даже если товар вы закупаете сами.',
                   'Иә, қызметке бөлек тапсырыс беруге болады — тауарды өзіңіз сатып алсаңыз да.',
                   'Yes, the service can be ordered separately — even if you purchase the goods yourself.')),
                (T('Что если на товар не нужен сертификат или декларация?', 'Тауарға сертификат немесе декларация қажет болмаса ше?', 'What if my product does not need a certificate or declaration?'),
                 T('Тогда документ ЕАЭС не обязателен. Проверим это по описанию и коду ТН ВЭД и подскажем, нужны ли другие документы для ввоза.',
                   'Онда ЕАЭО құжаты міндетті емес. Мұны сипаттама мен СЭҚ ТН коды бойынша тексеріп, әкелу үшін басқа құжаттар қажет пе екенін айтамыз.',
                   'Then an EAEU document is not mandatory. We will check this from the description and HS code and tell you whether any other import documents are needed.')),
            ]},
            {'type': 'cta', 'form': True,
             't': T('Узнайте, какой документ нужен на ваш товар', 'Тауарыңызға қандай құжат керек екенін біліңіз', 'Find out which document your product needs'),
             'p': T('Пришлите описание или фото товара — определим техрегламент, вид документа и назовём стоимость оформления.',
                    'Тауардың сипаттамасын немесе фотосын жіберіңіз — техникалық регламентті, құжат түрін анықтап, рәсімдеу құнын айтамыз.',
                    'Send a description or photo of the product — we will identify the regulation and document type and quote the price.')},
            {'type': 'see_also', 'links': [('services/customs-certification/', SVC['customs-certification']), ('services/quality-control/', SVC['quality-control']),
                                           ('services/china-logistics/', SVC['china-logistics']), ('services/', UI['all_services'])]},
        ]}


SERVICE_PAGES = ([hub_page(), eaeu_page(), oem_page()] +
                 [service_page(s) for s in ORDER if s != 'oem-private-label'])

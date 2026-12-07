# -*- coding: utf-8 -*-
"""Структура страниц: из каких блоков состоит каждая страница."""
from content import *

HOME_SERVICES = [  # иконка, ключ старого словаря, ссылка на страницу услуги
    ('search', 's1', 'services/china-sourcing/'),
    ('badge', 's2', 'services/branded-products/'),
    ('shield', 's3', 'services/quality-control/'),
    ('cart', 's4', 'services/wholesale-supply/'),
    ('truck', 's5', 'services/china-logistics/'),
]


def industry_page(ind):
    name = ind['name']
    lead = T(
        f"{ind['products']['ru']} — подбираем производителей, контролируем качество и организуем доставку {ind['aud']['ru']}.",
        f"{ind['products']['kk']} — {ind['aud']['kk']} өндірушілерді іріктейміз, сапаны бақылаймыз және жеткізуді ұйымдастырамыз.",
        f"{ind['products']['en']} — we select manufacturers, control quality and organize delivery {ind['aud']['en']}.")
    title = T(f"Поставки из Китая для отрасли «{name['ru']}» | PROVANTRA",
              f"«{name['kk']}» саласына Қытайдан жеткізілім | PROVANTRA",
              f"Supply from China for the «{name['en']}» industry | PROVANTRA")
    p_lc = {l: ind['products'][l][0].lower() + ind['products'][l][1:] for l in LANGS}
    desc = T(f"Поставки из Китая {ind['aud']['ru']}: {p_lc['ru']}. Поиск производителей, OEM и СТМ, контроль качества, доставка в Казахстан.",
             f"Қытайдан жеткізілім {ind['aud']['kk']}: {p_lc['kk']}. Өндірушілерді іздеу, OEM және Private Label, сапаны бақылау, Қазақстанға жеткізу.",
             f"Supply from China {ind['aud']['en']}: {p_lc['en']}. Manufacturer search, OEM and private label, quality control, delivery to Kazakhstan.")
    h1 = T(f"Поставки из Китая: {name['ru']}", f"Қытайдан жеткізілім: {name['kk']}", f"Supply from China: {name['en']}")
    return {
        'path': f"industries/{ind['slug']}/", 'title': title, 'desc': desc, 'service': True,
        'crumbs': [('industries/', UI['nav_industries']), (None, h1)],
        'sections': [
            {'type': 'hero', 'eyebrow': T(f"Отрасль: {name['ru']}", f"Сала: {name['kk']}", f"Industry: {name['en']}"),
             'h1': h1, 'lead': lead, 'chips': ind['chips'], 'icon': ind['icon'],
             'cta_service': h1},
            {'type': 'cards', 'title': T('Что мы делаем для отрасли', 'Сала үшін не істейміз', 'What we do for the industry'), 'cols': 3,
             'items': [
                 ('search', T('Подбор под задачу', 'Тапсырмаға сай іріктеу', 'Search for your task'), ind['products']),
                 ('shield', T('Контроль качества', 'Сапаны бақылау', 'Quality control'), T('Проверка до отгрузки.', 'Тиеп жөнелтуге дейін тексеру.', 'Check before shipment.')),
                 ('truck', T('Логистика', 'Логистика', 'Logistics'), T('Доставка в Казахстан.', 'Қазақстанға жеткізу.', 'Delivery to Kazakhstan.')),
             ]},
            {'type': 'oem'},
            {'type': 'steps', 'compact': True},
            {'type': 'faq', 'items': FAQ_COMMON},
            {'type': 'cta'},
            {'type': 'see_also', 'links': [('industries/', UI['all_industries']), ('services/oem-private-label/', SERVICES[2][1]), ('how-it-works/', MAIN_NAV[3][1])]},
        ]}


PAGES = [
    # ------------------------------------------------------------ ГЛАВНАЯ
    {'path': '', 'home': True,
     'title': T('Поставки из Китая для бизнеса в Казахстане | OEM и СТМ | PROVANTRA',
                'Қазақстандағы бизнеске Қытайдан жеткізілім | OEM және Private Label | PROVANTRA',
                'Supply from China for business in Kazakhstan | OEM and Private Label | PROVANTRA'),
     'desc': T('PROVANTRA: поставки из Китая в Казахстан, OEM-производство и СТМ под ключ, брендирование, контроль качества и доставка.',
               'PROVANTRA: Қытайдан Қазақстанға жеткізілім, OEM өндірісі және Private Label, брендтеу, сапаны бақылау және жеткізу.',
               'PROVANTRA: supply from China to Kazakhstan, turnkey OEM manufacturing and private label, branding, quality control and delivery.'),
     'sections': [
         {'type': 'hero_home'},
         {'type': 'audiences'},
         {'type': 'services'},
         {'type': 'oem'},
         {'type': 'steps', 'link': True},
         {'type': 'qc'},
         {'type': 'route'},
         {'type': 'merch'},
         {'type': 'industries', 'title': T('Отраслевые решения', 'Салалық шешімдер', 'Industry solutions')},
         {'type': 'why_home'},
         {'type': 'faq', 'items': FAQ_FULL},
         {'type': 'cta', 'form': True},
     ]},

    # ------------------------------------------------------------ B2B
    {'path': 'b2b/', 'service': True,
     'title': T('Поставки из Китая для бизнеса (B2B) | PROVANTRA', 'Бизнеске Қытайдан жеткізілім (B2B) | PROVANTRA', 'Supply from China for business (B2B) | PROVANTRA'),
     'desc': T('B2B-поставки из Китая: поиск производителей, опт, OEM и СТМ, контроль качества и доставка в Казахстан.',
               'Қытайдан B2B жеткізілімдері: өндірушілерді іздеу, көтерме, OEM және Private Label, сапаны бақылау және Қазақстанға жеткізу.',
               'B2B supply from China: manufacturer search, wholesale, OEM and private label, quality control and delivery to Kazakhstan.'),
     'crumbs': [(None, T('Поставки из Китая для бизнеса', 'Бизнеске Қытайдан жеткізілім', 'Supply from China for business'))],
     'sections': [
         {'type': 'hero', 'eyebrow': T('Для бизнеса', 'Бизнеске', 'For business'), 'icon': 'briefcase',
          'h1': T('Поставки из Китая для бизнеса', 'Бизнеске арналған Қытайдан жеткізілім', 'Supply from China for business'),
          'lead': T('Помогаем компаниям закупать продукцию в Китае и создавать собственные продукты и марки.',
                    'Компанияларға Қытайдан өнім сатып алуға және өз өнімдері мен маркаларын құруға көмектесеміз.',
                    'We help companies buy products in China and create their own products and brands.')},
         {'type': 'cards', 'title': T('Что получает бизнес', 'Бизнес не алады', 'What business gets'), 'cols': 4,
          'items': [
              ('box', T('Опт и регулярные поставки', 'Көтерме және тұрақты жеткізілімдер', 'Wholesale and regular supply'), T('Закупка у производителей под ваши объёмы.', 'Сіздің көлеміңізге сай өндірушілерден сатып алу.', 'Purchasing from manufacturers for your volumes.')),
              ('tag', T('OEM и СТМ', 'OEM және Private Label', 'OEM and Private Label'), T('Собственный продукт и торговая марка.', 'Өз өніміңіз және сауда маркаңыз.', 'Your own product and brand.')),
              ('shield', T('Контроль качества', 'Сапаны бақылау', 'Quality control'), T('Проверка до отгрузки.', 'Тиеп жөнелтуге дейін тексеру.', 'Check before shipment.')),
              ('truck', T('Логистика', 'Логистика', 'Logistics'), T('Доставка в Казахстан.', 'Қазақстанға жеткізу.', 'Delivery to Kazakhstan.')),
          ]},
         {'type': 'oem'},
         {'type': 'steps', 'compact': True},
         {'type': 'faq', 'items': FAQ_COMMON},
         {'type': 'cta'},
         {'type': 'see_also', 'links': [('services/', UI['all_services']), ('services/oem-private-label/', SERVICES[2][1]), ('how-it-works/', MAIN_NAV[3][1])]},
     ]},

    # ------------------------------------------------------------ B2C
    {'path': 'b2c/', 'service': True,
     'title': T('Индивидуальные закупки из Китая для частных клиентов | PROVANTRA', 'Жеке клиенттерге Қытайдан жеке сатып алулар | PROVANTRA', 'Individual purchases from China for private customers | PROVANTRA'),
     'desc': T('Индивидуальные закупки из Китая для частных клиентов: поиск товара по запросу, проверка и доставка в Казахстан.',
               'Жеке клиенттерге Қытайдан жеке сатып алулар: сұраныс бойынша тауар іздеу, тексеру және Қазақстанға жеткізу.',
               'Individual purchases from China for private customers: product search on request, inspection and delivery to Kazakhstan.'),
     'crumbs': [(None, T('Индивидуальные закупки из Китая', 'Қытайдан жеке сатып алулар', 'Individual purchases from China'))],
     'sections': [
         {'type': 'hero', 'eyebrow': T('Частным клиентам', 'Жеке клиенттерге', 'For private customers'), 'icon': 'user',
          'h1': T('Индивидуальные закупки из Китая', 'Қытайдан жеке сатып алулар', 'Individual purchases from China'),
          'lead': T('Найдём нужный товар по вашему запросу и организуем покупку и доставку.',
                    'Сұранысыңыз бойынша қажетті тауарды тауып, сатып алу мен жеткізуді ұйымдастырамыз.',
                    'We will find the product you need and organize purchase and delivery.')},
         {'type': 'numbered', 'title': T('Как это работает', 'Бұл қалай жұмыс істейді', 'How it works'),
          'items': [
              ('search', T('Поиск по запросу', 'Сұраныс бойынша іздеу', 'Search by request'), T('Опишите товар или пришлите ссылку.', 'Тауарды сипаттаңыз немесе сілтеме жіберіңіз.', 'Describe the product or send a link.')),
              ('shield', T('Покупка и проверка', 'Сатып алу және тексеру', 'Purchase and inspection'), T('Выкупаем и проверяем перед отправкой.', 'Сатып алып, жібермес бұрын тексереміз.', 'We buy it and inspect it before shipping.')),
              ('truck', T('Доставка', 'Жеткізу', 'Delivery'), T('Привозим в Казахстан.', 'Қазақстанға жеткіземіз.', 'We bring it to Kazakhstan.')),
          ]},
         {'type': 'faq', 'items': FAQ_COMMON},
         {'type': 'cta'},
         {'type': 'see_also', 'links': [('services/', UI['all_services']), ('services/oem-private-label/', SERVICES[2][1]), ('how-it-works/', MAIN_NAV[3][1])]},
     ]},

    # ------------------------------------------------------------ B2G
    {'path': 'b2g/', 'service': True,
     'title': T('Поставки для госорганизаций и учреждений | PROVANTRA', 'Мемлекеттік ұйымдар мен мекемелерге жеткізілім | PROVANTRA', 'Supply for government organizations and institutions | PROVANTRA'),
     'desc': T('Поставки из Китая для государственных учреждений и организаций: закупка по ТЗ, брендированная продукция, документы и доставка.',
               'Мемлекеттік мекемелер мен ұйымдарға Қытайдан жеткізілім: техникалық тапсырма бойынша сатып алу, брендтелген өнім, құжаттар және жеткізу.',
               'Supply from China for government institutions and organizations: purchasing to specification, branded products, documents and delivery.'),
     'crumbs': [(None, T('Поставки для госорганизаций и учреждений', 'Мемлекеттік ұйымдар мен мекемелерге жеткізілім', 'Supply for government organizations and institutions'))],
     'sections': [
         {'type': 'hero', 'eyebrow': T('Госорганизациям', 'Мемлекеттік ұйымдарға', 'For government organizations'), 'icon': 'landmark',
          'h1': T('Поставки для государственных организаций', 'Мемлекеттік ұйымдарға жеткізілім', 'Supply for government organizations'),
          'lead': T('Работаем по техническому заданию заказчика: подбор продукции, согласование образцов, поставка и сопровождение документов.',
                    'Тапсырыс берушінің техникалық тапсырмасы бойынша жұмыс істейміз: өнімді іріктеу, үлгілерді келісу, жеткізу және құжаттарды сүйемелдеу.',
                    "We work to the customer's technical specification: product selection, sample approval, delivery and document support.")},
         {'type': 'cards', 'title': T('Особенности работы с госзаказчиками', 'Мемлекеттік тапсырыс берушілермен жұмыс ерекшеліктері', 'Specifics of working with government customers'), 'cols': 4,
          'items': [
              ('file', T('Работа по ТЗ', 'Техникалық тапсырма бойынша жұмыс', 'Work to specification'), T('Подбираем продукцию в соответствии с техническим заданием.', 'Өнімді техникалық тапсырмаға сәйкес іріктейміз.', 'We select products in accordance with the technical specification.')),
              ('box', T('Образцы', 'Үлгілер', 'Samples'), T('Согласование образцов до поставки.', 'Жеткізуге дейін үлгілерді келісу.', 'Sample approval before delivery.')),
              ('clipboard', T('Документы', 'Құжаттар', 'Documents'), T('Подготовка документов по требованиям заказчика.', 'Тапсырыс беруші талаптары бойынша құжаттарды дайындау.', "Preparing documents to the customer's requirements.")),
              ('gift', T('Брендированная продукция', 'Брендтелген өнім', 'Branded products'), T('Подарочная и сувенирная продукция с символикой организации.', 'Ұйым символикасы бар сыйлық және кәдесый өнімдері.', "Gift and souvenir products with the organization's symbols.")),
          ],
          'note': T('Участие в конкретных закупках и тендерах обсуждается индивидуально, в зависимости от требований заказчика и процедуры.',
                    'Нақты сатып алулар мен тендерлерге қатысу тапсырыс берушінің талаптары мен рәсімге байланысты жеке талқыланады.',
                    "Participation in specific procurements and tenders is discussed individually, depending on the customer's requirements and procedure.")},
         {'type': 'oem'},
         {'type': 'faq', 'items': FAQ_COMMON},
         {'type': 'cta'},
         {'type': 'see_also', 'links': [('services/', UI['all_services']), ('services/oem-private-label/', SERVICES[2][1]), ('how-it-works/', MAIN_NAV[3][1])]},
     ]},

    # ------------------------------------------------------------ О КОМПАНИИ
    {'path': 'about/',
     'title': T('О компании PROVANTRA — поставки из Китая | PROVANTRA', 'PROVANTRA туралы — Қытайдан жеткізілім | PROVANTRA', 'About PROVANTRA — supply from China | PROVANTRA'),
     'desc': T('PROVANTRA — комплексные поставки из Китая в Казахстан: поиск производителей, OEM и СТМ, контроль качества и логистика. Алматы.',
               'PROVANTRA — Қытайдан Қазақстанға кешенді жеткізілім: өндірушілерді іздеу, OEM және Private Label, сапаны бақылау және логистика. Алматы.',
               'PROVANTRA — comprehensive supply from China to Kazakhstan: manufacturer search, OEM and private label, quality control and logistics. Almaty.'),
     'crumbs': [(None, T('О компании PROVANTRA', 'PROVANTRA туралы', 'About PROVANTRA'))],
     'sections': [
         {'type': 'hero', 'eyebrow': T('О компании', 'Компания туралы', 'About us'), 'icon': 'layers',
          'h1': T('О компании PROVANTRA', 'PROVANTRA туралы', 'About PROVANTRA'),
          'lead': T('Организуем поставки из Китая для бизнеса, частных клиентов и государственных организаций.',
                    'Қытайдан бизнеске, жеке клиенттерге және мемлекеттік ұйымдарға жеткізілімдерді ұйымдастырамыз.',
                    'We organize supply from China for businesses, private customers and government organizations.')},
         {'type': 'cards', 'title': T('Что мы делаем', 'Біз не істейміз', 'What we do'), 'cols': 3,
          'items': [
              ('box', T('Поставки', 'Жеткізілімдер', 'Supply'), T('Опт, индивидуальные закупки, поиск товара.', 'Көтерме, жеке сатып алулар, тауар іздеу.', 'Wholesale, individual purchases, product search.')),
              ('tag', T('OEM и СТМ', 'OEM және Private Label', 'OEM and Private Label'), T('Разработка продукта с заводом и создание брендов.', 'Зауытпен бірге өнім әзірлеу және бренд құру.', 'Developing products with the factory and creating brands.')),
              ('shield', T('Качество и логистика', 'Сапа және логистика', 'Quality and logistics'), T('Контроль в Китае и доставка в Казахстан.', 'Қытайда бақылау және Қазақстанға жеткізу.', 'Control in China and delivery to Kazakhstan.')),
          ]},
         {'type': 'statement',
          'text': T('Мы работаем как организатор закупок и поставок, а не как производитель. Берём на себя организацию процесса — от поиска поставщиков и согласования условий до проверки продукции и доставки. Вы получаете единую точку контакта вместо множества переговоров с разными сторонами.',
                    'Біз өндіруші емеспіз — сатып алу мен жеткізілімді ұйымдастырушымыз. Процесті ұйымдастыруды өзімізге аламыз — жеткізушілерді іздеу мен шарттарды келісуден бастап өнімді тексеру мен жеткізуге дейін. Түрлі тараптармен көптеген келіссөздердің орнына сіз бір байланыс нүктесін аласыз.',
                    'We act as a purchasing and supply organizer, not as a manufacturer. We take on the organization of the process — from finding suppliers and agreeing terms to inspecting products and delivery. You get a single point of contact instead of many negotiations with different parties.')},
         {'type': 'why'},
         {'type': 'checklist', 'title': FOR_WHOM_T, 'items': FOR_WHOM},
         {'type': 'steps', 'compact': True, 'link': True},
         {'type': 'cta'},
     ]},

    # ------------------------------------------------------------ КАК РАБОТАЕМ
    {'path': 'how-it-works/',
     'title': T('Как мы работаем: этапы поставки из Китая | PROVANTRA', 'Қалай жұмыс істейміз: Қытайдан жеткізу кезеңдері | PROVANTRA', 'How we work: stages of supply from China | PROVANTRA'),
     'desc': T('Этапы работы PROVANTRA: заявка, подбор поставщика или завода, образцы, договор, производство, контроль качества и доставка.',
               'PROVANTRA жұмыс кезеңдері: өтінім, жеткізушіні немесе зауытты іріктеу, үлгілер, шарт, өндіріс, сапаны бақылау және жеткізу.',
               'PROVANTRA work stages: request, supplier or factory selection, samples, contract, production, quality control and delivery.'),
     'crumbs': [(None, MAIN_NAV[3][1])],
     'sections': [
         {'type': 'hero', 'eyebrow': T('Процесс', 'Процесс', 'Process'), 'icon': 'route',
          'h1': STEPS_TITLE, 'lead': STEPS_LEAD},
         {'type': 'steps', 'title': T('Этапы', 'Кезеңдер', 'Stages'), 'big': True},
         {'type': 'qc'},
         {'type': 'oem'},
         {'type': 'faq', 'items': FAQ_COMMON},
         {'type': 'cta'},
     ]},

    # ------------------------------------------------------------ КОНТАКТЫ
    {'path': 'contacts/',
     'title': T('Контакты PROVANTRA — Алматы | PROVANTRA', 'PROVANTRA байланыстары — Алматы | PROVANTRA', 'PROVANTRA contacts — Almaty | PROVANTRA'),
     'desc': T('Контакты PROVANTRA: Алматы, телефон +7 (707) 425-61-00, info@provantrab2b.kz, WhatsApp.',
               'PROVANTRA байланыстары: Алматы, телефон +7 (707) 425-61-00, info@provantrab2b.kz, WhatsApp.',
               'PROVANTRA contacts: Almaty, phone +7 (707) 425-61-00, info@provantrab2b.kz, WhatsApp.'),
     'crumbs': [(None, UI['nav_contacts'])],
     'sections': [
         {'type': 'hero', 'eyebrow': UI['nav_contacts'], 'icon': 'phone',
          'h1': UI['nav_contacts'],
          'lead': T('Свяжитесь с нами любым удобным способом.', 'Бізбен өзіңізге ыңғайлы кез келген тәсілмен байланысыңыз.', 'Contact us in any way that suits you.'),
          'no_aside': True},
         {'type': 'contacts'},
     ]},

    # ------------------------------------------------------------ ОТРАСЛИ
    {'path': 'industries/',
     'title': T('Отраслевые решения для поставок из Китая | PROVANTRA', 'Қытайдан жеткізілімге арналған салалық шешімдер | PROVANTRA', 'Industry solutions for supply from China | PROVANTRA'),
     'desc': T('Поставки из Китая для строительства, образования, ритейла, HoReCa, e-commerce и производства.',
               'Құрылысқа, білім беруге, бөлшек саудаға, HoReCa, e-commerce және өндіріске Қытайдан жеткізілім.',
               'Supply from China for construction, education, retail, HoReCa, e-commerce and manufacturing.'),
     'crumbs': [(None, T('Отраслевые решения PROVANTRA', 'PROVANTRA салалық шешімдері', 'PROVANTRA industry solutions'))],
     'sections': [
         {'type': 'hero', 'eyebrow': UI['nav_industries'], 'icon': 'factory',
          'h1': T('Отраслевые решения PROVANTRA', 'PROVANTRA салалық шешімдері', 'PROVANTRA industry solutions'),
          'lead': T('Выберите свою отрасль, чтобы узнать, какие товары мы поставляем.', 'Қандай тауарлар жеткізетінімізді білу үшін салаңызды таңдаңыз.', 'Choose your industry to see what we supply.')},
         {'type': 'industries', 'title': UI['nav_industries'], 'big': True},
         {'type': 'oem'},
         {'type': 'cta'},
     ]},

    # ------------------------------------------------------------ ПОСАДОЧНАЯ
    {'path': 'china-supply-kazakhstan/', 'landing': True,
     'title': T('Организация B2B-поставок из Китая в Казахстан | PROVANTRA', 'Қытайдан Қазақстанға B2B жеткізілімдерін ұйымдастыру | PROVANTRA', 'B2B supply from China to Kazakhstan | PROVANTRA'),
     'desc': T('PROVANTRA организует B2B-поставки из Китая в Казахстан: поиск производителей, подбор товаров, закупку, контроль качества и доставку для бизнеса.',
               'PROVANTRA Қытайдан Қазақстанға B2B жеткізілімдерін ұйымдастырады: өндірушілерді іздеу, тауар іріктеу, сатып алу, сапаны бақылау және бизнеске жеткізу.',
               'PROVANTRA organizes B2B supply from China to Kazakhstan: manufacturer search, product selection, purchasing, quality control and delivery for business.'),
     'crumbs': [(None, T('Поставки из Китая в Казахстан', 'Қытайдан Қазақстанға жеткізілім', 'Supply from China to Kazakhstan'))],
     'sections': [
         {'type': 'hero', 'eyebrow': T('PROVANTRA B2B Sourcing & Supply', 'PROVANTRA B2B Sourcing & Supply', 'PROVANTRA B2B Sourcing & Supply'), 'icon': 'globe',
          'h1': T('Поставки из Китая в Казахстан', 'Қытайдан Қазақстанға жеткізілім', 'Supply from China to Kazakhstan'),
          'h1_gold': T('для бизнеса', 'бизнес үшін', 'for business'),
          'lead': T('PROVANTRA помогает компаниям организовать закупки и B2B-поставки из Китая: находим производителей, подбираем товары, согласуем образцы, организуем проверку качества и доставку. Мы работаем как организатор закупок и поставок, а не как производитель.',
                    'PROVANTRA компанияларға Қытайдан сатып алу мен B2B жеткізілімдерді ұйымдастыруға көмектеседі: өндірушілерді табамыз, тауарларды іріктейміз, үлгілерді келісеміз, сапаны тексеруді және жеткізуді ұйымдастырамыз. Біз өндіруші емеспіз — сатып алу мен жеткізілімді ұйымдастырушымыз.',
                    'PROVANTRA helps companies organize purchasing and B2B supply from China: we find manufacturers, select products, approve samples, arrange quality checks and delivery. We act as a purchasing and supply organizer, not as a manufacturer.'),
          'cta_label': FORM['submit']},
         {'type': 'prose', 'title': T('Как PROVANTRA помогает компаниям закупать товары из Китая', 'PROVANTRA компанияларға Қытайдан тауар сатып алуға қалай көмектеседі', 'How PROVANTRA helps companies buy goods from China'),
          'paras': [
              T('Закупки из Китая требуют времени, проверенных контактов и контроля на каждом этапе. Мы берём на себя организацию процесса: от поиска поставщиков и согласования условий до проверки продукции и доставки. Вы получаете единую точку контакта вместо множества переговоров с разными сторонами.',
                'Қытайдан сатып алу уақытты, сенімді байланыстарды және әр кезеңде бақылауды талап етеді. Процесті ұйымдастыруды өзімізге аламыз: жеткізушілерді іздеу мен шарттарды келісуден бастап өнімді тексеру мен жеткізуге дейін. Түрлі тараптармен көптеген келіссөздердің орнына сіз бір байланыс нүктесін аласыз.',
                'Buying from China takes time, reliable contacts and control at every stage. We take on the organization of the process: from finding suppliers and agreeing terms to inspecting products and delivery. You get a single point of contact instead of many negotiations with different parties.'),
              T('Подходим как для разовых, так и для регулярных закупок. Оптовые закупки из Китая для бизнеса мы организуем под конкретную задачу: условия зависят от товара, объёма и требований проекта.',
                'Бір реттік те, тұрақты сатып алуларға да сай келеміз. Бизнеске арналған Қытайдан көтерме сатып алуларды нақты тапсырмаға қарай ұйымдастырамыз: шарттар тауарға, көлемге және жобаның талаптарына байланысты.',
                'We suit both one-off and regular purchases. We organize wholesale purchasing from China for each specific task: terms depend on the product, volume and project requirements.'),
          ]},
         {'type': 'cards', 'title': T('Что мы можем организовать', 'Біз нені ұйымдастыра аламыз', 'What we can organize'), 'cols': 3,
          'items': [
              ('search', T('Поиск производителей и поставщиков', 'Өндірушілер мен жеткізушілерді іздеу', 'Finding manufacturers and suppliers'), T('Находим производителей и поставщиков в Китае под требования вашей компании и запрашиваем предложения.', 'Компанияңыздың талаптарына сай Қытайдағы өндірушілер мен жеткізушілерді тауып, ұсыныстар сұраймыз.', "We find manufacturers and suppliers in China that meet your company's requirements and request offers.")),
              ('target', T('Подбор продукции', 'Өнімді іріктеу', 'Product selection'), T('Подбираем товары под ваш запрос, бюджет и задачу, а не предлагаем готовый каталог.', 'Дайын каталог ұсынбаймыз, тауарларды сұранысыңызға, бюджетіңізге және міндетіңізге қарай іріктейміз.', 'We select products for your request, budget and task instead of offering a ready-made catalog.')),
              ('cart', T('Закупка товаров', 'Тауарларды сатып алу', 'Purchasing goods'), T('Взаимодействуем с поставщиками, согласовываем характеристики, стоимость и условия поставки.', 'Жеткізушілермен жұмыс істеп, сипаттамаларды, құнды және жеткізу шарттарын келісеміз.', 'We work with suppliers and agree on specifications, cost and delivery terms.')),
              ('shield', T('Контроль качества', 'Сапаны бақылау', 'Quality control'), T('Организуем проверку образцов и продукции в Китае, при необходимости силами нашего сотрудника на месте.', 'Үлгілер мен өнімді Қытайда тексеруді ұйымдастырамыз, қажет болса — жергілікті қызметкеріміздің күшімен.', 'We organize inspection of samples and products in China, if needed by our own on-site employee.')),
              ('truck', T('Доставка в Казахстан', 'Қазақстанға жеткізу', 'Delivery to Kazakhstan'), T('Организуем доставку из Китая в Казахстан, Алматы и регионы с привлечением логистических партнёров и сопровождаем таможенное оформление.', 'Логистикалық серіктестерді тарта отырып, Қытайдан Қазақстанға, Алматыға және өңірлерге жеткізуді ұйымдастырамыз және кедендік ресімдеуді сүйемелдейміз.', 'We organize delivery from China to Kazakhstan, Almaty and the regions with logistics partners and support customs clearance.')),
              ('gift', T('Мерч и продукция с логотипом', 'Мерч және логотипі бар өнім', 'Merch and logo products'), T('Организуем производство корпоративного мерча и промопродукции с логотипом заказчика.', 'Тапсырыс берушінің логотипімен корпоративтік мерч пен промо-өнім өндірісін ұйымдастырамыз.', "We organize production of corporate merch and promo products with the client's logo."), '#merch'),
          ]},
         {'type': 'numbered', 'title': T('Как проходит сотрудничество', 'Ынтымақтастық қалай өтеді', 'How cooperation works'),
          'lead': T('Ниже типовая последовательность. Для каждого заказа она может отличаться: этапы и условия зависят от товара и особенностей проекта.',
                    'Төменде үлгілік реттілік берілген. Әр тапсырыс үшін ол өзгеше болуы мүмкін: кезеңдер мен шарттар тауарға және жобаның ерекшеліктеріне байланысты.',
                    'Below is a typical sequence. It may differ for each order: stages and terms depend on the product and project specifics.'),
          'items': [
              ('inbox', T('Запрос', 'Сұраныс', 'Request'), T('Вы описываете, что нужно: товар, объём, требования и сроки.', 'Сізге не керек екенін сипаттайсыз: тауар, көлем, талаптар мен мерзімдер.', 'You describe what you need: product, volume, requirements and timeline.')),
              ('search', T('Подбор вариантов', 'Нұсқаларды іріктеу', 'Selecting options'), T('Мы изучаем требования и подбираем подходящих производителей и товары.', 'Талаптарды зерделеп, қолайлы өндірушілер мен тауарларды іріктейміз.', 'We study the requirements and select suitable manufacturers and products.')),
              ('file', T('Согласование', 'Келісу', 'Approval'), T('Согласовываются продукция, образцы и условия закупки.', 'Өнім, үлгілер және сатып алу шарттары келісіледі.', 'Products, samples and purchasing terms are agreed.')),
              ('cart', T('Закупка', 'Сатып алу', 'Purchasing'), T('Организуем закупку основной партии.', 'Негізгі партияны сатып алуды ұйымдастырамыз.', 'We organize the purchase of the main batch.')),
              ('shield', T('Проверка качества', 'Сапаны тексеру', 'Quality check'), T('При необходимости организуется проверка качества в Китае.', 'Қажет болса, Қытайда сапаны тексеру ұйымдастырылады.', 'If needed, a quality check is organized in China.')),
              ('truck', T('Доставка', 'Жеткізу', 'Delivery'), T('Организуем доставку в Казахстан.', 'Қазақстанға жеткізуді ұйымдастырамыз.', 'We organize delivery to Kazakhstan.')),
          ]},
         {'type': 'qc'},
         {'type': 'prose', 'title': T('Доставка товаров из Китая в Казахстан', 'Қытайдан Қазақстанға тауар жеткізу', 'Delivery of goods from China to Kazakhstan'), 'alt': True,
          'paras': [
              T('Мы организуем доставку в Казахстан, включая Алматы и другие регионы, и привлекаем для этого логистических партнёров. Сопровождаем таможенное оформление и помогаем заранее оценить логистические и таможенные расходы. Один из возможных маршрутов: Китай, КПП Хоргос, Алматы. Вариант подбирается под конкретный заказ.',
                'Қазақстанға, соның ішінде Алматыға және басқа өңірлерге жеткізуді ұйымдастырамыз және бұл үшін логистикалық серіктестерді тартамыз. Кедендік ресімдеуді сүйемелдеп, логистикалық және кедендік шығындарды алдын ала бағалауға көмектесеміз. Мүмкін бағыттардың бірі: Қытай — Қорғас өткізу пункті — Алматы. Нұсқа нақты тапсырысқа қарай таңдалады.',
                'We organize delivery to Kazakhstan, including Almaty and other regions, using logistics partners. We support customs clearance and help estimate logistics and customs costs in advance. One possible route: China — Khorgos border crossing — Almaty. The option is chosen for each specific order.'),
          ],
          'link': ('#route', T('Схема маршрута на главной', 'Басты беттегі бағыт сызбасы', 'Route map on the home page'))},
         {'type': 'checklist', 'title': FOR_WHOM_T, 'items': FOR_WHOM},
         {'type': 'why'},
         {'type': 'faq', 'items': FAQ_FULL},
         {'type': 'cta', 'form': True},
     ]},
] + [industry_page(i) for i in INDUSTRIES]

from services import SERVICE_PAGES  # noqa: E402
PAGES += SERVICE_PAGES

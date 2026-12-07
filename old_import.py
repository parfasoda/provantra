# -*- coding: utf-8 -*-
"""Разовый перенос текстов старых страниц услуг (репозиторий parfasoda/provantra)
в services_old.json. Дизайн берётся новый, тексты — без изменений.
Запуск: python3 old_import.py /путь/к/клону/provantra
"""
import json, os, re, sys
from bs4 import BeautifulSoup, Tag

SLUGS = ['', 'china-sourcing', 'wholesale-supply', 'oem-private-label', 'corporate-gifts',
         'branded-products', 'china-logistics', 'quality-control', 'customs-certification']
PRE = {'ru': '', 'kk': 'kk/', 'en': 'en/'}


def txt(el):
    return re.sub(r'\s+', ' ', el.get_text(' ', strip=True)).replace(' .', '.').replace(' ,', ',').strip()


def parse(path):
    s = BeautifulSoup(open(path, encoding='utf-8').read(), 'lxml')
    page = {'title': txt(s.title), 'desc': s.find('meta', attrs={'name': 'description'})['content'].strip(),
            'sections': []}
    for sec in s.find('main').find_all('section', recursive=False):
        h1 = sec.find('h1')
        if h1:
            nav = sec.find('nav')
            page['crumb'] = txt(nav.find_all('span')[-1]) if nav and nav.find('span') else txt(h1)
            ps = [p for p in sec.find_all('p')]
            page['eyebrow'] = txt(h1.find_previous_sibling('p')) if h1.find_previous_sibling('p') else ''
            page['h1'] = txt(h1)
            page['lead'] = txt(h1.find_next_sibling('p'))
            continue
        if sec.find('details'):
            items = [(txt(d.find('summary')).rstrip('+').strip(), txt(d.find('p'))) for d in sec.find_all('details')]
            page['sections'].append({'kind': 'faq', 'title': txt(sec.find('h2')), 'items': items})
            continue
        if sec.find('ul') and '▸' in sec.get_text():
            page['sections'].append({'kind': 'oem'})
            continue
        if not sec.find('h2'):
            links = [(a['href'], txt(a)) for a in sec.find_all('a')]
            page['sections'].append({'kind': 'also', 'title': txt(sec.find('p')), 'links': links})
            continue
        h2 = sec.find('h2')
        items = []
        for h3 in sec.find_all('h3'):
            p = h3.find_next_sibling('p')
            a = h3.find_parent('a') or (h3.find_next_sibling('a'))
            items.append({'t': txt(h3), 'p': txt(p) if p else '', 'href': a['href'] if a and a.has_attr('href') else None})
        # абзацы вне карточек (примечания под сеткой)
        notes = []
        for p in sec.find_all('p'):
            if p.find_parent(lambda t: isinstance(t, Tag) and t.find('h3', recursive=False) is not None):
                continue
            if p.find_previous_sibling('h3') or p.find_parent('a'):
                continue
            a = p.find('a')
            if a:
                full = txt(p); at = txt(a)
                i = full.find(at)
                notes.append({'pre': full[:i].rstrip(), 'link': at, 'href': a['href'], 'post': full[i + len(at):].lstrip()})
            else:
                notes.append({'text': txt(p)})
        page['sections'].append({'kind': 'cards', 'title': txt(h2), 'items': items, 'notes': notes})
    return page


def merge(vals):
    """{'ru': x, 'kk': y, 'en': z} для строк, рекурсивно для списков/словарей одинаковой формы."""
    a = vals['ru']
    if isinstance(a, str):
        return {L: vals[L] for L in vals}
    if a is None or isinstance(a, (int, float, bool)):
        return a
    if isinstance(a, (list, tuple)):
        return [merge({L: vals[L][i] for L in vals}) for i in range(len(a))]
    if isinstance(a, dict):
        out = {}
        for k in a:
            if k in ('kind', 'href'):
                out[k] = a[k]
            else:
                out[k] = merge({L: vals[L][k] for L in vals})
        return out
    raise TypeError(type(a))


def main(repo):
    data = {}
    for slug in SLUGS:
        per = {}
        for L, pre in PRE.items():
            rel = os.path.join(pre + 'services', slug, 'index.html') if slug else os.path.join(pre + 'services', 'index.html')
            per[L] = parse(os.path.join(repo, rel))
        data[slug or 'hub'] = merge(per)
        # ссылки в "Смотрите также" должны совпадать по всем языкам (без префикса)
    json.dump(data, open('services_old.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    print('ok', list(data))


if __name__ == '__main__':
    main(sys.argv[1] if len(sys.argv) > 1 else '/home/claude/parfasoda/provantra')

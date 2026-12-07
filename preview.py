# -*- coding: utf-8 -*-
"""Один HTML-файл для просмотра всего сайта (все страницы на трёх языках, без отправки форм и аналитики)."""
import base64, glob, html as H, json, os, re

ROOT = 'site'
LOGO = 'data:image/png;base64,' + base64.b64encode(open('img/logo.png', 'rb').read()).decode()
FAV = 'data:image/png;base64,' + base64.b64encode(open('img/favicon.png', 'rb').read()).decode()
css = open('static/pv.css', encoding='utf-8').read()
js = open('static/pv.js', encoding='utf-8').read()

tpls = []
IMGS = {}
for f in sorted(glob.glob(ROOT + '/**/index.html', recursive=True)):
    d = os.path.dirname(os.path.relpath(f, ROOT))
    path = '/' if d in ('', '.') else '/' + d + '/'
    s = open(f, encoding='utf-8').read()
    title = H.unescape(re.search(r'<title>(.*?)</title>', s).group(1))
    lang = re.search(r'<html lang="(\w+)"', s).group(1)
    body = s[s.index('<body>') + 6: s.index('<script src="/assets/v2/pv.js')]
    body = body.replace('/assets/v2/logo.png', '{{LOGO}}')
    # остальные картинки из assets/v2 (логотипы партнёров и т.п.): метка {{IMG:имя}}, данные хранятся один раз
    for img_path in set(re.findall(r'/assets/v2/[A-Za-z0-9@._-]+\.(?:png|jpg|jpeg|webp|svg)', body)):
        name = img_path.rsplit('/', 1)[1]
        if name not in IMGS:
            data = open(ROOT + img_path, 'rb').read()
            mime = 'image/svg+xml' if name.endswith('.svg') else 'image/' + name.rsplit('.', 1)[1].replace('jpg', 'jpeg')
            IMGS[name] = 'data:%s;base64,%s' % (mime, base64.b64encode(data).decode())
        body = body.replace(img_path, '{{IMG:' + name + '}}')
    meta = H.escape(json.dumps({'t': title, 'l': lang}, ensure_ascii=False), quote=True)
    tpls.append(f'<template id="p:{path}" data-meta="{meta}">{body}</template>')

router = r'''
(function(){
  var LOGO = %s;
  var IMGS = %s;
  var d = document;
  function note(msg){
    var n = d.getElementById('pv-note'); if(!n){ n = d.createElement('div'); n.id='pv-note'; d.body.appendChild(n); }
    n.textContent = msg; n.classList.add('show'); clearTimeout(n._t); n._t = setTimeout(function(){ n.classList.remove('show'); }, 3200);
  }
  function badge(){
    var b = d.createElement('div'); b.id = 'pv-badge';
    b.textContent = 'Предпросмотр · формы не отправляются';
    d.body.appendChild(b);
  }
  function render(path, hash){
    var t = d.getElementById('p:' + path); if(!t) return false;
    var m = JSON.parse(t.getAttribute('data-meta'));
    d.title = m.t; d.documentElement.lang = m.l;
    d.body.className = '';
    d.body.innerHTML = t.innerHTML.split('{{LOGO}}').join(LOGO).replace(/\{\{IMG:([^}]+)\}\}/g, function(_, n){ return IMGS[n] || ''; });
    badge();
    window.scrollTo(0, 0);
    if (window.PV_INIT) window.PV_INIT();
    if (hash){ var el = d.getElementById(hash); if (el) setTimeout(function(){ el.scrollIntoView(); }, 30); }
    return true;
  }
  d.addEventListener('click', function(e){
    var a = e.target.closest && e.target.closest('a[href]'); if(!a) return;
    var href = a.getAttribute('href');
    if (href.charAt(0) === '/') {
      e.preventDefault();
      var parts = href.split('#');
      if (!render(parts[0], parts[1])) note('Эта страница в предпросмотр не входит.');
    } else if (href.length > 1 && href.charAt(0) === '#' && !a.hasAttribute('data-privacy')) {
      var el = d.getElementById(href.slice(1));
      if (el) { e.preventDefault(); el.scrollIntoView({behavior:'smooth'}); }
    }
  }, true);
  d.addEventListener('DOMContentLoaded', function(){ render('/'); });
})();
''' % (json.dumps(LOGO), json.dumps(IMGS))

extra_css = '''
#pv-badge{position:fixed;left:12px;top:calc(var(--hdr) + 10px);z-index:58;padding:6px 10px;border-radius:8px;background:rgba(29,78,216,.92);color:#fff;font:700 11px/1.2 var(--font);letter-spacing:.02em;pointer-events:none}
#pv-note{position:fixed;left:50%;bottom:96px;z-index:120;transform:translate(-50%,20px);max-width:min(92vw,520px);padding:12px 16px;border-radius:12px;background:#0d1b33;border:1px solid var(--gold-b);color:#fff;font:500 14px/1.45 var(--font);opacity:0;transition:.25s;pointer-events:none;text-align:center}
#pv-note.show{opacity:1;transform:translate(-50%,0)}
'''

out = f'''<!DOCTYPE html>
<html lang="ru" class="js" data-preview="1" data-api="">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<meta name="robots" content="noindex">
<title>PROVANTRA — предпросмотр</title>
<link rel="icon" type="image/png" href="{FAV}">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Montserrat:wght@400;500;600;700;800&display=swap">
<style>{css}{extra_css}</style>
{"".join(tpls)}
<script>{js}</script>
<script>{router}</script>
</head>
<body></body>
</html>
'''
open('provantra-preview.html', 'w', encoding='utf-8').write(out)
print('templates:', len(tpls), 'size KB:', len(out.encode()) // 1024)

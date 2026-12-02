/* PROVANTRA — интерфейс: меню, окна, формы заявки, анимации. */
(function () {
  'use strict';
  var d = document, html = d.documentElement;
  window.PV_OK = true;
  function $(id) { return d.getElementById(id); }

  /* шапка при прокрутке */
  function onScroll() { var h = d.querySelector('.hdr'); if (h) h.classList.toggle('is-scrolled', window.scrollY > 8); }
  window.addEventListener('scroll', onScroll, { passive: true });

  /* мобильное меню */
  function setMenu(open) {
    var b = $('burger'), m = $('mmenu');
    if (!b || !m) return;
    m.hidden = !open;
    b.setAttribute('aria-expanded', String(open));
    b.querySelector('use').setAttribute('href', open ? '#i-x' : '#i-menu');
    lockScroll();
  }
  window.addEventListener('resize', function () { var m = $('mmenu'); if (window.innerWidth >= 1300 && m && !m.hidden) setMenu(false); });

  /* блокировка прокрутки, пока открыто меню или окно */
  function lockScroll() {
    var m = $('mmenu');
    var any = (m && !m.hidden) || d.querySelector('.modal.open');
    d.body.classList.toggle('no-scroll', !!any);
  }

  /* модальные окна */
  var lastFocus = [];
  function openModal(id) {
    var m = $(id); if (!m || m.classList.contains('open')) return;
    lastFocus.push(d.activeElement);
    m.classList.add('open'); m.setAttribute('aria-hidden', 'false');
    var mm = $('mmenu'); if (mm && !mm.hidden) setMenu(false);
    lockScroll();
    setTimeout(function () {
      var f = m.querySelector('[data-autofocus]') || m.querySelector('input,button,textarea,[tabindex]');
      if (f) f.focus({ preventScroll: true });
    }, 60);
  }
  function closeModal(m) {
    if (!m || !m.classList.contains('open')) return;
    m.classList.remove('open'); m.setAttribute('aria-hidden', 'true');
    lockScroll();
    if (m.id === 'privacy' && location.hash === '#privacy') {
      try { history.replaceState(null, '', location.pathname + location.search); } catch (e) {}
    }
    var f = lastFocus.pop(); if (f && f.focus && d.contains(f)) f.focus({ preventScroll: true });
  }
  function topModal() { var o = d.querySelectorAll('.modal.open'); return o[o.length - 1]; }

  d.addEventListener('click', function (e) {
    var t;
    if ((t = e.target.closest('#burger'))) { var m = $('mmenu'); setMenu(m && m.hidden); return; }
    if ((t = e.target.closest('[data-rfq]'))) {
      e.preventDefault();
      var field = d.querySelector('#rfq [name="product"]');
      var v = t.getAttribute('data-rfq');
      if (field && v) field.value = v;
      openModal('rfq'); return;
    }
    if ((t = e.target.closest('[data-privacy]'))) { e.preventDefault(); openModal('privacy'); return; }
    if ((t = e.target.closest('[data-close]'))) { closeModal(t.closest('.modal')); return; }
    if (e.target.classList && e.target.classList.contains('modal')) { closeModal(e.target); return; }
    if ((t = e.target.closest('#mmenu a'))) { setMenu(false); }
    if ((t = e.target.closest('.langs a'))) { try { localStorage.setItem('pv_lang', t.getAttribute('hreflang')); } catch (err) {} }
  });

  d.addEventListener('keydown', function (e) {
    var m = topModal(), mm = $('mmenu');
    if (e.key === 'Escape') {
      if (m) closeModal(m); else if (mm && !mm.hidden) { setMenu(false); $('burger').focus(); }
      return;
    }
    if (e.key === 'Tab' && m) { /* фокус не уходит за пределы окна */
      var f = m.querySelectorAll('a[href],button:not([disabled]),input,textarea,[tabindex]:not([tabindex="-1"])');
      if (!f.length) return;
      var first = f[0], last = f[f.length - 1];
      if (e.shiftKey && d.activeElement === first) { e.preventDefault(); last.focus(); }
      else if (!e.shiftKey && d.activeElement === last) { e.preventDefault(); first.focus(); }
    }
  });

  /* прямая ссылка на политику: /#privacy */
  function checkHash() { if (location.hash === '#privacy') openModal('privacy'); }
  window.addEventListener('hashchange', checkHash);

  /* отправка заявки — тот же формат данных, что и раньше (Cloudflare Worker) */
  function val(f, n) { var el = f.querySelector('[name="' + n + '"]'); return el ? el.value.trim() : ''; }
  function send(payload) {
    if (html.hasAttribute('data-preview')) { /* предпросмотр: ничего не отправляем */
      return new Promise(function (r) { setTimeout(function () { r(true); }, 700); });
    }
    var ctrl = window.AbortController ? new AbortController() : null;
    var timer = ctrl ? setTimeout(function () { ctrl.abort(); }, 20000) : null;
    return fetch(html.getAttribute('data-api'), { method: 'POST', headers: { 'Content-Type': 'application/json' }, body: JSON.stringify(payload), signal: ctrl ? ctrl.signal : undefined })
      .then(function (res) { return res.json().catch(function () { return null; }).then(function (data) { return !!(res.ok && data && data.success === true); }); })
      .catch(function (e2) { console.error('[RFQ]', e2); return false; })
      .then(function (ok) { if (timer) clearTimeout(timer); return ok; });
  }
  d.addEventListener('submit', function (e) {
    var form = e.target.closest && e.target.closest('form.rfq-form');
    if (!form) return;
    e.preventDefault();
    if (form.getAttribute('aria-busy') === 'true') return;
    if (!form.checkValidity()) { form.classList.add('was-validated'); form.reportValidity(); return; }
    var btn = form.querySelector('button[type="submit"]');
    var label = btn.querySelector('span');
    var err = form.querySelector('.form__err');
    var name = val(form, 'name');
    var payload = {
      company: val(form, 'company') || name,
      name: name,
      phone: val(form, 'phone'),
      email: val(form, 'email'),
      product: val(form, 'product'),
      quantity: val(form, 'quantity'),
      comment: val(form, 'comment')
    };
    form.setAttribute('aria-busy', 'true'); err.hidden = true;
    var old = label.textContent;
    btn.disabled = true;
    label.textContent = form.getAttribute('data-sending');
    btn.insertAdjacentHTML('afterbegin', '<span class="spin" aria-hidden="true"></span>');
    send(payload).then(function (ok) {
      form.removeAttribute('aria-busy'); btn.disabled = false;
      label.textContent = old;
      var sp = btn.querySelector('.spin'); if (sp) sp.remove();
      if (ok) {
        form.reset(); form.classList.remove('was-validated');
        if (window.gtag) window.gtag('event', 'generate_lead', { form_location: form.getAttribute('data-place') || 'site', language: html.lang });
        closeModal(form.closest('.modal'));
        openModal('rfq-ok');
      } else {
        err.textContent = form.getAttribute('data-error');
        err.hidden = false;
      }
    });
  });

  /* плавное появление блоков */
  function initReveal() {
    var rv = d.querySelectorAll('.rv');
    if ('IntersectionObserver' in window) {
      var io = new IntersectionObserver(function (es) {
        es.forEach(function (en) { if (en.isIntersecting) { en.target.classList.add('in'); io.unobserve(en.target); } });
      }, { threshold: 0.12, rootMargin: '0px 0px -40px 0px' });
      rv.forEach(function (el) { io.observe(el); });
    } else { rv.forEach(function (el) { el.classList.add('in'); }); }
  }

  /* запуск; повторно вызывается при смене страницы в файле предпросмотра */
  window.PV_INIT = function () { lastFocus = []; onScroll(); initReveal(); checkHash(); lockScroll(); };
  if (d.readyState === 'loading') d.addEventListener('DOMContentLoaded', window.PV_INIT); else window.PV_INIT();
})();

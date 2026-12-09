/* Kayeli's King Net — interactions */
(function () {
  'use strict';
  var doc = document.documentElement;
  doc.classList.add('js');
  var reduce = window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  var finePointer = window.matchMedia('(hover: hover) and (pointer: fine)').matches;
  var $ = function (s, c) { return (c || document).querySelector(s); };
  var $$ = function (s, c) { return Array.prototype.slice.call((c || document).querySelectorAll(s)); };

  /* ---------- Header, progress, back-to-top, parallax (one rAF loop) ---------- */
  var header = $('.site-header');
  var bar = $('.progress span');
  var toTop = $('.to-top');
  var fab = $('.fab-call');
  var parallax = $$('[data-parallax]');
  var timeline = $('.timeline');
  var ticking = false;

  function onScroll() {
    var y = window.scrollY;
    var h = doc.scrollHeight - window.innerHeight;
    if (header) header.classList.toggle('scrolled', y > 30);
    if (bar) bar.style.transform = 'scaleX(' + (h > 0 ? y / h : 0) + ')';
    if (toTop) toTop.classList.toggle('show', y > 900);
    if (fab) fab.classList.toggle('show', y > 500);
    if (!reduce) {
      parallax.forEach(function (el) {
        var r = el.parentElement.getBoundingClientRect();
        if (r.bottom < 0 || r.top > window.innerHeight) return;
        var speed = parseFloat(el.getAttribute('data-parallax')) || 0.15;
        var off = (r.top + r.height / 2 - window.innerHeight / 2) * speed;
        el.style.transform = 'translate3d(0,' + off.toFixed(1) + 'px,0)';
      });
    }
    if (timeline) {
      var tr = timeline.getBoundingClientRect();
      var p = Math.min(1, Math.max(0, (window.innerHeight * 0.75 - tr.top) / (tr.height + window.innerHeight * 0.2)));
      timeline.style.setProperty('--p', p.toFixed(3));
      var line = $('.timeline-line span', timeline);
      if (line) line.style.transform = 'scaleX(' + p + ')';
      $$('.tl-step', timeline).forEach(function (s, i, all) {
        s.classList.toggle('lit', p >= (i / (all.length - 1 || 1)) - 0.02);
      });
    }
    ticking = false;
  }
  window.addEventListener('scroll', function () {
    if (!ticking) { ticking = true; requestAnimationFrame(onScroll); }
  }, { passive: true });
  window.addEventListener('resize', onScroll);
  onScroll();
  if (toTop) toTop.addEventListener('click', function () { window.scrollTo({ top: 0, behavior: reduce ? 'auto' : 'smooth' }); });

  /* ---------- Mobile nav ---------- */
  var toggle = $('.nav-toggle');
  var nav = $('#nav');
  function setNav(open) {
    nav.classList.toggle('open', open);
    toggle.setAttribute('aria-expanded', open ? 'true' : 'false');
    toggle.setAttribute('aria-label', open ? 'Fermer le menu' : 'Ouvrir le menu');
    document.body.style.overflow = open ? 'hidden' : '';
  }
  if (toggle && nav) {
    toggle.addEventListener('click', function () { setNav(!nav.classList.contains('open')); });
    $$('a', nav).forEach(function (a) { a.addEventListener('click', function () { setNav(false); }); });
    document.addEventListener('keydown', function (e) {
      if (e.key === 'Escape' && nav.classList.contains('open')) { setNav(false); toggle.focus(); }
    });
    window.addEventListener('resize', function () { if (window.innerWidth > 980 && nav.classList.contains('open')) setNav(false); });
  }

  /* ---------- Reveal on scroll ---------- */
  var revealEls = $$('.reveal, .reveal-img');
  if ('IntersectionObserver' in window && !reduce) {
    var io = new IntersectionObserver(function (entries) {
      entries.forEach(function (en) {
        if (en.isIntersecting) { en.target.classList.add('in'); io.unobserve(en.target); }
      });
    }, { threshold: 0.15, rootMargin: '0px 0px -60px 0px' });
    revealEls.forEach(function (el) { io.observe(el); });
  } else {
    revealEls.forEach(function (el) { el.classList.add('in'); });
  }

  /* ---------- Word-by-word highlight ---------- */
  $$('.split-words').forEach(function (el) {
    var html = el.innerHTML.split(/(<[^>]+>)/);
    el.innerHTML = html.map(function (part) {
      if (part.charAt(0) === '<') return part;
      return part.replace(/(\S+)/g, '<span class="w">$1</span>');
    }).join('');
    var words = $$('.w', el);
    if (reduce) { words.forEach(function (w) { w.classList.add('lit'); }); return; }
    function paint() {
      var r = el.getBoundingClientRect();
      var p = (window.innerHeight * 0.85 - r.top) / (r.height + window.innerHeight * 0.35);
      var n = Math.round(Math.min(1, Math.max(0, p)) * words.length);
      words.forEach(function (w, i) { w.classList.toggle('lit', i < n); });
    }
    window.addEventListener('scroll', function () { requestAnimationFrame(paint); }, { passive: true });
    paint();
  });

  /* ---------- Hero slideshow ---------- */
  var hero = $('.hero');
  if (hero) {
    var slides = $$('.hero-slide', hero);
    var dots = $$('.hero-dots button', hero);
    var cur = 0, timer = null;
    function show(i) {
      slides[cur].classList.remove('active'); dots[cur] && dots[cur].classList.remove('active');
      dots[cur] && dots[cur].setAttribute('aria-current', 'false');
      cur = (i + slides.length) % slides.length;
      slides[cur].classList.add('active');
      if (dots[cur]) { dots[cur].classList.remove('active'); void dots[cur].offsetWidth; dots[cur].classList.add('active'); dots[cur].setAttribute('aria-current', 'true'); }
    }
    function play() { stop(); if (!reduce) timer = setInterval(function () { show(cur + 1); }, 6000); hero.classList.toggle('paused', reduce); }
    function stop() { if (timer) clearInterval(timer); timer = null; }
    dots.forEach(function (d, i) { d.addEventListener('click', function () { show(i); play(); }); });
    document.addEventListener('visibilitychange', function () { document.hidden ? stop() : play(); });
    if (slides.length > 1) play();
  }

  /* ---------- Rotating word ---------- */
  $$('.rotator').forEach(function (r) {
    var items = $$('span', r);
    if (items.length < 2 || reduce) return;
    var i = 0;
    setInterval(function () {
      var prev = items[i];
      prev.classList.remove('on'); prev.classList.add('off');
      setTimeout(function () { prev.classList.remove('off'); }, 650);
      i = (i + 1) % items.length;
      items[i].classList.add('on');
    }, 2400);
  });

  /* ---------- Services explorer ---------- */
  var explorer = $('.explorer');
  if (explorer) {
    var items = $$('.explorer-item', explorer);
    var panels = $$('.stage-panel', explorer);
    var mobile = window.matchMedia('(max-width: 980px)');
    function activate(i) {
      items.forEach(function (it, j) {
        it.classList.toggle('active', i === j);
        var a = it.querySelector('a');
        if (a) a.setAttribute('aria-expanded', i === j ? 'true' : 'false');
      });
      panels.forEach(function (p, j) { p.classList.toggle('active', i === j); });
    }
    items.forEach(function (it, i) {
      var a = it.querySelector('a');
      it.addEventListener('mouseenter', function () { if (!mobile.matches) activate(i); });
      a.addEventListener('focus', function () { if (!mobile.matches) activate(i); });
      a.addEventListener('click', function (e) {
        if (mobile.matches) {
          e.preventDefault();
          activate(it.classList.contains('active') ? -1 : i);
        }
      });
    });
  }

  /* ---------- Audience switch (tabs) ---------- */
  $$('.switch').forEach(function (sw) {
    var tabs = $$('[role="tab"]', sw);
    var pill = $('.pill', sw);
    function movePill(t) {
      if (!pill) return;
      pill.style.width = t.offsetWidth + 'px';
      pill.style.transform = 'translateX(' + t.offsetLeft + 'px)';
    }
    function select(t, focus) {
      tabs.forEach(function (x) {
        var on = x === t;
        x.setAttribute('aria-selected', on ? 'true' : 'false');
        x.tabIndex = on ? 0 : -1;
        var panel = document.getElementById(x.getAttribute('aria-controls'));
        if (panel) {
          panel.hidden = !on;
          if (on) { panel.classList.remove('enter'); void panel.offsetWidth; panel.classList.add('enter'); }
        }
      });
      movePill(t);
      if (focus) t.focus();
    }
    tabs.forEach(function (t, i) {
      t.addEventListener('click', function () { select(t); });
      t.addEventListener('keydown', function (e) {
        if (e.key === 'ArrowRight' || e.key === 'ArrowLeft') {
          e.preventDefault();
          select(tabs[(i + (e.key === 'ArrowRight' ? 1 : tabs.length - 1)) % tabs.length], true);
        }
      });
    });
    var initial = tabs.filter(function (t) { return t.getAttribute('aria-selected') === 'true'; })[0] || tabs[0];
    movePill(initial);
    window.addEventListener('resize', function () { movePill(tabs.filter(function (t) { return t.getAttribute('aria-selected') === 'true'; })[0]); });
    if (document.fonts && document.fonts.ready) document.fonts.ready.then(function () { movePill(initial); });
  });

  /* ---------- Counters ---------- */
  var counters = $$('[data-count]');
  if (counters.length && 'IntersectionObserver' in window) {
    var cio = new IntersectionObserver(function (entries) {
      entries.forEach(function (en) {
        if (!en.isIntersecting) return;
        var el = en.target, end = parseInt(el.getAttribute('data-count'), 10), t0 = null;
        cio.unobserve(el);
        if (reduce) { el.textContent = end; return; }
        function step(t) {
          if (!t0) t0 = t;
          var k = Math.min(1, (t - t0) / 1400);
          el.textContent = Math.round(end * (1 - Math.pow(1 - k, 3)));
          if (k < 1) requestAnimationFrame(step);
        }
        requestAnimationFrame(step);
      });
    }, { threshold: 0.6 });
    counters.forEach(function (c) { cio.observe(c); });
  }

  /* ---------- Tilt + glow cards, magnetic buttons ---------- */
  if (finePointer && !reduce) {
    $$('.feature').forEach(function (card) {
      card.addEventListener('pointermove', function (e) {
        var r = card.getBoundingClientRect();
        var x = (e.clientX - r.left) / r.width, y = (e.clientY - r.top) / r.height;
        card.style.setProperty('--mx', (x * 100) + '%');
        card.style.setProperty('--my', (y * 100) + '%');
        card.style.setProperty('--ry', ((x - 0.5) * 8).toFixed(2) + 'deg');
        card.style.setProperty('--rx', ((0.5 - y) * 8).toFixed(2) + 'deg');
      });
      card.addEventListener('pointerleave', function () {
        card.style.setProperty('--rx', '0deg'); card.style.setProperty('--ry', '0deg');
      });
    });
    $$('.magnetic').forEach(function (b) {
      b.addEventListener('pointermove', function (e) {
        var r = b.getBoundingClientRect();
        b.style.setProperty('--bx', ((e.clientX - r.left - r.width / 2) * 0.18).toFixed(1) + 'px');
        b.style.setProperty('--by', ((e.clientY - r.top - r.height / 2) * 0.3).toFixed(1) + 'px');
      });
      b.addEventListener('pointerleave', function () { b.style.setProperty('--bx', '0px'); b.style.setProperty('--by', '0px'); });
    });
  }

  /* ---------- Services page scrollspy ---------- */
  var sideLinks = $$('.svc-side a[href^="#"]');
  if (sideLinks.length && 'IntersectionObserver' in window) {
    var map = {};
    sideLinks.forEach(function (a) { map[a.getAttribute('href').slice(1)] = a; });
    var sio = new IntersectionObserver(function (entries) {
      entries.forEach(function (en) {
        if (en.isIntersecting) {
          sideLinks.forEach(function (a) { a.classList.remove('current'); });
          var a = map[en.target.id]; if (a) a.classList.add('current');
        }
      });
    }, { rootMargin: '-45% 0px -50% 0px' });
    Object.keys(map).forEach(function (id) { var s = document.getElementById(id); if (s) sio.observe(s); });
  }

  /* ---------- FAQ accordion ---------- */
  $$('.faq-item button').forEach(function (b) {
    b.addEventListener('click', function () {
      var item = b.closest('.faq-item');
      var open = !item.classList.contains('open');
      item.classList.toggle('open', open);
      b.setAttribute('aria-expanded', open ? 'true' : 'false');
    });
  });

  /* ---------- Copy to clipboard ---------- */
  $$('[data-copy]').forEach(function (b) {
    b.addEventListener('click', function () {
      var txt = b.getAttribute('data-copy');
      var label = b.querySelector('span');
      var done = function () {
        b.classList.add('done'); if (label) label.textContent = 'Copié !';
        setTimeout(function () { b.classList.remove('done'); if (label) label.textContent = 'Copier'; }, 1800);
      };
      if (navigator.clipboard) navigator.clipboard.writeText(txt).then(done, function () {});
    });
  });

  /* ---------- Year ---------- */
  $$('[data-year]').forEach(function (el) { el.textContent = new Date().getFullYear(); });

  /* ---------- Forms ---------- */
  function fieldOf(el) { return el.closest('.field'); }
  function validate(scope) {
    var ok = true, first = null;
    $$('[required]', scope).forEach(function (el) {
      var valid;
      if (el.type === 'checkbox' && el.closest('.consent')) valid = el.checked;
      else valid = el.checkValidity();
      var f = fieldOf(el) || el.closest('.consent');
      if (f) f.classList.toggle('invalid', !valid);
      if (!valid) { ok = false; first = first || el; }
    });
    $$('[data-min-checked]', scope).forEach(function (fs) {
      var valid = $$('input:checked', fs).length >= parseInt(fs.getAttribute('data-min-checked'), 10);
      fs.classList.toggle('invalid', !valid);
      if (!valid) { ok = false; first = first || $('input', fs); }
    });
    if (first) first.focus({ preventScroll: false });
    return ok;
  }
  $$('form[data-mailto] input, form[data-mailto] select, form[data-mailto] textarea').forEach(function (el) {
    el.addEventListener('input', function () { var f = fieldOf(el); if (f && f.classList.contains('invalid')) f.classList.remove('invalid'); });
    el.addEventListener('change', function () { var f = fieldOf(el); if (f) f.classList.remove('invalid'); });
  });

  function collect(form) {
    var lines = [];
    $$('[data-label]', form).forEach(function (el) {
      var label = el.getAttribute('data-label'), value;
      if (el.tagName === 'FIELDSET') {
        value = $$('input:checked', el).map(function (i) { return i.getAttribute('data-title') || i.value; }).join(', ');
      } else value = (el.value || '').trim();
      if (value) lines.push([label, value]);
    });
    return lines;
  }

  // Multi-step
  $$('form[data-steps]').forEach(function (form) {
    var panes = $$('.step-pane', form);
    var marks = $$('.stepper li', form);
    var idx = 0;
    var recap = $('[data-recap]', form);
    function go(n) {
      panes[idx].hidden = true;
      idx = n;
      panes[idx].hidden = false;
      panes[idx].classList.remove('enter'); void panes[idx].offsetWidth; panes[idx].classList.add('enter');
      marks.forEach(function (m, i) {
        m.classList.toggle('done', i < idx); m.classList.toggle('current', i === idx);
        if (i === idx) m.setAttribute('aria-current', 'step'); else m.removeAttribute('aria-current');
      });
      if (recap && idx === panes.length - 1) {
        recap.innerHTML = collect(form).map(function (l) {
          return '<dt>' + l[0] + '</dt><dd>' + l[1].replace(/[<>&]/g, function (c) { return { '<': '&lt;', '>': '&gt;', '&': '&amp;' }[c]; }) + '</dd>';
        }).join('');
      }
      var top = form.getBoundingClientRect().top + window.scrollY - 110;
      if (window.scrollY > top) window.scrollTo({ top: top, behavior: reduce ? 'auto' : 'smooth' });
      var h = $('.step-title', panes[idx]); if (h) { h.setAttribute('tabindex', '-1'); h.focus({ preventScroll: true }); }
    }
    $$('[data-next]', form).forEach(function (b) { b.addEventListener('click', function () { if (validate(panes[idx])) go(idx + 1); }); });
    $$('[data-prev]', form).forEach(function (b) { b.addEventListener('click', function () { go(idx - 1); }); });
  });

  // Pre-select service from URL (?service=vitres)
  var pre = new URLSearchParams(window.location.search).get('service');
  if (pre) {
    $$('input[name="services"]').forEach(function (i) { if (i.value === pre) i.checked = true; });
  }

  // Envoi : Web3Forms (e-mail direct) ; en cas d'échec, ouverture de la messagerie (mailto)
  var FALLBACK_HELP = 'Rien ne s\'ouvre ? Appelez-nous au <a href="tel:+33752502490">07 52 50 24 90</a> ou au ' +
    '<a href="tel:+33746368935">07 46 36 89 35</a>, ou écrivez à <a href="mailto:kayelisknet@gmail.com">kayelisknet@gmail.com</a>.';
  function showStatus(form, html, isError) {
    var status = $('.form-status', form);
    if (!status) return;
    status.innerHTML = html;
    status.classList.toggle('error', !!isError);
    status.classList.add('show');
  }
  $$('form[data-mailto]').forEach(function (form) {
    var sending = false;
    form.addEventListener('submit', function (e) {
      e.preventDefault();
      if (sending || !validate(form)) return;
      var subject = form.getAttribute('data-subject') || 'Demande depuis le site';
      var nom = (form.elements.nom && form.elements.nom.value || '').trim();
      if (nom) subject += ' — ' + nom;
      // Champ piège rempli : la demande est signalée, jamais bloquée.
      var trap = form.elements.website;
      var flagged = !!(trap && trap.value.trim() !== '');
      if (flagged) subject = '[A VERIFIER] ' + subject;
      var lines = collect(form);
      var body = lines.map(function (l) { return l[0] + ' : ' + l[1]; }).join('\n') +
        "\n\n— Envoyé depuis le site Kayeli's King Net";

      function viaMailto(intro) {
        window.location.href = 'mailto:' + form.getAttribute('data-mailto') +
          '?subject=' + encodeURIComponent(subject) + '&body=' + encodeURIComponent(body);
        showStatus(form, intro + ' ' + FALLBACK_HELP, true);
      }
      var key = form.getAttribute('data-w3f');
      if (!key || !window.fetch) {
        viaMailto("Votre messagerie s'ouvre avec votre demande préremplie : il ne vous reste qu'à l'envoyer.");
        return;
      }
      var payload = { access_key: key, subject: subject, from_name: "Site Kayeli's King Net", page: location.pathname };
      lines.forEach(function (l) { payload[l[0]] = l[1]; });
      if (flagged) payload['Contrôle anti-robot'] = 'Champ piège rempli : demande à vérifier';
      var email = form.elements.email && form.elements.email.value.trim();
      if (email) payload.replyto = email;

      var btn = $('button[type="submit"]', form);
      var label = btn ? btn.innerHTML : '';
      sending = true;
      if (btn) { btn.disabled = true; btn.textContent = 'Envoi en cours…'; }
      fetch('https://api.web3forms.com/submit', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json', Accept: 'application/json' },
        body: JSON.stringify(payload)
      }).then(function (r) { return r.json().catch(function () { return {}; }); })
        .then(function (res) {
          if (!res || !res.success) throw new Error((res && res.message) || 'Envoi refusé');
          showStatus(form, '<strong>Merci, votre demande a bien été envoyée&nbsp;!</strong> ' +
            'Nous vous recontactons très rapidement. Pour une urgence : <a href="tel:+33752502490">07 52 50 24 90</a> ou ' +
            '<a href="tel:+33746368935">07 46 36 89 35</a>.');
          if (btn) { btn.innerHTML = label; btn.disabled = true; }
        })
        .catch(function () {
          sending = false;
          if (btn) { btn.innerHTML = label; btn.disabled = false; }
          viaMailto("L'envoi automatique n'a pas abouti : votre messagerie s'ouvre avec votre demande préremplie.");
        });
    });
  });
  /* ---------- Choix du numéro à appeler ---------- */
  var sheet = $('#call-sheet');
  var callBtns = $$('[data-call]');
  function setSheet(open, btn) {
    if (!sheet) return;
    sheet.hidden = !open;
    callBtns.forEach(function (b) { b.setAttribute('aria-expanded', open && b === btn ? 'true' : 'false'); });
    if (open) { var f = $('a', sheet); if (f) f.focus(); }
  }
  callBtns.forEach(function (b) {
    b.addEventListener('click', function (e) { e.stopPropagation(); setSheet(sheet.hidden, b); });
  });
  document.addEventListener('click', function (e) { if (sheet && !sheet.hidden && !sheet.contains(e.target)) setSheet(false); });
  document.addEventListener('keydown', function (e) { if (e.key === 'Escape' && sheet && !sheet.hidden) setSheet(false); });

  /* ---------- Calendrier Cal.com (chargé à l'approche de la section) ---------- */
  var calBox = $('[data-cal]');
  if (calBox) {
    var calStarted = false;
    var startCal = function () {
      if (calStarted) return;
      calStarted = true;
      (function (C, A, L) {
        var p = function (a, ar) { a.q.push(ar); };
        var d = C.document;
        C.Cal = C.Cal || function () {
          var cal = C.Cal, ar = arguments;
          if (!cal.loaded) { cal.ns = {}; cal.q = cal.q || []; d.head.appendChild(d.createElement('script')).src = A; cal.loaded = true; }
          if (ar[0] === L) {
            var api = function () { p(api, arguments); };
            var namespace = ar[1];
            api.q = api.q || [];
            if (typeof namespace === 'string') { cal.ns[namespace] = cal.ns[namespace] || api; p(cal.ns[namespace], ar); p(cal, ['initNamespace', namespace]); }
            else p(cal, ar);
            return;
          }
          p(cal, ar);
        };
      })(window, 'https://app.cal.com/embed/embed.js', 'init');
      var config = { layout: 'month_view', theme: 'light' };
      // Service présélectionné (?service=vitres) : la réponse est préremplie dans Cal.com
      try {
        var map = JSON.parse(calBox.getAttribute('data-cal-services') || '{}');
        var key = new URLSearchParams(window.location.search).get('service');
        if (key && map[key]) config.service = map[key];
      } catch (err) { /* sans présélection */ }
      Cal('init', 'kkn', { origin: 'https://cal.com' });
      Cal.ns.kkn('inline', { elementOrSelector: '#' + calBox.id, calLink: calBox.getAttribute('data-cal'), config: config });
      Cal.ns.kkn('ui', {
        theme: 'light', hideEventTypeDetails: false, layout: 'month_view',
        cssVarsPerTheme: { light: { 'cal-brand': '#0b1d5c', 'cal-brand-emphasis': '#071340', 'cal-brand-text': '#ffffff' } }
      });
      Cal.ns.kkn('on', { action: 'linkReady', callback: function () { var l = $('.cal-loading', calBox); if (l) l.remove(); } });
    };
    if ('IntersectionObserver' in window) {
      var calIo = new IntersectionObserver(function (es) {
        if (es[0].isIntersecting) { calIo.disconnect(); startCal(); }
      }, { rootMargin: '600px 0px' });
      calIo.observe(calBox);
    } else startCal();
  }

  /* ---------- Transition « porte » entre les pages ---------- */
  var doors = $('.doors');
  if (doors && !reduce) {
    document.addEventListener('click', function (e) {
      if (e.defaultPrevented || e.button !== 0 || e.metaKey || e.ctrlKey || e.shiftKey || e.altKey) return;
      var a = e.target.closest && e.target.closest('a[href]');
      if (!a || a.target === '_blank' || a.hasAttribute('download')) return;
      var url = new URL(a.href, location.href);
      if (url.origin !== location.origin || !/(\.html|\/)$/.test(url.pathname)) return;
      if (url.pathname === location.pathname && url.search === location.search) return; // ancre sur la même page
      e.preventDefault();
      if (nav && nav.classList.contains('open')) setNav(false);
      doors.classList.add('closing');
      setTimeout(function () { location.href = url.href; }, 720);
    });
    window.addEventListener('pageshow', function (e) {
      if (!e.persisted) return; // retour arrière : on rouvre les portes
      var parts = [doors].concat($$('.leaf, .door-seal', doors));
      doors.classList.remove('closing');
      parts.forEach(function (el) { el.style.animation = 'none'; });
      void doors.offsetWidth;
      parts.forEach(function (el) { el.style.animation = ''; });
    });
  }
})();

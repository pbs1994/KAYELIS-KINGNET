// Kayeli's King Net — interactions
(function () {
  'use strict';

  // Menu mobile
  var toggle = document.querySelector('.nav-toggle');
  var nav = document.getElementById('nav');
  if (toggle && nav) {
    toggle.addEventListener('click', function () {
      var open = nav.classList.toggle('open');
      toggle.setAttribute('aria-expanded', open ? 'true' : 'false');
    });
    document.addEventListener('keydown', function (e) {
      if (e.key === 'Escape' && nav.classList.contains('open')) {
        nav.classList.remove('open');
        toggle.setAttribute('aria-expanded', 'false');
        toggle.focus();
      }
    });
  }

  // Apparition au scroll
  var items = document.querySelectorAll('.reveal');
  if ('IntersectionObserver' in window) {
    var io = new IntersectionObserver(function (entries) {
      entries.forEach(function (en) {
        if (en.isIntersecting) { en.target.classList.add('in'); io.unobserve(en.target); }
      });
    }, { threshold: 0.12, rootMargin: '0px 0px -40px 0px' });
    items.forEach(function (el) { io.observe(el); });
  } else {
    items.forEach(function (el) { el.classList.add('in'); });
  }

  // Année du footer
  document.querySelectorAll('[data-year]').forEach(function (el) {
    el.textContent = new Date().getFullYear();
  });

  // Pré-sélection du service depuis l'URL (devis.html?service=vitres)
  var params = new URLSearchParams(window.location.search);
  var pre = params.get('service');
  if (pre) {
    var box = document.querySelector('input[name="services"][value="' + CSS.escape(pre) + '"]');
    if (box) box.checked = true;
  }

  // Formulaires : composition d'un e-mail prérempli vers l'adresse de l'entreprise.
  // Le site est statique : aucune donnée n'est envoyée à un serveur tiers.
  document.querySelectorAll('form[data-mailto]').forEach(function (form) {
    form.addEventListener('submit', function (e) {
      e.preventDefault();
      var status = form.querySelector('.form-status');
      if (!form.checkValidity()) { form.reportValidity(); return; }

      var data = new FormData(form);
      var lines = [];
      var subject = form.getAttribute('data-subject') || 'Demande depuis le site';
      var suspicious = (data.get('website') || '').toString().trim() !== '';

      form.querySelectorAll('[data-label]').forEach(function (el) {
        var name = el.getAttribute('name');
        var label = el.getAttribute('data-label');
        var value;
        if (el.tagName === 'FIELDSET') {
          value = Array.prototype.map.call(el.querySelectorAll('input:checked'), function (i) { return i.getAttribute('data-title') || i.value; }).join(', ');
        } else {
          value = (data.get(name) || '').toString().trim();
        }
        if (value) lines.push(label + ' : ' + value);
      });

      var nom = (data.get('nom') || '').toString().trim();
      if (nom) subject += ' — ' + nom;
      // Champ piège rempli : on signale, on ne bloque pas.
      if (suspicious) subject = '[A VERIFIER] ' + subject;

      var body = lines.join('\n') + '\n\n— Envoyé depuis le site Kayeli\'s King Net';
      var href = 'mailto:' + form.getAttribute('data-mailto') +
        '?subject=' + encodeURIComponent(subject) +
        '&body=' + encodeURIComponent(body);

      window.location.href = href;
      if (status) {
        status.classList.remove('error');
        status.innerHTML = 'Votre messagerie s\'ouvre avec votre demande préremplie : il ne vous reste qu\'à l\'envoyer. ' +
          'Rien ne s\'ouvre ? Appelez-nous au <a href="tel:+33752502490">07 52 50 24 90</a> ou écrivez à ' +
          '<a href="mailto:kayelisknet@gmail.com">kayelisknet@gmail.com</a>.';
        status.classList.add('show');
      }
    });
  });
})();

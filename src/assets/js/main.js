/*
 * main.js: page behaviour. Wires the language buttons to the i18n engine and
 * validates the backend-free contact form (it builds a mailto: link; nothing is sent or stored).
 * Loaded with "defer" after i18n.js, so the DOM is ready when it runs.
 */
(function () {
  'use strict';

  // Public contact address for the mailto: link (approved by the student for publication).
  var CONTACT_EMAIL = 'aliaidarmm0@gmail.com';

  var I18n = window.I18n;
  if (!I18n) return; // i18n.js failed to load: the English HTML stays readable.

  I18n.apply(I18n.resolve());

  var buttons = document.querySelectorAll('[data-lang]');
  for (var i = 0; i < buttons.length; i++) {
    buttons[i].addEventListener('click', function (event) {
      I18n.setLanguage(event.currentTarget.getAttribute('data-lang'));
    });
  }

  initContactForm(document.getElementById('contact-form'));

  // Messages are shown with data-i18n, so a language switch re-translates them automatically.
  function showMessage(el, key) {
    if (key) {
      el.setAttribute('data-i18n', key);
      el.textContent = I18n.t(key);
    } else {
      el.removeAttribute('data-i18n');
      el.textContent = '';
    }
  }

  function initContactForm(form) {
    if (!form) return;
    // R-03: the form ships hidden so it can never submit a GET with the visitor's data without JS.
    form.hidden = false;

    var EMAIL_RE = /^[^\s@]+@[^\s@.]+(\.[^\s@.]+)*\.[^\s@.]{2,}$/;
    var fields = {
      name: form.elements.namedItem('name'),
      email: form.elements.namedItem('email'),
      message: form.elements.namedItem('message')
    };
    var status = document.getElementById('cf-status');
    var submitted = false;

    var rules = {
      name: function (v) { return inRange(v, fields.name) ? null : 'form.error.name'; },
      email: function (v) {
        if (!v) return 'form.error.emailRequired';
        return (inRange(v, fields.email) && EMAIL_RE.test(v)) ? null : 'form.error.email';
      },
      message: function (v) { return inRange(v, fields.message) ? null : 'form.error.message'; }
    };

    // R-14: limits come from the minlength / maxlength attributes in index.html (single source).
    function inRange(value, input) {
      var min = input.minLength > 0 ? input.minLength : 0;
      var max = input.maxLength > 0 ? input.maxLength : Infinity;
      return value.length >= min && value.length <= max;
    }

    function check(name) {
      var input = fields[name];
      var errorKey = rules[name](input.value.trim());
      var errorEl = document.getElementById(input.getAttribute('aria-describedby'));
      if (errorKey) {
        input.setAttribute('aria-invalid', 'true');
      } else {
        input.removeAttribute('aria-invalid');
      }
      showMessage(errorEl, errorKey);
      return !errorKey;
    }

    Object.keys(fields).forEach(function (name) {
      fields[name].addEventListener('input', function () {
        if (submitted) check(name);
      });
    });

    form.addEventListener('submit', function (event) {
      event.preventDefault();
      submitted = true;

      var firstInvalid = null;
      Object.keys(fields).forEach(function (name) {
        if (!check(name) && !firstInvalid) firstInvalid = fields[name];
      });

      if (firstInvalid) {
        showMessage(status, 'form.error.summary');
        firstInvalid.focus();
        return;
      }

      if (!CONTACT_EMAIL) {
        showMessage(status, 'form.status.unavailable');
        return;
      }

      var body = I18n.t('form.mail.nameLabel') + ': ' + fields.name.value.trim() + '\n' +
        I18n.t('form.mail.emailLabel') + ': ' + fields.email.value.trim() + '\n\n' +
        fields.message.value.trim();
      var href = 'mailto:' + CONTACT_EMAIL +
        '?subject=' + encodeURIComponent(I18n.t('form.mail.subject')) +
        '&body=' + encodeURIComponent(body.replace(/\r?\n/g, '\r\n')); // R-12: RFC 6068 line breaks

      showMessage(status, 'form.status.opening');
      window.location.href = href;
    });
  }
}());

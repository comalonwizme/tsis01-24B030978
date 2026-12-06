/*
 * main.js: page behaviour. Wires the language buttons to the i18n engine.
 * Loaded with "defer" after i18n.js, so the DOM is ready when it runs.
 */
(function () {
  'use strict';

  var I18n = window.I18n;
  if (!I18n) return; // i18n.js failed to load: the English HTML stays readable.

  I18n.apply(I18n.resolve());

  var buttons = document.querySelectorAll('[data-lang]');
  for (var i = 0; i < buttons.length; i++) {
    buttons[i].addEventListener('click', function (event) {
      I18n.setLanguage(event.currentTarget.getAttribute('data-lang'));
    });
  }
}());

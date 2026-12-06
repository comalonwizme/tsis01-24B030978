/*
 * i18n.js: all user-visible strings (kk / ru / en) and the language engine.
 * Every language has the same keys. HTML keeps English as default content.
 *   data-i18n="key"                      → element.textContent
 *   data-i18n-attr="attr:key;attr2:key2" → element.setAttribute(attr, value)
 * Language order: ?lang= → localStorage "lang" → navigator.languages → "en".
 * localStorage holds only the language code. Strings are never inserted as HTML.
 */
(function () {
  'use strict';

  var STRINGS = {
    kk: {
      'meta.title': 'Aliaidar Abilmansur — студент-әзірлеуші, ҚБТУ',
      'meta.description': 'Aliaidar Abilmansur — ҚБТУ-дың 3-курс студенті, NeuroDent SaaS-жүйесінің жалғыз әзірлеушісі: білімі, жобалары, дағдылары және байланыс.',
      'skip': 'Негізгі мазмұнға өту',
      'brand.alt': 'AA монограммасы — Aliaidar Abilmansur сайтының логотипі',
      'lang.label': 'Тіл',
      'nav.label': 'Сайт бөлімдері',
      'nav.education': 'Білім',
      'nav.subjects': 'Пәндер',
      'nav.activities': 'Белсенділік',
      'nav.projects': 'Жобалар',
      'nav.plans': 'Жоспарлар',
      'nav.contact': 'Байланыс',
      'nav.privacy': 'Құпиялылық',
      'intro.kicker': 'Бакалавриаттың 3-курс студенті · ҚБТУ, Алматы',
      'intro.lead': 'Мен ҚБТУ-дың 3-курс студентімін және стоматологиялық клиниканы басқаруға арналған NeuroDent SaaS-жүйесінің жалғыз әзірлеушісімін: тіркеуден бастап CRM-ге дейінгі барлық модульдерін өзім жасап, Docker, автоматты тесттер мен CI/CD-ны баптадым.',
      'intro.seeking': 'Backend, full-stack немесе ML бағытында бағдарламалық жасақтама инженері қызметін іздеп жүрмін.',
      'intro.ctaProjects': 'Жобаларды қарау',
      'intro.ctaContact': 'Маған жазу',
      'skills.title': 'Дағдылар',
      'skills.tests': 'Автоматты тесттер',
      'skills.languages': 'Тілдер: қазақ, орыс, ағылшын (B2)',
      'edu.title': 'Білім',
      'edu.kbtu.name': 'Қазақстан-Британ техникалық университеті (ҚБТУ)',
      'edu.kbtu.meta': 'Алматы · 2024–2028',
      'edu.kbtu.degree': 'Бакалавриат, 3-курс',
      'edu.kbtu.programme': 'Білім беру бағдарламасы: ВТиПО',
      'subjects.title': 'Оқып шыққан пәндер',
      'activities.title': 'Қызығушылықтар, жетістіктер және белсенділік',
      'projects.title': 'Жобалар',
      'projects.neurodent.meta': 'Стоматологиялық клиниканы басқаруға арналған SaaS · жалғыз әзірлеуші',
      'projects.neurodent.body': 'Тіркеуден бастап CRM-ге дейінгі барлық модульдерді жасап, Docker, автоматты тесттер мен CI/CD-ны баптадым.',
      'projects.neurodent.note': 'Код пен клиенттер деректері құпия, сондықтан мұнда сілтеме де, скриншот та жоқ.',
      'plans.title': 'Жоспарлар',
      'plans.body': 'Backend, full-stack немесе ML бағытында бағдарламалық жасақтама инженері қызметін іздеп жүрмін және ҚБТУ-дағы бакалавриат оқуымды 2028 жылға дейін жалғастырып жатырмын.',
      'contact.title': 'Байланыс',
      'contact.intro': 'Маған осы форма арқылы жазыңыз: ол сіздің пошта қолданбаңызды дайын хатпен ашады. Сайт ештеңе сақтамайды.',
      'form.name': 'Атыңыз',
      'form.email': 'Электрондық поштаңыз',
      'form.message': 'Хабарлама',
      'form.submit': 'Хат дайындау',
      'form.error.name': 'Атыңызды жазыңыз (2–80 таңба).',
      'form.error.emailRequired': 'Электрондық пошта мекенжайыңызды жазыңыз.',
      'form.error.email': 'Электрондық пошта мекенжайы дұрыс емес. Мысалы: name@example.com',
      'form.error.message': 'Хабарлама 10–2000 таңбадан тұруы керек.',
      'form.error.summary': 'Белгіленген өрістерді түзетіңіз.',
      'form.status.opening': 'Пошта қолданбасы дайын хатпен ашылуы керек. Ештеңе болмаса, құрылғыңызда пошта бапталмаған болуы мүмкін.',
      'form.status.unavailable': 'Байланысқа арналған жария пошта мекенжайы әлі жарияланбаған, сондықтан хатты әзірге жіберу мүмкін емес.',
      'form.mail.subject': 'Сайт арқылы келген хабарлама',
      'form.mail.nameLabel': 'Аты',
      'form.mail.emailLabel': 'Пошта',
      'privacy.title': 'Құпиялылық',
      'privacy.storage': 'Бұл сайт cookie файлдарын, аналитиканы және трекерлерді қолданбайды, деректеріңізді ешқайда жібермейді. Браузеріңізде тек таңдаған тіліңіз сақталады (localStorage, «lang» кілті). Оны браузер баптауларынан кез келген уақытта өшіре аласыз.',
      'privacy.form': 'Байланыс формасы ештеңе сақтамайды: ол тек сіздің пошта қолданбаңызды ашады.',
      'privacy.personal': 'Мұнда телефон нөмірімді, мекенжайымды, бағаларымды және құжаттарымды жарияламаймын.',
      'footer.copy': '© 2026 Aliaidar Abilmansur',
      'footer.top': 'Жоғарыға оралу',
      'notfound.metaTitle': 'Бет табылмады — Aliaidar Abilmansur',
      'notfound.metaDescription': 'Бұл бет Aliaidar Abilmansur сайтында жоқ. Басты бетке оралыңыз.',
      'notfound.title': 'Бет табылмады',
      'notfound.body': 'Мекенжай қате терілген немесе бет басқа жерге көшірілген болуы мүмкін.',
      'notfound.back': 'Басты бетке оралу'
    },

    ru: {
      'meta.title': 'Aliaidar Abilmansur — студент-разработчик, КБТУ',
      'meta.description': 'Aliaidar Abilmansur — студент 3 курса КБТУ и единственный разработчик SaaS-системы NeuroDent: образование, проекты, навыки и контакты.',
      'skip': 'Перейти к содержанию',
      'brand.alt': 'Монограмма AA — логотип сайта Aliaidar Abilmansur',
      'lang.label': 'Язык',
      'nav.label': 'Разделы сайта',
      'nav.education': 'Образование',
      'nav.subjects': 'Дисциплины',
      'nav.activities': 'Активность',
      'nav.projects': 'Проекты',
      'nav.plans': 'Планы',
      'nav.contact': 'Контакты',
      'nav.privacy': 'Конфиденциальность',
      'intro.kicker': 'Студент 3 курса бакалавриата · КБТУ, Алматы',
      'intro.lead': 'Я студент 3 курса КБТУ и единственный разработчик NeuroDent — SaaS-системы для управления стоматологической клиникой: создал все её модули, от регистрации до CRM, и настроил Docker, автотесты и CI/CD.',
      'intro.seeking': 'Ищу позицию инженера-программиста в backend, full-stack или ML-разработке.',
      'intro.ctaProjects': 'Смотреть проекты',
      'intro.ctaContact': 'Написать мне',
      'skills.title': 'Навыки',
      'skills.tests': 'Автотесты',
      'skills.languages': 'Языки: казахский, русский, английский (B2)',
      'edu.title': 'Образование',
      'edu.kbtu.name': 'Казахстанско-Британский технический университет (КБТУ)',
      'edu.kbtu.meta': 'Алматы · 2024–2028',
      'edu.kbtu.degree': 'Бакалавриат, 3 курс',
      'edu.kbtu.programme': 'Образовательная программа: ВТиПО',
      'subjects.title': 'Пройденные дисциплины',
      'activities.title': 'Интересы, достижения и активность',
      'projects.title': 'Проекты',
      'projects.neurodent.meta': 'SaaS для управления стоматологической клиникой · единственный разработчик',
      'projects.neurodent.body': 'Создал все модули, от регистрации до CRM, и настроил Docker, автотесты и CI/CD.',
      'projects.neurodent.note': 'Код и данные клиентов конфиденциальны, поэтому здесь нет ни ссылки, ни скриншотов.',
      'plans.title': 'Планы',
      'plans.body': 'Ищу позицию инженера-программиста в backend, full-stack или ML-разработке и продолжаю учёбу в бакалавриате КБТУ до 2028 года.',
      'contact.title': 'Контакты',
      'contact.intro': 'Напишите мне через эту форму: она откроет ваше почтовое приложение с готовым письмом. Сайт ничего не сохраняет.',
      'form.name': 'Ваше имя',
      'form.email': 'Ваш e-mail',
      'form.message': 'Сообщение',
      'form.submit': 'Подготовить письмо',
      'form.error.name': 'Введите имя (от 2 до 80 символов).',
      'form.error.emailRequired': 'Введите адрес e-mail.',
      'form.error.email': 'Адрес e-mail указан неверно. Пример: name@example.com',
      'form.error.message': 'Сообщение должно содержать от 10 до 2000 символов.',
      'form.error.summary': 'Исправьте отмеченные поля.',
      'form.status.opening': 'Сейчас должно открыться почтовое приложение с готовым письмом. Если ничего не произошло, возможно, на устройстве не настроена почта.',
      'form.status.unavailable': 'Публичный адрес для связи ещё не опубликован, поэтому письмо пока нельзя отправить.',
      'form.mail.subject': 'Сообщение с сайта',
      'form.mail.nameLabel': 'Имя',
      'form.mail.emailLabel': 'E-mail',
      'privacy.title': 'Конфиденциальность',
      'privacy.storage': 'Сайт не использует cookie, аналитику и трекеры и никуда не передаёт ваши данные. В браузере хранится только выбранный язык (localStorage, ключ «lang»). Его можно удалить в настройках браузера в любой момент.',
      'privacy.form': 'Форма связи ничего не сохраняет: она только открывает ваше почтовое приложение.',
      'privacy.personal': 'Я не публикую здесь номер телефона, адрес, оценки и документы.',
      'footer.copy': '© 2026 Aliaidar Abilmansur',
      'footer.top': 'Наверх',
      'notfound.metaTitle': 'Страница не найдена — Aliaidar Abilmansur',
      'notfound.metaDescription': 'Такой страницы нет на сайте Aliaidar Abilmansur. Вернитесь на главную.',
      'notfound.title': 'Страница не найдена',
      'notfound.body': 'Возможно, адрес набран с ошибкой или страница была перемещена.',
      'notfound.back': 'Вернуться на главную'
    },

    en: {
      'meta.title': 'Aliaidar Abilmansur — student developer, KBTU',
      'meta.description': 'Aliaidar Abilmansur, 3rd-year KBTU student and sole developer of NeuroDent, a dental clinic management SaaS: education, projects, skills and contact.',
      'skip': 'Skip to content',
      'brand.alt': 'Monogram AA, logo of Aliaidar Abilmansur\'s website',
      'lang.label': 'Language',
      'nav.label': 'Sections',
      'nav.education': 'Education',
      'nav.subjects': 'Subjects',
      'nav.activities': 'Activities',
      'nav.projects': 'Projects',
      'nav.plans': 'Plans',
      'nav.contact': 'Contact',
      'nav.privacy': 'Privacy',
      'intro.kicker': '3rd-year bachelor\'s student · KBTU, Almaty',
      'intro.lead': 'I am a 3rd-year student at KBTU and the sole developer of NeuroDent, a dental clinic management SaaS: I built all of its modules, from registration to CRM, together with Docker, automated tests and CI/CD.',
      'intro.seeking': 'I am looking for a software engineer role in backend, full-stack or ML development.',
      'intro.ctaProjects': 'See projects',
      'intro.ctaContact': 'Contact me',
      'skills.title': 'Skills',
      'skills.tests': 'Automated tests',
      'skills.languages': 'Languages: Kazakh, Russian, English (B2)',
      'edu.title': 'Education',
      'edu.kbtu.name': 'Kazakh-British Technical University (KBTU)',
      'edu.kbtu.meta': 'Almaty · 2024–2028',
      'edu.kbtu.degree': 'Bachelor\'s degree, 3rd year',
      'edu.kbtu.programme': 'Programme: ВТиПО',
      'subjects.title': 'Completed subjects',
      'activities.title': 'Interests, achievements and activities',
      'projects.title': 'Projects',
      'projects.neurodent.meta': 'Dental clinic management SaaS · sole developer',
      'projects.neurodent.body': 'I built all modules, from registration to CRM, and set up Docker, automated tests and CI/CD.',
      'projects.neurodent.note': 'The code and client data are confidential, so there is no public link or screenshot.',
      'plans.title': 'Plans',
      'plans.body': 'I am looking for a software engineer role in backend, full-stack or ML development, and I am continuing my bachelor\'s studies at KBTU until 2028.',
      'contact.title': 'Contact',
      'contact.intro': 'Write to me with this form: it opens your own e-mail app with the message ready to send. The site stores nothing.',
      'form.name': 'Your name',
      'form.email': 'Your e-mail',
      'form.message': 'Message',
      'form.submit': 'Create e-mail',
      'form.error.name': 'Please enter your name (2–80 characters).',
      'form.error.emailRequired': 'Please enter your e-mail address.',
      'form.error.email': 'This e-mail address is not valid. Example: name@example.com',
      'form.error.message': 'The message must be 10–2000 characters long.',
      'form.error.summary': 'Please correct the marked fields.',
      'form.status.opening': 'Your e-mail app should open now with the message ready. If nothing happens, your device may have no e-mail app set up.',
      'form.status.unavailable': 'The public contact e-mail has not been published yet, so the message cannot be sent for now.',
      'form.mail.subject': 'Message from your website',
      'form.mail.nameLabel': 'Name',
      'form.mail.emailLabel': 'E-mail',
      'privacy.title': 'Privacy',
      'privacy.storage': 'This site uses no cookies, analytics or trackers and sends your data nowhere. It keeps only one thing in your browser: the language you chose (localStorage key "lang"). You can delete it at any time in your browser settings.',
      'privacy.form': 'The contact form stores nothing: it only opens your own e-mail app.',
      'privacy.personal': 'I do not publish my phone number, address, grades or documents here.',
      'footer.copy': '© 2026 Aliaidar Abilmansur',
      'footer.top': 'Back to top',
      'notfound.metaTitle': 'Page not found — Aliaidar Abilmansur',
      'notfound.metaDescription': 'This page does not exist on Aliaidar Abilmansur\'s website. Go back to the home page.',
      'notfound.title': 'Page not found',
      'notfound.body': 'The address may be mistyped, or the page has moved.',
      'notfound.back': 'Back to the home page'
    }
  };

  var SUPPORTED = ['kk', 'ru', 'en'];
  var DEFAULT_LANG = 'en';
  var STORAGE_KEY = 'lang';
  var current = DEFAULT_LANG;

  function normalize(value) {
    var code = String(value || '').slice(0, 2).toLowerCase();
    return SUPPORTED.indexOf(code) !== -1 ? code : null;
  }

  function t(key, lang) {
    var table = STRINGS[lang || current] || {};
    if (Object.prototype.hasOwnProperty.call(table, key)) return table[key];
    return Object.prototype.hasOwnProperty.call(STRINGS.en, key) ? STRINGS.en[key] : null;
  }

  function readStored() {
    try { return window.localStorage.getItem(STORAGE_KEY); } catch (e) { return null; }
  }

  function store(lang) {
    try { window.localStorage.setItem(STORAGE_KEY, lang); } catch (e) { /* storage blocked: keep working */ }
  }

  function fromQuery() {
    try { return new URLSearchParams(window.location.search).get('lang'); } catch (e) { return null; }
  }

  function fromNavigator() {
    var list = (navigator.languages && navigator.languages.length) ? navigator.languages : [navigator.language];
    for (var i = 0; i < list.length; i++) {
      var code = normalize(list[i]);
      if (code) return code;
    }
    return null;
  }

  function resolve() {
    return normalize(fromQuery()) || normalize(readStored()) || fromNavigator() || DEFAULT_LANG;
  }

  function apply(lang) {
    lang = normalize(lang) || DEFAULT_LANG;
    current = lang;
    document.documentElement.setAttribute('lang', lang);

    var nodes = document.querySelectorAll('[data-i18n]');
    for (var i = 0; i < nodes.length; i++) {
      var text = t(nodes[i].getAttribute('data-i18n'), lang);
      if (text !== null) nodes[i].textContent = text;
    }

    var attrNodes = document.querySelectorAll('[data-i18n-attr]');
    for (var j = 0; j < attrNodes.length; j++) {
      var pairs = attrNodes[j].getAttribute('data-i18n-attr').split(';');
      for (var k = 0; k < pairs.length; k++) {
        var parts = pairs[k].split(':');
        if (parts.length !== 2) continue;
        var value = t(parts[1].trim(), lang);
        if (value !== null) attrNodes[j].setAttribute(parts[0].trim(), value);
      }
    }

    var buttons = document.querySelectorAll('[data-lang]');
    for (var b = 0; b < buttons.length; b++) {
      buttons[b].setAttribute('aria-pressed', buttons[b].getAttribute('data-lang') === lang ? 'true' : 'false');
    }

    document.dispatchEvent(new CustomEvent('languagechange', { detail: { lang: lang } }));
  }

  function setLanguage(lang) {
    lang = normalize(lang);
    if (!lang) return;
    apply(lang);
    store(lang);
    // Keep a shared ?lang= link in step with the choice, without reloading or scrolling.
    try {
      var url = new URL(window.location.href);
      if (url.searchParams.has('lang')) {
        url.searchParams.set('lang', lang);
        window.history.replaceState(null, '', url.toString());
      }
    } catch (e) { /* old browser: ignore */ }
  }

  window.I18n = {
    supported: SUPPORTED.slice(),
    t: t,
    apply: apply,
    setLanguage: setLanguage,
    current: function () { return current; },
    resolve: resolve
  };
}());

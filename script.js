// ─── i18n ───────────────────────────────────────────
  const i18n = {
    en: {
      'status': 'online',
      'scroll': 'scroll',
      'cit': 'cit.',

      'nav.currently': 'currently',
      'nav.education': 'education',
      'nav.research': 'research',
      'nav.publications': 'publications',
      'nav.collaborators': 'collaborators',
      'nav.contact': 'contact',
      'kb.title': 'keyboard shortcuts',
      'kb.close': 'close',
      'kb.hint': 'shortcuts',
      'kb.t': 'toggle dark / light theme',
      'kb.l': 'switch language EN / RO',
      'kb.slash': 'search publications',
      'kb.g1': 'jump to currently · education · research',
      'kb.g2': 'jump to publications · awards · collaborators',
      'kb.g3': 'jump to contact · top of page',
      'kb.esc': 'clear search · close this window',
      'kb.q': 'show this window',
      'nav.awards': 'awards',
      'aw.meta': '3 best papers · 2 research stays',
      'aw.r1b': '★ best paper',
      'aw.r1': 'CompSysTech\'25 · Crystal Award, Educational Aspects of IT Systems section · keynote: gamification of student assessment via RFID, smart simulators and blockchain',
      'aw.r2b': '★ best paper',
      'aw.r2': 'CompSysTech\'24 · Crystal Award, Network & Information Security section · keynote: blockchain for validation and certification of competencies in education',
      'aw.r3b': '★ best paper',
      'aw.r3': 'RU&SU\'23, 62nd Scientific Conference, University of Ruse · Crystal Award · a dynamic load balancing algorithm for distributed web systems',
      'aw.r4b': '1st place',
      'aw.r4': 'UNbreakable Romania 2021 · national cybersecurity competition (team) · Bit Sentinel, Orange, ANSSI',
      'aw.r5b': 'erasmus+',
      'aw.r5': 'visiting doctoral researcher · „Angel Kanchev" University of Ruse, Bulgaria · May-Jun · talk: testing specified program systems by finite state machines',
      'aw.r6b': 'erasmus+',
      'aw.r6': 'visiting doctoral researcher · LORIA, Université de Lorraine / Inria, Nancy, France · Nov-Dec · formal analysis of system specifications via FSM and timed automata',
      'aw.r7b': 'teaching',
      'aw.r7': 'course: testing specified program systems by FSM · Erasmus+ students from 7 countries · University of Ruse',
      'aw.r8b': 'reviewer',
      'aw.r8': 'certificates of excellence in reviewing · Asian J. of Education and Social Studies (2024, 2025) · Asian J. of Research in Computer Science · J. of Scientific Research and Reports · Book Publisher International',

      'hero.role': 'cs_researcher · phd_defended_2026 · politehnica_bucharest · pitesti_university_center',
      'hero.meta.defense.val': 'rated excellent',
      'hero.focus': 'i work on distributed systems that are too complex to test by hand. the tools i build learn how a healthy system behaves, then flag the failures that written tests never think to look for.',
      'hero.meta.pubs': 'PUBLICATIONS',
      'hero.meta.cites': 'CITATIONS',
      'hero.meta.based': 'BASED_IN',
      'hero.meta.based.val': 'pitesti, ro',
      'hero.meta.fields': 'FIELDS',
      'hero.meta.defense': 'DEFENSE',

      'cur.meta': '3 items',
      'cur.thesis': 'phd thesis defended 14.09.2026 · rated excellent · cnatdcu confirmation pending',
      'cur.code': 'ecg encoding in hl7 fhir · <a href="https://github.com/marianileana/ecg-fhir-encoding" target="_blank" rel="noopener">github</a> · <a href="https://doi.org/10.5281/zenodo.24459922" target="_blank" rel="noopener">zenodo</a>',
      'cur.book': 'monograph: arhitecturi web distribuite · editura pim, iași · isbn 978-630-385-023-8',
      'badge.active': 'ACTIVE',
      'badge.defended': 'DEFENDED',
      'badge.published': 'PUBLISHED',

      'edu.meta': '4 milestones',
      'edu.1.t': 'Computer Science',
      'edu.1.w': 'Faculty of Mathematics and Computer Science · University of Bucharest',
      'edu.2.t': 'Economic Informatics <span class="edu-tag">research</span>',
      'edu.2.w': 'Faculty of Cybernetics, Statistics and Economic Informatics · ASE Bucharest',
      'edu.3.t': 'Databases &amp; Web Technologies <span class="edu-tag">professional</span>',
      'edu.3.w': 'Faculty of Mathematics and Computer Science · University of Bucharest',
      'edu.4.t': 'Computer Science <span class="edu-tag tag-active">defended · 2026</span>',
      'edu.4.w': 'POLITEHNICA Bucharest · Pitesti University Center · Interdisciplinary Doctoral School',

      'res.meta': '5 areas',
      'res.k5': 'model checking · timed automata · smt · finite state machines',
      'res.k1': 'microservices · container orchestration · coordination patterns',
      'res.k2': 'automated testing · system monitoring · pattern recognition',
      'res.k3': 'real-time data · hl7 fhir · healthcare systems',
      'res.k4': 'bibliometric mapping · co-authorship · citation networks',

      'pub.meta': '45 papers · h10 · 252 cit.',
      'idx.note': 'B / C / D: thesis venue classification · quartiles per latest JCR / Scopus release',
      'pub.f.all': '--all',
      'pub.f.j': '--journal',
      'pub.f.c': '--conference',
      'pub.f.ch': '--chapter',
      'pub.f.b': '--book',
      'cy.todate': 'so far',
      'cy.src': '(google scholar · 252 total)',
      'pub.search': 'ileana',
      'skip': 'skip to content',
      'pub.mono': 'Monograph',
      'pub.f.pre': '--preprint',
      'pub.f.high': '--high-impact',
      'pub.s.year': '--by-year',
      'pub.s.cites': '--by-cites',

      'coll.meta': '14 co-authors · 45 papers',
      'coll.papers': 'papers',
      'coll.r1.aff': 'St. Cyril & St. Methodius University · Veliko Tarnovo · Bulgaria',
      'coll.r2.aff': 'St. Cyril & St. Methodius University · Veliko Tarnovo · Bulgaria',
      'coll.r3.aff': 'POLITEHNICA Bucharest',
      'coll.r4.aff': 'POLITEHNICA Bucharest · Faculty of Electronics, Telecommunications & IT',
      'coll.r5.aff': 'POLITEHNICA Bucharest · Pitesti University Center',
      'coll.r6.aff': 'POLITEHNICA Bucharest · Pitesti University Center',
      'coll.r7.aff': '„Angel Kanchev" University of Ruse · Bulgaria',
      'coll.r8.aff': '„Alexandru Ioan Cuza" University of Iași · Faculty of Law',
      'coll.others': 'single co-publications',
      'coll.note': 'recurring collaboration with the Veliko Tarnovo group (Petrov & Milev) spans 21 of 45 papers.',

      'cv': 'cv.pdf',
      'con.meta': '12 channels',
      'ch.email': 'email',
      'ch.cv': 'curriculum vitae',
      'ch.publist': 'publication list',
      'ch.publistf': 'publications.pdf',
      'ch.vcard': 'save contact',
      'con.msg': 'i read everything that lands at <a href="mailto:contact@marianileana.ro">contact@marianileana.ro</a>. <span class="it">write me.</span>',
      'foot.loc': 'pitesti · ro',
      'view.simple': 'simple',
      'view.classic': 'classic',
      'view.aria': 'switch between the simple and the classic layout',
      's.role': 'Computer science researcher · PhD thesis defended in 2026, rated Excellent · POLITEHNICA Bucharest, Pitești University Center',
      's.intro': 'I study how large websites and online services can check themselves for errors. These systems run on many computers at once, so testing them by hand is not enough. The tools I build learn what normal behaviour looks like and raise an alarm when something unusual happens, before users notice. I apply these methods to healthcare, education, online shops and connected devices (IoT).',
      's.cv': 'Download CV',
      's.pubs': 'Publications',
      's.contact': 'Contact',
      's.res.k1.t': 'Large web applications',
      's.res.k1': 'How to build websites and online services that run on many computers at once and stay fast and reliable as the number of users grows.',
      's.res.k5.t': 'Checking systems mathematically',
      's.res.k5': 'Mathematical models that check, before a system goes live, that it cannot get stuck or behave in unexpected ways.',
      's.res.k2.t': 'Automatic problem detection',
      's.res.k2': 'Software that learns how a healthy system behaves and flags unusual activity, such as failures or attacks, without someone watching it all the time.',
      's.res.k3.t': 'Healthcare, customers and smart devices',
      's.res.k3': 'Putting these methods to work in electronic health records, remote patient monitoring, customer relationship software and connected sensors.',
      's.res.k4.t': 'Measuring research',
      's.res.k4': 'Analysing publications and citations to see who works with whom and how research fields grow.',
      's.nav.currently': 'Now',
      's.nav.education': 'Education',
      's.nav.research': 'Research',
      's.nav.publications': 'Publications',
      's.nav.awards': 'Awards',
      's.nav.collaborators': 'Co-authors',
      's.nav.contact': 'Contact',
      's.cur.thesis': 'PhD thesis defended on 14.09.2026, rated Excellent; confirmation of the title by CNATDCU is in progress',
      's.cur.book': 'Book: Arhitecturi web distribuite (Distributed Web Architectures), Editura PIM, Iași, 2026, ISBN 978-630-385-023-8',
      's.cur.code': 'Open-source code: storing heart signals (ECG) in the HL7 FHIR medical data standard · <a href="https://github.com/marianileana/ecg-fhir-encoding" target="_blank" rel="noopener">GitHub</a> · <a href="https://doi.org/10.5281/zenodo.24459922" target="_blank" rel="noopener">Zenodo</a>'
    },
    ro: {
      'status': 'online',
      'scroll': 'derulează',
      'cit': 'cit.',

      'nav.currently': 'în_lucru',
      'nav.education': 'studii',
      'nav.research': 'cercetare',
      'nav.publications': 'publicații',
      'nav.collaborators': 'colaboratori',
      'nav.contact': 'contact',
      'kb.title': 'scurtături de tastatură',
      'kb.close': 'închide',
      'kb.hint': 'scurtături',
      'kb.t': 'comută tema dark / light',
      'kb.l': 'schimbă limba EN / RO',
      'kb.slash': 'caută în publicații',
      'kb.g1': 'sari la în lucru · studii · cercetare',
      'kb.g2': 'sari la publicații · distincții · colaboratori',
      'kb.g3': 'sari la contact · începutul paginii',
      'kb.esc': 'golește căutarea · închide fereastra',
      'kb.q': 'arată această fereastră',
      'nav.awards': 'distincții',
      'aw.meta': '3 best paper · 2 stagii de cercetare',
      'aw.r1b': '★ best paper',
      'aw.r2b': '★ best paper',
      'aw.r3b': '★ best paper',
      'aw.r4b': 'locul 1',
      'aw.r5b': 'erasmus+',
      'aw.r6b': 'erasmus+',
      'aw.r7b': 'predare',
      'aw.r8b': 'recenzent',
      'aw.r1': 'CompSysTech\'25 · Crystal Award, secțiunea Educational Aspects of IT Systems · prezentare keynote: gamificarea evaluării studenților prin RFID, simulatoare inteligente și blockchain',
      'aw.r2': 'CompSysTech\'24 · Crystal Award, secțiunea Network & Information Security · prezentare keynote: blockchain pentru validarea și certificarea competențelor în educație',
      'aw.r3': 'RU&SU\'23, a 62-a Conferință Științifică, Universitatea din Ruse · Crystal Award · un algoritm dinamic de echilibrare a încărcării pentru sisteme web distribuite',
      'aw.r4': 'UNbreakable Romania 2021 · competiție națională de securitate cibernetică (echipă) · Bit Sentinel, Orange, ANSSI',
      'aw.r5': 'cercetător doctorand în vizită · Universitatea „Angel Kanchev” din Ruse, Bulgaria · mai-iun · prezentare: testarea sistemelor de programe specificate prin mașini cu stări finite',
      'aw.r6': 'cercetător doctorand în vizită · LORIA, Université de Lorraine / Inria, Nancy, Franța · nov-dec · analiza formală a specificațiilor de sistem prin FSM și automate temporizate',
      'aw.r7': 'curs: testarea sistemelor de programe specificate prin FSM · studenți Erasmus+ din 7 țări · Universitatea din Ruse',
      'aw.r8': 'certificate de excelență în recenzare · Asian J. of Education and Social Studies (2024, 2025) · Asian J. of Research in Computer Science · J. of Scientific Research and Reports · Book Publisher International',

      'hero.role': 'cercetător_informatică · doctorat_susținut_2026 · politehnica_bucurești · centrul_universitar_pitești',
      'hero.meta.defense.val': 'calificativ excelent',
      'hero.focus': 'lucrez cu sisteme distribuite prea complexe ca să fie testate manual. instrumentele pe care le construiesc învață cum se comportă un sistem sănătos și semnalează defecțiunile la care testele scrise nu se gândesc.',
      'hero.meta.pubs': 'PUBLICAȚII',
      'hero.meta.cites': 'CITĂRI',
      'hero.meta.based': 'LOCALIZAT_ÎN',
      'hero.meta.based.val': 'pitești, ro',
      'hero.meta.fields': 'DOMENII',
      'hero.meta.defense': 'SUSȚINERE',

      'cur.meta': '3 elemente',
      'cur.thesis': 'teză susținută 14.09.2026 · calificativ excelent · confirmare cnatdcu în curs',
      'cur.code': 'codificarea ecg în hl7 fhir · <a href="https://github.com/marianileana/ecg-fhir-encoding" target="_blank" rel="noopener">github</a> · <a href="https://doi.org/10.5281/zenodo.24459922" target="_blank" rel="noopener">zenodo</a>',
      'cur.book': 'monografie: arhitecturi web distribuite · editura pim, iași · isbn 978-630-385-023-8',
      'badge.active': 'ACTIV',
      'badge.defended': 'SUSȚINUT',
      'badge.published': 'PUBLICAT',

      'edu.meta': '4 etape',
      'edu.1.t': 'Informatică',
      'edu.1.w': 'Facultatea de Matematică și Informatică · Universitatea din București',
      'edu.2.t': 'Informatică Economică <span class="edu-tag">cercetare</span>',
      'edu.2.w': 'Facultatea de Cibernetică, Statistică și Informatică Economică · ASE București',
      'edu.3.t': 'Baze de Date și Tehnologii Web <span class="edu-tag">profesional</span>',
      'edu.3.w': 'Facultatea de Matematică și Informatică · Universitatea din București',
      'edu.4.t': 'Informatică <span class="edu-tag tag-active">susținut · 2026</span>',
      'edu.4.w': 'POLITEHNICA București · Centrul Universitar Pitești · Școala Doctorală Interdisciplinară',

      'res.meta': '5 direcții',
      'res.k5': 'model checking · automate temporizate · smt · mașini cu stări finite',
      'res.k1': 'microservicii · orchestrare containere · patternuri de coordonare',
      'res.k2': 'testare automată · monitorizare sisteme · recunoaștere de tipare',
      'res.k3': 'date în timp real · hl7 fhir · sisteme medicale',
      'res.k4': 'mapare bibliometrică · co-autorat · rețele de citări',

      'pub.meta': '45 lucrări · h10 · 252 cit.',
      'idx.note': 'B / C / D: clasificarea venue-urilor din teză · cuartile conform ultimei ediții JCR / Scopus',
      'pub.f.all': '--toate',
      'pub.f.j': '--jurnal',
      'pub.f.c': '--conferință',
      'pub.f.ch': '--capitol',
      'pub.f.b': '--carte',
      'cy.todate': 'până acum',
      'cy.src': '(google scholar · 252 în total)',
      'pub.search': 'ileana',
      'skip': 'sari la conținut',
      'pub.mono': 'Monografie',
      'pub.f.pre': '--preprint',
      'pub.f.high': '--high-impact',
      'pub.s.year': '--după-an',
      'pub.s.cites': '--după-citări',

      'coll.meta': '14 coautori · 45 de lucrări',
      'coll.papers': 'lucrări',
      'coll.r1.aff': 'Universitatea „Sf. Chiril și Metodiu" · Veliko Tarnovo · Bulgaria',
      'coll.r2.aff': 'Universitatea „Sf. Chiril și Metodiu" · Veliko Tarnovo · Bulgaria',
      'coll.r3.aff': 'POLITEHNICA București',
      'coll.r4.aff': 'POLITEHNICA București · Facultatea de Electronică, Telecomunicații și Tehnologia Informației',
      'coll.r5.aff': 'POLITEHNICA București · Centrul Universitar Pitești',
      'coll.r6.aff': 'POLITEHNICA București · Centrul Universitar Pitești',
      'coll.r7.aff': 'Universitatea „Angel Kanchev" din Ruse · Bulgaria',
      'coll.r8.aff': 'Universitatea „Alexandru Ioan Cuza" din Iași · Facultatea de Drept',
      'coll.others': 'co-publicații izolate',
      'coll.note': 'colaborarea recurentă cu grupul de la Veliko Tarnovo (Petrov & Milev) cuprinde 21 din 45 de lucrări.',

      'cv': 'cv.pdf',
      'con.meta': '12 canale',
      'ch.email': 'email',
      'ch.cv': 'curriculum vitae',
      'ch.publist': 'lista lucrărilor',
      'ch.publistf': 'lista-lucrari.pdf',
      'ch.vcard': 'salvează contactul',
      'con.msg': 'citesc tot ce ajunge la <a href="mailto:contact@marianileana.ro">contact@marianileana.ro</a>. <span class="it">scrie-mi.</span>',
      'foot.loc': 'pitești · ro',
      'view.simple': 'simplu',
      'view.classic': 'clasic',
      'view.aria': 'comută între aspectul simplu și cel clasic',
      's.role': 'Cercetător în informatică · teză de doctorat susținută în 2026, calificativ Excelent · POLITEHNICA București, Centrul Universitar Pitești',
      's.intro': 'Studiez cum își pot verifica singure funcționarea aplicațiile web mari și serviciile online. Aceste sisteme rulează pe multe calculatoare în același timp, așa că testarea manuală nu este suficientă. Instrumentele pe care le dezvolt învață cum arată funcționarea normală și semnalează automat orice comportament neobișnuit, înainte ca utilizatorii să observe o problemă. Aplic aceste metode în sănătate, educație, comerț online și la dispozitivele conectate (IoT).',
      's.cv': 'Descarcă CV-ul',
      's.pubs': 'Publicații',
      's.contact': 'Contact',
      's.res.k1.t': 'Aplicații web mari',
      's.res.k1': 'Cum se construiesc site-uri și servicii online care rulează pe mai multe calculatoare deodată și rămân rapide și sigure pe măsură ce crește numărul de utilizatori.',
      's.res.k5.t': 'Verificarea matematică a sistemelor',
      's.res.k5': 'Modele matematice care verifică, înainte ca un sistem să fie pus în funcțiune, că acesta nu se poate bloca și nu se poate comporta neașteptat.',
      's.res.k2.t': 'Detectarea automată a problemelor',
      's.res.k2': 'Programe care învață cum funcționează normal un sistem și semnalează activitatea neobișnuită, cum ar fi defecțiunile sau atacurile, fără ca cineva să-l supravegheze permanent.',
      's.res.k3.t': 'Sănătate, clienți și dispozitive inteligente',
      's.res.k3': 'Folosirea acestor metode în dosare medicale electronice, monitorizarea pacienților la distanță, programe de relații cu clienții și senzori conectați.',
      's.res.k4.t': 'Analiza activității de cercetare',
      's.res.k4': 'Analiza publicațiilor și a citărilor, ca să se vadă cine colaborează cu cine și cum evoluează domeniile de cercetare.',
      's.nav.currently': 'Acum',
      's.nav.education': 'Studii',
      's.nav.research': 'Cercetare',
      's.nav.publications': 'Publicații',
      's.nav.awards': 'Distincții',
      's.nav.collaborators': 'Coautori',
      's.nav.contact': 'Contact',
      's.cur.thesis': 'Teză de doctorat susținută pe 14.09.2026, calificativ Excelent; confirmarea titlului de către CNATDCU este în curs',
      's.cur.book': 'Carte: Arhitecturi web distribuite, Editura PIM, Iași, 2026, ISBN 978-630-385-023-8',
      's.cur.code': 'Cod sursă deschis: stocarea semnalelor cardiace (ECG) în standardul de date medicale HL7 FHIR · <a href="https://github.com/marianileana/ecg-fhir-encoding" target="_blank" rel="noopener">GitHub</a> · <a href="https://doi.org/10.5281/zenodo.24459922" target="_blank" rel="noopener">Zenodo</a>'
    }
  };

  const langBtn = document.getElementById('langToggle');
  function applyLang(lang) {
    document.documentElement.lang = lang;
    document.querySelectorAll('a.pub-title-link').forEach(a => { a.setAttribute('href', a.getAttribute('href').replace(/^\/(ro\/)?p\//, lang === 'ro' ? '/ro/p/' : '/p/')); });
    document.querySelectorAll('[data-href-' + lang + ']').forEach(el => { el.setAttribute('href', el.getAttribute('data-href-' + lang)); });
    document.querySelectorAll('[data-i18n-aria]').forEach(el => {
      const v = (i18n[lang] || {})[el.dataset.i18nAria]; if (v) el.setAttribute('aria-label', v);
    });
    document.querySelectorAll('[data-i18n-ph]').forEach(el => {
      const v = (i18n[lang] || {})[el.dataset.i18nPh]; if (v) el.placeholder = v;
    });
    setTimeout(() => document.dispatchEvent(new Event('langchange')), 0);
    document.querySelectorAll('[data-i18n]').forEach(el => {
      const key = el.dataset.i18n;
      const txt = i18n[lang][key];
      if (txt === undefined) return;
      if (el.dataset.i18nHtml !== undefined || /<[a-z]/i.test(txt)) el.innerHTML = txt;
      else el.textContent = txt;
    });
    // toggle EN/RO indicator in nav button
    const en = langBtn.querySelector('[data-lang-mark="en"]');
    const ro = langBtn.querySelector('[data-lang-mark="ro"]');
    en.classList.toggle('lang-on', lang === 'en');
    en.classList.toggle('lang-off', lang !== 'en');
    ro.classList.toggle('lang-on', lang === 'ro');
    ro.classList.toggle('lang-off', lang !== 'ro');
    try { localStorage.setItem('lang', lang); } catch(e) {}
    document.title = lang === 'ro' ? 'Marian ILEANA | Cercetător în informatică' : 'Marian ILEANA | Computer Science Researcher';
    // keep the address bar in sync with the language (/ <-> /ro/)
    if (/^https?:$/.test(location.protocol) && /^\/(ro\/?|index\.html|ro\/index\.html)?$/.test(location.pathname)) {
      const target = lang === 'ro' ? '/ro/' : '/';
      if (location.pathname !== target) { try { history.replaceState(null, '', target + location.search + location.hash); } catch(e) {} }
    }
  }
  // /ro/ is the indexable Romanian page; on / the saved preference wins
  const onRoPage = /^\/ro(\/|\/index\.html)?$/.test(location.pathname);
  let savedLang = onRoPage ? 'ro' : 'en';
  if (!onRoPage) { try { savedLang = localStorage.getItem('lang') || 'en'; } catch(e) {} }
  applyLang(savedLang);

  langBtn.addEventListener('click', () => {
    const next = document.documentElement.lang === 'en' ? 'ro' : 'en';
    applyLang(next);
  });

  // ─── theme toggle ───────────────────────────────────
  const root = document.documentElement;
  const toggleBtn = document.getElementById('themeToggle');
  const toggleLabel = toggleBtn.querySelector('.label');

  function applyTheme(theme, persist) {
    root.setAttribute('data-theme', theme);
    toggleLabel.textContent = theme;
    toggleBtn.setAttribute('aria-label', theme + ', switch theme');
    if (persist) { try { localStorage.setItem('theme', theme); } catch(e) {} }
  }

  // first visit: follow the system (light/dark); a manual choice is remembered and wins
  const systemDark = window.matchMedia ? window.matchMedia('(prefers-color-scheme: dark)') : null;
  const systemTheme = () => (systemDark && !systemDark.matches) ? 'light' : 'dark';
  let saved = null;
  try { saved = localStorage.getItem('theme'); } catch(e) {}
  applyTheme(saved || systemTheme(), false);
  if (systemDark && systemDark.addEventListener) {
    systemDark.addEventListener('change', () => {
      let manual = null;
      try { manual = localStorage.getItem('theme'); } catch(e) {}
      if (!manual) applyTheme(systemTheme(), false);
    });
  }

  toggleBtn.addEventListener('click', () => {
    const next = root.getAttribute('data-theme') === 'dark' ? 'light' : 'dark';
    applyTheme(next, true);
  });

  // ─── simple view (plain layout for readers outside IT) ───
  const viewBtn = document.getElementById('viewToggle');
  function deRo(n) { const r = n % 100; return (n >= 20 && (r === 0 || r >= 20)) ? ' de' : ''; }
  function fillFacts() {
    const f = document.getElementById('sFacts');
    const a = [...document.querySelectorAll('.hero-meta .accent')].map(e => parseInt(e.textContent, 10));
    if (!f || a.length < 3 || a.slice(0, 3).some(isNaN)) return;
    const [p, c, h] = a;
    f.textContent = document.documentElement.lang === 'ro'
      ? `${p}${deRo(p)} lucrări științifice și o carte · ${c}${deRo(c)} citări în Google Scholar · h-index ${h}`
      : `${p} scientific papers and a book · ${c} citations on Google Scholar · h-index ${h}`;
  }
  function applySimpleLabels() {
    const lang = document.documentElement.lang, simple = root.classList.contains('simple');
    document.querySelectorAll('[data-s]').forEach(el => {
      const txt = (i18n[lang] || {})[simple ? el.dataset.s : el.dataset.i18n];
      if (txt === undefined) return;
      if (/<[a-z]/i.test(txt)) el.innerHTML = txt; else el.textContent = txt;
    });
  }
  // contact channels: proper product names in the simple view
  const CH_NAMES = { 'email': 'Email', 'scholar': 'Google Scholar', 'orcid': 'ORCID', 'researchgate': 'ResearchGate',
    'linkedin': 'LinkedIn', 'github': 'GitHub', 'sciprofiles': 'SciProfiles', 'ieee xplore': 'IEEE Xplore', 'scopus': 'Scopus',
    'web of science': 'Web of Science', 'semantic scholar': 'Semantic Scholar', 'brainmap': 'BrainMap', 'bibtex': 'BibTeX' };
  document.querySelectorAll('.channels .label:not([data-i18n])').forEach(el => {
    const k = el.textContent.trim().toLowerCase(); if (CH_NAMES[k]) { el.dataset.plain = CH_NAMES[k]; el.dataset.term = el.textContent; }
  });
  function applyChannelNames() {
    const simple = root.classList.contains('simple');
    document.querySelectorAll('.channels .label[data-plain]').forEach(el => { el.textContent = simple ? el.dataset.plain : el.dataset.term; });
  }
  document.addEventListener('langchange', applySimpleLabels);
  // publication years without the terminal brackets in the simple view
  function applyPlainYears() {
    const simple = root.classList.contains('simple'), ro = document.documentElement.lang === 'ro';
    document.querySelectorAll('.pub-year').forEach(el => {
      const t = [...el.childNodes].find(n => n.nodeType === 3 && n.textContent.trim());
      if (!t) return;
      if (el.dataset.term === undefined) el.dataset.term = t.textContent;
      const raw = el.dataset.term.trim().replace(/^\[|\]$/g, '');
      t.textContent = simple ? (raw === 'preprint' ? 'Preprint' : raw) : el.dataset.term;
    });
  }
  document.addEventListener('langchange', applyPlainYears);
  function applyView(simple, persist) {
    root.classList.toggle('simple', simple);
    applySimpleLabels();
    applyChannelNames();
    applyPlainYears();
    if (viewBtn) viewBtn.setAttribute('aria-pressed', simple ? 'true' : 'false');
    if (persist) { try { localStorage.setItem('view', simple ? 'simple' : 'classic'); } catch(e) {} }
  }
  fillFacts();
  document.addEventListener('langchange', fillFacts);
  applyView(root.classList.contains('simple'), false);
  if (viewBtn) viewBtn.addEventListener('click', () => {
    applyView(!root.classList.contains('simple'), true);
    const u = new URL(location.href);
    if (u.searchParams.has('simplu') || u.searchParams.has('simple')) {
      u.searchParams.delete('simplu'); u.searchParams.delete('simple');
      try { history.replaceState(null, '', u.pathname + u.search + u.hash); } catch(e) {}
    }
  });

  // keyboard shortcut: 't' to toggle theme, 'l' for language
  document.addEventListener('keydown', (e) => {
    if (e.ctrlKey || e.metaKey || e.altKey || e.target.isContentEditable || e.target.tagName === 'INPUT' || e.target.tagName === 'TEXTAREA') return;
    if (e.key === 't' || e.key === 'T') {
      const next = root.getAttribute('data-theme') === 'dark' ? 'light' : 'dark';
      applyTheme(next, true);
    }
    if (e.key === 'l' || e.key === 'L') {
      const next = document.documentElement.lang === 'en' ? 'ro' : 'en';
      applyLang(next);
    }
    if (e.key === '/') {
      const si = document.getElementById('pubSearch');
      if (si) { e.preventDefault(); si.scrollIntoView({ block: 'center' }); si.focus({ preventScroll: true }); }
    }
    if (e.key === '?') { e.preventDefault(); openKbdHelp(); }
  });

  // ─── shortcuts window ('?') ───
  const kbdDlg = document.getElementById('kbdHelp');
  function openKbdHelp() { if (kbdDlg && !kbdDlg.open && kbdDlg.showModal) kbdDlg.showModal(); }
  if (kbdDlg) {
    kbdDlg.querySelector('.kbd-close').addEventListener('click', () => kbdDlg.close());
    kbdDlg.addEventListener('click', e => { if (e.target === kbdDlg) kbdDlg.close(); });   // click on backdrop
  }
  document.querySelectorAll('.kbd-open').forEach(b => b.addEventListener('click', openKbdHelp));

  // ─── pub filter & sort ──────────────────────────────
  const filterBtns = document.querySelectorAll('.pubs-filter button[data-filter]');
  const sortBtns = document.querySelectorAll('.pubs-filter button[data-sort]');
  const pubsList = document.querySelector('.pubs-list');
  const pubs = Array.from(document.querySelectorAll('.pub'));
  pubs.forEach(p => p.classList.toggle('hot', parseInt(p.dataset.cites || '0', 10) >= 10));
  [...filterBtns, ...sortBtns].forEach(b => b.setAttribute('aria-pressed', b.classList.contains('active') ? 'true' : 'false'));
  let currentFilter = 'all';
  let currentSort = 'year';
  let currentQuery = '';

  // ─── search helpers ───
  const fold = str => str.normalize('NFD').replace(/[\u0300-\u036f]/g, '').toLowerCase().trim();
  let searchCache = new WeakMap();
  function searchText(p) {
    if (!searchCache.has(p)) {
      const parts = ['.pub-title', '.pub-authors', '.pub-venue'].map(sel => (p.querySelector(sel) || {}).textContent || '');
      parts.push(p.dataset.year || '', p.dataset.type || '', p.dataset.idx || '', p.dataset.key || '');
      searchCache.set(p, fold(parts.join(' ')));
    }
    return searchCache.get(p);
  }
  function highlight(p, query) {
    p.querySelectorAll('mark').forEach(m => { m.replaceWith(document.createTextNode(m.textContent)); });
    ['.pub-title', '.pub-authors', '.pub-venue'].forEach(sel => { const el = p.querySelector(sel); if (el) el.normalize(); });
    const words = query.trim().split(/\s+/).filter(w => w.length > 1).map(w => w.replace(/[.*+?^${}()|[\]\\]/g, '\\$&'));
    if (!words.length) return;
    const re = new RegExp('(' + words.join('|') + ')', 'gi');
    ['.pub-title', '.pub-authors', '.pub-venue'].forEach(sel => {
      const el = p.querySelector(sel); if (!el) return;
      const walker = document.createTreeWalker(el, NodeFilter.SHOW_TEXT);
      const nodes = []; while (walker.nextNode()) nodes.push(walker.currentNode);
      nodes.forEach(node => {
        if (!re.test(node.nodeValue)) return; re.lastIndex = 0;
        const frag = document.createDocumentFragment();
        node.nodeValue.split(re).forEach((part, i) => {
          if (i % 2) { const m = document.createElement('mark'); m.textContent = part; frag.appendChild(m); }
          else if (part) frag.appendChild(document.createTextNode(part));
        });
        node.replaceWith(frag);
      });
    });
  }
  const countEl = document.getElementById('pubCount');
  function updateCount() {
    if (!countEl) return;
    const n = pubs.filter(p => p.style.display !== 'none').length;
    const ro = document.documentElement.lang === 'ro';
    countEl.innerHTML = (currentQuery || currentFilter !== 'all')
      ? `<span class="n">${n}</span> ${ro ? 'din' : 'of'} ${pubs.length} ${ro ? 'publicații' : 'publications'}${n === 0 ? (ro ? ' · nicio potrivire' : ' · no match') : ''}`
      : '';
  }
  const searchInput = document.getElementById('pubSearch');
  if (searchInput) {
    let t;
    searchInput.addEventListener('input', () => {
      clearTimeout(t);
      t = setTimeout(() => { currentQuery = searchInput.value; applyFilterAndSort(); }, 120);
    });
    searchInput.addEventListener('keydown', e => { if (e.key === 'Escape') { searchInput.value = ''; currentQuery = ''; applyFilterAndSort(); searchInput.blur(); } });
  }

  // ─── BibTeX: "cite" button per publication (loads publications.bib on first use) ───
  let absPromise = null;
  function loadAbstracts() {
    if (!absPromise) absPromise = fetch('/abstracts.json').then(r => r.json());
    return absPromise;
  }
  let bibPromise = null;
  function loadBib() {
    if (!bibPromise) {
      bibPromise = fetch('/publications.bib').then(r => r.text()).then(txt => {
        const map = {};
        txt.split(/\n(?=@)/).forEach(e => { const m = e.match(/^@\w+\{([^,]+),/); if (m) map[m[1]] = e.trim(); });
        return map;
      });
    }
    return bibPromise;
  }
  function citeLabel(state) {
    const ro = document.documentElement.lang === 'ro';
    if (state === 'ok') return ro ? 'copiat ✓' : 'copied ✓';
    return ro ? 'citează --bib' : 'cite --bib';
  }
  function setCite(btn, state) {
    btn.textContent = citeLabel(state);
    btn.setAttribute('aria-label', citeLabel(state) + ': ' + btn.dataset.title);
  }
  pubs.forEach(p => {
    if (!p.dataset.key) return;
    let links = p.querySelector('.pub-links');
    if (!links) {
      links = document.createElement('div');
      links.className = 'pub-links';
      p.querySelector(':scope > div:last-child').appendChild(links);
    }
    if (p.dataset.abs) {
      const ab = document.createElement('button');
      ab.type = 'button';
      ab.className = 'cite-btn abs-btn';
      ab.dataset.title = ((p.querySelector('.pub-title') || {}).textContent || '').trim();
      const setAbs = () => {
        const ro = document.documentElement.lang === 'ro';
        ab.textContent = ro ? 'rezumat' : 'abstract';
        ab.setAttribute('aria-label', ab.textContent + ': ' + ab.dataset.title);
      };
      setAbs();
      ab.setAttribute('aria-expanded', 'false');
      ab.addEventListener('click', async () => {
        let box = p.querySelector('.pub-abs');
        if (box) { box.hidden = !box.hidden; ab.setAttribute('aria-expanded', String(!box.hidden)); return; }
        const all = await loadAbstracts();
        const a = all[p.dataset.key]; if (!a) return;
        box = document.createElement('div');
        box.className = 'pub-abs';
        a.paragraphs.forEach(t => { const para = document.createElement('p'); para.textContent = t; box.appendChild(para); });
        const lic = document.createElement('p');
        lic.className = 'pub-abs-lic';
        lic.innerHTML = '© the authors · <a href="' + a.license_url + '" target="_blank" rel="noopener license">' + a.license + '</a> · ' + a.source.replace(/</g, '&lt;');
        box.appendChild(lic);
        p.appendChild(box);
        ab.setAttribute('aria-expanded', 'true');
      });
      document.addEventListener('langchange', setAbs);
      links.appendChild(ab);
    }

    const btn = document.createElement('button');
    btn.type = 'button';
    btn.className = 'cite-btn';
    btn.dataset.title = ((p.querySelector('.pub-title') || {}).textContent || '').trim();
    setCite(btn);
    btn.addEventListener('click', async () => {
      const map = await loadBib();
      const bib = map[p.dataset.key];
      if (!bib) return;
      let pre = p.querySelector('.pub-bib');
      if (!pre) {
        pre = document.createElement('pre');
        pre.className = 'pub-bib';
        pre.textContent = bib;
        p.appendChild(pre);
      } else {
        pre.hidden = !pre.hidden;
      }
      try {
        await navigator.clipboard.writeText(bib);
        setCite(btn, 'ok'); btn.classList.add('ok');
        setTimeout(() => { setCite(btn); btn.classList.remove('ok'); }, 1800);
      } catch (e) {
        const r = document.createRange(); r.selectNodeContents(pre);
        const sel = window.getSelection(); sel.removeAllRanges(); sel.addRange(r);
      }
    });
    links.appendChild(btn);

    // direct link to this publication (https://marianileana.ro/#key)
    const lb = document.createElement('button');
    lb.type = 'button';
    lb.className = 'cite-btn link-btn';
    lb.dataset.title = btn.dataset.title;
    const setLink = state => {
      const ro = document.documentElement.lang === 'ro';
      lb.textContent = state === 'ok' ? (ro ? 'copiat ✓' : 'copied ✓') : 'link';
      lb.setAttribute('aria-label', lb.textContent + ': ' + lb.dataset.title);
    };
    setLink();
    lb.addEventListener('click', async () => {
      const url = location.origin + (document.documentElement.lang === 'ro' ? '/ro/p/' : '/p/') + p.dataset.key + '/';
      try {
        await navigator.clipboard.writeText(url);
        setLink('ok'); lb.classList.add('ok');
        setTimeout(() => { setLink(); lb.classList.remove('ok'); }, 1800);
      } catch (e) { window.prompt('Link:', url); }
    });
    document.addEventListener('langchange', () => { if (!lb.classList.contains('ok')) setLink(); });
    links.appendChild(lb);
  });

  // open a publication from the URL hash: reset filters, scroll to it, flash it
  function focusPubFromHash() {
    const id = decodeURIComponent(location.hash.slice(1));
    const el = id && document.getElementById(id);
    if (!el || !el.classList.contains('pub')) return;
    currentFilter = 'all'; currentQuery = '';
    if (searchInput) searchInput.value = '';
    filterBtns.forEach(b => { const on = b.dataset.filter === 'all'; b.classList.toggle('active', on); b.setAttribute('aria-pressed', on ? 'true' : 'false'); });
    applyFilterAndSort();
    requestAnimationFrame(() => {
      el.scrollIntoView({ block: 'center' });
      el.classList.remove('flash'); void el.offsetWidth; el.classList.add('flash');
    });
  }
  window.addEventListener('hashchange', focusPubFromHash);
  focusPubFromHash();
  document.addEventListener('langchange', () => {
    searchCache = new WeakMap();
    document.querySelectorAll('.cite-btn:not(.link-btn):not(.abs-btn):not(.ok)').forEach(b => setCite(b));
    updateCount();
  });

  function applyFilterAndSort() {
    // filter
    const q = fold(currentQuery);
    pubs.forEach(p => {
      let show = false;
      if (currentFilter === 'all') show = true;
      else if (currentFilter === 'high') show = parseInt(p.dataset.cites || '0', 10) >= 10;
      else show = p.dataset.type === currentFilter;
      if (show && q) show = q.split(/\s+/).every(w => searchText(p).includes(w));
      p.style.display = show ? 'grid' : 'none';
      highlight(p, show ? currentQuery : '');
    });
    updateCount();

    // sort
    const visible = pubs.filter(p => p.style.display !== 'none');
    visible.sort((a, b) => {
      if (currentSort === 'cites') {
        return parseInt(b.dataset.cites || '0', 10) - parseInt(a.dataset.cites || '0', 10);
      } else {
        return parseInt(b.dataset.year || '0', 10) - parseInt(a.dataset.year || '0', 10);
      }
    });
    visible.forEach(p => pubsList.appendChild(p));
  }

  filterBtns.forEach(btn => {
    btn.addEventListener('click', () => {
      filterBtns.forEach(b => { b.classList.remove('active'); b.setAttribute('aria-pressed', 'false'); });
      btn.classList.add('active');
      btn.setAttribute('aria-pressed', 'true');
      currentFilter = btn.dataset.filter;
      applyFilterAndSort();
    });
  });

  sortBtns.forEach(btn => {
    btn.addEventListener('click', () => {
      sortBtns.forEach(b => { b.classList.remove('active'); b.setAttribute('aria-pressed', 'false'); });
      btn.classList.add('active');
      btn.setAttribute('aria-pressed', 'true');
      currentSort = btn.dataset.sort;
      applyFilterAndSort();
    });
  });

  // ─── live clock in footer ───────────────────────────
  const clockEl = document.getElementById('clock');
  function updateClock() {
    const d = new Date();
    const pad = n => String(n).padStart(2, '0');
    clockEl.textContent = `${d.getFullYear()}.${pad(d.getMonth()+1)}.${pad(d.getDate())} ${pad(d.getHours())}:${pad(d.getMinutes())}:${pad(d.getSeconds())}`;
  }
  updateClock();
  setInterval(updateClock, 1000);

  // ─── keyboard shortcuts: g+r, g+p, g+j, g+c ─────────
  let lastKey = null;
  let lastKeyAt = 0;
  document.addEventListener('keydown', (e) => {
    if (e.ctrlKey || e.metaKey || e.altKey || e.target.isContentEditable || e.target.tagName === 'INPUT' || e.target.tagName === 'TEXTAREA') return;
    const now = Date.now();
    if (lastKey === 'g' && (now - lastKeyAt) < 1000) {
      const map = { c: '#currently', e: '#education', r: '#research', p: '#publications', a: '#awards', j: '#collaborators', x: '#contact', h: '#' };
      const target = map[e.key.toLowerCase()];
      if (target) {
        e.preventDefault();
        if (target === '#') window.scrollTo({ top: 0, behavior: 'smooth' });
        else document.querySelector(target).scrollIntoView({ behavior: 'smooth' });
      }
      lastKey = null;
    } else {
      lastKey = e.key.toLowerCase();
      lastKeyAt = now;
    }
  });

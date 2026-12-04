/* Site texts — the ONLY place where visible text lives (AGENTS.md, NFR-06).

   Format: one entry per key, with the three languages side by side, so a missing or
   outdated translation is visible at a glance:

     "section.item": { kk: "…", ru: "…", en: "…" },

   Rules
   - Every entry needs kk, ru and en (checked by T-17 in tests/run_checks.py and by
     tools/sync_fallback.py).
   - Plain text only: values are inserted with textContent, never as HTML.
   - After changing an English text run:  python3 tools/sync_fallback.py
     (copies English into index.html / 404.html as the no-JavaScript fallback; T-25 checks it).
*/
window.TEXTS = {

  /* ---------- Page metadata (<title>, description) ---------- */
  "meta.title": {
    kk: "Айдана Азаматқызы — ҚБТУ, Ақпараттық жүйелер студенті",
    ru: "Айдана Азаматкызы — студентка КБТУ, Информационные системы",
    en: "Aidana Azamatkyzy — Information Systems student at KBTU"
  },
  "meta.description": {
    kk: "Қазақстан-Британ техникалық университетінің Ақпараттық жүйелер мамандығы студенті Айдана Азаматқызының жеке сайты: білімі, пәндері, жобалары мен жоспарлары.",
    ru: "Личный сайт Айданы Азаматкызы, студентки специальности «Информационные системы» Казахстанско-Британского технического университета: образование, предметы, проекты и планы.",
    en: "Personal website of Aidana Azamatkyzy, Information Systems student at Kazakh-British Technical University: education, subjects, projects and plans."
  },

  /* ---------- Header and navigation ---------- */
  "nav.skip": {
    kk: "Негізгі мазмұнға өту",
    ru: "Перейти к содержанию",
    en: "Skip to content"
  },
  "nav.label": {
    kk: "Негізгі мәзір",
    ru: "Главное меню",
    en: "Main navigation"
  },
  "nav.language": {
    kk: "Тіл",
    ru: "Язык",
    en: "Language"
  },
  "nav.menu": {
    kk: "Мәзір",
    ru: "Меню",
    en: "Menu"
  },
  "nav.education": {
    kk: "Білімім",
    ru: "Образование",
    en: "Education"
  },
  "nav.subjects": {
    kk: "Пәндер",
    ru: "Предметы",
    en: "Subjects"
  },
  "nav.activities": {
    kk: "Жетістіктерім",
    ru: "Активности",
    en: "Activities"
  },
  "nav.projects": {
    kk: "Жобаларым",
    ru: "Проекты",
    en: "Projects"
  },
  "nav.plans": {
    kk: "Жоспарлар",
    ru: "Планы",
    en: "Plans"
  },
  "nav.contact": {
    kk: "Байланыс",
    ru: "Контакты",
    en: "Contact"
  },
  "nav.privacy": {
    kk: "Құпиялылық",
    ru: "Конфиденциальность",
    en: "Privacy"
  },

  /* ---------- intro — home / introduction ---------- */
  "intro.name": {
    kk: "Айдана Азаматқызы",
    ru: "Айдана Азаматкызы",
    en: "Aidana Azamatkyzy"
  },
  "intro.avatarAlt": {
    kk: "Айдана Азаматқызының фотосуреті",
    ru: "Фотография Айданы Азаматкызы",
    en: "Photo of Aidana Azamatkyzy"
  },
  "intro.eyebrow": {
    kk: "ҚБТУ · Ақпараттық жүйелер · Алматы",
    ru: "КБТУ · Информационные системы · Алматы",
    en: "KBTU · Information Systems · Almaty"
  },
  "intro.hello": {
    kk: "Сәлем, мен",
    ru: "Привет, я",
    en: "Hi, I'm"
  },
  "intro.firstName": {
    kk: "Айданамын",
    ru: "Айдана",
    en: "Aidana"
  },
  "intro.lead": {
    kk: "Мен Қазақстан-Британ техникалық университетінде Ақпараттық жүйелер мамандығы бойынша 3-курста оқимын. Бағдарламалық қамтамасыз етудің сапасын тексеру (QA) мен деректерді талдауға қызығамын. Жүйені тексермес немесе жақсартпас бұрын, оның қалай жұмыс істейтінін түсінгенді ұнатамын.",
    ru: "Я студентка 3 курса специальности «Информационные системы» в Казахстанско-Британском техническом университете. Меня интересуют тестирование программного обеспечения (QA) и анализ данных. Мне нравится сначала понять, как работает система, а потом проверять или улучшать её.",
    en: "I am a third-year Information Systems student at Kazakh-British Technical University. I am interested in software quality assurance (QA) and data analysis, and I like to understand how a system works before I test or improve it."
  },
  "intro.tagsLabel": {
    kk: "Мен білетін тілдер",
    ru: "Языки, которыми я владею",
    en: "Languages I speak"
  },
  "intro.tag1": {
    kk: "Қазақ тілі — ана тілі",
    ru: "Казахский — родной",
    en: "Kazakh — native"
  },
  "intro.tag2": {
    kk: "Орыс тілі — жоғары деңгей",
    ru: "Русский — продвинутый",
    en: "Russian — advanced"
  },
  "intro.tag3": {
    kk: "Ағылшын тілі — жоғары деңгей",
    ru: "Английский — продвинутый",
    en: "English — advanced"
  },
  "intro.tag4": {
    kk: "Корей тілі — орта деңгей",
    ru: "Корейский — средний",
    en: "Korean — intermediate"
  },
  "intro.ctaContact": {
    kk: "Менімен байланысу",
    ru: "Написать мне",
    en: "Contact me"
  },
  "intro.ctaProjects": {
    kk: "Жобаларды көру",
    ru: "Смотреть проекты",
    en: "See projects"
  },

  /* ---------- education ---------- */
  "education.title": {
    kk: "Білімім",
    ru: "Образование",
    en: "Education"
  },
  "education.kbtuWhen": {
    kk: "2024 — 2028 (күтілуде)",
    ru: "2024 — 2028 (ожидается)",
    en: "2024 — 2028 (expected)"
  },
  "education.kbtuName": {
    kk: "Қазақстан-Британ техникалық университеті (ҚБТУ), Алматы",
    ru: "Казахстанско-Британский технический университет (КБТУ), Алматы",
    en: "Kazakh-British Technical University (KBTU), Almaty"
  },
  "education.kbtuMajor": {
    kk: "Ақпараттық жүйелер бакалавриат бағдарламасы, Ақпараттық технологиялар және инженерия мектебі. Қазір 3-курста оқимын.",
    ru: "Бакалавриат по программе «Информационные системы», Школа информационных технологий и инженерии. Сейчас учусь на 3 курсе.",
    en: "Bachelor's programme in Information Systems, School of Information Technology and Engineering. Currently in the third year."
  },
  "education.schoolWhen": {
    kk: "2024 жылға дейін",
    ru: "До 2024 года",
    en: "Until 2024"
  },
  "education.schoolName": {
    kk: "Ғабит Мүсірепов атындағы №86 мектеп-гимназия",
    ru: "Школа-гимназия № 86 имени Габита Мусрепова",
    en: "School-Gymnasium No. 86 named after Gabit Musrepov"
  },
  "education.schoolText": {
    kk: "Мектепті бітірген соң ҚБТУ-ға Ақпараттық жүйелер мамандығына түстім.",
    ru: "После окончания школы поступила в КБТУ на специальность «Информационные системы».",
    en: "After graduating from school I entered KBTU to study Information Systems."
  },

  /* ---------- subjects ---------- */
  "subjects.title": {
    kk: "Пәндер",
    ru: "Предметы",
    en: "Subjects"
  },
  "subjects.note": {
    kk: "ҚБТУ-дағы пәндердің бір бөлігі. Бағалар жарияланбаған.",
    ru: "Часть курсов в КБТУ. Оценки не публикуются.",
    en: "A selection of KBTU courses. Grades are not published."
  },
  "subjects.doneTitle": {
    kk: "Аяқталған",
    ru: "Пройденные",
    en: "Completed"
  },
  "subjects.nowTitle": {
    kk: "Осы семестрде",
    ru: "В этом семестре",
    en: "This semester"
  },
  "subjects.s1": {
    kk: "Алгоритмдер және деректер құрылымдары",
    ru: "Алгоритмы и структуры данных",
    en: "Algorithms and Data Structures"
  },
  "subjects.s1d": {
    kk: "Сұрыптау, іздеу, графтар және алгоритмдердің тиімділігін бағалау.",
    ru: "Сортировка, поиск, графы и оценка сложности алгоритмов.",
    en: "Sorting, searching, graphs and analysing how efficient an algorithm is."
  },
  "subjects.s2": {
    kk: "Компьютер архитектурасы",
    ru: "Архитектура компьютера",
    en: "Computer Architecture"
  },
  "subjects.s2d": {
    kk: "Процессор, жад және компьютердің төменгі деңгейде қалай жұмыс істейтіні.",
    ru: "Процессор, память и то, как компьютер работает на низком уровне.",
    en: "The processor, memory and how a computer works at a low level."
  },
  "subjects.s3": {
    kk: "Деректер қорлары",
    ru: "Базы данных",
    en: "Databases"
  },
  "subjects.s3d": {
    kk: "Реляциялық модельдеу, SQL сұраныстары және дерекқорды жобалау.",
    ru: "Реляционное моделирование, SQL-запросы и проектирование баз данных.",
    en: "Relational modelling, SQL queries and database design."
  },
  "subjects.s4": {
    kk: "Объектіге бағытталған бағдарламалау және жобалау",
    ru: "Объектно-ориентированное программирование и проектирование",
    en: "Object-Oriented Programming and Design"
  },
  "subjects.s4d": {
    kk: "Кластар, мұрагерлік, жобалау үлгілері және командалық қорытынды жоба.",
    ru: "Классы, наследование, паттерны проектирования и командный финальный проект.",
    en: "Classes, inheritance, design patterns and a final team project."
  },
  "subjects.n1": {
    kk: "Бағдарламалық инженерия",
    ru: "Программная инженерия",
    en: "Software Engineering"
  },
  "subjects.n1d": {
    kk: "Талаптар, жобалау, тестілеу және жасанды интеллект көмегімен әзірлеу.",
    ru: "Требования, проектирование, тестирование и разработка с помощью ИИ.",
    en: "Requirements, design, testing and AI-assisted development."
  },
  "subjects.n2": {
    kk: "Машиналық оқытуға кіріспе",
    ru: "Введение в машинное обучение",
    en: "Introduction to Machine Learning"
  },
  "subjects.n2d": {
    kk: "Деректерді дайындау, барлау талдауы және Python-дағы негізгі модельдер.",
    ru: "Подготовка данных, разведочный анализ и базовые модели на Python.",
    en: "Data preparation, exploratory analysis and basic models in Python."
  },
  "subjects.n3": {
    kk: "Киберқауіпсіздік негіздері",
    ru: "Основы кибербезопасности",
    en: "Cybersecurity Foundations"
  },
  "subjects.n3d": {
    kk: "Желілер, қауіптер және Cisco Packet Tracer-дегі практикалық зертханалар.",
    ru: "Сети, угрозы и практические лабораторные работы в Cisco Packet Tracer.",
    en: "Networks, threats and practical labs in Cisco Packet Tracer."
  },
  "subjects.n4": {
    kk: "Ақпараттық жүйелерге арналған бизнес негіздері",
    ru: "Основы бизнеса для информационных систем",
    en: "Fundamentals of Business for Information Systems"
  },
  "subjects.n4d": {
    kk: "Ақпараттық жүйелер бизнес-процестерді қалай қолдайды және деректерді басқару.",
    ru: "Как информационные системы поддерживают бизнес-процессы, и управление данными.",
    en: "How information systems support business processes, and data governance."
  },
  "subjects.s5": {
    kk: "Веб-әзірлеу",
    ru: "Веб-разработка",
    en: "Web Development"
  },
  "subjects.s5d": {
    kk: "Frontend және backend: Angular, Django және REST API.",
    ru: "Frontend и backend: Angular, Django и REST API.",
    en: "Frontend and backend: Angular, Django and REST APIs."
  },
  "subjects.s6": {
    kk: "IT инфрақұрылымы және компьютерлік желілер",
    ru: "ИТ-инфраструктура и компьютерные сети",
    en: "IT Infrastructure and Computer Networks"
  },
  "subjects.s6d": {
    kk: "Желі модельдері, IP адрестеу, маршруттау және серверлік инфрақұрылым.",
    ru: "Сетевые модели, IP-адресация, маршрутизация и серверная инфраструктура.",
    en: "Network models, IP addressing, routing and server infrastructure."
  },

  /* ---------- activities — achievements and hobbies ---------- */
  "activities.title": {
    kk: "Жетістіктерім мен хоббилерім",
    ru: "Достижения и активности",
    en: "Achievements and activities"
  },
  "activities.a1": {
    kk: "Корей тілі",
    ru: "Корейский язык",
    en: "Korean language"
  },
  "activities.a1d": {
    kk: "Корея Республикасы Елшілігінің Корей білім беру орталығында корей тілін оқимын, қазір 3-деңгейдемін.",
    ru: "Изучаю корейский язык в Корейском образовательном центре при Посольстве Республики Корея, сейчас на 3 уровне.",
    en: "I study Korean at the Korean Education Center of the Embassy of the Republic of Korea and am currently at Level 3."
  },
  "activities.a4": {
    kk: "Спорт",
    ru: "Спорт",
    en: "Sport"
  },
  "activities.a4d": {
    kk: "Аптасына бірнеше рет спорт залында жаттығамын.",
    ru: "Несколько раз в неделю тренируюсь в спортзале.",
    en: "I train at the gym several times a week."
  },
  "activities.a5": {
    kk: "Кітап оқу",
    ru: "Чтение",
    en: "Reading"
  },
  "activities.a5d": {
    kk: "Үш тілде оқимын — жақында ағылшынша «Гарри Поттер», Джек Лондонның «Мартин Иден» романы және қазақ кітаптарын оқыдым.",
    ru: "Читаю на трёх языках — недавно «Гарри Поттера» на английском, «Мартина Идена» Джека Лондона и казахские книги.",
    en: "I read in three languages — recently Harry Potter in English, Jack London's Martin Eden and Kazakh books."
  },
  "activities.achTitle": {
    kk: "Жетістіктер",
    ru: "Достижения",
    en: "Achievements"
  },
  "activities.hobTitle": {
    kk: "Хоббилерім",
    ru: "Хобби и активности",
    en: "Hobbies and activities"
  },
  "activities.g1": {
    kk: "EPAM x TechOrda грант",
    ru: "Грант EPAM x TechOrda",
    en: "EPAM x TechOrda grant"
  },
  "activities.g1d": {
    kk: "Astana Hub жүргізетін EPAM x TechOrda бағдарламасы аясында «Java Development with AI Tools» курсына грант жеңіп алдым. 2026 жылдың қарашасынан бері оқып жүрмін, курс шамамен 2027 жылдың маусымында аяқталады.",
    ru: "Выиграла грант на курс «Java Development with AI Tools» по программе EPAM x TechOrda от Astana Hub. Учусь с ноября 2026 года, курс закончится примерно в июне 2027 года.",
    en: "Won a grant for the \"Java Development with AI Tools\" course in the EPAM x TechOrda programme run by Astana Hub. I have been studying since November 2026; the course ends around June 2027."
  },
  "activities.g2": {
    kk: "ООП қорытынды жобасы — команда жетекшісі",
    ru: "Финальный проект по ООП — лидер команды",
    en: "OOP final project — team leader"
  },
  "activities.g2d": {
    kk: "Объектіге бағытталған бағдарламалау пәні бойынша командалық қорытынды жобаны жетекші ретінде басқарып, сәтті қорғадық.",
    ru: "Руководила командой в финальном проекте по объектно-ориентированному программированию; мы успешно его защитили.",
    en: "Led my team in the final project of Object-Oriented Programming, which we defended successfully."
  },
  "activities.g3": {
    kk: "Stepik курстары",
    ru: "Курсы на Stepik",
    en: "Stepik courses"
  },
  "activities.g3d": {
    kk: "«White Hacker» (ақпараттық қауіпсіздік) және «Software Testing from Scratch» курстарын аяқтадым.",
    ru: "Прошла курсы «White Hacker» (информационная безопасность) и «Software Testing from Scratch».",
    en: "Completed the courses \"White Hacker\" (information security) and \"Software Testing from Scratch\"."
  },

  /* ---------- projects ---------- */
  "projects.title": {
    kk: "Жобаларым",
    ru: "Проекты",
    en: "Projects"
  },
  "projects.p1": {
    kk: "Smart Campus — бос аудиторияларды тексеру",
    ru: "Smart Campus — проверка свободных аудиторий",
    en: "Smart Campus — Room Availability Checker"
  },
  "projects.p1d": {
    kk: "Университеттегі бос аудиторияларды көрсететін веб-қосымша. Бағдарламалық инженерия практикаларында кезең-кезеңімен жасалды: талаптар, код арқылы және low-code нұсқалары, Git-пен жұмыс және код ревью.",
    ru: "Веб-приложение, которое показывает свободные аудитории университета. Разрабатывалось поэтапно на практиках по программной инженерии: требования, версии на коде и на low-code, работа с Git и код-ревью.",
    en: "A web app that shows which university rooms are free, developed step by step in Software Engineering practice classes: requirements, a code-based and a low-code version, Git workflow and code review."
  },
  "projects.p2": {
    kk: "GymFlow — спорт залына жазылу қосымшасы",
    ru: "GymFlow — приложение для записи в спортзал",
    en: "GymFlow — gym booking app"
  },
  "projects.p2d": {
    kk: "Бес студенттен тұратын командалық жоба: жаттығуларға жазылу, жаттықтырушы порталы және жүйенің қауіпсіздік аудиті. Мен қосымшаны әзірлеу бөліміне жауап бердім.",
    ru: "Командный проект пяти студентов: запись на занятия, портал тренера и аудит безопасности системы. Я отвечала за разработку приложения.",
    en: "A team project of five students: class booking, a trainer portal and a security audit of the system. I was responsible for developing the application."
  },
  "projects.p3": {
    kk: "Машиналық оқыту бойынша топтық жоба",
    ru: "Групповой проект по машинному обучению",
    en: "Machine learning group project"
  },
  "projects.p3d": {
    kk: "«Машиналық оқытуға кіріспе» пәніндегі командалық жоба, онда мен деректерді барлау талдауына жетекшілік етемін.",
    ru: "Командный проект по предмету «Введение в машинное обучение», в котором я руковожу разведочным анализом данных.",
    en: "A team project in Introduction to Machine Learning, where I lead the exploratory data analysis."
  },
  "projects.p4": {
    kk: "Academic Mobility Portal",
    ru: "Academic Mobility Portal",
    en: "Academic Mobility Portal"
  },
  "projects.p4d": {
    kk: "Веб-әзірлеу пәні бойынша үш адамдық командалық жоба: ҚБТУ студенттеріне GPA мен ағылшын тілі деңгейіне қарай серіктес университеттерді табуға көмектесетін платформа. Angular және Django.",
    ru: "Командный проект трёх студентов по веб-разработке: платформа, которая помогает студентам КБТУ подобрать университеты-партнёры по GPA и уровню английского. Angular и Django.",
    en: "A team project of three students in Web Development: a platform that helps KBTU students find partner universities based on their GPA and English level. Built with Angular and Django."
  },
  "projects.repo": {
    kk: "GitHub-тағы репозиторий",
    ru: "Репозиторий на GitHub",
    en: "Repository on GitHub"
  },
  "projects.newTab": {
    kk: "(жаңа бетте ашылады)",
    ru: "(откроется в новой вкладке)",
    en: "(opens in a new tab)"
  },
  "projects.p5": {
    kk: "Осы сайт",
    ru: "Этот сайт",
    en: "This website"
  },
  "projects.p5d": {
    kk: "Жасанды интеллект көмекшісімен құжатталған инженерлік процесте жасалды: талаптар, дизайн, тесттер мен ревью ашық репозиторийде.",
    ru: "Создан с ИИ-ассистентом в рамках документированного инженерного процесса: требования, дизайн, тесты и ревью лежат в открытом репозитории.",
    en: "Built with an AI assistant in a documented engineering process: requirements, design, tests and review are all in the public repository."
  },

  /* ---------- plans ---------- */
  "plans.title": {
    kk: "Болашақ жоспарлар",
    ru: "Планы на будущее",
    en: "Future plans"
  },
  "plans.p1": {
    kk: "Бағдарламалық қамтамасыз етуді тестілеу (QA) немесе деректерді талдау саласында алғашқы тағылымдамадан өту.",
    ru: "Пройти первую стажировку в тестировании ПО (QA) или анализе данных.",
    en: "Get my first internship in software testing (QA) or data analytics."
  },
  "plans.p2": {
    kk: "EPAM x TechOrda курсын аяқтап, Java және тест автоматтандыру бойынша білімімді тереңдету.",
    ru: "Закончить курс EPAM x TechOrda и углубить знания Java и автоматизации тестирования.",
    en: "Finish the EPAM x TechOrda course and deepen my knowledge of Java and test automation."
  },
  "plans.p3": {
    kk: "Корей тілін жалғастырып, деңгейімді ресми сертификатпен растау.",
    ru: "Продолжить изучать корейский и подтвердить уровень официальным сертификатом.",
    en: "Continue Korean and confirm my level with an official certificate."
  },
  "plans.p4": {
    kk: "2028 жылы ҚБТУ-ды бітіріп, Кореяда магистратурада оқуды қарастыру.",
    ru: "Окончить КБТУ в 2028 году и рассмотреть магистратуру в Корее.",
    en: "Graduate from KBTU in 2028 and consider a master's degree in Korea."
  },

  /* ---------- contact — e-mail and LinkedIn ---------- */
  "contact.title": {
    kk: "Байланыс",
    ru: "Контакты",
    en: "Contact"
  },
  "contact.text": {
    kk: "Менімен байланысудың ең жақсы жолы — электрондық пошта. Кәсіби байланыс үшін LinkedIn-де де жаза аласыз.",
    ru: "Лучше всего связаться со мной по электронной почте. Для профессиональных контактов можно написать и в LinkedIn.",
    en: "The best way to reach me is by e-mail. For professional contacts you can also write to me on LinkedIn."
  },
  "contact.linkedin": {
    kk: "LinkedIn профилі",
    ru: "Профиль в LinkedIn",
    en: "LinkedIn profile"
  },

  /* ---------- contact form — labels and validation messages ---------- */
  "form.name": {
    kk: "Атыңыз",
    ru: "Ваше имя",
    en: "Your name"
  },
  "form.email": {
    kk: "Электрондық поштаңыз",
    ru: "Ваш e-mail",
    en: "Your e-mail"
  },
  "form.message": {
    kk: "Хабарлама",
    ru: "Сообщение",
    en: "Message"
  },
  "form.submit": {
    kk: "Хат жазу",
    ru: "Написать письмо",
    en: "Write an e-mail"
  },
  "form.note": {
    kk: "Форма сіздің өз пошта қолданбаңызды ашады. Бұл сайт сіздің деректеріңізді сақтамайды және жібермейді.",
    ru: "Форма открывает ваше собственное почтовое приложение. Сайт не хранит и не отправляет ваши данные.",
    en: "The form opens your own e-mail app. This site does not store or send your data."
  },
  "form.errName": {
    kk: "Атыңызды енгізіңіз (кемінде 2 таңба).",
    ru: "Введите имя (не менее 2 символов).",
    en: "Please enter your name (at least 2 characters)."
  },
  "form.errEmailEmpty": {
    kk: "Электрондық пошта мекенжайын енгізіңіз.",
    ru: "Введите адрес электронной почты.",
    en: "Please enter your e-mail address."
  },
  "form.errEmail": {
    kk: "Электрондық пошта мекенжайы дұрыс емес, мысалы: name@example.com.",
    ru: "Неверный адрес электронной почты, например: name@example.com.",
    en: "This e-mail address is not valid, for example: name@example.com."
  },
  "form.errMessage": {
    kk: "Хабарлама кемінде 10 таңбадан тұруы керек.",
    ru: "Сообщение должно содержать не менее 10 символов.",
    en: "The message must be at least 10 characters long."
  },
  "form.mailSubject": {
    kk: "Сайттан хат:",
    ru: "Письмо с сайта:",
    en: "Message from the website:"
  },
  "form.opening": {
    kk: "Пошта қолданбасы ашылуда. Егер ашылмаса, жоғарыдағы мекенжайға тікелей жазыңыз.",
    ru: "Открывается почтовое приложение. Если этого не произошло, напишите напрямую на адрес выше.",
    en: "Your e-mail app is opening. If nothing happens, write to the address above directly."
  },

  /* ---------- privacy ---------- */
  "privacy.title": {
    kk: "Құпиялылық",
    ru: "Конфиденциальность",
    en: "Privacy"
  },
  "privacy.p1": {
    kk: "Бұл сайт cookie файлдарын (келушілерді бақылауға арналған шағын файлдар) және аналитиканы қолданбайды, деректерді серверде сақтамайды. Браузеріңіздің жергілікті жадында (localStorage) тек таңдаған тіліңіз сақталады, оны кез келген уақытта өшіре аласыз.",
    ru: "Этот сайт не использует куки-файлы (cookie — небольшие файлы для отслеживания посетителей) и аналитику и не хранит данные на сервере. В локальном хранилище вашего браузера (localStorage) сохраняется только выбранный язык, и вы можете удалить его в любой момент.",
    en: "This site uses no cookies (small files that track visitors) and no analytics, and it stores nothing on a server. Only your language choice is saved in your browser's local storage (localStorage), and you can clear it at any time."
  },
  "privacy.p2": {
    kk: "Мен телефон нөмірімді, мекенжайымды, бағаларымды және құжаттарымды әдейі жарияламаймын. Сайттағы жалғыз фото — профиль суретім, оны өз қалауыммен қойдым, онда орын туралы дерек жоқ.",
    ru: "Я сознательно не публикую номер телефона, адрес, оценки и документы. Единственное фото на сайте — моё фото профиля: я добавила его сама, в нём нет данных о местоположении.",
    en: "I deliberately do not publish my phone number, address, grades or documents. The only photo on this site is my profile picture, which I chose to add; it contains no location data."
  },

  /* ---------- footer ---------- */
  "footer.copy": {
    kk: "© 2026 Айдана Азаматқызы",
    ru: "© 2026 Айдана Азаматкызы",
    en: "© 2026 Aidana Azamatkyzy"
  },
  "footer.source": {
    kk: "Бастапқы код",
    ru: "Исходный код",
    en: "Source code"
  },
  "footer.privacy": {
    kk: "Құпиялылық",
    ru: "Конфиденциальность",
    en: "Privacy"
  },
  "footer.updated": {
    kk: "Соңғы жаңарту: 2026 жылғы желтоқсан",
    ru: "Последнее обновление: декабрь 2026",
    en: "Last updated: December 2026"
  },

  /* ---------- 404 page ---------- */
  "nf.title": {
    kk: "Бет табылмады — Айдана Азаматқызы",
    ru: "Страница не найдена — Айдана Азаматкызы",
    en: "Page not found — Aidana Azamatkyzy"
  },
  "nf.heading": {
    kk: "Бет табылмады",
    ru: "Страница не найдена",
    en: "Page not found"
  },
  "nf.text": {
    kk: "Сіз іздеген бет жоқ немесе жылжытылған.",
    ru: "Страницы, которую вы ищете, нет или она была перемещена.",
    en: "The page you are looking for does not exist or has been moved."
  },
  "nf.back": {
    kk: "Басты бетке оралу",
    ru: "Вернуться на главную",
    en: "Back to the home page"
  }
};

/* Build per-language tables { kk: {key: text}, ru: {...}, en: {...} } used by app.js. */
window.I18N = (function (texts) {
  var tables = { kk: {}, ru: {}, en: {} };
  Object.keys(texts).forEach(function (key) {
    Object.keys(tables).forEach(function (lang) { tables[lang][key] = texts[key][lang]; });
  });
  return tables;
})(window.TEXTS);

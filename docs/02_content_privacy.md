# T2. Content, privacy and ethics

## Content inventory (kk, ru, en)

Every text exists in all three languages in `src/js/i18n.js` (one key, three values).
"Owner" means who the content belongs to; "Source" means where it came from.

| Block (`data-section`) | Content | kk | ru | en | Source | Owner |
| --- | --- | --- | --- | --- | --- | --- |
| intro | Name, role, short introduction | ✓ | ✓ | ✓ | Written by me, drafted with AI, reviewed by me | Me |
| education | KBTU, Information Systems, expected 2028, previous school | ✓ | ✓ | ✓ | Me | Me |
| subjects | Completed subjects with short descriptions | ✓ | ✓ | ✓ | KBTU curriculum, descriptions by me | Me |
| activities | Achievements (EPAM x TechOrda grant, OOP final project as team leader, Stepik courses) and hobbies (Korean, gym, reading) | ✓ | ✓ | ✓ | Me | Me |
| projects | Smart Campus, GymFlow, ML project, Academic Mobility Portal, this site; links only to public repositories | ✓ | ✓ | ✓ | My public GitHub | Me |
| plans | Study and career plans | ✓ | ✓ | ✓ | Me | Me |
| contact | University e-mail, LinkedIn link and client-side form | ✓ | ✓ | ✓ | Me | Me |
| privacy | Short privacy statement | ✓ | ✓ | ✓ | Written for this site | Me |
| metadata | `<title>`, description, nav labels, buttons, validation messages | ✓ | ✓ | ✓ | Written for this site | Me |
| Profile photo | `src/img/aidana.jpg` (480 × 480, cropped selfie); alt text in all three languages | ✓ | ✓ | ✓ | Taken by me | Me |
| Logo | Initials "AA" drawn in CSS | — | — | — | Own work | Me |
| Icons | Hand-written inline SVG (menu, squiggle), Unicode symbols | — | — | — | Own work | Me |
| Fonts | Nunito, Caveat (self-hosted, SIL OFL 1.1) | — | — | — | Google Fonts open-source projects | The Nunito and Caveat Project Authors |
| Favicon | Inline SVG with initials | — | — | — | Own work | Me |

No photographs, certificates, icon packs or other third-party files are used, except two open-licence fonts.
See [LICENSES.md](../LICENSES.md).

## Public / private / omitted

| Personal detail | Decision | Reason |
| --- | --- | --- |
| Full name (Azamatkyzy Aidana) | Public | Needed for a personal website |
| University, major, year of study, expected graduation | Public | Core content |
| Previous high school name and city | Public | Required by the brief; no class or graduation details |
| Completed subjects (names only) | Public | Required; **grades omitted** |
| Course and project scores (e.g. Stepik %, OOP project points) | Omitted | Scores are a form of grades; achievements are stated without them |
| EPAM x TechOrda grant, Stepik courses, OOP team-leader role | Public | Real achievements stated by me |
| GPA and grades | Omitted | Brief forbids grades |
| Student ID | Not shown as text on the site | Private identifier; it appears only inside the repository URL (`tsis01-24B031602`) because the course requires that name (review R-11) |
| Languages spoken | Public | Relevant to skills |
| Courses outside KBTU (Korean, Java, Stepik) | Public | No group numbers, exam dates or schedule |
| Public GitHub projects | Public | Already public; link only to public repositories |
| Group-project classmates' names | Omitted | I chose not to name them; described as "team of three / five". The Academic Mobility Portal link points to a public repository owned by a teammate, which already shows the members' names there |
| University e-mail (aid_azamatkyzy@kbtu.kz) | Public | Professional contact; not a personal mailbox |
| LinkedIn profile | Public | Professional profile, managed by me |
| Phone number | Omitted | Brief forbids it |
| Home address, exact district | Omitted | Brief forbids it; only "Almaty" is shown |
| Daily schedule, gym times | Omitted | Would show where I am at a given time |
| Health, religion, family details | Omitted | Sensitive and not needed |
| My profile photo (one cropped selfie) | Public | I chose to add it on 4 Dec 2026 (first version used initials only). It shows only my face against a plain wall: no other people, no location, no documents. Re-saved as a new JPEG, so it carries no camera metadata (no GPS) |
| Other personal photographs | Omitted | Not needed; no login area for private content |
| Internship applications in progress | Omitted | Outcome unknown; would be a premature claim |

## Permissions

No information or photograph about another person is published. Group projects are described
without classmates' names. The Academic Mobility Portal entry links to a public repository owned by
a teammate; it is already public and the link adds no new data. The teammates have not been told about the link yet;
if any of them objects, the link will be removed. If a name is added later, written
permission (for example a chat message) will be saved before publishing.

## Risk assessment: oversharing, copyright, false claims, bias, account security

| Risk | What could happen | Control on this site |
| --- | --- | --- |
| Oversharing | Schedule, phone or location lets a stranger find me | Classification above; automated check that no phone pattern appears in the page |
| Copyright | Reused photo, icon or font without a licence | Only two third-party components: the fonts Nunito and Caveat (SIL OFL 1.1, licence texts shipped in `src/fonts/`). Everything else (photo, icons, texts, code) is my own work. Every item, with source, owner and licence, is listed in LICENSES.md |
| False claims | AI adds achievements, certificates or skill levels that are not true | Every sentence reviewed by me against real facts; AI suggestions that invented facts were rejected (see 05_ai_review.md) |
| Bias in generated text | AI uses clichés, gendered or exaggerated wording ("passionate rockstar developer"), or a weaker Kazakh version than English | Plain factual wording; Kazakh and Russian written and checked by a native speaker, not only machine-translated |
| Account security | GitHub, InfinityFree or e-mail account taken over; credentials leaked in the repo | 2FA on GitHub and e-mail; strong unique InfinityFree password; credentials never committed; `git log -p` checked before release |
| Spam to the e-mail | Address on a public page attracts spam | Address shown only in the contact block; acceptable trade-off for a public CV |

## Contact method

A `mailto:` link and a small form. The form checks the fields in the browser, then opens the
visitor's own e-mail program with the subject and message already filled in.
The university address `aid_azamatkyzy@kbtu.kz` and a LinkedIn link are shown; a personal
mailbox is not. The site has no
server code, so it stores nothing and needs no SMTP password. The visitor sees only the
e-mail address. No phone number or social accounts with private content are shown.

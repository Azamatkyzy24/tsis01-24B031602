# T2. Content, privacy and ethics

## Content inventory (kk, ru, en)

Every text exists in all three languages in `src/js/i18n.js` (one key, three values).
"Owner" means who the content belongs to; "Source" means where it came from.

| Block (`data-section`) | Content | kk | ru | en | Source | Owner |
| --- | --- | --- | --- | --- | --- | --- |
| intro | Name, role, short introduction | ✓ | ✓ | ✓ | Written by Aidana, drafted with AI, reviewed by Aidana | Aidana |
| education | KBTU, Information Systems, expected 2028, previous school | ✓ | ✓ | ✓ | Aidana | Aidana |
| subjects | Completed subjects with short descriptions | ✓ | ✓ | ✓ | KBTU curriculum, descriptions by Aidana | Aidana |
| activities | Korean course, Java course, testing course, sport, reading | ✓ | ✓ | ✓ | Aidana | Aidana |
| projects | Course projects with public links only | ✓ | ✓ | ✓ | Aidana's public GitHub | Aidana |
| plans | Study and career plans | ✓ | ✓ | ✓ | Aidana | Aidana |
| contact | E-mail link and client-side form | ✓ | ✓ | ✓ | Aidana | Aidana |
| privacy | Short privacy statement | ✓ | ✓ | ✓ | Written for this site | Aidana |
| metadata | `<title>`, description, nav labels, buttons, validation messages | ✓ | ✓ | ✓ | Written for this site | Aidana |
| Avatar | Initials "AA" drawn in CSS, no photo | — | — | — | Own work | Aidana |
| Icons | Hand-written inline SVG (menu, external link) | — | — | — | Own work | Aidana |
| Favicon | Inline SVG with initials | — | — | — | Own work | Aidana |

No photographs, certificates, fonts, icon packs or other third-party files are used.
See [LICENSES.md](../LICENSES.md).

## Public / private / omitted

| Personal detail | Decision | Reason |
| --- | --- | --- |
| Full name (Azamatkyzy Aidana) | Public | Needed for a personal website |
| University, major, year of study, expected graduation | Public | Core content |
| Previous high school name and city | Public | Required by the brief; no class or graduation details |
| Completed subjects (names only) | Public | Required; **grades omitted** |
| GPA and grades | Omitted | Brief forbids grades |
| Student ID | Not shown as text on the site | Private identifier; it appears only inside the repository URL (`tsis01-24B031602`) because the course requires that name (review R-11) |
| Languages spoken | Public | Relevant to skills |
| Courses outside KBTU (Korean, Java, testing) | Public | Achievements; no group numbers or exam dates |
| Public GitHub projects | Public | Already public; link only to public repositories |
| Group-project classmates' names | Omitted | No written permission collected; described as "team of N" |
| E-mail address | Public | Only contact channel |
| Phone number | Omitted | Brief forbids it |
| Home address, exact district | Omitted | Brief forbids it; only "Almaty" is shown |
| Daily schedule, gym times | Omitted | Would show where Aidana is at a given time |
| Health, religion, family details | Omitted | Sensitive and not needed |
| Photographs of Aidana | Omitted | No login area for private content; initials avatar used instead |
| Internship applications in progress | Omitted | Outcome unknown; would be a premature claim |

## Permissions

No information or photograph about another person is published. Group projects are described
without classmates' names, so no permission was needed. If a name is added later, written
permission (for example a chat message) will be saved before publishing.

## Risk assessment: oversharing, copyright, false claims, bias, account security

| Risk | What could happen | Control on this site |
| --- | --- | --- |
| Oversharing | Schedule, phone or location lets a stranger find Aidana | Classification above; automated check that no phone pattern appears in the page |
| Copyright | Reused photo, icon or font without a licence | No third-party assets at all; LICENSES.md lists own work only |
| False claims | AI adds achievements, certificates or skill levels that are not true | Every sentence reviewed by Aidana against real facts; AI suggestions that invented facts were rejected (see 05_ai_review.md) |
| Bias in generated text | AI uses clichés, gendered or exaggerated wording ("passionate rockstar developer"), or a weaker Kazakh version than English | Plain factual wording; Kazakh and Russian written and checked by a native speaker, not only machine-translated |
| Account security | GitHub, InfinityFree or e-mail account taken over; credentials leaked in the repo | 2FA on GitHub and e-mail; strong unique InfinityFree password; credentials never committed; `git log -p` checked before release |
| Spam to the e-mail | Address on a public page attracts spam | Address shown only in the contact block; acceptable trade-off for a public CV |

## Contact method

A `mailto:` link and a small form. The form checks the fields in the browser, then opens the
visitor's own e-mail program with the subject and message already filled in. The site has no
server code, so it stores nothing and needs no SMTP password. The visitor sees only the
e-mail address. No phone number or social accounts with private content are shown.

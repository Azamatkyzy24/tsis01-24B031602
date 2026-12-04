---
id: 3
date: 2026-12-04
tool: Claude (claude.ai, agent mode with file and shell tools)
model: Claude Opus 5.5
stage: testing
---
## Prompt summary

Manual testing of the translations. Aidana reviewed the Kazakh and Russian versions in the live preview as a native speaker and
reported five defects with screenshots: an unexplained technical term ("cookie", "localStorage"),
a wrong fact (Russian level), an unnatural button label, a wrong verb form and a wrong
translation of "при Посольстве" ("жанындағы").

## Exact prompt

Attachments: six screenshots of the preview (privacy block in ru and kk, language tags in ru,
the "Маған жазу" button, the subjects note in kk, the Korean-course item in kk).

```text
1. почему cookie не меняется ни на русском ни на казахском, могут же быть люди которые не знают что это такое. 2. Сделай чтобы русский язык стоял как продвинутый а не родной во всех языках. 3. Маған жазу замени Менімен байланысу. 4. Бағала жарияланбайды емес, Бағалар жарияланбаған. 5. Корей Республикасы Елшілігі жанындағы... деген сөйлемдегі жанындағы деп аударған қате, дұрыстап аудар.
```

## Complete response

The assistant changed five keys in `src/js/i18n.js` and the English fallback in `src/index.html`.
It re-ran the checks (23 passed, 0 failed), republished the preview and replied:

> Все 5 пунктов исправлены, превью уже обновлено. Все 23 автоматические проверки снова проходят.
>
> 1. **Cookie.** Теперь на каждом языке рядом стоит объяснение простыми словами:
>    - RU: «не использует куки-файлы (cookie — небольшие файлы для отслеживания посетителей)…»
>    - KK: «cookie файлдарын (келушілерді бақылауға арналған шағын файлдар)…»
>    - EN: «no cookies (small files that track visitors)…»
>
>    Само слово cookie осталось в скобках: это общепринятый термин, и автоматическая проверка T-11 ищет его в тексте. «localStorage» тоже теперь пояснено: «локальное хранилище браузера» / «браузеріңіздің жергілікті жады».
> 2. **Русский язык:** на всех трёх языках теперь «продвинутый»: «Орыс тілі — жоғары деңгей», «Русский — продвинутый», «Russian — advanced».
> 3. **Кнопка:** «Маған жазу» заменено на «Менімен байланысу».
> 4. **Оценки:** теперь «Бағалар жарияланбаған».
> 5. **Корейский:** теперь «Корея Республикасы Елшілігінің Корей білім беру орталығында корей тілін оқимын, қазір 3-деңгейдемін.» Русский вариант («при Посольстве») остался без изменений, там это обычная формулировка.
>
> Эти исправления — хорошее доказательство для отчёта: требование T5 говорит, что переводы должен проверить сам студент. Это записано как отдельный AI-обмен (этап debugging): 5 дефектов перевода, которые нашла ты и исправил ИИ. Если найдёшь ещё что-то в казахской или русской версии, присылай так же.


## Follow-up prompt (same review, 2026-12-04 11:15)

Attachment: screenshot of the Kazakh heading "Сәлем, мен — Айдана".

```text
Айдана емес Айданамын деп тұру керек
```

Response: the assistant changed `intro.hello` (kk) to «Сәлем, мен» and `intro.firstName` (kk) to
«Айданамын», so the heading now reads «Сәлем, мен Айданамын». The dash was removed because Kazakh uses the
personal ending (-мын) instead. Russian and English were not changed. The checks still passed (23/23) and the preview was republished.
It replied in Kazakh: «Түзетілді: енді тақырып «Сәлем, мен Айданамын» болып тұр (сызықшасыз). Превью жаңартылды.»

Problem found: the AI copied the English sentence structure ("Hi, I'm Aidana") word for word into Kazakh. That is
grammatical in Russian but unnatural in Kazakh. This is a bias in generated text towards the English pattern.

## Second follow-up prompt (after the redesign, 2026-12-04 16:47)

Attachments: four screenshots of the Kazakh section titles on the live site.

```text
"білімім", "жобаларым",  "жетістіктерім мен хоббилерім" деп өзгертші  және белсенділігім деген сөзді алып тастап тек "хоббилерім" дегенді қалдыр
```

Response: the assistant changed four Kazakh keys in `src/js/i18n.js` (`education.title` «Білімім»,
`projects.title` «Жобаларым», `activities.title` «Жетістіктерім мен хоббилерім», `activities.hobTitle`
«Хоббилерім») and left Russian, English and the navigation labels unchanged. It bumped the file version to
`?v=20261204c` so browsers load the new texts, re-ran the checks (24 passed) and replied in Kazakh:
«Өзгертілді: «Білімім», «Жобаларым», «Жетістіктерім мен хоббилерім» және «Хоббилерім». Мәзірдегі
қысқа атаулар («Білімі», «Жобалар», «Белсенділік») өзгеріссіз қалды — оларды да өзгерту керек пе?»

Problem found: the AI titles were impersonal ("Білімі" = "his/her education") on a page written in the
first person; the owner made them personal. Recorded as manual test T-34.

Aidana answered the question (16:49): «иә, оларды да өзгерту керек». The assistant changed the Kazakh navigation
labels `nav.education` «Білімім», `nav.projects` «Жобаларым» and `nav.activities` «Жетістіктерім» (shortest
form of the new section title), bumped the version to `?v=20261204d`, checked that the longer labels do not
overflow the header at 320–1280 px, and re-ran the checks (24 passed).

## Note on the stage

The reply calls this a debugging exchange. It was later filed as **testing**, because it records Aidana's
manual test of the translations; exchange 04 is the debugging exchange.

## Output used

All five corrections (commit after this file, "fix: translation defects found in native-speaker review").

## Problems found

- These were real defects in AI-generated text. The automated checks could not find them: T-01/T-02
  only prove that the text *is* Kazakh/Russian, not that it is correct or natural.
- The English version also had the unexplained term, so it was changed too for consistency.
- The fact "Russian — native" came from earlier saved notes, not from this assignment. It was wrong for
  the site, which shows why every fact must be checked by the owner.

## Changes made

`intro.tag2` (kk/ru/en), `intro.ctaContact` (kk), `subjects.note` (kk), `activities.a1d` (kk),
`privacy.p1` (kk/ru/en); English fallback in `index.html` for `intro.tag2` and `privacy.p1`.

## Verification sources

- Aidana's native-speaker review (this prompt).
- `python3 tests/run_checks.py http://localhost:8765`: 23 passed (T-11 still finds "cookie" and
  "localStorage" in all languages; T-25 confirms the HTML fallback equals English).

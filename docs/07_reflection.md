# Reflection (400-600 words)

## From first prompt to launch

My first prompt was very short: "let's do this assignment", with the brief, the submission guide and the
template attached. The AI assistant (Claude) did not start with code. It first wrote the requirements,
the privacy classification and the design, and asked me nine questions about my real facts. Where it did not
know something, it left clearly marked placeholders instead of inventing a school or achievements. I think
this was the most important difference from my earlier vibe-coding experience in Bolt.new: the code came
after the requirements, so every part of the site can be traced to an FR, NFR or acceptance criterion.

The first usable version already had all eight sections, three languages and a mobile menu. However, it
changed a lot before launch. An independent reviewer agent found twelve issues. The most serious one was that
without JavaScript the contact form put the visitor's message into the URL. The design also changed: my
first idea was a PHP contact form, but InfinityFree restricts `mail()`, so the form now opens the visitor's own
e-mail app and the site stores nothing. Later I asked for a refactoring, and the translations moved to one
entry per key with Kazakh, Russian and English side by side, plus a tool that keeps the English fallback in sync.

## What I verified

I did not accept the AI output without checking it. Twenty-four automated browser checks cover every
acceptance criterion, including an accessibility scan with axe-core. They caught a mistake in one of the
reviewer's own suggestions: the label it proposed for the language buttons broke the WCAG rule that the
accessible name must contain the visible text. So "AI review" does not mean "correct"; every finding
needed evidence.

The most useful verification was my own reading as a native speaker. The automated tests could only prove
that the text was Kazakh or Russian, not that it was good. I found six problems: unexplained words like
"cookie", a wrong fact (my Russian level), an unnatural button label, a wrong verb form, a wrong translation
of "при Посольстве" and a greeting that copied the English sentence pattern. I also found that the footer
Privacy link seemed to do nothing at the bottom of the page. The Privacy-link fix got a new
automated test (T-26); the translation fixes were re-checked by hand. Finally, I checked the deployed site on my laptop and phone, and a classmate tested it on her iPhone in Safari.

## Remaining limitations

- Kazakh and Russian need JavaScript; without it the page is shown in English.
- The contact form depends on the visitor having an e-mail app and gives no delivery confirmation.
- Automated tests ran only in Chromium; other browsers were checked by hand.
- HTTPS relies on InfinityFree's shared certificate, and HSTS is not enabled yet.
- I decided not to publish course scores, so some achievements are described without numbers.

## Next improvement

Next I would add a Korean version of the site, because I study Korean and it fits my plan to apply for a
master's degree in Korea. I would also run the test script automatically on every push with GitHub Actions,
so that a broken translation or layout is found before it is uploaded.

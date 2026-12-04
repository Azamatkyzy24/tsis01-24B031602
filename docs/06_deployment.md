# T8. Deployment and launch

## Hosting platforms (all must use HTTPS)

| Platform | Used for | URL | HTTPS |
| --- | --- | --- | --- |
| InfinityFree (free plan, free subdomain) | Hosting the website | https://24b031602.freedev.app/ | Yes, system-wide certificate for free subdomains |
| GitHub | Public source repository | https://github.com/Azamatkyzy24/tsis01-24B031602 | Yes |
| Claude (claude.ai) | AI coding assistant / vibe-coding platform | see `submission/02_Source.txt` | Yes |

Nothing was bought: no paid hosting, domain or AI subscription was purchased for this project.

## Public URL

**https://24b031602.freedev.app/**

## Release tag

`v1.0` on the final commit (`git tag v1.0 && git push origin v1.0`). The full 40-character SHA of `v1.0`
(`git rev-parse v1.0`) is entered in the submission form. A file cannot contain the SHA of the commit it is
part of, so `submission/04_Demo.txt` names the tag.

## Launch date

4 December 2026: first upload and check of the live site.

## Deployment steps

1. Created an InfinityFree account and the free subdomain `24b031602.freedev.app` (the brief's suggested
   pattern "StudentID.freedev.app").
2. Tried to request an SSL certificate. InfinityFree answered that free subdomains no longer support custom
   certificates and are protected automatically by a system-wide certificate, so no certificate was needed.
3. Opened the File Manager, uploaded the **contents** of `src/` into `htdocs/` (first launch: `index.html`, `404.html`,
   `favicon.svg`, `.htaccess`, `css/`, `js/`) and checked that the file sizes matched the local files.
   Since the redesign `src/` also contains `fonts/` and `img/`; the current upload is the whole `src/` folder as one
   zip, unpacked with **Upload & Unzip** in `htdocs`.
4. Deleted InfinityFree's placeholder files (`index2.html`, "files for your website should be uploaded here!").
5. Opened the public URL and checked it (see below).

## Screenshots

| Screenshot | File |
| --- | --- |
| Uploaded files in `htdocs` (File Manager), taken right after upload and **before** the placeholder files were deleted in step 4 | `docs/evidence/manual/deploy_htdocs_files.png` |
| Live site, Kazakh, desktop | `docs/evidence/manual/m04_hosted_kk_desktop.png` |
| Live site on my classmate's iPhone 15 (Safari): English, Russian, project link | `docs/evidence/manual/t31_classmate_iphone_*.png` |


## Checks on hosted site

| Check | Result | Test |
| --- | --- | --- |
| Site opens from the free subdomain on a laptop (Chrome, Windows); KK, RU and EN correct | PASS | T-30 |
| Classmate on iPhone 15 (Safari): languages, menu, empty form, project link (3 screenshots + written note) | PASS | T-31 |
| My own phone: HTTPS, KK/RU/EN, menu | PASS | T-32 |
| Unknown URL `/abc` shows the site's own 404 page (`.htaccess` `ErrorDocument` works) | PASS | T-33 |
| "Source code" link opens the public GitHub repository | PASS | T-29 follow-up |
| After the redesign: pastel design, profile photo and new texts live (laptop, Chrome, dark mode) | PASS | T-35 |
| After the redesign: Kazakh titles and menu, Russian version (laptop) | PASS | T-36, T-37 |
| After the redesign: my iPhone (EN, light mode) | PASS | T-38 |
| After the redesign: own 404 page in the new style | PASS | T-39 |
| Live files in `htdocs` have the same sizes as `src/`, including `fonts/` and `img/` | PASS | T-40 |

## Redeploy after the redesign

After the pastel redesign (exchange 07), `htdocs-upload.zip` was unpacked into `htdocs`, but the live site still
looked unchanged. The most likely cause is caching: the browser and the host kept serving the old
`css/style.css` under the same address. Fix: the CSS and JS links
now carry a version (`style.css?v=20261204b`), so a new version is a new address and is always downloaded.
The version must be bumped on every deploy (AGENTS.md).

Redeploy steps used for every later change (redesign, Kazakh titles, profile photo):

1. Bump the `?v=` version in `index.html` and `404.html`.
2. Zip the contents of `src/` (now: `index.html`, `404.html`, `favicon.svg`, `.htaccess`, `css/`, `js/`, `fonts/`, `img/`).
3. File Manager → `htdocs` → **Upload & Unzip**, allow overwrite.
4. Open the site with Ctrl+F5 and check the change.

The last redeploy (privacy sentence about the photo) hit two File Manager errors: **Upload & Unzip** answered
"Invalid response from server", and a normal upload then failed with "Authentication…" because the File Manager
session had expired. I reopened the File Manager from the InfinityFree dashboard and uploaded the three changed
files (`index.html`, `404.html`, `js/i18n.js`) one by one. Result checked in T-35.

## Hosting limitations

- During setup the InfinityFree dashboard showed "Control Panel on https://cpanel.infinityfree.com unreachable".
  This was an outage on the host's side. The File Manager still worked.
- Custom SSL certificates are not available for free subdomains; HTTPS depends on InfinityFree's
  shared certificate.
- PHP `mail()` is restricted on free hosting, so the contact form opens the visitor's own e-mail app (DD-02).
- A new free subdomain can take some time before it resolves everywhere.
- The automated checks could not be run from the AI assistant's environment against the live site, because its
  network only allows package registries and GitHub. The deployed site was therefore checked by hand
  (T-30 … T-33, T-35 … T-40). `tests/run_checks.py` can be run against the live URL from any laptop with Python and Node.

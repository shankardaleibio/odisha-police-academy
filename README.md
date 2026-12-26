# Odisha Police Academy

Mobile-first bilingual (Odia + English) study PWA for Odisha Police Constable preparation.

## Included
- Responsive installable PWA and offline cache
- Odisha GK, General Studies, Computer Awareness, language and reasoning notes
- Topic-wise practice and mixed mock practice from included question bank
- Correct/wrong/unattempted scoring (+1 / -0.25 / 0)
- Local progress history, accuracy and study checklist
- Local-only admin workspace to add/import/export questions
- Scheduled RSS collection workflow for public current-affairs feeds

## Important accuracy note
The seeded questions and notes are starter material, not an official question bank. The mock test uses the questions currently present in `data/questions.json`; it will not pretend to have 100 unique questions if fewer are available. The current-affairs collector stores source title, date, summary and original link. Review the source and relevance before treating an item as exam fact. Recruitment scheme and marking rules can change; always follow the latest official notification.

## Deploy to GitHub Pages (Android-friendly)
1. Create a public repository named `odisha-police-academy` under `shankardaleibio`.
2. Upload all files and folders from this project ZIP to the repository root (not inside another nested folder).
3. In GitHub: **Settings → Pages → Build and deployment → Deploy from a branch → main → / (root) → Save**.
4. Open `https://shankardaleibio.github.io/odisha-police-academy/`.
5. In Chrome Android, open the site menu and choose **Install app** or **Add to Home screen**. HTTPS is required for service workers.
6. Go to **Actions** and enable workflows if GitHub asks. The scheduled feed workflow runs daily at 01:30 UTC (07:00 IST). You can also run it manually using **Run workflow**.

## Automatic collection
`.github/workflows/update-content.yml` runs `scripts/update_content.py`. It fetches the PIB RSS feed and the Odisha Chief Minister press-release listing, normalises items, removes duplicates and writes `data/current-affairs.json`. It does not scrape login-protected sites or bypass paywalls. If a source changes its page format or blocks automated requests, that source may stop updating; inspect the Actions run log.

## Admin limitations and security
GitHub Pages is static hosting. The Admin workspace saves additions in the current browser's localStorage only; it does not publish them to all users. To publish shared questions, edit `data/questions.json` and commit to GitHub. Never put a GitHub token, API key, admin password or private data in frontend code. For multi-user secure admin, a separate authenticated backend is required.

## Official links
- Odisha Police Constable page: https://police.odisha.gov.in/en/sun/homepage/join-as-constable
- Odisha Police: https://police.odisha.gov.in/
- Odisha CM press releases: https://cm.odisha.gov.in/en/media-library/press-release
- PIB RSS: https://www.pib.gov.in/ViewRss.aspx?lang=1&reg=1
- OUSSSC: https://osssc.gov.in/ (verify the correct current recruiting authority and notice before applying)

## Test checklist
- Open `index.html` via a local web server or GitHub Pages (service workers do not work reliably from `file://`).
- Test navigation, quiz answer/review, scoring, local question creation, JSON import/export and reload persistence.
- Test install prompt on supported Chrome Android; otherwise use Chrome menu → Add to Home screen.
- Run the GitHub Actions workflow manually and inspect `data/current-affairs.json`.

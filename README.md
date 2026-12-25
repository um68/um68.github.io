# um68.github.io

Developer website for the apps by Uwe Meier, served by GitHub Pages at https://apps.meier-clan.net
(custom domain since 2026-12-21, `CNAME` file; https://um68.github.io/... redirects there).

- `index.html` – developer/support page (App Store "Developer Website" / Marketing URL)
- `site.css` – the one stylesheet of all pages (App Store look; privacy policies as an iOS sheet)
- `img/` – main page art: wood texture
- `demos.html` (all games, linked on the main page) and `<group>/demos.html` – demo videos: games in the side panel, devices as tabs, each game with four videos `<group>/video/<key>-<duo|ipad|pro|mini>.mp4` + `.jpg`; linked in the header of the group's page. Made by
  `make-demos.py` from its list; the videos (drawn iPhone, iPad, folding iPhone Duo) by `foldvideo.swift` and
  `foldrec.sh` (`AppStore/_tools` in the ios-boardgames repo).
- `boardgames/` – Board Games: `index.html` (store-style app list, App Store links), `privacy.html` (privacy policy
  for these four apps; keep the URL, it is in App Store Connect and AdMob), `icons/` (180 px app icons), `img/`
  (map texture, app tiles)
- `puzzles/` – Puzzles, same structure (own page since 2026-12-24, before that part of `boardgames/`): `privacy.html`
  is the policy for these five apps. Until their 3.1 is live, their store pages still link to `boardgames/privacy.html`:
  the notice "Looking for a puzzle game?" there is for them (remove it when all five have
  the new URL, BG-145)
- The two policies have the same text except for the list of games: **change both**
- The tiles and `hero-1200.jpg` of both are made by `AppStore/_tools/web.sh` in the ios-boardgames repo; `img/screens/`
  are real app screens
- `cardgames/` – Solitaire & Card Games, same structure: `index.html`, `privacy.html` (policy for these eleven
  apps from version 2.0), `icons/`, `img/`. The tiles and `hero-1200.jpg` are made by
  `AppStore/_tools/web.sh` in the ios-cardgames repo; `img/screens/` are real app screens. Klondike, Free Cell and Mrs. Mop show "Soon" until they are back on sale
- `appanalytics/` – App Analytics (repo ios-appanalytics, not in the App Store): only `privacy.html`, needed for its Google sign-in
  (keep the URL, it is in the Google Cloud project's consent screen). On purpose not linked from the main page
- `app-ads.txt` – Google AdMob authorized sellers file (must stay at the site root)

**Changed `site.css`? Run `./stamp-css.sh`** before committing (new version in the stylesheet link of every page, so
no browser shows a new page with its saved old stylesheet).

To change something: edit the file, update the "Last updated" date in the privacy policy you changed,
commit and push to `main`. GitHub Pages publishes it within a minute or two.

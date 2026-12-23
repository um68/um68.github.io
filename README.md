# um68.github.io

Developer website for the apps by Uwe Meier, served by GitHub Pages at https://apps.meier-clan.net
(custom domain since 2026-12-21, `CNAME` file; https://um68.github.io/... redirects there).

- `index.html` – developer/support page (App Store "Developer Website" / Marketing URL)
- `site.css` – the one stylesheet of all pages (App Store look; privacy policies as an iOS sheet)
- `img/` – main page art: wood texture
- `boardgames/` – Board Games & Puzzles: `index.html` (store-style app list, App Store links), `privacy.html`
  (privacy policy for these nine apps; keep the URL, it is in App Store Connect and AdMob),
  `icons/` (180 px app icons), `img/` (map texture, app tiles). The tiles and `hero-1200.jpg` are made by
  `AppStore/_tools/web.sh` in the ios-boardgames repo; `img/screens/` are real app screens
- `cardgames/` – Solitaire & Card Games, same structure: `index.html`, `privacy.html` (policy for these eleven
  apps from version 2.0), `icons/`, `img/`. The tiles and `hero-1200.jpg` are made by
  `AppStore/_tools/web.sh` in the ios-cardgames repo; `img/screens/` are real app screens. Klondike, Free Cell and Mrs. Mop show "Soon" until they are back on sale
- `app-ads.txt` – Google AdMob authorized sellers file (must stay at the site root)

To change something: edit the file, update the "Last updated" date in the privacy policy you changed,
commit and push to `main`. GitHub Pages publishes it within a minute or two.

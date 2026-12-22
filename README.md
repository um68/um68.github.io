# um68.github.io

Developer website for the apps by Uwe Meier, served by GitHub Pages at https://apps.meier-clan.net
(custom domain since 2026-12-21, `CNAME` file; https://um68.github.io/... redirects there).

- `index.html` – developer/support page (App Store "Developer Website" / Marketing URL)
- `site.css` – the one stylesheet of all pages (App Store look; privacy policies as an iOS sheet)
- `img/`, `icons/` – main page art: wood texture, icons of the solitaire and card games (180 px)
- `boardgames/` – Board Games & Puzzles: `index.html` (store-style app list, App Store links), `privacy.html`
  (privacy policy for these nine apps; keep the URL, it is in App Store Connect and AdMob),
  `icons/` (180 px app icons), `img/` (banner screens, map texture, app banners)
- The solitaire and card games have no privacy policy here for now (the old `privacy.html` was removed
  on 2026-12-22); they get a group page and policy of their own with their next update.
- `app-ads.txt` – Google AdMob authorized sellers file (must stay at the site root)

To change something: edit the file, update the "Last updated" date in the privacy policy you changed,
commit and push to `main`. GitHub Pages publishes it within a minute or two.

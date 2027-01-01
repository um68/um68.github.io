# um68.github.io

Developer website for the apps by Uwe Meier, served by GitHub Pages at https://apps.meier-clan.net
(custom domain since 2026-12-21, `CNAME` file; https://um68.github.io/... redirects there).

**All pages for iPhone, iPad and Mac are in `ios/`** (moved there 2026-12-31, to make room for `android/`). Always write `/ios/` in small letters.
At the top level are only:

- `index.html` – the start page (since 2027-01-01): choose iPhone, iPad & Mac or Android, and help for both. Written by hand, no forward any more; old links with `#...` still go to `ios/`.
  The iOS pages don't link to it: the App Store's Marketing URL is `/ios/`, and Apple doesn't want other platforms named there. An Android app is live: "Coming soon" goes
- `forwards.txt`, `make-forwards.py` – **the old addresses** (`boardgames/`, `puzzles/`, `cardgames/`, `support/`, `demos.html`): small pages that send visitors on to `ios/`, and
  full copies of the three privacy policies. Never remove one: app versions in the store link to them. **Never edit the pages there**, only those in `ios/`, then run `ios/stamp-css.sh` or `make-forwards.py`
- `hooks/pre-commit` – refuses a commit while the copies don't match. Once per clone: `git config core.hooksPath hooks`
- `404.html` – sends old picture and video addresses and `/iOS/` to the right place
- `appanalytics/` and `app-ads.txt` stay here (below)

- `img/` – the start page's two tiles: a board game, a puzzle and cards together on felt (owner, 2027-01-01: not the world map again). Made by `AppStore/_tools/start_web.sh` in the ios-boardgames repo

In `ios/`:

**No two tiles on one page with the same background** (owner, 2027-01-01): board games on teal felt, puzzles on wood, card games on the map.
The app tiles on the Board Games and Puzzles pages lie on felt in the color of the app's icon (`ICONCOLOR` in `web.sh`, owner, 2027-01-01).

- `index.html` – developer/support page (App Store "Developer Website" / Marketing URL)
- `site.css` – the one stylesheet of all pages (App Store look; privacy policies as an iOS sheet)
- `img/` – main page art: wood texture
- `demos.html` (all games, linked on the main page) and `<group>/demos.html` – demo videos: games in the side panel, devices as tabs, each game with four videos `<group>/video/<key>-<duo|ipad|pro|mini>.mp4` + `.jpg`; linked in the header of the group's page. Made by
  `make-demos.py` from its list; the videos (drawn iPhone, iPad, folding iPhone Duo) by `foldvideo.swift` and
  `foldrec.sh` (`AppStore/_tools` in the ios-boardgames repo).
- `boardgames/` – Board Games: `index.html` (store-style app list, App Store links), `privacy.html` (privacy policy
  for these apps; the URL is in App Store Connect and AdMob), `icons/` (180 px app icons), `img/`
  (map texture, app tiles)
- `puzzles/` – Puzzles, same structure (own page since 2026-12-24, before that part of `boardgames/`): `privacy.html`
  is the policy for these five apps. Until their 3.1 is live, their store pages still link to `boardgames/privacy.html`:
  the notice "Looking for a puzzle game?" there is for them (remove it when all five have
  the new URL, BG-145)
- The two policies have the same text except for the list of games: **change both**
- The tiles and `hero-1200.jpg` of both are made by `AppStore/_tools/web.sh` in the ios-boardgames repo; `img/boards/`
  are the boards and puzzles moving in the header (`boards_web.sh` there: cut out, no device around them; owner, 2026-12-30)
- `cardgames/` – Solitaire & Card Games, same structure: `index.html`, `privacy.html` (policy for these eleven
  apps from version 2.0), `icons/`, `img/`. The tiles and `hero-1200.jpg` are made by
  `AppStore/_tools/web.sh` in the ios-cardgames repo; `img/screens/` are real app screens, `<device>-<game>.jpg`, for the
  header, which draws each device around them (`.dev` in `site.css`: iPhone and iPad upright and sideways, iPhone Duo closing and opening, for which
  `duoopen-<game>` and `duoclosed-<game>` show the same position). Whole screens only, a cropped one cuts through the cards.
  Pictures and videos of the card games: one light look each, no dark themes, never several themes in one (owner, 2026-12-30). Klondike, Free Cell and Mrs. Mop show "Soon" until they are back on sale
- `cardgames/themes.html#<theme>` – the theme picker of the apps to try out; everything in it comes from `img/looks/looks.json` and the
  pictures there, the game on the iPad below it from `img/looks/games/` (its cards in every front, and `game.json`, the app's own layout and panel colors) (made from the app's own cards, `AppStore/_tools` in the ios-cardgames repo). A new theme: new pictures and an entry there, and a tile in `index.html`
- `support/` – help and questions for all apps: a list of apps and topics, each with its own page. **Never edit the `.html` files or `search.js` there**, they are made by
  `make-support.py` from `support/_src/*.md` (each question is written once and appears on every page it fits: `for:`/`not:` say which apps, `since:` the version it needs).
  After a change: in `ios/`, `python3 make-support.py && ./stamp-css.sh`. An id (`@ id:`) never changes once published, links to answers use it. A new app: one line in `APPS`.
  Version 4.0 / 3.0 is out: add it to `RELEASED` in the script, the "From 4.0" marks go away

In `android/` (since 2027-01-01; not linked from the iOS pages until the first Android app is in Google Play):

- `index.html` – the three Android apps (Board Games, Puzzles, Solitaire), all "Soon". An app is live: its "Soon" becomes a link to Google Play; all are: the note away
- `privacy.html` – one privacy policy for all three, `terms.html` – the terms of service Google asks a trader for. The policy is **not a copy** of the iOS ones: Android has no tracking prompt, so the
  advertising ID is used unless the player deletes it. It has to fit `AndroidServicesKit` and Google's Data safety answers; a new service (e.g. Google Play Games) goes in before the app that uses it
- `support/index.html` – help, one page written by hand (not made by `make-support.py`); `icons/` – the apps' icons. Pictures and `site.css` come from `ios/`

At the top level:

- `appanalytics/` – App Analytics (repo ios-appanalytics, not in the App Store): only `privacy.html`, needed for its Google sign-in
  (keep the URL, it is in the Google Cloud project's consent screen). On purpose not linked from the main page
- `app-ads.txt` – Google AdMob authorized sellers file (must stay at the site root)

**Changed `site.css`? Run `ios/stamp-css.sh`** before committing (new version in the stylesheet link of every page, so
no browser shows a new page with its saved old stylesheet).

To change something: edit the file, update the "Last updated" date in the privacy policy you changed,
commit and push to `main`. GitHub Pages publishes it within a minute or two.

## Apps that aren't released yet

`releases.js` holds everything about that, for all pages: the note at the top ("Some pictures, videos and features on this page
belong to new versions ...") and the App Store IDs of apps that aren't in the store yet (they get "Soon" and no link).
- A new app is live: take its line out of `soon`.
- All new versions are out: set `note` to `''`. Then "From version 4.0, ..." in the texts can become plain "Every game is free" again.
- The two Christmas puzzle apps are not on the pages until their release (late 2027, owner 2026-12-30). Their pictures stay in `puzzles/`;
  the section, header boards and icons are in the commit "Christmas apps off the pages": take them back from there. The two privacy pages don't name them either:
  put them back into `puzzles/privacy.html` BEFORE they are submitted.

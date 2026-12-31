#!/usr/bin/env python3
"""Writes the support pages (support/*.html and support/search.js) from the texts in support/_src/. Every question is written once
there and appears wherever it belongs: on its topic page and on the page of each app it fits.
  support/_src/<topic>.md   questions of a topic; games.md = rules of the games; apps.md = questions about single apps
  ## heading, ### question, then a line "@ id: ...; top; for: ...; not: ...; since: 4.0; words: ..."
     id     part of the link, never change it once published
     top    shown at once on the app pages; the others after "Show all"
     for / not   boards, puzzles, cards or the names of app icons (nothing = every app)
     since  shows "From 4.0" (a line "@ since: ..." below the title: for the whole file). RELEASED below switches it off
     words  for the search: what people would type
  Text: **bold**, *italic*, [text](link), (topic:ads#bad-ad) = link to another answer, [[Menu > New Game]] = a way through menus,
        "- " and "1. " lists, "> " a tip, {app} the app's name, ::name = one of the building blocks below (WIDGETS).
New app: a line in APPS. Afterwards run this script, then ./stamp-css.sh."""
import html, json, os, re, sys
from urllib.parse import quote
os.chdir(os.path.dirname(os.path.abspath(__file__)))
SRC, OUT, MAIL = "support/_src", "support", "apps@meier-clan.net"
RELEASED = set()   # versions that are out everywhere, e.g. {"4.0", "3.0"}: no "From ..." for them any more

GROUPS = {"boards": ("Board Games", "boardgames", "board-play"), "puzzles": ("Puzzles", "puzzles", "puzzle-play"),
          "cards": ("Solitaire & Card Games", "cardgames", "card-play")}
# icon name: (group, name, name on the Home Screen, App Store ID (None = "Soon"), line below the name, rules in games.md)
APPS = {
 "board-game-collection": ("boards", "Board Game Collection", "Board Game Collection", 408463633, "19 classics in one app",
   "fourinarow tictactoe tictactoe5 fiveinarow gomoku achi nineholes yinyang yinyang2 checkers pool morris9 morrisfly morris356 hex amazons"),
 "checkers-and-draughts": ("boards", "Checkers and Draughts", "Checkers and Draughts", 400196847, "Checkers from all over the world", "checkers checkersrules junior pool alquerque"),
 "nine-mens-morris": ("boards", "Nine Men's Morris", "Nine Men's Morris", 424610463, "Seven games of mills", "morris9 morrisfly morris356 morris12 lasker"),
 "yin-and-yang": ("boards", "Yin and Yang", "Yin and Yang", 406492638, "Turn the stones", "yinyang yinyang2 yinyangsizes"),
 "mancala": ("boards", "Mancala & Oware", "Mancala", 6851394803, "Six sowing games", "mancala oware congkak pallanguzhi bao baokiswahili"),
 "viking-chess": ("boards", "Viking Chess", "Viking Chess", 6851395753, "Hnefatafl and other old hunts", "hnefatafl copenhagen tablut smalltafl fox fanorona konane alquerque surakarta"),
 "dots-and-boxes": ("boards", "Dots & Boxes", "Dots & Boxes", 6851394474, "Eleven boards, one pencil", "dots dotsboards"),
 "picture-scrambler": ("puzzles", "Picture Scrambler", "Picture Scrambler", 427028003, "Turn and swap the tiles", "scrambler"),
 "picture-scrambler-2": ("puzzles", "Picture Scrambler 2", "Picture Scrambler 2", 567477072, "More pictures to unscramble", "scrambler"),
 "brain-teaser-extreme": ("puzzles", "Slide Puzzle: Brain Teaser", "Slide Puzzle", 429102963, "Formerly Brain Teaser Extreme", "slidepuzzle"),
 "solitaire-collection": ("cards", "Solitaire Collection", "Solitaire Collection", 1032999047, "Ten games in one app",
   "klondike spider freecell yukon russian canfield fortythieves egypt bakersdozen mrsmop"),
 "spider-solitaire": ("cards", "Spider Solitaire", "Spider Solitaire", 575253036, "One, two or four suits", "spider"),
 "klondike-solitaire": ("cards", "Klondike Solitaire", "Klondike Solitaire", None, "The classic", "klondike"),
 "free-cell": ("cards", "Free Cell Solitaire", "Free Cell", None, "Every card in view", "freecell"),
 "40-thieves": ("cards", "40 Thieves Solitaire", "40 Thieves", 584373764, "Two decks, one pass", "fortythieves"),
 "thieves-of-egypt": ("cards", "Thieves of Egypt", "Thieves of Egypt", 586981044, "A pyramid of cards", "egypt"),
 "yukon-solitaire": ("cards", "Yukon Solitaire", "Yukon", 925365366, "Move whole groups", "yukon"),
 "russian-solitaire": ("cards", "Russian Solitaire", "Russian", 920818221, "Yukon, but harder", "russian"),
 "canfield-solitaire": ("cards", "Canfield Solitaire", "Canfield", 918501498, "Empty the reserve", "canfield"),
 "bakers-dozen-solitaire": ("cards", "Baker's Dozen Solitaire", "Baker's Dozen", 926016904, "Thirteen columns", "bakersdozen"),
 "mrs-mop": ("cards", "Mrs. Mop Solitaire", "Mrs. Mop", None, "Spider with open cards", "mrsmop"),
}
TOPICS = ["start", "friend", "ads", "purchases", "board-play", "card-play", "puzzle-play", "gamecenter", "fix", "privacy", "contact"]
# Side panel: these are at the bottom, below the apps, and these first in their group of apps; the other topics are at the top
LAST_TOPICS = ["contact", "privacy"]
FIRST_IN_GROUP = {"boards": "board-play", "puzzles": "puzzle-play", "cards": "card-play"}
TOPIC_GROUPS = {"friend": "boards", "board-play": "boards", "card-play": "cards", "puzzle-play": "puzzles"}
# On the first page
POPULAR = ["ads#bad-ad", "purchases#restore", "friend#no-notifications", "friend#badge", "friend#find-invitation", "start#game-lost", "friend#draw", "board-play#cheat", "card-play#winnable", "fix#first-aid"]

SVG = {
 "flag": '<path d="M5 21V4h13l-3 4.5L18 13H5"/>', "bell": '<path d="M6 16V11a6 6 0 0 1 12 0v5l2 2H4zM10 21h4"/>',
 "eye": '<path d="M2 12s4-7 10-7 10 7 10 7-4 7-10 7S2 12 2 12z"/><circle cx="12" cy="12" r="3"/>',
 "next": '<path d="m5 5 9 7-9 7zM18 5v14"/>', "wand": '<path d="m4 20 11-11M14 3v4M12 5h4M19 9v4M17 11h4M6 4v3M4.5 5.5h3"/>',
 "undo": '<path d="M9 14 4 9l5-5"/><path d="M4 9h10a6 6 0 0 1 0 12h-3"/>', "cube": '<path d="m12 3 8 4.5v9L12 21l-8-4.5v-9zM12 12l8-4.5M12 12v9M12 12 4 7.5"/>',
 "rotate": '<path d="M4 12a8 8 0 1 0 2.5-5.8"/><path d="M4 3v5h5"/>', "menu": '<path d="M4 7h16M4 12h16M4 17h16"/>',
 "mail": '<rect x="3" y="5" width="18" height="14" rx="2"/><path d="m3 7 9 6 9-6"/>', "link": '<path d="M10 14a4 4 0 0 0 6 0l3-3a4 4 0 0 0-6-6l-1 1M14 10a4 4 0 0 0-6 0l-3 3a4 4 0 0 0 6 6l1-1"/>',
 "bug": '<rect x="7" y="8" width="10" height="12" rx="5"/><path d="M9 8a3 3 0 0 1 6 0M3 13h4M17 13h4M4 7l3 3M20 7l-3 3M4 20l3-3M20 20l-3-3M12 8v12"/>',
 "bulb": '<path d="M9 18h6M10 21h4M12 3a6 6 0 0 0-4 10.5c.8.8 1 1.5 1 2.5h6c0-1 .2-1.700 1-2.5A6 6 0 0 0 12 3z"/>', "ad": '<path d="M4 10v4h4l8 5V5l-8 5zM19 9a4 4 0 0 1 0 6"/>',
}
def svg(name): return f'<svg viewBox="0 0 24 24" aria-hidden="true">{SVG[name]}</svg>'
LEGEND = {
 "flag": ("Flag", "Resign, or offer a draw. Before your friend has joined: take the invitation back."),
 "bell": ("Bell (Remind)", "Sends your friend a notification that it's their turn. It appears a minute after your move."),
 "eye": ("Eye", "Shows your friend's last move once more, before you make yours."),
 "next": ("Next Match", "Another friend is waiting for you: go straight to that match."),
 "wand": ("Magic wand", "The computer makes a good move for you."),
 "undo": ("Undo", "Takes back your last move, and the computer's answer."),
 "cube": ("2D / 3D", "Switches between the flat board and the one with depth."),
 "rotate": ("Turn the board", "Puts your side on the right, on top or on the left."),
 "menu": ("Menu", "New game, how to play, settings and everything else."),
}
# name, squares, pieces each, kings fly, men take backward, must take, must take most
CHECKERS = [
 ("American", "8x8", 12, 0, 0, 1, 0), ("Junior", "8x8", 12, 0, 0, 0, 0), ("Pool", "8x8", 12, 1, 1, 1, 0), ("International", "10x10", 20, 1, 1, 1, 1),
 ("Brazilian", "8x8", 12, 1, 1, 1, 1), ("Philippines", "8x8", 12, 1, 1, 1, 1), ("Canadian", "12x12", 30, 1, 1, 1, 1), ("Frisian", "10x10", 20, 1, 1, 1, 1),
 ("Russian", "8x8, 10x8", "12, 15", 1, 1, 1, 0), ("Italian", "8x8", 12, 0, 0, 1, 1), ("Spanish", "8x8", 12, 1, 0, 1, 1), ("Czech", "8x8", 12, 1, 0, 1, 0),
 ("Thai", "8x8", 8, 1, 0, 1, 0), ("Turkish", "8x8", 16, 1, 0, 1, 1), ("Malaysian", "8x8, 10x10, 12x12", "12, 20, 30", 1, 0, 1, 1)]
MAILS = {   # button, icon, subject, text
 "problem": ("Report a problem", "bug", "Problem with {app}", "Hello Uwe,\n\nApp: {app}\nGame:\nDevice (for example iPhone 17, iPad Air):\niOS version (Settings > General > About):\n\nWhat I did:\n\nWhat happened:\n\nWhat I expected:\n\nDoes it happen every time?\n\n(A screenshot helps a lot.)\n"),
 "idea": ("Send me your idea", "bulb", "Idea for {app}", "Hello Uwe,\n\nApp: {app}\n\nI would like to:\n\nIt would help me because:\n"),
 "ad": ("Report an ad", "ad", "Bad ad in {app}", "Hello Uwe,\n\nApp: {app}\nCountry:\nDate and time I saw it:\nWhat the ad was for:\nWhat is wrong with it:\n\n(Please add the screenshot of the ad here.)\n"),
}

esc = html.escape
class Q: pass

def words(text): return [w.strip() for w in text.split(",") if w.strip()]

def read(name):
    """-> title, glyph, color, subtitle, questions"""
    lines = open(f"{SRC}/{name}.md", encoding="utf-8").read().split("\n")
    head = [p.strip() for p in lines[0][2:].split("|")] + ["", "", ""]
    section, since, items, q = "", None, [], None
    for n, line in enumerate(lines[1:], 2):
        if line.startswith("## "): section, q = line[3:], None
        elif line.startswith("### "):
            q = Q(); q.title, q.section, q.topic, q.lines = line[4:], section, name, []
            q.id, q.top, q.only, q.never, q.since, q.words = None, False, [], [], since, ""
            items.append(q)
        elif line.startswith("@ "):
            for part in line[2:].split(";"):
                key, _, value = (s.strip() for s in part.partition(":"))
                if q is None: since = value; continue
                if key == "id": q.id = value
                elif key == "top": q.top = True
                elif key == "for": q.only = words(value)
                elif key == "not": q.never = words(value)
                elif key == "since": q.since = value
                elif key == "words": q.words = value
                else: sys.exit(f"{name}.md:{n}: unknown {key!r}")
        elif q: q.lines.append(line)
    for q in items:
        if not q.id: sys.exit(f"{name}.md: {q.title!r} has no id")
        for x in q.only + q.never:
            if x not in APPS and x not in GROUPS: sys.exit(f"{name}.md: {q.id}: no app or group {x!r}")
    return head[0], head[1], head[2], head[3], items

DATA = {name: read(name) for name in TOPICS + ["games", "apps"]}
RULES = {q.id: q for q in DATA["games"][4]}
ALL = {(q.topic, q.id): q for d in DATA.values() for q in d[4]}
if len(ALL) != sum(len(d[4]) for d in DATA.values()) or len({q.id for q in ALL.values()}) != len(ALL): sys.exit("The same id twice")

def fits(q, app):
    group = APPS[app][0]
    return (not q.only or app in q.only or group in q.only) and app not in q.never and group not in q.never

# ---------- Text to HTML ----------
def inline(text, page):
    app = page.get("app")
    def link(m):
        to = m[2]
        if to.startswith("topic:"):
            topic, _, anchor = to[6:].partition("#")
            if topic not in TOPICS or (anchor and (topic, anchor) not in ALL): sys.exit(f"Link to nowhere: {to}")
            here = anchor and anchor in page["ids"]
            to = f"#{anchor}" if here else f"{topic}.html" + (f"#{anchor}" if anchor else "")
        elif to.startswith("#"):
            q = next((q for q in ALL.values() if q.id == to[1:]), None)
            if not q: sys.exit(f"Link to nowhere: {to}")
            if to[1:] not in page["ids"]: to = f"{q.topic}.html{to}"
        return f'<a href="{to}">{m[1]}</a>'
    text = esc(text, quote=False).replace("{app}", esc(APPS[app][2]) if app else "the app's name")
    text = re.sub(r"\[\[(.+?)\]\]", lambda m: '<span class="way">' + "<i>›</i>".join(f"<span>{s.strip()}</span>" for s in m[1].split("&gt;")) + "</span>", text)
    text = re.sub(r"\[([^\]]+)\]\(([^)]+)\)", link, text)
    text = re.sub(r"\*\*(.+?)\*\*", r"<b>\1</b>", text)
    return re.sub(r"\*(.+?)\*", r"<em>\1</em>", text)

def mail(kind, page):
    label, icon, subject, body = MAILS[kind]
    app = APPS[page["app"]][1] if page.get("app") else ""
    subject = subject.replace("{app}", app or ("one of your apps" if kind != "idea" else "your apps"))
    url = f"mailto:{MAIL}?subject={quote(subject, safe='')}&body={quote(body.replace('{app}', app).replace(chr(10), chr(13) + chr(10)), safe='')}"
    return f'<a class="mail" href="{esc(url)}">{svg(icon)}{label}</a>'

def widget(name, arg, page):
    app = page.get("app")
    if name == "mail": return mail(arg, page)
    if name == "copy": return f'<button class="mail copy" type="button" data-copy="{MAIL}">{svg("mail")}<span>Copy the address</span></button>'
    if name == "legend": return '<ul class="legend">' + "".join(f"<li><span>{svg(k)}</span><div><b>{LEGEND[k][0]}</b>{LEGEND[k][1]}</div></li>" for k in words(arg)) + "</ul>"
    if name == "badge":
        icon = app or "mancala"
        return f'<div class="badge-demo"><span><img src="../{GROUPS[APPS[icon][0]][1]}/icons/{icon}.png" alt="" width="64" height="64"><b>2</b></span><small>{esc(APPS[icon][2])}</small></div>'
    if name == "restore":
        ways = {"boards": "Menu > Remove Ads > Restore Purchases", "puzzles": "Menu > Remove Ads > Restore Purchases", "cards": "Menu > Restore Purchases"}
        if app: return f'<p>{inline("[[" + ways[APPS[app][0]] + "]]", page)}</p>'
        return "<ul>" + "".join(f'<li><b>{t}:</b> {inline("[[" + w + "]]", page)}</li>' for t, w in (("Board games and puzzles", ways["boards"]), ("Card games", ways["cards"]))) + "</ul>"
    if name == "devices":
        rows = [("How", "You take turns on one phone, iPad or Mac", "Each of you plays on your own"), ("Where", "Side by side", "Anywhere in the world"), ("Internet", "Not needed", "Needed"),
                ("Game Center", "Not needed", "Both have to be signed in"), ("The app", "On one device", "On both, free"), ("When", "Now", "Now, or over days"), ("Undo", "Yes", "No")]
        return '<div class="table"><table><tr><td></td><th>On This Device</th><th>On Two Devices</th></tr>' + "".join(f"<tr><th>{a}</th><td>{b}</td><td>{c}</td></tr>" for a, b, c in rows) + "</table></div>"
    if name == "checkers":
        yes = lambda v: '<td class="yes">Yes</td>' if v else '<td class="no">No</td>'
        return '<div class="table wide"><table><tr><th>Game</th><th>Squares</th><th>Pieces</th><th>Kings fly</th><th>Take backward</th><th>Must take</th><th>Must take most</th></tr>' + "".join(
            f"<tr><th>{r[0]}</th><td>{r[1]}</td><td>{r[2]}</td>{''.join(map(yes, r[3:]))}</tr>" for r in CHECKERS) + "</table></div>"
    if name == "shots":
        rows = [("iPhone without a Home button", "Press the side button and the volume up button together, briefly."), ("iPhone with a Home button", "Press the Home button and the side button together."),
                ("iPad", "Press the top button and a volume button together (with a Home button: Home and top button)."), ("Mac", "Press Shift, Command and 4, then draw a frame.")]
        return '<ul class="ways">' + "".join(f"<li><b>{a}</b>{b}</li>" for a, b in rows) + "</ul>"
    sys.exit(f"No building block {name!r}")

def body(q, page):
    out = []
    for block in re.split(r"\n\s*\n", "\n".join(q.lines).strip()):
        lines = block.split("\n")
        if block.startswith("::"):
            name, _, arg = block[2:].partition(" "); out.append(widget(name, arg, page))
        elif lines[0].startswith("- "): out.append("<ul>" + "".join(f"<li>{inline(l[2:], page)}</li>" for l in lines) + "</ul>")
        elif re.match(r"\d+\. ", lines[0]): out.append("<ol>" + "".join(f"<li>{inline(l.split('. ', 1)[1], page)}</li>" for l in lines) + "</ol>")
        elif lines[0].startswith("> "): out.append(f'<p class="tip">{inline(" ".join(l[2:] for l in lines), page)}</p>')
        else: out.append(f"<p>{inline(' '.join(lines), page)}</p>")
    return "".join(out)

def pill(since): return f'<span class="since">From {since}</span>' if since and since not in RELEASED else ""

def shared(qs):
    """All of them need the same version: it is said once, in the heading."""
    return qs[0].since if len(qs) > 1 and len({q.since for q in qs}) == 1 else None

def question(q, page, top=True, said=None):
    since = pill(q.since) if q.since != said else ""
    title = q.title
    # "Morris: why ...": on the page of the Morris app without the name of the game
    if page.get("app") and "collection" not in page["app"] and re.match(r"(Morris|Checkers|Klondike|Spider): ", title):
        title = title.split(": ", 1)[1]; title = title[0].upper() + title[1:]
    only = ""
    if not page.get("app") and q.only and q.topic not in TOPIC_GROUPS:
        only = f'<span class="since">{", ".join(GROUPS[g][0] if g in GROUPS else esc(APPS[g][1]) for g in q.only)}</span>'
    return (f'<details class="qa{"" if top else " extra"}" id="{q.id}" name="faq"><summary><span>{inline(title, page)}{only}{since}</span></summary>'
            f'<div class="answer">{body(q, page)}</div></details>')

def rows(qs, page, said=None): return '<div class="group faq">' + "".join(question(q, page, said=said) for q in qs) + "</div>"

def section(anchor, title, glyph, color, qs, page, short=True):
    """A headed list. On the app pages the less common questions are behind a button."""
    if not qs: return ""
    qs = sorted(qs, key=lambda q: not q.top) if short else qs
    hidden = sum(not q.top for q in qs) if short else 0
    if hidden < 3: hidden = 0
    more = f'<button class="show-all" type="button">Show all {len(qs)} questions</button>' if hidden else ""
    return (f'<section id="{anchor}"><h2><span class="glyph {color}">{glyph}</span>{title}{pill(shared(qs))}</h2><div class="group faq">'
            + "".join(question(q, page, q.top or not hidden, shared(qs)) for q in qs) + more + "</div></section>")

def contact(page):
    return (f'<section class="write"><h2><span class="glyph blue">✉️</span>Still stuck?</h2><p>Write to me. I\'m Uwe, I make these apps, and I read every message.</p>'
            f'<div class="mails">{mail("problem", page)}{mail("idea", page)}{mail("ad", page)}</div>'
            f'<p class="footnote">Quickest from inside the app: {inline("[[Menu > Send Feedback]]", page)} It adds your version and device by itself. '
            f'<a href="contact.html#contact-problem">What to write, so that I can help</a></p></section>')

# ---------- Pages ----------
def sidebar(current):
    def row(key, icon, title, small=""):
        here = ' aria-current="page"' if key == current else ""
        return f'<li><a href="{key}.html"{here}>{icon}<span><b>{esc(title)}</b>{f"<small>{esc(small)}</small>" if small else ""}</span></a></li>'
    out = ['<h2 class="side-title">Support</h2>' if current == "index" else '<a class="side-title" href="./">Support</a>',
           '<label class="search"><svg viewBox="0 0 24 24" aria-hidden="true"><circle cx="10.5" cy="10.5" r="6.5"/><path d="m15.5 15.5 5 5"/></svg>'
           '<input type="search" placeholder="Search: badge, ads, draw ..." aria-label="Search all questions" autocomplete="off"></label><div class="lists">',
           '<nav class="jumps" aria-label="In this list"><a href="#l-topics">General help</a><a href="#l-boards">Board games</a><a href="#l-puzzles">Puzzles</a><a href="#l-cards">Card games</a><a href="#l-last">Contact</a></nav>']
    def topic(t): return row(t, f'<span class="glyph {DATA[t][2]}">{DATA[t][1]}</span>', DATA[t][0])
    def topics(anchor, title, keys): return f'<h3 id="{anchor}">{title}</h3><ul class="picks">' + "".join(map(topic, keys)) + "</ul>"
    out.append(topics("l-topics", "General help", [t for t in TOPICS if t not in LAST_TOPICS and t not in FIRST_IN_GROUP.values()]))
    for g, (title, folder, _) in GROUPS.items():
        out.append(f'<h3 id="l-{g}">{esc(title)}</h3><ul class="picks">' + topic(FIRST_IN_GROUP[g]) + "".join(
            row(k, f'<img src="../{folder}/icons/{k}.png" alt="" width="34" height="34">', a[1], a[4]) for k, a in APPS.items() if a[0] == g) + "</ul>")
    out.append(topics("l-last", "Contact &amp; privacy", LAST_TOPICS) + "</div>")
    return "".join(out)

def write(name, title, description, main, kind):
    page = f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(title)}</title>
<meta name="description" content="{esc(description)}">
<link rel="icon" href="../boardgames/icons/board-game-collection.png">
<link rel="stylesheet" href="../site.css?v=0">
</head>
<body class="help {kind}">
<nav class="topbar"><div class="inner"><a class="back" href="{'../' if kind == 'home' else './'}">{'Apps' if kind == 'home' else 'Support'}</a></div></nav>
<div class="split">
<nav class="side" aria-label="Apps and topics"><a class="back" href="../">All apps</a>
{sidebar(name)}</nav>
<main class="detail"><div class="results" hidden aria-live="polite"></div><div class="page">
{main}
</div></main>
</div>
<footer class="site">© Uwe Meier · <a href="../">All my apps</a> · <a href="contact.html">Contact</a></footer>
<script src="help.js"></script>
</body>
</html>
"""
    open(f"{OUT}/{name}.html", "w", encoding="utf-8").write(page)

NOTE = '<script src="../releases.js"></script>'   # its note, while new versions aren't out

for key, (group, name, _, store, line, rules) in APPS.items():
    own = [q for q in DATA["apps"][4] if fits(q, key)]
    play = [RULES[r] for r in rules.split()]
    title, folder, how = GROUPS[group]
    topics = [t for t in ([how] + [t for t in TOPICS if t not in TOPIC_GROUPS or t == "friend"]) if TOPIC_GROUPS.get(t, group) == group and t != "contact"]
    per = {t: [q for q in DATA[t][4] if fits(q, key)] for t in topics}
    page = {"app": key, "ids": {q.id for q in own + play + sum(per.values(), [])}}
    get = f'<a class="get" href="https://apps.apple.com/app/id{store}">App Store</a>' if store else '<span class="get soon">Soon</span>'
    jumps = [("rules", "How to play")] + [(t, DATA[t][0]) for t in topics]
    main = (f'<header class="app-head"><img src="../{folder}/icons/{key}.png" alt="" width="84" height="84"><div><h1>{esc(name)}</h1><p>{esc(line)}</p></div>{get}</header>'
            f'<nav class="jumps" aria-label="On this page">' + "".join(f'<a href="#{a if a == "rules" else "t-" + a}">{b}</a>' for a, b in jumps) + "</nav>"
            + NOTE
            + section("own", f"About {esc(name)}", "⭐️", "orange", own, page)
            + f'<section id="rules"><h2><span class="glyph green">📖</span>How to play</h2><p class="lead">Short and simple. In the app, {inline("[[Menu > " + ("How to Play" if group != "cards" else "Rules") + " > Show Me]]", page)} plays example moves for you.</p>{rows(play, page)}</section>'
            + "".join(section("t-" + t, *DATA[t][:3], per[t], page) for t in topics) + contact(page))
    write(key, f"{name} – Help and Questions", f"Help for {name}: how to play, questions and answers, and how to reach the developer.", main, "app-help")

for t in TOPICS:
    title, glyph, color, line, qs = DATA[t]
    page = {"ids": {q.id for q in qs}}
    parts, seen = [], []
    for q in qs:
        if q.section not in seen: seen.append(q.section)
    for s in seen: parts.append((f"<h2>{s}</h2>" if s else "") + rows([q for q in qs if q.section == s], page, shared(qs)))
    main = (f'<header class="app-head"><span class="glyph big {color}">{glyph}</span><div><h1>{esc(title)}{pill(shared(qs))}</h1><p>{esc(line)}</p></div></header>'
            + NOTE + "".join(f"<section>{p}</section>" for p in parts) + ("" if t == "contact" else contact(page)))
    write(t, f"{title} – Support", line, main, "topic")

popular = [ALL[tuple(p.split("#"))] for p in POPULAR]
page = {"ids": {q.id for q in popular}}
write("index", "Support – Apps by Uwe Meier", "Help for all my games: questions and answers, how to play, playing with a friend, ads, purchases, and how to reach me.",
      '<header class="welcome"><h1>How can I help?</h1><p>Choose your app in the list, or type a word into the search. No question is too simple.</p></header>'
      + '<ul class="tiles">' + "".join(f'<li><a href="{t}.html"><span class="glyph {DATA[t][2]}">{DATA[t][1]}</span><b>{esc(DATA[t][0])}</b></a></li>' for t in TOPICS if t not in TOPIC_GROUPS or t == "friend") + "</ul>"
      + NOTE + f'<section><h2>Asked most often</h2>{rows(popular, page)}</section>' + contact(page), "home")

# ---------- Search ----------
found, home = [], {}
for (topic, _), q in ALL.items():
    if topic in TOPICS: where, url = DATA[topic][0], f"{topic}.html"
    else:
        apps = [k for k, a in APPS.items() if (q.id in a[5].split() if topic == "games" else fits(q, k))]
        single = min(apps, key=lambda k: len(APPS[k][5].split())); where, url = APPS[single][1], f"{single}.html"
    text = body(q, {"ids": set()})
    found.append({"q": inline(q.title, {"ids": set()}), "w": (q.words + " " + (" ".join(APPS[a][1] for a in q.only if a in APPS))).lower(), "t": where, "u": f"{url}#{q.id}", "a": text})
open(f"{OUT}/search.js", "w", encoding="utf-8").write("window.FAQ = " + json.dumps(found, ensure_ascii=False, separators=(",", ":")) + ";\n")
print(f"{len(APPS)} apps, {len(TOPICS)} topics, {len(ALL)} questions")

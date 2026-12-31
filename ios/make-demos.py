#!/usr/bin/env python3
"""Writes the demo pages (<group>/demos.html, and demos.html with all of them) from the list below: games in the side panel,
devices as tabs above the video. Every game needs its four videos <group>/video/<key>-<duo|ipad|pro|mini>.mp4 (960x720, made with
foldvideo.swift in the ios-boardgames repo) and a .jpg of the same name (the first picture).
New demo: add the files and a line here, run this script, then ./stamp-css.sh."""
import html, os, re
os.chdir(os.path.dirname(os.path.abspath(__file__)))
STORE = "https://apps.apple.com/app/id"
DEVICES = {"duo": "iPhone Duo", "ipad": "iPad", "pro": "iPhone Pro", "mini": "iPhone mini"}   # the first one is shown at the start
PLAY = "Game play"
# What a video shows on a device, if it isn't just game play: (subtitle in the side panel, sentence below the video)
UNFOLD = ("Unfolding in mid-game", "Open your iPhone, and the game goes on right where you were.")
TURN_IPAD = ("Turning in mid-game", "Turn your iPad, and the game turns with it.")
TURN_PHONE = ("Turning in mid-game", "Turn your iPhone, and the cards use the whole width.")
# Mancala's board is wide: on an iPad it lies on its side, on an upright iPhone the board is turned (owner, 2026-12-30)
OWN = {("mancala", "ipad"): (PLAY, "On its side, the iPad is filled by the board."),
       ("mancala", "pro"): ("Turning the board", "One tap turns the board, and it fills the screen."),
       ("mancala", "mini"): ("Turning the board", "One tap turns the board, and it fills the screen.")}
# group: page title, icon, turns on iPhones too, [(key, game, feature, text, app, App Store id or None = coming soon)]
PAGES = {
 "boardgames": ("Board Games", "board-game-collection", False, [
  ("checkers", "American Checkers", PLAY, "Jump over the other pieces, one after the other.", "Checkers and Draughts", 400196847),
  ("morris", "Nine Men's Morris", PLAY, "Three in a row is a mill, and a mill takes a piece.", "Nine Men's Morris", 424610463),
  ("fourinarow", "Four in a Row", PLAY, "Drop your pieces, block the computer, get four in a row.", "Board Game Collection", 408463633),
  ("yinyang", "Yin and Yang", PLAY, "Close your opponent in, and the whole row turns over.", "Yin and Yang", 406492638),
  ("mancala", "Mancala", PLAY, "Sow the seeds one by one, and catch the most.", "Mancala & Oware", 6851394803),
  ("tablut", "Tablut", PLAY, "Bring the king to safety, or stop him.", "Viking Chess: Hnefatafl & More", 6851395753),
  ("dots", "Dots and Boxes", PLAY, "Close a box, and you go again.", "Dots & Boxes: Hex & More", 6851394474),
 ]),
 "puzzles": ("Puzzles", "picture-scrambler", False, [
  ("scrambler", "Picture Scrambler", PLAY, "Turn and swap the tiles until the picture is right.", "Picture Scrambler", 427028003),
  ("brainteaser", "Slide Puzzle", PLAY, "One gap, and every tile has to slide.", "Slide Puzzle: Brain Teaser", 429102963),
  ("scrambler2", "Picture Scrambler 2", PLAY, "Every tile has its place. Find it.", "Picture Scrambler 2", "PS2"),
  ("mypictures", "Picture Scrambler 2", "Your own photo as a puzzle", "Make a puzzle of your own photo. Free in all my puzzle apps.", "Picture Scrambler 2", "PS2"),
 ]),
 "cardgames": ("Solitaire & Card Games", "solitaire-collection", True, [
  ("klondike", "Klondike", PLAY, "The classic, played to the last card.", "Solitaire Collection: 10 Games", 1032999047),
  ("spider", "Spider", PLAY, "Sort a whole suit from king to ace.", "Spider Solitaire: 1 2 4 Suits", 575253036),
  ("freecell", "Free Cell", PLAY, "Park cards in the free cells and win.", "Solitaire Collection: 10 Games", 1032999047),
  ("yukon", "Yukon", PLAY, "Move whole groups of cards at once.", "Yukon Solitaire: Large Cards", 925365366),
  ("themes", "Themes", "Dressing up cards and table", "Change the cards, their backs and the table, or put on a whole theme with one tap.", "Solitaire Collection: 10 Games", 1032999047),
 ]),
}
# The note in the side panel: the demos are only a selection
MORE = {
 "demos.html": "This is just a selection. The apps have many more games, boards and variations to discover.",
 "boardgames": "This is just a selection. The apps have many more games, boards and variations to discover.",
 "puzzles": "This is just a selection. The apps have many more pictures and board sizes to discover.",
 "cardgames": "This is just a selection. The apps have many more solitaire games and variations to discover.",
}
ICONS = {"Checkers and Draughts": "checkers-and-draughts", "Nine Men's Morris": "nine-mens-morris", "Board Game Collection": "board-game-collection",
         "Yin and Yang": "yin-and-yang", "Mancala & Oware": "mancala", "Viking Chess: Hnefatafl & More": "viking-chess",
         "Dots & Boxes: Hex & More": "dots-and-boxes", "Picture Scrambler": "picture-scrambler", "Picture Scrambler 2": "picture-scrambler-2",
         "Slide Puzzle: Brain Teaser": "brain-teaser-extreme", "Solitaire Collection: 10 Games": "solitaire-collection",
         "Spider Solitaire: 1 2 4 Suits": "spider-solitaire", "Yukon Solitaire: Large Cards": "yukon-solitaire"}
SCRIPT = """<script>
  /* The side panel chooses the game, the tabs the device. The video plays by itself (without sound), unless the visitor wants less motion. */
  (function () {
    var player = document.querySelector('.player'), video = player.querySelector('video'), name = player.querySelector('h1'),
        about = player.querySelector('.about'), items = [].slice.call(document.querySelectorAll('.picker a')),
        tabs = [].slice.call(document.querySelectorAll('.devices button')), game = items[0], device = tabs[0].dataset.device,
        still = matchMedia('(prefers-reduced-motion: reduce)').matches;
    function show() {
      var tab = tabs.filter(function (t) { return t.dataset.device === device; })[0], base = game.dataset.base + device;
      items.forEach(function (i) { if (i === game) i.setAttribute('aria-current', 'true'); else i.removeAttribute('aria-current'); });
      tabs.forEach(function (t) { t.setAttribute('aria-pressed', t === tab); });
      name.textContent = 'Demo of ' + game.dataset.game + ' on ' + tab.textContent;
      video.setAttribute('aria-label', name.textContent);
      about.innerHTML = game.querySelector('template').innerHTML;
      about.querySelector('p').textContent = game.dataset[device + 'Text'];
      video.poster = base + '.jpg';
      video.src = base + '.mp4';
      if (!still) { var p = video.play(); if (p) p.catch(function () {}); }
    }
    function pictures() {   /* the list shows the games on the chosen device */
      items.forEach(function (i) {
        i.querySelector('img').src = i.dataset.base + device + '.jpg';
        i.querySelector('small').textContent = i.dataset[device];
        i.href = i.dataset.base + device + '.mp4';
      });
    }
    function keep() { history.replaceState(null, '', '#' + game.dataset.key + '-' + device); }
    items.forEach(function (a) {
      a.addEventListener('click', function (event) {
        if (event.metaKey || event.ctrlKey || event.shiftKey) return;
        event.preventDefault();
        game = a; show(); keep();
        if (player.getBoundingClientRect().top < 0) window.scrollTo({ top: 0, behavior: still ? 'auto' : 'smooth' });
      });
    });
    tabs.forEach(function (t) { t.addEventListener('click', function () { device = t.dataset.device; pictures(); show(); keep(); }); });
    function fromAddress() {
      var want = location.hash.slice(1).split('-');
      var a = items.filter(function (i) { return i.dataset.key === want[0]; })[0];
      if (a) {
        game = a;
        if (tabs.some(function (t) { return t.dataset.device === want[1]; })) device = want[1];
        var side = document.querySelector('.side'); side.scrollTop = a.offsetTop - side.clientHeight / 2;
      }
      pictures(); show();
    }
    window.addEventListener('hashchange', fromAddress);
    fromAddress();
  })();
</script>
"""
e = html.escape

def items(group, demos, turns, up=""):
    """The entries of the side panel; up = the group's folder, seen from the page."""
    index, out = open(f"{group}/index.html").read(), []
    for key, game, feature, text, app, store in demos:
        for d in DEVICES:
            for kind in ("mp4", "jpg"):
                assert os.path.exists(f"{group}/video/{key}-{d}.{kind}"), f"missing: {group}/video/{key}-{d}.{kind}"
        if store == "PS2":   # the id as the app list has it
            store = re.search(r'app/id(\d+)"(?:(?!</a>).)*<h3>Picture Scrambler 2: Tile Swap</h3>', index, re.S).group(1)
        data = ""
        for d in DEVICES:
            special = UNFOLD if d == "duo" else TURN_IPAD if d == "ipad" else TURN_PHONE if turns else (PLAY, text)
            if feature != PLAY: special = (feature, text)
            special = OWN.get((key, d), special)
            data += f' data-{d}="{e(special[0])}" data-{d}-text="{e(special[1])}"'
            if d == "duo": first = special
        get = (f'<a class="get" href="{STORE}{store}" aria-label="{e(app)} on the App Store">View</a>' if store
               else '<span class="get soon">Soon</span>')
        about = (f'<img src="{up}icons/{ICONS[app]}.png" alt="" width="60" height="60">'
                 f'<div><b>{e(app, False)}</b><p>{first[1]}</p></div>{get}')
        out.append((f"{up}video/{key}-duo", f"Demo of {e(game, False)} on {DEVICES['duo']}", about,
                    f'''      <li><a href="{up}video/{key}-duo.mp4" data-key="{key}" data-base="{up}video/{key}-" data-game="{e(game)}"{data}CURRENT>
        <img src="{up}video/{key}-duo.jpg" alt="" width="960" height="720">
        <span><b>{e(game, False)}</b><small>{first[0]}</small></span><template>{about}</template></a></li>
'''))
    return out

def others(path):
    """Links to the demos of the other groups, at the end of the side panel. (demos.html has all games.)"""
    if "/" not in path: return ""
    links = [(f"../{g}/demos.html", p[0], f"../{g}/icons/{p[1]}.png") for g, p in PAGES.items() if not path.startswith(g + "/")]
    return ('    <h3>More demos</h3>\n    <ul class="more-demos">\n'
            + "".join(f'      <li><a href="{u}"><img src="{i}" alt="" width="34" height="34">{e(t)}</a></li>\n' for u, t, i in links)
            + '      <li><a href="../demos.html"><span class="all" aria-hidden="true">▶</span>All demos</a></li>\n    </ul>\n')

def page(path, title, back, icon, groups):
    """groups: [(heading or None, items)]"""
    root = "../" if "/" in path else ""
    index = open(os.path.join(os.path.dirname(path), "index.html")).read()
    css = re.search(r'site\.css(\?v=\w+)?', index).group(0)
    footer = index[index.index('<footer class="site">'):]
    video, name, text, _ = groups[0][1][0]
    lists = "".join((f"    <h3>{e(h)}</h3>\n" if h else "") + '    <ul class="picker">\n' + "".join(x[3] for x in g) + "    </ul>\n" for h, g in groups)
    lists = lists.replace("CURRENT", ' aria-current="true"', 1).replace("CURRENT", "")
    tabs = "".join(f'<button type="button" data-device="{d}" aria-pressed="{str(d == "duo").lower()}">{n}</button>' for d, n in DEVICES.items())
    share = os.path.normpath(os.path.join(os.path.dirname(path), video))
    open(path, "w").write(f'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Demos: {e(title)} – Apps by Uwe Meier</title>
<meta name="description" content="Demo videos of my {e(title[0].lower() + title[1:])} on iPhone and iPad.">
<meta property="og:title" content="Demos: {e(title)}">
<meta property="og:description" content="Demo videos on iPhone and iPad.">
<meta property="og:image" content="https://apps.meier-clan.net/ios/{share}.jpg">
<link rel="apple-touch-icon" href="{icon}">
<link rel="icon" href="{icon}">
<link rel="stylesheet" href="{root}{css}">
</head>
<body class="demo-app">

<!-- Made by make-demos.py: change the list there, not this file. -->
<div class="split">
  <main class="player">
    <div class="devices" role="group" aria-label="Device">{tabs}</div>
    <h1 aria-live="polite">{name}</h1>
    <video src="{video}.mp4" poster="{video}.jpg" width="960" height="720" muted playsinline controls preload="metadata" aria-label="{name}"></video>
    <div class="about">{text}</div>
    <script src="{root}releases.js"></script>
  </main>
  <nav class="side" aria-label="Choose a demo">
    <a class="back" href="./">{e(back)}</a>
    <h2>Demos</h2>
    <p class="more">{MORE[path.split("/")[0]]} <a href="./">See all apps</a></p>
{lists}{others(path)}  </nav>
</div>
{SCRIPT}
{footer}''')
    print(path, sum(len(g) for _, g in groups))

everything = []
for group, (title, icon, turns, demos) in PAGES.items():
    page(f"{group}/demos.html", title, title, f"icons/{icon}.png", [(None, items(group, demos, turns))])
    everything.append((title, items(group, demos, turns, f"{group}/")))
page("demos.html", "Board Games, Puzzles and Card Games", "Apps by Uwe Meier", "boardgames/icons/board-game-collection.png", everything)

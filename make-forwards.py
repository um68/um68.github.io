#!/usr/bin/env python3
"""Keeps the addresses of before the move to /ios/ alive (2026-12-31).

App versions in the store link to them, and other websites do: never remove one.
forwards.txt lists the old pages. Each gets a small page that sends the visitor to the same page in ios/, with
what stands after # and ?. The three privacy policies are full copies instead: a program that checks the link
may not follow such a page. Never edit the pages made here; after a change of a policy in ios/ run this again
(ios/stamp-css.sh does). New pages in ios/ need nothing here.

    python3 make-forwards.py           make them
    python3 make-forwards.py --check   only say whether they are up to date
"""
import os, posixpath, re, sys

os.chdir(os.path.dirname(os.path.abspath(__file__)))
SITE = "https://apps.meier-clan.net"
COPIES = {"boardgames/privacy.html", "puzzles/privacy.html", "cardgames/privacy.html"}


def forward(to):
    return f'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>This page has moved</title>
<link rel="canonical" href="{SITE}{to}">
<script>location.replace('{to}' + location.search + location.hash)</script>
<noscript><meta http-equiv="refresh" content="0; url={to}"></noscript>
</head>
<body><p><a href="{to}">This page has moved here</a></p></body>
</html>
'''


def copy(page):
    """The page itself, its relative links pointing into ios/."""
    def link(m):
        to = m[2]
        if re.match(r"[a-z]+:|/|#", to): return m[0]
        path = posixpath.normpath(posixpath.join("/ios", posixpath.dirname(page), to))
        return f'{m[1]}="{path}{"/" if to.endswith("/") or to in (".", "..") else ""}"'
    text = re.sub(r'\b(href|src)="([^"]*)"', link, open(f"ios/{page}", encoding="utf-8").read())
    return text.replace("</title>", f'</title>\n<link rel="canonical" href="{SITE}/ios/{page}">', 1)


pages, wrong = open("forwards.txt").read().split(), []
for page in pages:
    if not os.path.exists(f"ios/{page}"): sys.exit(f"ios/{page} is missing: an old address would lead nowhere")
    text = copy(page) if page in COPIES else forward("/ios/" + re.sub(r"(^|/)index\.html$", r"\1", page))
    if os.path.exists(page) and open(page, encoding="utf-8").read() == text: continue
    wrong.append(page)
    if "--check" not in sys.argv:
        os.makedirs(os.path.dirname(page) or ".", exist_ok=True)
        open(page, "w", encoding="utf-8").write(text)
if "--check" in sys.argv and wrong: sys.exit("not up to date, run make-forwards.py: " + ", ".join(wrong))
print(f"{len(pages)} old addresses, {len(wrong)} written")

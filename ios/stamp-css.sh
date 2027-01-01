#!/bin/sh
# Run after every change to site.css: puts a version made from its content into the link on every page
# (site.css?v=...). Without it, browsers show a new page with their saved old stylesheet for up to 10 minutes.
# Then the copies of the privacy policies at their old addresses are made again (make-forwards.py).
cd "$(dirname "$0")" || exit 1
v=$(shasum site.css | cut -c1-8)
sed -i '' -E "s|site\.css(\?v=[0-9a-f]*)?\"|site.css?v=$v\"|" *.html */*.html ../index.html ../appanalytics/*.html ../android/*.html ../android/*/*.html
grep -c "site.css?v=$v\"" *.html */*.html ../index.html ../appanalytics/*.html ../android/*.html ../android/*/*.html
python3 ../make-forwards.py

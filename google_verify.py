from pathlib import Path
import re, sys

tag = '<meta name="google-site-verification" content="vapOlUCjYEmE4uCMUSw-0E497a62HAEgCA4bNFUZtkk" />'
root = Path("dist")
files = list(root.rglob("*.html")) if root.exists() else []

if not files:
    sys.exit("ERROR: No generated HTML files found in dist/")

updated = 0
for p in files:
    html = p.read_text(encoding="utf-8")
    if 'name="google-site-verification"' in html:
        continue
    new, count = re.subn(
        r"(<head\b[^>]*>)",
        lambda m: m.group(1) + "\n    " + tag,
        html, count=1, flags=re.I
    )
    if count:
        p.write_text(new, encoding="utf-8")
        updated += 1

print(f"Google verification tag present on {len(files)} HTML pages; added to {updated}.")

from pathlib import Path
import sys

root = Path("dist")
widget = Path("concierge-widget.html")

if not root.exists() or not widget.exists():
    sys.exit("ERROR: dist/ or concierge-widget.html missing")

index = root / "index.html"
if not index.exists():
    sys.exit("ERROR: dist/index.html missing")

html = index.read_text(encoding="utf-8")
snippet = widget.read_text(encoding="utf-8")

if "IMPERIAL AI CONCIERGE WIDGET" not in html:
    if "</body>" not in html.lower():
        sys.exit("ERROR: Homepage has no closing body tag")
    pos = html.lower().rfind("</body>")
    html = html[:pos] + "\n" + snippet + "\n" + html[pos:]
    index.write_text(html, encoding="utf-8")

print("Imperial AI Concierge installed in dist/index.html")

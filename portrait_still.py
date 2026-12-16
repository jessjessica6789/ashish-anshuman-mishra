from pathlib import Path
import re

css = """
/* FIXED IMPERIAL PORTRAIT — ORIGINAL PHOTO PRESERVED */
/* STATIC THRONE — NO ROTATION */
.throne, .throne:before, .throne img { animation: none !important; transition: none !important; transform: none !important; rotate: none !important; }
img[src*="portrait"], img[src*="emperor"],
.portrait, .emperor-portrait, #portrait, .throne, .throne:before,
.portrait img, .emperor-portrait img, #portrait img {
  animation: none !important;
  transition: none !important;
  transform: none !important;
  rotate: none !important;
  scale: none !important;
}
img[src*="portrait.png"], img[src*="emperor.png"],
.portrait img, .emperor-portrait img, #portrait img {
  display: block !important;
  object-fit: cover;
  object-position: center top;
  border: 3px solid #d7b45a !important;
  border-radius: 16px !important;
  box-shadow: 0 0 0 5px rgba(215,180,90,.13),
              0 12px 38px rgba(0,0,0,.55),
              0 0 24px rgba(215,180,90,.20) !important;
}
"""

root = Path("dist")
pages = list(root.rglob("*.html")) if root.exists() else []
if not pages:
    raise SystemExit("ERROR: dist HTML not found")

changed = 0
for p in pages:
    html = p.read_text(encoding="utf-8")
    if "FIXED IMPERIAL PORTRAIT" in html:
        continue
    block = "<style>\n" + css + "\n</style>"
    if re.search(r"</head>", html, re.I):
        html = re.sub(r"</head>", block + "\n</head>", html, count=1, flags=re.I)
        p.write_text(html, encoding="utf-8")
        changed += 1

print(f"Still portrait styling applied to {changed} page(s).")

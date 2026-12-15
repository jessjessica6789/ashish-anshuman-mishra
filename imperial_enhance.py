from pathlib import Path
import re

root = Path("dist")
pages = list(root.rglob("*.html"))
if not pages:
    raise SystemExit("ERROR: No generated HTML pages found.")

css = r"""
<style id="imperial-upgrade">
:root{--imperial-gold:#e8c56b;--imperial-dark:#070b16;--imperial-blue:#101d35}
html{scroll-behavior:smooth}
body{background-color:#070b16!important}
body:before{content:"";position:fixed;inset:0;pointer-events:none;z-index:9990;opacity:.13;background:radial-gradient(ellipse at 50% 0%,#b58b37 0%,transparent 48%)}
.imperial-top{position:relative;isolation:isolate;overflow:hidden;padding:13px 18px;text-align:center;background:linear-gradient(110deg,#080d1c,#172746,#080d1c);border-bottom:1px solid #c8a45166;color:#f8e6b2;font:600 11px/1.6 system-ui;letter-spacing:3px;text-transform:uppercase}
.imperial-top:after{content:"";position:absolute;inset:0;z-index:-1;background:linear-gradient(110deg,transparent 20%,#ffffff12 48%,transparent 70%);transform:translateX(-100%);animation:imperialShine 7s infinite}
@keyframes imperialShine{to{transform:translateX(100%)}}
.imperial-top b{color:#f2cb70}
.imperial-command{position:relative;overflow:hidden;margin:34px auto;padding:clamp(24px,5vw,55px);max-width:1180px;border:1px solid #c7a14e66;border-radius:22px;background:radial-gradient(ellipse at 50% 0%,#263b5c 0%,#111c32 48%,#080d19 100%);box-shadow:0 24px 90px #0009,inset 0 0 50px #d4ad4c0b;color:#fff;text-align:center}
.imperial-command:before,.imperial-command:after{content:"";position:absolute;width:220px;height:220px;border:1px solid #d6b35a22;border-radius:50%;pointer-events:none}
.imperial-command:before{top:-150px;left:-90px}.imperial-command:after{right:-100px;bottom:-160px}
.imperial-eyebrow{color:#e9c66e;letter-spacing:4px;font-size:10px;font-weight:800}
.imperial-command h2{font-family:Georgia,serif!important;color:#f5dda0!important;font-size:clamp(27px,5vw,48px)!important;line-height:1.15;margin:15px 0}
.imperial-command p{color:#c7d0df;max-width:650px;margin:12px auto;line-height:1.8}
.imperial-grid{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:12px;margin:30px auto 0;max-width:760px}
.imperial-stat{padding:20px 8px;border:1px solid #d8b65b44;border-radius:13px;background:linear-gradient(145deg,#ffffff0b,#ffffff03)}
.imperial-stat strong{display:block;font: bold clamp(25px,4vw,38px) Georgia,serif;color:#f2cf7a}
.imperial-stat span{display:block;margin-top:7px;color:#bfc8d8;font-size:10px;letter-spacing:2px}
.imperial-seal{display:inline-flex;align-items:center;justify-content:center;width:62px;height:62px;border:1px solid #d8b65b;border-radius:50%;color:#f2cf7a;font-size:28px;box-shadow:0 0 28px #d8b65b25}
.imperial-command .imperial-motto{color:#e9c66e;font-size:11px;letter-spacing:3px;margin-top:26px}
a,button{transition:all .25s ease}
a:hover,button:hover{filter:brightness(1.18)}
@media(max-width:520px){.imperial-grid{gap:7px}.imperial-stat{padding:15px 4px}.imperial-stat span{font-size:8px;letter-spacing:1px}.imperial-command{margin:20px 10px;border-radius:16px}}
@media(prefers-reduced-motion:reduce){*,*:before,*:after{animation:none!important;scroll-behavior:auto!important}}
</style>
"""
banner = """
<div class="imperial-top">♛ &nbsp; <b>ASHISH ANSHUMAN MISHRA</b> &nbsp; | &nbsp; IMPERIAL DIGITAL COMMAND &nbsp; | &nbsp; INDIA • INNOVATION • INFINITY</div>
"""
panel = """
<section class="imperial-command" aria-label="Imperial command center">
  <div class="imperial-seal">♛</div>
  <div class="imperial-eyebrow">THE IMPERIAL DIGITAL ECOSYSTEM</div>
  <h2>One Vision. A Connected Digital World.</h2>
  <p>A growing ecosystem of digital platforms, tools and initiatives — built around innovation, ambition and meaningful connections.</p>
  <div class="imperial-grid">
    <div class="imperial-stat"><strong>40+</strong><span>DIGITAL DIVISIONS</span></div>
    <div class="imperial-stat"><strong>01</strong><span>UNIFIED VISION</span></div>
    <div class="imperial-stat"><strong>∞</strong><span>ROOM TO INNOVATE</span></div>
  </div>
  <div class="imperial-motto">BUILD &nbsp; • &nbsp; CONNECT &nbsp; • &nbsp; INSPIRE</div>
</section>
"""
updated = 0
for page in pages:
    html = page.read_text(encoding="utf-8")
    if "imperial-upgrade" in html:
        continue
    if re.search(r"</head\s*>", html, re.I):
        html = re.sub(r"</head\s*>", css + "\n</head>", html, count=1, flags=re.I)
    else:
        html = css + html
    if re.search(r"<body[^>]*>", html, re.I):
        html = re.sub(r"(<body[^>]*>)", r"\1\n" + banner, html, count=1, flags=re.I)
    if re.search(r"</body\s*>", html, re.I):
        html = re.sub(r"</body\s*>", panel + "\n</body>", html, count=1, flags=re.I)
    page.write_text(html, encoding="utf-8")
    updated += 1
print(f"Imperial interface added to {updated} HTML pages.")

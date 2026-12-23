import csv,html,json,re
from pathlib import Path
from datetime import date
from urllib.parse import quote
D=Path("dist"); CSV=Path("pseo_data.csv"); HOST="https://ashish-anshuman-mishra.cv"; OLD="https://ashish-anshuman-mishra.pages.dev"; WA="919827060887"
BRAND="Ashish Anshuman Mishra | Royal Digital Empire Command Center"
def esc(x): return html.escape(str(x),quote=True)
def slug(x): return re.sub(r"[^a-z0-9]+","-",x.lower()).strip("-")
def css():
 return """
:root{color-scheme:dark;--gold:#d6ad55;--gold2:#f4d78a;--muted:#a9b1c2}*{box-sizing:border-box}
body{margin:0;background:radial-gradient(ellipse at 50% -15%,#29213a,#080b12 60%);color:#f7f1e5;font:16px/1.65 system-ui}
a{color:var(--gold2);text-decoration:none}.wrap{width:min(1120px,calc(100% - 32px));margin:auto}
header{padding:18px 0;background:#090c13;border-bottom:1px solid #4b3d27}.brand{font-weight:900;color:white}
.hero{padding:38px 0 20px}.kicker{color:var(--gold);text-transform:uppercase;letter-spacing:.15em;font-size:.76rem}
h1{font-size:clamp(2rem,5vw,3.5rem);line-height:1.1}h2{color:var(--gold2)}
.panel,.node{background:#111827;border:1px solid #57472c;border-radius:16px;padding:20px;margin:18px 0}
.grid,.xray{display:grid;grid-template-columns:repeat(auto-fit,minmax(210px,1fr));gap:13px}.node{text-align:center}
.stat{background:#0b101a;border:1px solid #50432d;border-radius:12px;padding:14px}.stat strong{display:block;color:var(--gold2);font-size:1.3rem}
.btn{display:inline-block;background:linear-gradient(120deg,#9e742c,#f1d78b);color:#17120a;padding:11px 16px;border-radius:9px;font-weight:900;border:0;cursor:pointer}
.field{width:100%;padding:11px;background:#080d16;color:white;border:1px solid #5b513e;border-radius:9px;font:inherit}
footer{border-top:1px solid #443923;padding:25px 0;color:var(--muted)}
.modal{display:none;position:fixed;inset:0;background:#02040bea;z-index:9999;padding:3vh 3vw}.modal[aria-hidden=false]{display:grid;place-items:center}
.modalbox{width:min(1100px,100%);height:94vh;background:#101722;border:1px solid var(--gold);display:flex;flex-direction:column}
.modal iframe{width:100%;flex:1;border:0;background:white}.bar{padding:12px;display:flex;gap:12px}
@media(max-width:650px){.wrap{width:calc(100% - 22px)}.modal{padding:0}.modalbox{height:100vh}}
"""
def page(r,related):
 base="solutions" if r["page_type"]=="solution" else "kingdoms"; name=r["industry"];city=r["city"]
 sl=slug(r["industry_slug"])+"-"+slug(city);url=f"{HOST}/{base}/{sl}/"
 title=f"{name} pSEO Architecture in {city} | Royal Digital Empire"
 desc=f"Practical digital growth, pSEO and edge deployment blueprint for {name} in {city}, {r['region']}, {r['country']}."
 leads=int(r["monthly_leads_assumption"]);ticket=float(r["average_contract_value_assumption"]);margin=float(r["gross_margin_percent_assumption"])
 wa=quote(f"Hello Ashish, I want a {name} pSEO blueprint for {city}.")
 schema={"@context":"https://schema.org","@type":"Service" if base=="solutions" else "Article","name":title,"headline":title,"description":desc,"url":url,"provider":{"@type":"Person","name":"Ashish Anshuman Mishra"},"areaServed":{"@type":"Place","name":f"{city}, {r['country']}"}}
 links="".join(f'<li><a href="/{b}/{s}/">{esc(t)}</a></li>' for b,s,t in related)
 return f"""<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{esc(title)}</title><meta name="description" content="{esc(desc)}"><meta name="robots" content="index,follow"><link rel="canonical" href="{esc(url)}">
<meta property="og:type" content="article"><meta property="og:site_name" content="{esc(BRAND)}"><meta property="og:title" content="{esc(title)}"><meta property="og:description" content="{esc(desc)}"><meta property="og:url" content="{esc(url)}">
<style>{css()}</style><script type="application/ld+json">{json.dumps(schema,ensure_ascii=False).replace("</","<\\/")}</script></head><body>
<header><div class="wrap"><a class="brand" href="/">{esc(BRAND)}</a></div></header><main class="wrap"><section class="hero"><div class="kicker">Royal Digital Empire • {esc(base.title())}</div>
<h1>{esc(title)}</h1><p>{esc(desc)}</p><p>{esc("एक विचार, चालीस राज्य, चार लाख द्वार — हर प्रश्न का सटीक उत्तर, हर व्यापार का सीधा विस्तार।")}</p>
<a class="btn" href="https://wa.me/{WA}?text={wa}">Discuss on WhatsApp</a> <a class="btn" href="/">Command Center</a></section>
<section class="panel"><h2>Market planning snapshot</h2><p>{esc(r["market_note"])}. Values below are illustrative planning assumptions, not audited market data or guaranteed outcomes.</p>
<div class="grid"><div class="stat"><strong>{leads}</strong>Assumed monthly leads</div><div class="stat"><strong>${ticket:,.0f}</strong>Assumed contract value</div><div class="stat"><strong>{margin}%</strong>Assumed gross margin</div><div class="stat"><strong>${leads*ticket*margin/100:,.0f}</strong>Gross contribution at 100% conversion</div></div></section>
<section class="panel"><h2>Interactive ROI scenario estimator</h2><div class="grid">
<label>Monthly leads<input class="field" id="l" type="number" value="{leads}" min="0"></label><label>Conversion %<input class="field" id="c" type="number" value="5" min="0" max="100" step=".1"></label>
<label>Contract value ($)<input class="field" id="t" type="number" value="{ticket:.0f}" min="0"></label><label>Gross margin %<input class="field" id="m" type="number" value="{margin}" min="0" max="100"></label></div>
<div class="grid"><div class="stat"><strong id="customers">—</strong>Customers / month</div><div class="stat"><strong id="revenue">—</strong>Revenue / month</div><div class="stat"><strong id="profit">—</strong>Gross contribution / month</div></div></section>
<section class="panel"><h2>Execution blueprint</h2><ol><li>Maintain verified first-party industry and local-market data.</li><li>Generate distinct pages with local context and useful conversion paths.</li><li>Publish static HTML, canonical URLs, schema, sitemap and internal links.</li><li>Review search engagement and prune low-value pages.</li></ol></section>
<section class="panel"><h2>Related blueprints</h2><ul>{links}</ul></section></main>
<footer><div class="wrap">यत्र ज्ञानम्, तत्र साम्राज्यम् — असीम विस्तार, पारदर्शी मूल्य, अजेय विश्वास।</div></footer>
<script>(()=>{{const $=id=>document.getElementById(id),fmt=n=>new Intl.NumberFormat('en-US',{{style:'currency',currency:'USD',maximumFractionDigits:0}}).format(n||0);function calc(){{let l=+$('l').value||0,c=+$('c').value||0,t=+$('t').value||0,m=+$('m').value||0,n=l*c/100,v=n*t;$('customers').textContent=n.toFixed(1);$('revenue').textContent=fmt(v);$('profit').textContent=fmt(v*m/100)}}['l','c','t','m'].forEach(x=>$(x).addEventListener('input',calc));calc()}})();</script></body></html>"""
def homepage():
 p=D/"index.html"
 if not p.exists(): raise SystemExit("dist/index.html missing; run existing build_empire.py first")
 s=p.read_text(encoding="utf-8")
 s=re.sub(r'<link\b(?=[^>]*rel=["\']canonical["\'])[^>]*>',f'<link rel="canonical" href="{HOST}/">',s,flags=re.I)
 if not re.search(r'<link\b[^>]*rel=["\']canonical',s,re.I):s=s.replace("</head>",f'<link rel="canonical" href="{HOST}/"></head>',1)
 if re.search(r'<meta\b(?=[^>]*property=["\']og:url["\'])',s,re.I):s=re.sub(r'(<meta\b[^>]*property=["\']og:url["\'][^>]*content=["\'])[^"\']*',r'\g<1>'+HOST+'/',s,flags=re.I)
 else:s=s.replace("</head>",f'<meta property="og:url" content="{HOST}/"></head>',1)
 s=s.replace(OLD,HOST)
 addon=f"""
<style>{css()}</style><section class="wrap panel" id="empire-pseo-xray"><div class="kicker">Interactive architecture</div><h2>pSEO Architecture X-Ray</h2>
<div class="xray"><div class="node"><b>pseo_data.csv</b><br>Industry, city and scenario data</div><div class="node"><b>build_empire.py + imperial_pseo.py</b><br>Static page generation</div><div class="node"><b>Cloudflare Edge</b><br>Global static HTML delivery</div></div>
<p>Static delivery avoids a per-request application server for these pages. Domain, bandwidth, plan limits and build capacity may still cost money.</p></section>
<section class="wrap panel" id="kingdom-sandbox"><div class="kicker">Live Kingdom Sandbox</div><h2>Preview a Kingdom portal here</h2><p>Enter a public HTTPS pages.dev URL. Some portals block iframe embedding with security headers.</p>
<div class="grid"><input class="field" id="kingdom-url" type="url" placeholder="https://your-portal.pages.dev/"><button class="btn" id="kingdom-open" type="button">Open preview</button></div><p id="kingdom-status" aria-live="polite"></p></section>
<div class="modal" id="kingdom-modal" aria-hidden="true"><div class="modalbox"><div class="bar"><b>Kingdom Preview</b><span style="flex:1"></span><a id="kingdom-newtab" target="_blank" rel="noopener">Open new tab</a><button class="btn" id="kingdom-close">Close</button></div><iframe id="kingdom-frame" title="Kingdom portal preview" loading="lazy" sandbox="allow-forms allow-scripts allow-same-origin allow-popups"></iframe></div></div>
<script>(()=>{{const $=id=>document.getElementById(id),modal=$('kingdom-modal');function close(){{modal.setAttribute('aria-hidden','true');$('kingdom-frame').src='about:blank'}}$('kingdom-open').onclick=()=>{{let u;try{{u=new URL($('kingdom-url').value.trim())}}catch(e){{$('kingdom-status').textContent='Enter a valid URL';return}}if(u.protocol!=='https:'||!u.hostname.endsWith('.pages.dev')||u.hostname==='ashish-anshuman-mishra.pages.dev'){{$('kingdom-status').textContent='Use another public HTTPS *.pages.dev portal';return}}$('kingdom-frame').src=u.href;$('kingdom-newtab').href=u.href;modal.setAttribute('aria-hidden','false')}};$('kingdom-close').onclick=close;modal.onclick=e=>{{if(e.target===modal)close()}};document.addEventListener('keydown',e=>{{if(e.key==='Escape')close()}})}})();</script>"""
 if 'id="empire-pseo-xray"' not in s:
  if re.search(r'</footer\s*>',s,re.I):s=re.sub(r'</footer\s*>',addon+'</footer>',s,count=1,flags=re.I)
  else:s=re.sub(r'</body\s*>',addon+'</body>',s,count=1,flags=re.I)
 p.write_text(s,encoding="utf-8")
def main():
 if not D.is_dir():raise SystemExit("Run python3 build_empire.py first")
 with CSV.open(newline="",encoding="utf-8-sig") as f:rows=list(csv.DictReader(f))
 if len(rows)<300:raise SystemExit("pseo_data.csv must contain at least 300 rows")
 if not rows or not {"page_type","industry","industry_slug","city","region","country","monthly_leads_assumption","average_contract_value_assumption","gross_margin_percent_assumption","market_note"}.issubset(rows[0]):raise SystemExit("CSV columns are incomplete")
 for r in rows:
  base="solutions" if r["page_type"]=="solution" else "kingdoms";sl=slug(r["industry_slug"])+"-"+slug(r["city"])
  rel=[]
  for x in rows:
   xb="solutions" if x["page_type"]=="solution" else "kingdoms";xs=slug(x["industry_slug"])+"-"+slug(x["city"])
   if (xb,xs)!=(base,sl) and (x["industry"]==r["industry"] or x["city"]==r["city"]):rel.append((xb,xs,x["industry"]+" in "+x["city"]))
   if len(rel)==6:break
  p=D/base/sl/"index.html";p.parent.mkdir(parents=True,exist_ok=True);p.write_text(page(r,rel),encoding="utf-8")
 homepage()
 urls=[HOST+"/"];today=date.today().isoformat()
 for r in rows:
  b="solutions" if r["page_type"]=="solution" else "kingdoms";urls.append(f'{HOST}/{b}/{slug(r["industry_slug"])}-{slug(r["city"])}/')
 for p in D.rglob("*.html"):
  rel=p.relative_to(D).as_posix()
  if rel=="index.html" or rel.startswith(("solutions/","kingdoms/")):continue
  urls.append(HOST+"/"+(rel[:-10] if rel.endswith("/index.html") else rel))
 urls=list(dict.fromkeys(urls));xml=['<?xml version="1.0" encoding="UTF-8"?>','<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">']
 xml += [f'<url><loc>{esc(u)}</loc><lastmod>{today}</lastmod></url>' for u in urls];xml.append("</urlset>")
 (D/"sitemap.xml").write_text("\n".join(xml),encoding="utf-8")
 (D/"robots.txt").write_text(f"User-agent: *\nAllow: /\nSitemap: {HOST}/sitemap.xml\n",encoding="utf-8")
 (D/"_redirects").write_text(f"{OLD}/* {HOST}/:splat 301\n",encoding="utf-8")
 print(f"Generated {len(rows)} pages; sitemap contains {len(urls)} URLs.")
if __name__=="__main__":main()

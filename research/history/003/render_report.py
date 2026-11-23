"""Optional readable HTML export. The supplied HTML does not require Python."""
from pathlib import Path
import re
import mistune
p=Path(__file__).resolve().parent
text=(p/'REPORT.md').read_text(encoding='utf-8').split('\n',1)[1].lstrip()
body=mistune.create_markdown(plugins=['table'])(text)
items=[]
def heading(m):
    title=m.group(1); ident='section-'+str(len(items)+1); items.append((ident,title)); return f'<h2 id="{ident}">{title}</h2>'
body=re.sub(r'<h2>(.*?)</h2>',heading,body)
body=body.replace('<table>','<div class="table-wrap"><table>').replace('</table>','</table></div>')
nav=''.join(f'<a href="#{i}">{t}</a>' for i,t in items)
css='''
:root{--ink:#183039;--muted:#536770;--accent:#235e61;--line:#d4dddf;--paper:#fbfaf6;--wash:#edf3f2}*{box-sizing:border-box}
html{scroll-behavior:smooth}body{margin:0;background:var(--paper);color:var(--ink);font:17px/1.65 system-ui,-apple-system,BlinkMacSystemFont,"Segoe UI",sans-serif}
header,main,footer{max-width:1050px;margin:auto;padding-left:44px;padding-right:44px}header{padding-top:55px;padding-bottom:32px;border-bottom:1px solid var(--line)}
.kicker{text-transform:uppercase;letter-spacing:.15em;font-size:12px;font-weight:750;color:var(--accent)}h1{font-size:46px;line-height:1.14;letter-spacing:-.035em;max-width:850px;margin:16px 0 20px}.deck{font-size:21px;line-height:1.5;color:var(--muted);max-width:825px}
.status{border-left:4px solid #a97825;background:#f6efdf;padding:13px 17px;max-width:825px;font-size:15px;color:#655126;margin-top:24px}.nav{display:flex;gap:7px 18px;flex-wrap:wrap;padding-top:28px;font-size:13px;line-height:1.4}.nav a{text-decoration:none;color:var(--accent)}main{padding-top:20px;padding-bottom:45px}h2{font-size:29px;line-height:1.3;letter-spacing:-.02em;margin:45px 0 18px;scroll-margin-top:20px}h3{font-size:20px;margin:27px 0 12px}p{margin:14px 0 18px}strong{font-weight:730}a{color:var(--accent);text-underline-offset:3px;overflow-wrap:anywhere}
pre{border:1px solid var(--line);border-radius:6px;background:var(--wash);padding:19px;overflow:auto;font-size:14px;line-height:1.6}code{font-family:ui-monospace,SFMono-Regular,Consolas,monospace;font-size:.91em}p code,td code{background:var(--wash);padding:2px 4px;border-radius:3px}.table-wrap{overflow-x:auto}table{width:100%;border-collapse:collapse;margin:23px 0;font-size:14px;line-height:1.5}th,td{text-align:left;border-bottom:1px solid var(--line);padding:13px 12px;vertical-align:top}th{background:#e3edeb;font-size:12px;letter-spacing:.02em}tr:nth-child(even)td{background:#f1f4ef}td{overflow-wrap:anywhere}footer{border-top:1px solid var(--line);font-size:13px;color:var(--muted);padding-top:25px;padding-bottom:35px}
@media(max-width:650px){header,main,footer{padding-left:21px;padding-right:21px}header{padding-top:32px}body{font-size:16px}h1{font-size:34px}.deck{font-size:19px}h2{font-size:25px}table{min-width:580px}.nav{font-size:12px}.status{font-size:14px}}
@media print{body{background:white;font-size:10.5pt}header,main,footer{max-width:none;padding-left:0;padding-right:0}header{padding-top:0}h1{font-size:27pt}h2{font-size:17pt;break-after:avoid}h3{break-after:avoid}p{orphans:3;widows:3}.nav,footer{display:none}table{min-width:0;font-size:9pt}tr{break-inside:avoid}pre{white-space:pre-wrap}.table-wrap{overflow:visible}}
'''
page=f'''<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Linear A — competing readings and independent participants</title><style>{css}</style></head><body><header><div class="kicker">Linear A · Research notes · Pass 3</div><h1>From plausible words<br>to independent participants</h1><p class="deck">Testing a rival restoration, circular word orders, paired quantities, and the relationship between writing and physical seals.</p><div class="status"><strong>Status:</strong> New constraints and counterexamples. No new English sentence deciphered.</div><nav class="nav" aria-label="Report sections">{nav}</nav></header><main>{body}</main><footer>Selected source-linked data · Reproducible standard-library Python analysis · 35 software tests · Publication priority not established</footer></body></html>'''
(p/'report.html').write_text(page,encoding='utf-8')
print('Created report.html')

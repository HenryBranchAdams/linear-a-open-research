"""Create a standalone, source-linked HTML report; analysis itself is stdlib-only."""
from pathlib import Path
import html,json,re,csv
import mistune
ROOT=Path(__file__).resolve().parents[1]
sources=json.loads((ROOT/'data/sources.json').read_text())
observations=json.loads((ROOT/'data/observations.json').read_text())
summary=json.loads((ROOT/'results/summary.json').read_text())
register=[]
for s in sources:
    register.append(f'<a id="{s["id"].lower()}"></a>\n\n**{s["id"]}. {s["title"]}.** '
        f'[{s["kind"]}]({s["url"]}). {s["locator"]} '
        f'Access: {s["access"]}. Consulted {s["consulted"]}.\n')
md=(ROOT/'research/REPORT.template.md').read_text().replace('<!-- SOURCE_REGISTER -->','\n'.join(register))
# Make bracketed source clusters directly navigable. Avoid touching external URL syntax.
md=re.sub(r'\[(S\d{2}(?:\s*[,–-]\s*S?\d{2})*(?:, p\.\d+)?)\]',lambda m:m.group(0),md)
(ROOT/'research/REPORT.md').write_text(md,encoding='utf-8')
render=mistune.create_markdown(escape=False,plugins=['table'])
body=render(md)
# Link source IDs that are prose references, not register anchors/titles or URLs.
parts=body.split('<h2>Sources</h2>',1)
parts[0]=re.sub(r'\bS(\d{2})\b',lambda m:f'<a class="cite" href="#s{m.group(1)}">S{m.group(1)}</a>',parts[0])
body='<h2>Sources</h2>'.join(parts)
body=re.sub(r'<table>(.*?)</table>',r'<div class="table-wrap"><table>\1</table></div>',body,flags=re.S)
rowhtml=[]
for o in observations:
    form='-'.join(o['signs'])
    status='complete / unqualified as edited'
    if o['left_boundary']!='closed_as_edited' or o['right_boundary']!='closed_as_edited':
        status=f'{o["left_boundary"]} / {o["right_boundary"]}'
    if o['doubtful_positions']: status+='; doubtful signs '+','.join(str(i+1) for i in o['doubtful_positions'])
    if o['segmentation_disputed']:status+='; segmentation under comparison'
    refs=' '.join(f'<a href="#{x.lower()}">{x}</a>' for x in o['source_ids'])
    rowhtml.append('<tr>'+''.join(f'<td>{html.escape(str(x or "—"))}</td>' for x in [o['document'],o['portion'],form,status,o['quantity'],o['quantity_kind']])+f'<td>{refs}</td></tr>')
appendix='''<section id="evidence"><h2>Observation register</h2>
<p class="small">29 observation rows, not 29 independent documents. Doubt indices in this view are 1-based; the JSON uses 0-based indices. Quantities and word-reading uncertainty are separate fields.</p>
<div class="table-wrap"><table><thead><tr><th>Document</th><th>Portion</th><th>Signs</th><th>Reading status</th><th>Quantity</th><th>Quantity type</th><th>Sources</th></tr></thead><tbody>'''+''.join(rowhtml)+'''</tbody></table></div></section>'''
css='''
:root{--ink:#17293a;--muted:#536472;--paper:#fff;--bg:#edf2f4;--line:#d8e1e5;--accent:#006e76;--amber:#fff4dc}
*{box-sizing:border-box}html{scroll-behavior:auto}body{margin:0;background:var(--bg);color:var(--ink);font:17px/1.65 system-ui,-apple-system,BlinkMacSystemFont,"Segoe UI",sans-serif}
header{background:#142b3e;color:#fff;padding:35px max(5vw,20px) 28px}header .kicker{font-size:12px;text-transform:uppercase;letter-spacing:.16em;font-weight:700;color:#bcd9df}header h1{font-size:clamp(25px,4.8vw,44px);line-height:1.12;margin:12px 0;max-width:1000px}header p{margin:0;max-width:900px;color:#d4e1e8}
main{max-width:1100px;margin:28px auto 60px;background:var(--paper);padding:clamp(20px,5vw,64px);border:1px solid var(--line);border-radius:7px}
.meta{display:flex;gap:10px;flex-wrap:wrap;margin:0 0 28px}.meta span{font-size:13px;background:#edf5f6;color:#235863;padding:5px 10px;border-radius:3px}
h1{font-size:29px;line-height:1.2}h2{font-size:25px;line-height:1.3;margin:46px 0 18px;border-top:1px solid var(--line);padding-top:24px}h3{font-size:19px;line-height:1.35;margin-top:26px}p{margin:14px 0}a{color:var(--accent);text-underline-offset:3px}a:focus-visible{outline:3px solid #af6500;outline-offset:3px}.cite{font-size:.88em;font-weight:650;white-space:nowrap}
pre{background:#f3f6f8;padding:16px 18px;border-left:3px solid #9bb5bf;white-space:pre-wrap;overflow-wrap:anywhere;line-height:1.65;font-size:14px}code{font-family:ui-monospace,SFMono-Regular,Consolas,monospace;font-size:.88em}pre code{font-size:inherit}
.table-wrap{overflow:auto;margin:20px 0;border:1px solid var(--line);border-radius:4px}table{border-collapse:collapse;min-width:550px;width:100%;font-size:14px;line-height:1.5}th{background:#eaf1f4;text-align:left;vertical-align:bottom}th,td{padding:11px 13px;border-bottom:1px solid var(--line);vertical-align:top}tbody tr:nth-child(even){background:#f8fafb}tbody tr:last-child td{border-bottom:0}
ul{padding-left:24px}.small{font-size:13px;color:var(--muted)}strong{font-weight:700}main>p:first-of-type{padding:14px 17px;background:var(--amber);border-left:4px solid #ad7616}footer{font-size:13px;color:var(--muted);margin-top:36px;padding-top:18px;border-top:1px solid var(--line)}
@media(max-width:600px){body{font-size:16px}main{margin:12px 8px;padding:20px 16px}h2{font-size:21px}.table-wrap{margin-left:0;margin-right:0}header{padding:26px 22px}pre{font-size:12px}}
@media print{body{background:white;font-size:10.5pt}header{background:white;color:var(--ink);padding:0 0 20px;border-bottom:1px solid #aaa}header p,header .kicker{color:var(--muted)}main{max-width:none;margin:0;border:none;padding:20px 0}h2,h3{break-after:avoid}.table-wrap{overflow:visible}table{min-width:0;font-size:9pt}tr,pre{break-inside:avoid}a{color:inherit;text-decoration:none}}
'''
htmltext='<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Linear A · Round 6 · Boundary-aware morphology</title><style>'+css+'</style></head><body><header><div class="kicker">Linear A research notebook · 06 September 2026</div><h1>Does the apparent grammar survive<br>the boundaries of the text?</h1><p>KU-MI-NA, final QE, and a source-checked test of apparent inflectional patterns.</p></header><main><div class="meta"><span>946 index labels screened</span><span>29 observation rows</span><span>18 document identifiers</span><span>No new English translation</span></div>'+body+appendix+'<footer>Research artifact generated for this investigation. Ancient data are distinguished from modern editorial readings and analysis. No source photographs, PDFs, or fonts are embedded.</footer></main></body></html>'
(ROOT/'research/report.html').write_text(htmltext,encoding='utf-8')
print('Wrote standalone HTML and Markdown reports')

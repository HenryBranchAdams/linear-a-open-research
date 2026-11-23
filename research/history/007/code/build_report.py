"""Optional HTML presentation. Requires the locally installed mistune package.

The analysis and its verification use only Python's standard library. The report
is a dated research snapshot, not a self-updating claim of decipherment.
"""
from pathlib import Path
import csv, html, json, re
import mistune
ROOT=Path(__file__).resolve().parents[1]
sources=json.loads((ROOT/'data/sources.json').read_text())
obs=json.loads((ROOT/'data/observations.json').read_text())
stats=json.loads((ROOT/'results/summary.json').read_text())
def sid(s):return 'src-'+re.sub('[^a-z0-9]+','-',s.lower()).strip('-')
refs=[]
for s in sources:
    refs.append(f'<a id="{sid(s["id"])}"></a>\n\n**{s["id"]}. {s["title"]}.** '
                f'[Source]({s["url"]}). {s["access"]} '
                f'{s.get("locator","")} {s.get("bibliographic_note","")}\n')
md=(ROOT/'research/REPORT.template.md').read_text()
for s in sources:
    md=md.replace('['+s['id']+']','['+s['id']+'](#'+sid(s['id'])+')')
md=md.replace('<!-- SOURCE_REGISTER -->','\n'.join(refs))
(ROOT/'research/REPORT.md').write_text(md,encoding='utf-8')
body=mistune.create_markdown(escape=False,plugins=['table'])(md)
body=re.sub(r'^<h1>.*?</h1>\s*','',body,count=1,flags=re.S)
body=re.sub(r'<table>(.*?)</table>',r'<div class="table-wrap"><table>\1</table></div>',body,flags=re.S)
rowhtml=[]
for o in obs:
    status='Complete as edited'
    if o['left_boundary']!='closed_as_edited' or o['right_boundary']!='closed_as_edited':
        status=f'{o["left_boundary"]} / {o["right_boundary"]}'
    if o['doubtful_positions']:status+='; doubtful/unresolved sign(s) '+','.join(str(i+1) for i in o['doubtful_positions'])
    if o['segmentation_disputed']:status+='; segmentation disputed'
    q=o['quantity_notation'] or '—'
    if o['quantity_uncertain']:q+=' (uncertain)'
    fields=[o['id'],o['document'],o['portion'],o['display'],status,q,o['quantity_kind'] or '—']
    cells=''.join('<td>'+html.escape(str(x))+'</td>' for x in fields)
    rowhtml.append('<tr>'+cells+f'<td><a href="#{sid(o["source_id"])}">{html.escape(o["source_id"])}</a></td></tr>')
appendix='''<section id="evidence"><h2>Observation register</h2><p class="small">All 35 rows are visible here. Face segments and complete joined readings of one inscription are not independent witnesses. Printed sign positions are 1-based; JSON uncertainty positions are 0-based.</p><div class="table-wrap"><table><thead><tr><th>Record ID</th><th>Document</th><th>Portion</th><th>Edited signs</th><th>Status</th><th>Quantity</th><th>Type of quantity</th><th>Source</th></tr></thead><tbody>'''+''.join(rowhtml)+'''</tbody></table></div></section>'''
css='''
:root{--ink:#192d3b;--muted:#536674;--accent:#086873;--rule:#d5dfe4;--paper:#fff;--bg:#f0f4f5}
*{box-sizing:border-box}body{margin:0;color:var(--ink);background:var(--bg);font:17px/1.65 system-ui,-apple-system,"Segoe UI",sans-serif}
header{padding:40px max(5vw,22px) 32px;background:#173341;color:white}header .kicker{font-size:12px;letter-spacing:.16em;text-transform:uppercase;color:#c6dce4;font-weight:700}header h1{font-size:clamp(28px,4.4vw,44px);line-height:1.14;max-width:950px;margin:12px 0}header p{max-width:870px;color:#dae6ec;margin:0}
main{max-width:1120px;margin:26px auto 55px;background:var(--paper);border:1px solid var(--rule);padding:clamp(20px,5vw,65px);border-radius:6px}.meta{display:flex;flex-wrap:wrap;gap:9px;margin-bottom:30px}.meta span{font-size:13px;background:#eaf2f4;padding:6px 10px;border-radius:3px;color:#24515d}
h1{font-size:28px;line-height:1.2}h2{font-size:25px;line-height:1.3;padding-top:25px;border-top:1px solid var(--rule);margin-top:42px}h3{font-size:19px}p{margin:15px 0}a{color:var(--accent);text-underline-offset:3px}a:focus-visible{outline:3px solid #b27112;outline-offset:3px}
code{font-family:ui-monospace,SFMono-Regular,Consolas,monospace;font-size:.9em}pre{padding:16px 20px;background:#edf3f6;border-left:3px solid #91b2bf;white-space:pre-wrap;overflow-wrap:anywhere;font-size:15px;line-height:1.7}pre code{font-size:inherit}
.table-wrap{overflow:auto;border:1px solid var(--rule);border-radius:4px;margin:22px 0}table{width:100%;border-collapse:collapse;min-width:550px;font-size:14px;line-height:1.55}th,td{text-align:left;vertical-align:top;padding:11px 13px;border-bottom:1px solid var(--rule)}th{background:#e7f0f3}tbody tr:nth-child(even){background:#f8fafb}tbody tr:last-child td{border-bottom:0}blockquote{margin:18px 0;padding:10px 18px;border-left:3px solid #a87727;background:#fff6e5}ul{padding-left:25px}.small,footer{font-size:13px;color:var(--muted)}footer{margin-top:36px;padding-top:20px;border-top:1px solid var(--rule)}
@media(max-width:600px){body{font-size:16px}main{margin:12px 8px;padding:22px 16px}header{padding:28px 23px}h2{font-size:21px}pre{font-size:13px}.table-wrap{max-width:100%}}
@media print{body{background:white;font-size:10.5pt}header{color:var(--ink);background:white;padding:0 0 20px}header p,header .kicker{color:var(--muted)}main{max-width:none;margin:0;padding:18px 0;border:0}h2,h3{break-after:avoid}tr,pre{break-inside:avoid}.table-wrap{overflow:visible}table{min-width:0;font-size:9pt}a{color:inherit}}
'''
page='<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Linear A · Iteration 7 · The missing fourth form</title><style>'+css+'</style></head><body><header><div class="kicker">Linear A research notebook · 6 September 2026</div><h1>The missing fourth form</h1><p>A source-checked three-form comparison, a damaged tablet, and a published pre-firing inscription. A morphological hypothesis—not an English decipherment.</p></header><main><div class="meta"><span>946 index strings</span><span>35 observation rows</span><span>One conditional missing-cell prediction</span><span>No new sentence translation</span></div>'+body+appendix+'<footer>Only source-linked transcription excerpts and original analysis are embedded. No source photographs, full-text PDFs, or font files are distributed.</footer></main></body></html>'
(ROOT/'research/report.html').write_text(page,encoding='utf-8')
ledger=[
 ['TA-NA family','Three distinct complete edited strings form three corners of a sign-level square.','Supported as written-form comparison','ZA10;HT7;HT10;HT98','One lexical identity is unproved; site and ending coincide.','A-TA-NA-TI independently read would complete the specified square.'],
 ['A-TA-NA-TI','Conditional predicted fourth string.','Not found in inherited index or targeted repository query','INDEX','Neither exhaustive non-attestation nor independent confirmation.','Independent contrary segmentation or a different lexical identity would weaken the construction.'],
 ['ZA9 final sign','An unresolved position follows A-TA-NA.','Unresolved; editor tentatively suggests TE','ZA9','Cannot fill with TI merely because predicted.','Independent visual TE/TI/other identification.'],
 ['Imported pithos','A-TA-NA-*46 associated with pre-firing Cretan-made vessel imported to Akrotiri.','Published textual evidence; original plate not inspected','KARNAVA2016','Adds a third ending, not the missing TI combination; exact semantic role unproved.','Independent named production or destination context with repeating contrasts.'],
 ['QE and SE','No general English meaning selected.','Unresolved','HT6;ZA14;HT29;ZA20;KH20;KH7;KH16','Whole-document and face-specific shortcuts fail; richer analyses remain.','Repeated complete forms with independently identified role difference.'],
 ['Original sentence goal','Action plus participant roles independently supported.','Not achieved in this iteration','all selected evidence','This is not a general impossibility result.','A construction with independent semantics and out-of-sample contextual confirmation.'],
]
with (ROOT/'results/claim_ledger.csv').open('w',newline='',encoding='utf-8') as f:
    w=csv.writer(f);w.writerow(['target','claim','status','sources','counterevidence_or_limit','discriminating_evidence']);w.writerows(ledger)
print('Wrote Markdown, standalone HTML and claim ledger.')

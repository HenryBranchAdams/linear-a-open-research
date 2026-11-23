"""Optional HTML rendering (requires mistune); not needed to run the analysis."""
from pathlib import Path
import mistune

root=Path(__file__).resolve().parent
text=(root/'REPORT.md').read_text(encoding='utf-8')
# The document's visible heading is supplied by the page template.
text=text.split('\n',1)[1].lstrip()
body=mistune.create_markdown(plugins=['table'])(text)
css='''
:root{color-scheme:light;--ink:#19313c;--muted:#5e6b72;--paper:#fcfaf5;--line:#d8e0dd;--accent:#2d6559}
*{box-sizing:border-box}body{margin:0;background:var(--paper);color:var(--ink);font:17px/1.68 ui-sans-serif,system-ui,-apple-system,BlinkMacSystemFont,"Segoe UI",sans-serif}
header,main,footer{max-width:970px;margin:auto;padding:0 42px}header{padding-top:56px;padding-bottom:30px;border-bottom:1px solid var(--line)}
.kicker{font-size:12px;letter-spacing:.14em;font-weight:750;color:var(--accent);text-transform:uppercase}
h1{font-size:46px;line-height:1.11;letter-spacing:-.035em;margin:17px 0 21px;max-width:740px}
.deck{font-size:21px;line-height:1.48;color:var(--muted);max-width:750px}.status{display:inline-block;font-size:13px;line-height:1.5;border:1px solid #c9b685;background:#f7efd9;padding:8px 12px;margin-top:13px;border-radius:5px;color:#69521c}
main{padding-top:26px;padding-bottom:28px}h2{font-size:28px;line-height:1.28;letter-spacing:-.025em;margin:48px 0 19px}h3{font-size:20px;line-height:1.35;margin:29px 0 12px}p{margin:14px 0 18px}strong{font-weight:730}a{color:var(--accent);text-decoration-thickness:1px;text-underline-offset:3px;overflow-wrap:anywhere}
pre{padding:20px;background:#edf2ef;border:1px solid var(--line);border-radius:7px;overflow:auto;font-size:14px;line-height:1.65}code{font:0.9em/1.55 ui-monospace,SFMono-Regular,Consolas,monospace}p code,li code{background:#edf2ef;padding:2px 5px;border-radius:3px}
table{border-collapse:collapse;width:100%;margin:24px 0;font-size:14px;line-height:1.5;table-layout:auto}th{background:#e5eeea;text-align:left;font-size:12px;letter-spacing:.025em}th,td{padding:13px 12px;border-bottom:1px solid var(--line);vertical-align:top}td{overflow-wrap:anywhere}tr:nth-child(even) td{background:#f3f5ef}
footer{border-top:1px solid var(--line);padding-top:22px;padding-bottom:36px;font-size:13px;color:var(--muted)}li{margin:7px 0}.table-wrap{overflow-x:auto}
@media(max-width:650px){body{font-size:16px}header,main,footer{padding-left:21px;padding-right:21px}header{padding-top:33px}h1{font-size:35px}.deck{font-size:18px}h2{font-size:25px}table{min-width:550px}pre{font-size:12px;padding:13px}.status{font-size:12px}}
@media print{body{font-size:10.5pt;background:white}header,main,footer{max-width:none;padding-left:0;padding-right:0}header{padding-top:0}h1{font-size:28pt}h2{break-after:avoid;font-size:17pt}h3{break-after:avoid;font-size:13pt}p{orphans:3;widows:3}pre{white-space:pre-wrap;font-size:9pt}table{font-size:9pt;min-width:0}tr{break-inside:avoid}.table-wrap{overflow:visible}a{color:inherit}footer{display:none}}
'''
body=body.replace('<table>','<div class="table-wrap"><table>').replace('</table>','</table></div>')
page=f'''<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Linear A — testing a missing-word hypothesis</title><style>{css}</style></head>
<body><header><div class="kicker">Linear A · Research continuation · 04 September 2026</div><h1>A missing word before<br>the ritual formula?</h1><p class="deck">A source-linked test of one proposed completion, one possible name connection, and the remaining gap between pattern and meaning.</p><div class="status">Unconfirmed reading hypothesis · No new English sentence deciphered</div></header>
<main>{body}</main><footer>Prepared from selected published readings. The accompanying data, code, and source-access ledger distinguish observation, restoration, and hypothesis.</footer></body></html>'''
(root/'report.html').write_text(page,encoding='utf-8')
print('Created report.html')

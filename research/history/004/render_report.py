from pathlib import Path
import html
ROOT=Path(__file__).resolve().parent
text=(ROOT/'research/report.md').read_text()
try:
    import markdown
    body=markdown.markdown(text,extensions=['tables','fenced_code'])
except ImportError:
    import mistune
    body=mistune.create_markdown(plugins=['table'])(text)
css='''
:root {color-scheme:light; --ink:#172c3c; --muted:#556777; --line:#d9e2e9; --accent:#236779;}
* {box-sizing:border-box} body {margin:0;background:#edf2f5;color:var(--ink);font:17px/1.65 Georgia,serif}
header {background:#172c3c;color:#fff;padding:27px max(6vw,24px);font:13px/1.5 system-ui,sans-serif;letter-spacing:.11em}
main {max-width:1030px;margin:35px auto;padding:40px 64px 60px;background:#fff;border:1px solid var(--line)}
h1,h2,h3,h4 {font-family:system-ui,sans-serif;line-height:1.25;color:var(--ink)}h1{font-size:40px;margin:0 0 10px}h2{font-size:26px;margin:42px 0 20px}h3{font-size:20px;margin-top:30px}
a{color:var(--accent);text-decoration-thickness:1px;text-underline-offset:3px}p{margin:14px 0}
code{font:14px/1.4 ui-monospace,monospace;background:#eff4f7;padding:2px 4px}pre{padding:20px;background:#eff4f7;border-left:4px solid var(--accent);overflow-x:auto;white-space:pre}
pre code {padding:0}table{width:100%;border-collapse:collapse;margin:23px 0;font:14px/1.5 system-ui,sans-serif}th,td{text-align:left;vertical-align:top;padding:12px;border-bottom:1px solid var(--line)}th{background:#eaf1f5;font-weight:650}tbody tr:nth-child(even){background:#f8fafb}
blockquote{margin:26px 0;padding:15px 24px;background:#f0f6f6;border-left:4px solid var(--accent)}footer{margin-top:40px;border-top:1px solid var(--line);padding-top:15px;font:13px system-ui,sans-serif;color:var(--muted)}
@media(max-width:760px){main{margin:0;padding:25px 20px}h1{font-size:32px}table{font-size:12px;display:block;overflow-x:auto}body{font-size:16px}}
@media print{body{background:white}header{display:none}main{border:0;margin:0;padding:0;max-width:none}h2,h3{break-after:avoid}tr{break-inside:avoid}a{color:inherit}pre{white-space:pre-wrap}}
'''
out='<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Linear A — Round 4 evidence report</title><style>'+css+'</style></head><body><header>LINEAR A INVESTIGATION / ROUND 04 / 06 SEPTEMBER 2026</header><main>'+body+'<footer>Evidence and uncertainty ledger · Reproducible descriptive analysis · No sentence decipherment claimed</footer></main></body></html>'
(ROOT/'research/report.html').write_text(out)
print('Rendered',len(out),'characters')

"""Build the static research note from the recorded analytical results.
Requires mistune for HTML rendering; analysis and tests use only Python stdlib.
"""
from pathlib import Path
import html,json
ROOT=Path(__file__).resolve().parents[1]

def run():
    import mistune
    summary=json.loads((ROOT/'results/summary.json').read_text())
    audit=json.loads((ROOT/'results/anchor_specificity.json').read_text())
    confound=json.loads((ROOT/'results/site_confound.json').read_text())
    template=(ROOT/'research/REPORT.template.md').read_text()
    table='| Candidate | Sign changes to TA-NA-TO | Exact match | Final-vowel tolerance | Also permit initial A removal |\n|---|---:|---|---|---|\n'
    for r in audit['candidate_comparison']:
      table+='| `'+r['form']+'` | '+str(r['sign_edit_distance_to_TA_NA_TO'])+' | '+' | '.join('Yes' if r[k] else 'No' for k in ['exact','final_vowel','final_vowel_and_optional_A'])+' |\n'
    counts='| Rule | Matching index strings | Count |\n|---|---|---:|\n'
    names={'exact':'Exact','final_vowel':'Permit final-vowel difference','final_vowel_and_optional_A':'Also permit initial A removal'}
    for k,forms in audit['index_matches'].items():
      counts+='| '+names[k]+' | '+(', '.join('`'+x+'`' for x in forms) if forms else 'None')+' | '+str(len(forms))+' |\n'
    sites='| Site | TE occurrences | TI occurrences |\n|---|---:|---:|\n'
    for site,c in confound['occurrence_table'].items():sites+=f'| {site} | {c.get("TE",0)} | {c.get("TI",0)} |\n'
    text=template.replace('{{MATCH_TABLE}}',table).replace('{{MATCH_COUNTS}}',counts).replace('{{SITE_TABLE}}',sites)
    text=text.replace('{{COUNTS}}',f'The source-linked dataset contains {summary["observation_records"]} records; the inherited screening input contains {summary["index_rows"]:,} labels, of which {summary["eligible_distinct_index_strings"]} pass its sign-string filter. These are not all complete ancient words.')
    if '{{' in text:raise ValueError('Unfilled report placeholder')
    (ROOT/'research/REPORT.md').write_text(text,encoding='utf-8')
    renderer=mistune.create_markdown(plugins=['table'])
    body=renderer(text)
    # Keep wide tables within their own labelled scroll regions, not the viewport.
    body=body.replace('<table>','<div class="table-wrap" role="region" aria-label="Research data table" tabindex="0"><table>').replace('</table>','</table></div>')
    css='''
:root{color-scheme:light;--ink:#203040;--muted:#546371;--accent:#235d69;--paper:#ffffff;--line:#d5dee3;--tint:#f0f5f6}
*{box-sizing:border-box}html{scroll-behavior:smooth}body{margin:0;background:#e9eef0;color:var(--ink);font:17px/1.72 Georgia,"Times New Roman",serif}main{max-width:960px;margin:35px auto;background:var(--paper);padding:56px 66px 72px;border-top:7px solid var(--accent);box-shadow:0 8px 32px #2030400c}.eyebrow,nav,footer{font:12px/1.6 system-ui,sans-serif;color:var(--muted);letter-spacing:.04em}.eyebrow{text-transform:uppercase}h1{font:700 43px/1.15 system-ui,sans-serif;letter-spacing:-.04em;margin:20px 0 14px}h2{font:650 24px/1.35 system-ui,sans-serif;margin:40px 0 14px;letter-spacing:-.02em}h1+h2{font:400 22px/1.4 system-ui,sans-serif;color:var(--muted);margin:0 0 28px}h3{font:650 19px/1.35 system-ui,sans-serif}p{margin:14px 0 20px}strong{font-weight:700}a{color:var(--accent);text-decoration-thickness:1px;text-underline-offset:3px;overflow-wrap:anywhere}nav{margin:14px 0 24px}nav a{margin-right:18px}code{font:14px/1.55 ui-monospace,SFMono-Regular,Consolas,monospace;background:var(--tint);padding:2px 4px;border-radius:3px;overflow-wrap:anywhere}pre{margin:22px 0;padding:20px 22px;background:var(--tint);border-left:3px solid var(--accent);overflow-x:auto;line-height:1.6}pre code{font-size:14px;padding:0}.table-wrap{overflow-x:auto;margin:24px 0;border:1px solid var(--line);border-radius:3px;max-width:100%}table{border-collapse:collapse;width:100%;font:14px/1.55 system-ui,sans-serif}th{text-align:left;background:var(--tint);font-weight:650}th,td{padding:13px 15px;vertical-align:top;border-bottom:1px solid var(--line)}tr:last-child td{border-bottom:0}table code{font-size:12px;white-space:nowrap}footer{border-top:1px solid var(--line);padding-top:20px;margin-top:45px}body:not(.x) main>p:first-of-type{font:16px/1.65 system-ui,sans-serif;background:var(--tint);padding:20px 23px;border:1px solid var(--line)}@media(max-width:700px){body{font-size:16px;background:white}main{margin:0;max-width:100%;padding:28px 20px 40px;box-shadow:none}h1{font-size:32px}h1+h2{font-size:19px}h2{font-size:22px;margin-top:32px}th,td{padding:10px 12px;min-width:100px}pre{padding:15px;font-size:13px}nav a{display:inline-block;margin-bottom:6px}}@media print{body{background:white;font-size:11pt}main{margin:0;max-width:none;padding:0;box-shadow:none}nav,.eyebrow{display:none}h1{font-size:26pt}h2{font-size:16pt;break-after:avoid}table{font-size:9pt}.table-wrap{overflow:visible}pre{white-space:pre-wrap}a{color:inherit}}
'''
    doc='<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><title>Linear A · Iteration 8 · Identity before inflection</title><style>'+css+'</style></head><body><main><div class="eyebrow">Research notebook / iteration 08 / evidence and falsification</div><nav><a href="REPORT.md">Plain-text report</a><a href="../results/claim_ledger.csv">Claim ledger</a><a href="../results/anchor_specificity.json">Matching results</a></nav>'+body+'<footer>Original analysis generated in this conversation. Published observations remain attributed to their authors. This note is not a peer-reviewed decipherment.</footer></main></body></html>'
    (ROOT/'research/report.html').write_text(doc,encoding='utf-8')
if __name__=='__main__':run()

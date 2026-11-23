"""Build a self-contained, source-linked HTML research report from checked results."""
from pathlib import Path
from html import escape
import csv,json
ROOT=Path(__file__).resolve().parents[1]
S=json.loads((ROOT/'data/sources.json').read_text())
summary=json.loads((ROOT/'results/screen_summary.json').read_text())
na=list(csv.DictReader((ROOT/'results/na_candidate_ledger.csv').read_text().splitlines()))
family=json.loads((ROOT/'results/kumina_family_audit.json').read_text())
cores=json.loads((ROOT/'results/mixed_edge_cores.json').read_text())
sensitivity=json.loads((ROOT/'results/threshold_sensitivity.json').read_text())
def cite(*keys):
    return ' <span class="refs">'+ ' · '.join(f'<a href="#src-{escape(k)}">{escape(k)}</a>' for k in keys)+'</span>'
def table(headers,rows):
    return '<div class="table-scroll"><table><thead><tr>'+''.join('<th>'+escape(str(h))+'</th>' for h in headers)+'</tr></thead><tbody>'+''.join('<tr>'+''.join('<td>'+escape(str(v))+'</td>' for v in r)+'</tr>' for r in rows)+'</tbody></table></div>'
familytable=table(['Document','Expression as transcribed','Proposed left part','Candidate shared part','Proposed right part','Evidence'],[
['ZA 10 a.1–2','A-KU-MI-NA','A','KU-MI-NA','—','Quantity 1'],
['ZA 10 a.3–4','A-DU-KU-MI-NA','A-DU','KU-MI-NA','—','Quantity 1'],
['HT Wc 3014 a–b','KU-MI-NA-QE','—','KU-MI-NA','QE','CAP on b; 3 seal impressions'],
['HT 54 a.2',']KU-MI-NA-QE[','unknown','KU-MI-NA','QE + unknown?','Both boundaries missing; not a fourth complete form']])
claims=[
 {'claim':'The prior internal-NA pair has no second internal-NA match with a shorter form of at least three signs in this screened index.','status':'Reproduced descriptive screen','support':'results/na_candidate_ledger.csv','limit':'Not a complete critical corpus; shorter-string candidates exist; no negative claim about all morphology.'},
 {'claim':'KU-MI-NA is a candidate common base in three complete edited expressions.','status':'Structural hypothesis','support':'ZA10; HTWc3014; results/kumina_family_audit.json','limit':'Segmentation, shared lexeme, grammatical function and English meaning not established.'},
 {'claim':'KU-MI-NA equals cumin.','status':'Published proposal, not adopted','support':'NAGY2019; RAISON1959','limit':'Known-language resemblance does not resolve whole-expression meanings; historical catalogue concordance not verified.'},
 {'claim':'KU-MI-NA-QE occurs with a goat logogram and three seal impressions.','status':'Observation in consulted transcription','support':'HTWc3014','limit':'No independent facsimile inspection; CAP conventional identification; impression count not automatically goat count.'},
 {'claim':'A-KU-MI-NA and A-DU-KU-MI-NA differ while document, assigned writer, list format and quantity are shared.','status':'Source-supported controlled comparison','support':'ZA10','limit':'Could be different names or lexical designations, not inflection of one word.'},
 {'claim':'Two index labels U-NA-KA and U-NA-KA-NA prove an NA suffix.','status':'Rejected as complete-form evidence','support':'PKZa20; TLZa1','limit':'Both endpoints are fragmentary; the latter also has doubtful NA.'},
 {'claim':'HT 104 arithmetic chooses whether TI is bound to the preceding word.','status':'Rejected for the compared parses','support':'HT104; results/ht104_segmentation_models.json','limit':'Both tokenizations preserve the signs and total; individual signs and a fraction are doubtful.'},
 {'claim':'A new Linear A action and its participant roles have been independently established.','status':'Not achieved','support':'No positive evidence in this pass','limit':'No translated sentence is claimed.'},
]
with (ROOT/'results/claim_ledger.csv').open('w',newline='',encoding='utf-8') as f:
    w=csv.DictWriter(f,fieldnames=claims[0]);w.writeheader();w.writerows(claims)
body=f'''
<header><div class="eyebrow">LINEAR A · RESEARCH NOTE 05 · 6 SEPTEMBER 2026</div>
<h1>From an isolated NA difference<br>to the KU-MI-NA family</h1>
<p class="dek">An exact sign-string screen, a bounded audit of published readings, and a candidate base linking a tablet to a sealed document.</p></header>
<div class="verdict"><strong>Verdict:</strong> This pass produces a more specific word-family hypothesis, not a new English sentence. The strongest positive lead is the common sequence KU-MI-NA in three complete edited expressions. Its grammatical status and meaning remain unproved.</div>
<nav><a href="#lead">Candidate family</a><a href="#na">NA replication</a><a href="#ti">TI ambiguity</a><a href="#methods">Methods</a><a href="#next">Tests and predictions</a><a href="#sources">Sources</a></nav>
<section id="lead"><h2>1. The positive lead: a base approached from both sides</h2>
<p>The search began with the known contrast <code>*333-DI-SU-KA / *333-DI-NA-SU-KA</code>. It led to a different family that can be compared without restoring missing syllables in its three principal examples.</p>
{familytable}
<p>The expressions and adjacent data are from Younger's transcriptions and commentary, mirrored in Linear A Explorer. The divisions into left part, shared part and right part are <strong>our proposed analysis</strong>, not additional dividers observed on the objects.{cite('ZA10','HTWc3014','HT54')}</p>
<p>The comparison has more structure than finding two vaguely similar words. The proposed core appears after A, after A-DU, and before QE. On ZA 10, the first two expressions occur on the same face, under the same published scribal-hand attribution, each followed by 1. The roundel provides a different object context and a separate CAP sign, conventionally identified as a goat logogram.{cite('ZA10','HTWc3014')}</p>
<pre>A    | KU-MI-NA | —
A-DU | KU-MI-NA | —
—    | KU-MI-NA | QE</pre>
<p><strong>Working hypothesis:</strong> KU-MI-NA participates in a family of related designations with material added on either side. This is a candidate morphological or word-formational family. It could also be related proper names, compounds, or a coincidental overlap. The maximum common string need not be a morpheme: KU-MI with a following NA is another conceivable internal division.</p>
<p>The goat sign offers an independent contextual connection, but does not identify a source, recipient, owner, or agent. A person's name, an institutional label, a goat category and a transaction-related expression can all occur next to a commodity sign. Similarly, three seal impressions must not silently become three animals without establishing the counting convention. We therefore do not gloss KU-MI-NA-QE as “goat,” “goat-owner,” “received,” or “giver.”</p>
<h3>The existing “cumin” proposal</h3>
<p>Gregory Nagy explicitly proposed Linear A <em>ku-mi-na</em> as “cumin,” comparing Linear B forms in his 2019 discussion and referring to his 1963 study. Raison's 1959 survey already reports a speculative cumin interpretation of the longer <em>ku-mi-na-qe</em>. The resemblance and commodity proposal are not new discoveries in this project.{cite('NAGY2019','RAISON1959')}</p>
<p>That proposal is a candidate to test, not an English meaning licensed by the present screen. It must explain the complete forms, including the surrounding material and their contexts. The goat sign does not by itself disprove cumin: associations between different commodities or names derived from commodity terms are logically possible. Nor does resemblance to the known cumin word establish the surrounding grammar.</p>
<p><strong>Source-access limit:</strong> Nagy's relevant section was available through web search extracts, but the full-page open timed out. His historical reference “Cr IV 51” was not reconciled here with a modern catalogue number. We do not treat that reference as an independently verified modern attestation of the bare core. The bare label KU-MI-NA is absent from the particular derived index screened, which is a much narrower statement.</p>
<h3>How unusual is the pattern in this index?</h3>
<p>After noticing KU-MI-NA, I screened all eligible labels for proper contiguous cores of at least three signs appearing in at least three distinct longer forms, with at least two different left contexts and two right contexts, and an empty left and empty right context represented somewhere. A bare core, when present, did not count toward its longer forms.</p>
<p>Only <strong>KU-MI-NA</strong> and <strong>SA-SA-RA</strong> pass that exact rule in the materialized index. The latter belongs to the already-discussed ritual-expression family. That does not validate the first core's meaning, nor validate every ritual label as a complete form. Only the KU-MI-NA examples were specifically audited for this new comparison.</p>
<p>The rule was chosen <strong>after noticing the candidate</strong>, and the index includes incomplete or uncertain expressions. “Only two” is a descriptive screening result, not a p-value, a blind discovery result, or evidence that the candidate must be grammatical. The threshold sensitivity makes the dependence on the chosen rule explicit:</p>
{table(['Minimum core length','Minimum longer forms','Number of candidates'],[[x['min_core_length'],x['min_extended_forms'],x['candidate_count']] for x in sensitivity])}
<p>Requiring four longer forms removes KU-MI-NA, which currently has only three in this index. Allowing two-sign cores produces many more matches. These facts constrain how much weight to place on the screen.</p>
</section>
<section id="na"><h2>2. The original NA hypothesis did not generalize cleanly</h2>
<p>The known pair on HT Wc 3009 and 3010 retains the same seal, four impressions, and a tentative common hand attribution, but different reverse-side catalogue information. Younger already points out their close resemblance. Our question was whether the internal NA difference replicated elsewhere.{cite('HTWc3009','HTWc3010')}</p>
<p>The screen finds 12 pairs differing by one NA sign. Only the original pair is an <em>internal</em> NA insertion where the shorter expression has at least three signs. This is not a claim that NA lacks a grammatical function. It means the longer-string replication sought in this index was not found.</p>
{table(['Short index label','Long index label','String position','Source-audit status'],[[x['short'],x['long'],x['kind'],x['audit_status']] for x in na])}
<p>Only three of the twelve candidates were specifically checked on both sides in the present audit. Two survive as complete forms in the consulted editions; one is not a comparison of two complete words. The remaining nine are explicitly left as index-only candidates, not silently promoted to evidence.</p>
<h3>A genuine short-string candidate, but no number rule</h3>
<p>TA-TI occurs with 21 on HT 26 and 2 on HT 97. TA-NA-TI occurs with 1 on HT 7, with 9 plus the fractional sign E on HT 10, and with fraction signs J and E on HT 98. These transcriptions justify comparing the strings; they do not independently show that the same lexical base is involved.{cite('HT26','HT97','HT7','HT10','HT98')}</p>
<p>A literal rule making the extra NA mean “more than one of the counted item” does not fit those quantities. That is not a refutation of grammatical plurality concerning some other participant. Quantities, commodity context, and grammatical number must remain separate variables.</p>
<h3>A false contrast created by missing damage markers</h3>
<pre>PK Za 20: ] U-NA-KA-[
TL Za 1:  U-NA-KA-NA?-[SI</pre>
<p>The index displays U-NA-KA and U-NA-KA-NA as labels. In the underlying transcriptions, the former breaks off and the latter has a doubtful NA followed by a gap in which SI is restored. They cannot independently establish the presence versus absence of a terminal NA in complete words.{cite('PKZa20','TLZa1')}</p>
</section>
<section><h2>3. Same-tablet contrasts narrow the explanations</h2>
<p>ZA 10 also contains TA-NA-TE 2 and A-TA-NA-TE 1. Together with A-KU-MI-NA 1 and A-DU-KU-MI-NA 1, this gives two related-looking pairs in the same list format on the same tablet.{cite('ZA10')}</p>
<p>These observations remove differing sites or different tablets' writers as the sole explanation for those contrasts. They do not decide between word formation, inflection, variant spelling, and different names. The equality of the two KU-MI-NA entries' quantities is especially useful for rejecting a model in which the DU difference is determined by that count alone.</p>
<p>Calling the additional DU an “infix” would go beyond the evidence. If the candidate base is KU-MI-NA, A and A-DU could instead be two alternative beginnings. A string alignment specifies what differs, not what the language does with the difference.</p>
<p>The ZA 10 resemblances have been discussed before, including on Peter van Soesbergen's author website. His proposed Hurrian translations are not adopted here. The source is used only to flag prior discussion of the forms, not to establish a decipherment.{cite('PRIOR_ZA10')}</p>
</section>
<section id="ti"><h2>4. A recurring final TI can be a word ending—or a separate sign</h2>
<p>HT 104 provides a useful control on automatic affix detection. The edited quantities total 95 when the two J signs are read as halves; one J and several syllabic signs are doubtful. The source explicitly gives two ways to group the signs.{cite('HT104')}</p>
{table(['Bound-ending parse','Separate-sign parse','Quantity as edited'],[
['DA-KU?-SE-NE-TI','DA-KU?-SE-NE | TI','45 J'],
['I-DU-TI','I-DU | TI','20 J?'],
['PA?-DA?-SU?-TI?','PA?-DA?-SU? | TI?','29']])}
<p>HT 103 supplies an independently complete DA-KU-SE-NE, making the comparison real rather than a fabricated stem. HT 119 lists TI separately before 7, showing that a separate-sign interpretation is a genuine possibility. Neither observation forces that analysis on HT 104.{cite('HT103','HT119')}</p>
<pre>45 + J + 20 + J + 29 = 95
94 + 2J = 95
J = 1/2, conditional on those readings</pre>
<p>This is a check of an already known numerical interpretation, not a new decipherment of a fraction. Both groupings preserve the same written sign sequence and the same arithmetic. The calculation cannot select a suffix, a logogram, or a verb. The code keeps the two tokenizations separate and verifies their observational equivalence for these particular checks.</p>
</section>
<section id="methods"><h2>5. Scope, methods, and reproducibility</h2>
<p>The starting index contains <strong>{summary['source_index_entries']:,} entries</strong>. The screen admits {summary['screenable_unique_labels']} unique labels whose components match an explicit sign-label syntax and excludes conventional commodity names, composite strings, numbers, and placeholders. It finds {summary['candidate_alignments']} one-sign addition alignments corresponding to {summary['distinct_candidate_pairs']} distinct pairs. Multiple alignments are retained when a repeated identical sign makes the insertion position ambiguous.</p>
<p><strong>This is not the complete critical Linear A corpus.</strong> The index is an exploratory network resource, not an edition. It loses some damage and segmentation information and contains nonwords. Its site field does not provide full geographic distributions and was not used as such. The selected source audit contains 25 records or portions of records, not 25 complete inscriptions.</p>
<p>The 1,019 index labels were manually materialized from inspected GitHub line ranges with IDs retained; subscript digits 2 and 3 were normalized and 13 nonlexical or unreadable glyph labels replaced by excluded placeholders. This is not a byte-exact download. The source blob identifier is <code>a300fc577064f91aa0edc1748585c220c8485dc1</code>. Candidate results remain conditional on the accuracy of that manual materialization.</p>
<p>The source-audited examples keep doubtful positions, restored signs, open boundaries, ambiguous segmentation, and uncertain quantities in separate fields. An unqualified sign means that the consulted transcription did not mark it doubtful; it does not mean that I independently certified the reading. The need to retain these distinctions is supported by the SigLA methodology.{cite('SIGLA')}</p>
<p><strong>Image limitation:</strong> I attempted to access the roundel facsimiles and GORILA II, but the accessible image response was truncated and the web PDF retrieval failed on its size. No original drawing or photograph was successfully inspected in this pass. I make no new stroke-level reading, spatial measurement, or reconstruction.</p>
<p>All analyses run offline in standard Python 3.10 or later. The supplied data are the exact curated inputs used here. Running <code>python code/reproduce.py</code> rebuilds the index and results. Running <code>python -m unittest discover -s tests -v</code> checks the implementation. Twenty checks passed in this session; that verifies code behavior and uncertainty retention, not the truth of a linguistic interpretation.</p>
<p>No trained classifier, candidate-language fitting, external held-out inscription, or statistical significance test was used. This pass does not claim a comprehensive literature search or first publication of any underlying comparison.</p>
</section>
<section id="next"><h2>6. Falsifiable next tests</h2>
<p><strong>Candidate base:</strong> Re-examine the three full expressions in a critical edition or on the objects, including the cross-face word on HT Wc 3014. An intervening divider or different sign reading could undermine the proposed family. Conversely, additional securely read expressions with the same internal sequence in comparable label positions would strengthen it.</p>
<p><strong>Independent combination:</strong> If A or A-DU and final QE are independently combinable material around KU-MI-NA, the following forms are conditional predictions:</p>
<pre>A-KU-MI-NA-QE
A-DU-KU-MI-NA-QE</pre>
<p>Neither appears in the screened index. They are predictions, not reconstructed inscriptions. Their absence in a small and incomplete corpus is not a decisive falsification. A new example would strengthen the factorization but would still not identify case, number, direction, or meaning.</p>
<p><strong>Semantic role:</strong> Seek a complete occurrence in which the same designation is independently tied to a seal-associated person, a producer, an institution, or a commodity class. The present goat context is not enough to choose among those categories. The “cumin” proposal should be tested against complete expressions and archaeological context, not merely repeated as an established lexical anchor.</p>
<p><strong>Counterexample discipline:</strong> Any new morphology should survive other short related forms, repeated names, context changes, and alternate segmentation. HT 104 shows why arithmetic agreement cannot rescue a grammatical parse that is not independently supported.</p>
<div class="verdict"><strong>Bottom line:</strong> The isolated NA contrast remains interesting but unreplicated at the longer-string threshold. KU-MI-NA now has a concrete three-form, two-object comparison suitable for a focused grammatical investigation. Its English meaning and the direction of any transaction are unresolved; no new action-plus-participant construction is claimed.</div>
</section>
<section id="sources"><h2>Sources and access ledger</h2><p>Links below identify the actual resources used. GORILA and other printed edition references are inherited from the consulted commentary; a reference does not imply that its plates were opened in this session.</p>
'''
for key,s in S.items():
    body+=f'<article class="source" id="src-{escape(key)}"><h3>{escape(key)} · {escape(s["title"])}</h3><p>{escape(s.get("author",""))}. {escape(s.get("edition",""))}</p><p>{escape(s.get("kind",""))}</p><a href="{escape(s["url"],quote=True)}">Open source</a>'
    if s.get('blob_sha'):body+=f'<p class="mono">Blob: {escape(s["blob_sha"])}</p>'
    body+='</article>'
body+='</section><footer>Research note 05 · Prepared in this conversation · The observations, source proposals, computational screens, and conjectures are deliberately distinguished.</footer>'
css='''
:root{color-scheme:light;--ink:#162634;--muted:#506271;--line:#d9e1e6;--accent:#176a75;--paper:#fff;--soft:#eff5f6}
*{box-sizing:border-box}html{scroll-behavior:smooth}body{margin:0;background:#f4f6f8;color:var(--ink);font-family:system-ui,-apple-system,BlinkMacSystemFont,"Segoe UI",sans-serif;font-size:16px;line-height:1.68}main{max-width:1040px;margin:40px auto;background:var(--paper);padding:48px 58px;border:1px solid var(--line)}h1{font-size:38px;line-height:1.18;letter-spacing:-.8px;margin:12px 0 20px}h2{font-size:25px;line-height:1.3;margin:40px 0 16px}h3{font-size:19px;line-height:1.35;margin:28px 0 10px}p{margin:12px 0}a{color:var(--accent);text-underline-offset:3px}.eyebrow{font-size:12px;letter-spacing:1.6px;color:var(--accent);font-weight:750}.dek{font-size:20px;color:var(--muted);max-width:760px}.verdict{background:var(--soft);border-left:4px solid var(--accent);padding:18px 22px;margin:25px 0}nav{display:flex;gap:12px 20px;flex-wrap:wrap;border-block:1px solid var(--line);padding:16px 0;font-size:14px}pre,code,.mono{font-family:ui-monospace,SFMono-Regular,Consolas,monospace}code{font-size:.9em;background:#f2f5f7;padding:1px 4px}pre{padding:18px 22px;background:#f2f5f7;overflow:auto;line-height:1.6;font-size:15px;border:1px solid var(--line)}.table-scroll{overflow:auto;margin:18px 0}table{border-collapse:collapse;width:100%;font-size:14px;line-height:1.5}th{text-align:left;background:var(--soft);font-weight:700}td,th{padding:11px 12px;border-bottom:1px solid var(--line);vertical-align:top}tbody tr:nth-child(even){background:#fafcfd}.refs{font-size:12px;white-space:normal}.source{padding:0 0 16px;border-bottom:1px solid var(--line)}.source h3{font-size:16px;margin:20px 0 6px}.source p{font-size:13px;color:var(--muted);margin:6px 0}.source a{font-size:13px}.mono{overflow-wrap:anywhere}footer{border-top:2px solid var(--line);margin-top:30px;padding-top:18px;font-size:12px;color:var(--muted)}@media(max-width:720px){main{margin:0;padding:28px 20px;border:0}h1{font-size:29px}.dek{font-size:18px}h2{font-size:22px}td,th{padding:9px}}@media print{body{background:#fff}main{max-width:none;margin:0;border:0;padding:0}nav{display:none}h2,h3{break-after:avoid}tr,pre,.verdict{break-inside:avoid}.source{break-inside:avoid}a{color:inherit}}
'''
html='<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Linear A research note 05 — KU-MI-NA and NA replication</title><style>'+css+'</style></head><body><main>'+body+'</main></body></html>'
(ROOT/'research/report.html').write_text(html,encoding='utf-8')
print('Wrote report:',len(html),'characters')

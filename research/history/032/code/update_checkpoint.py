"""Build append-only cumulative registers and the iteration32 handoff from retained inputs."""
from pathlib import Path
import json
ROOT=Path(__file__).resolve().parents[1]
DATE='2026-10-15'
def load(p): return json.loads((ROOT/p).read_text(encoding='utf-8'))
def save(p,x): (ROOT/p).write_text(json.dumps(x,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
def text(p,s): (ROOT/p).write_text(s,encoding='utf-8')
claims=load('history/prior_registers/claims.json')
prior_count=len(claims['claims'])
new_claims=[
 {'id':'LA-032-001','claim':'SYZa2 has a retained index numeral 1 conflicting with the accessed scholarly nonnumeric presentation; its numerical interpretation is quarantined in a named source-informed view.',
  'disposition':'documented_source_conflict_not_original_plate_arbitration',
  'witnesses':['SYZa2'],'evidence_path':'data/source_overlays.json',
  'basis_and_limits':'Raw index token at position3 remains unchanged. Steele2024 pp.62–63 discussion and drawing were inspected. GORILA V and full Syme original apparatus were not visually retrieved.',
  'strongest_rival':'An original-edition or physical reading could resolve the conflict differently; no new divider or ancient numeral is claimed.',
  'evidence_needed_to_reopen_or_advance':'Obtain original SYZa2 apparatus and a legible object photograph; identify the disputed mark without appealing to the expected syntax.'},
 {'id':'LA-032-002','claim':'The specified SYZa2/KOZa1 oil comparison does not uniquely identify I-PI-NA-MA: no two-flank replacement is recovered and alignment preference depends on treatment of A-JA.',
  'disposition':'new_bounded_identifiability_result_not_rejection_of_oil_meaning',
  'witnesses':['SYZa2','KOZa1'],
  'evidence_path':'results/model_comparison.json',
  'additional_evidence_paths':['results/two_flank_diagnostic.json','results/alignment_sensitivity.json','results/corpus_census.json'],
  'basis_and_limits':'U I S versus U OLE (with spatially separate A-JA); a no-other-change I replacement predicts U OLE S. All calculations conditional on supplied readings/linearizations; edit costs are not linguistic probabilities.',
  'strongest_rival':'I=oil with S omitted remains possible, as do S substitution with I omitted, phrase-level equivalence, and no recoverable lexical equation.',
  'evidence_needed_to_reopen_or_advance':'Source-checked independent matching flanks or another context that discriminates the candidate lexical spans; separate role evidence remains necessary.'},
 {'id':'LA-032-003','claim':'Ritual source annotations must retain the OLIV/RE branch, source underdots in SYZa4 and KOZa1, and the distinction between complete object/text and certain sign reading.',
  'disposition':'source_qualification_of_prior_ritual_description',
  'witnesses':['SYZa2','SYZa4','KOZa1'],
  'evidence_path':'data/critical_witnesses.json',
  'basis_and_limits':'Thomas2020 pp.4,8 records RE and underdots SYZa4 ZA; Steele2024 p.62 argues against RE and p.63 underdots the KO group. Source-specific alternatives are not equally weighted. SYZa4 completeness remains inherited source-backed evidence.',
  'strongest_rival':'Conventional OLIV and complete normalized syllabic readings remain viable; these qualifications do not license another restoration or identify a donor.',
  'evidence_needed_to_reopen_or_advance':'Better physical evidence or original critical apparatus can adjudicate individual readings without assumed grammar.'}
]
for c in new_claims:
 c.update(iteration=32,updated_date=DATE,campaign_archive='iterations/032/Linear_A_Iteration_32.zip',
          archive_path_resolution='Evidence paths are relative to the iteration32 archive root; older records retain their historical checkpoint scope.',
          evidence_access_level='Accessed scholarly PDF transcriptions/drawings and retained index; see sources/SOURCE_LEDGER.json for unaccessed originals.',
          dependencies=['immutable iteration21 discovery snapshot','named iteration32 source and spatial branches','inherited iteration29 PKZa27 correction'],
          novelty='New-to-project qualification or explicit computational diagnostic; no bibliographic discovery priority claim.')
claims['claims'].extend(new_claims)
claims['updated_date']=DATE
claims['authority']='Cumulative research claims through iteration32. Preserve source access, rivals and conditional dispositions; this is not a decipherment.'
save('registry/claims.json',claims)
experiments=load('history/prior_registers/experiments.json')
experiments.append({'id':'R32','iteration':32,'title':'Ritual oil-sign substitution and source-sensitive identifiability',
 'status':'completed','depends_on':[29,31], 'input':'data/discovery_snapshot.json', 'code':'code/analyze.py',
 'archive':'iterations/032/Linear_A_Iteration_32.zip','report':'REPORT.md',
 'outputs':['results/corpus_census.json','results/two_flank_diagnostic.json','results/alignment_sensitivity.json','results/model_comparison.json','results/summary.json','results/validation.json'],
 'method':'Exact-token/source-overlay census; observed two-flank diagnostic; exhaustive small monotone alignments; positive edit-cost and reading/segmentation sensitivity.',
 'novelty':'New source conflict/uncertainty record and explicit contextual-identifiability tests. SYZa4 omission and PKZa27 restoration controls are inherited.',
 'limitations':'Source-selected retrospective analysis, not an independently held-out prediction; no significance estimate; primary-object/complete original apparatus access incomplete; no established action/participant roles.'})
save('registry/experiments.json',experiments)
sources=load('history/prior_registers/sources.json')
for s in load('sources/SOURCE_LEDGER.json'):
 sources.append(dict(s,checkpoint_archive='iterations/032/Linear_A_Iteration_32.zip',path_scope='Local paths relative to this checkpoint archive'))
save('registry/sources.json',sources)
old=(ROOT/'history/prior_context/DO_NOT_REUSE.md').read_text()
text('context/DO_NOT_REUSE.md',old+'''\n\n## Added 15 October 2026 — iteration32\n\n- LA-032-001: Do not count SYZa2's raw index `1` as a verified offering quantity. It conflicts with the accessed nonnumeric scholarly presentation. Quarantine the interpretation in an overlay, preserve the original, and leave original-plate arbitration open.\n- LA-032-002: Do not turn U followed by OLE into an established I-PI-NA-MA = oil equation. The tested I replacement alone predicts U OLE S, and no independently matched right flank is recovered. A naive two-token alignment also equates S with A-JA; that is not an external fact. Conversely, do not claim this disproves I=oil with other changes.\n- LA-032-003: Do not suppress the published OLIV/RE branch or source underdots. Complete SYZa4 does not mean every sign is certain; KO's normalized DU-*314-RE is source-qualified. Do not label nearby words donor/recipient from the proposed VSO grammar.\n- The 13/5 alignment counts, 27 cost settings and eight reading/layout branches are diagnostics, not probabilities, independent attestations or a decipherment. Do not re-run them as another research advance without new evidence.\n''')
text('context/CURRENT_STATE.md',f'''# Linear A — current state after iteration 32

Updated 15 October 2026. Latest completed checkpoint: **iteration32**, continuing22–31. **No construction yet has independently established action and participant roles.**

## New in32

The selected SYZa2/SYZa4/KOZa1 ritual comparison is now executable. Its oil-word suggestion remains unresolved at the individual-word level. A model replacing I-PI-NA-MA by OLE and otherwise preserving the post-U continuation predicts SI-RU-TE after OLE, which the supplied SYZa2 continuation does not have. Broader models with omission or phrase replacement are not excluded. Neither action nor transaction direction follows.

The raw index has a numeral1 on SYZa2 that conflicts with Steele2024's nonnumeric presentation. The numerical reading is quarantined in a named source-informed overlay, not silently removed from the immutable index. Original-plate arbitration remains open.

Thomas2020 records an OLIV/RE alternative and underdots SYZa4's ZA; Steele2024 argues against RE and underdots KOZa1's DU-*314-RE group. Keep source qualifications separate from complete-inscription status. A-JA is at a separate lower-left position in the SYZa2 drawing; its grammatical linkage remains unknown.

## Completed calculations

Frozen corpus unchanged: 1,721 records, 60 stone-vessel records; SHA-256 `9b293509ab0ff928564c924e41f2c7da97e024ff28ac9b196e25cec638a2629b`.

Exact standalone U occurs in four raw records and five after SYZa2 source segmentation. The local marker/source filter leaves KOZa1 and SYZa2; only KO supplies unflagged U I S. No two-flank replacement for I, S or I S is recovered in the specified scan. A unit-cost aligner has one optimum for [I,S]→[OLE,A-JA] but two for [I,S]→[OLE]; the supposed unique I match in the former also assumes S↔A-JA. Edit costs are not linguistic probabilities.

Cumulative registers retain all {prior_count} earlier claims unchanged and append3, for **{len(claims['claims'])} claims**. There are **{len(experiments)} experiment records**. Tests and limitations are in the current archive. None of these counts establishes meaning.

## Essential inherited constraints

- HT103 KI-RA remainder remains conditional on numeral, loss, segmentation and scope; 6½,8½ and proposed18½ branches cannot be chosen to force an equation.
- HT104 TI may be an ideogram; its total95 cannot prove a suffix. Historical PA-DA-SU on HT20 is not independently recovered from PA-RO-SU.
- HT86/95 is a known prior cohort, not a fresh discovery. All120 label permutations preserve the constant20/10 ratio; units, same event and direction still need external anchors.
- HT30 common-rate and HT114a/121 fixed-basket/nesting exclusions remain conditional structural results, not translations. HT114b VIN9 is an isolated numerical match, not a linked HT30 account.
- SYZa4's complete short form and PKZa27's restored full U ending were established/corrected in29. Do not rediscover them.
- PH(?)31b has initial damage omitted from the index. Morphological matching without independently established identity/roles remains insufficient.

## Access and next action

The32 witness comparison uses scholarly PDF transcriptions and drawings, not new object examination. Original GORILA V SYZa2 imagery, the full Muhly–Olivier Syme paper and KOZa1 physical layout have not all been independently audited. Source access failures are recorded rather than filled with guessed apparatus.

Read REPORT.md, NEXT.md, source_overlays.json, critical_witnesses.json and the updated rejected-shortcut ledger. Seek a new observable discriminator: critical matching lexical flanks, or independently identified participant/event context. If recovered original pages merely repeat the existing sequence, pivot to linked-account context rather than repeat ritual alignment. Historical claims and source paths retain their older checkpoint scope;11–20 are not newly re-audited by this run.
''')
history=(ROOT/'history/prior_context/HISTORY.md').read_text()
text('context/HISTORY.md',history+f'''\n\n## 15 October 2026 — iteration32\n\nExecuted the selected ritual oil-sign comparison using the immutable corpus. Added a source-informed quarantine of SYZa2's index numeral1, preserved published reading/underdot qualifications, and tested matched flanks plus exhaustive alignment sensitivity. No uniquely established oil-word equation or action-and-role construction. The original Syme apparatus and KO physical layout remain incompletely accessed. Retained {prior_count} prior claims unchanged; appended3 (total{len(claims['claims'])}); appended experimentR32. Prior campaign archive is preserved inside the checkpoint.\n''')
text('NEXT.md','''# Continue after iteration32

## Mission
Establish an independently supported action and participant roles in one Linear A construction. This has not yet been achieved. Read the report, current state and rejected-shortcut ledger before choosing a test.

## Evidence gate A: critical ritual replacement
1. Obtain the original SYZa2 GORILA V pp.64–65 and Muhly–Olivier2008 pp.203–205, plus SYZa4 pp.207–208. Resolve whether the index1 has any numerical warrant. Do not identify a dot as a number or divider by desired grammar. Record originals versus later reproductions separately.
2. Obtain KOZa1 original layout/edges and the disputed group apparatus. Compare the post-U spans independently of guessed donor/recipient assignments.
3. A secure U OLE S alongside U I S, or another observed matching context, would improve the lexical discriminator. Check candidate target and flanks at the source. Do not allow shared unknown/end boundaries to manufacture a positive match.
4. Even a lexical equation would not prove U is an action or identify its participant. Seek a separately anchored maker, owner, donor, recipient or institution; keep identity and role distinct.

A-JA's physical separation does not prove it is a different sentence. OLIV/RE and logographic/uninterpreted*302 are sensitivity branches, not equiprobable readings. An original source simply repeating the present serialization is not another independent confirmation.

## Evidence gate B: pivot to linked accounts
If accessible ritual sources add no independent discriminator, return to HT86/95 findspot/hand/unit/event metadata or another independently linked packet. Use inherited basket and arithmetic failures as negative controls. State beforehand what observation would differ between incoming, outgoing, allocation, attendance or reserve accounts. Do not repeat the constant20:10 ratio or its120 permutations as a new result.

## Do not repeat
Do not rerun the zero-flank result,13/5 alignments,27 cost grid or eight source branches under a new number without new evidence or a materially different falsifiable model. Do not translate more plausible English sentences and count them as independent tests.

## Reproducibility
Current calculations: `python3 code/analyze.py`; checks: `python3 code/validate.py --rerun`; package integrity: `python3 code/manifest.py --check`. Read `results/validation.json` for scope. Raw and prior registers must remain unchanged. Append new claims with witnesses, rivals, access level and reopening evidence; update the Library entry point, current state, history and registers together.
''')
text('START_HERE.md',f'''# Linear A research — iteration32 checkpoint

**Latest completed iteration:32,15 October2026.** The action-and-participant-role mission remains open.

Read `REPORT.md`, `context/CURRENT_STATE.md`, `context/DO_NOT_REUSE.md`, then `NEXT.md`. The new result concerns whether the oil-sign comparison can identify an individual word; it does not establish an oil-word translation.

Run:
```sh
python3 code/analyze.py
python3 code/validate.py --rerun
python3 code/manifest.py --check
```

The immutable discovery index, source-informed observations/overlays, exact results, cumulative registers ({len(claims['claims'])} claims; {len(experiments)} experiments), and prior campaign archive are included. Earlier source paths retain their historical checkpoint scope. Local tests need no network and do not certify epigraphic readings.

Full original Syme apparatus and KO physical-layout audit remain open. Read the source ledger before treating any source as successfully accessed. See the workspace's `iterations/032/` for this report and archive; the preceding campaign remains at `iterations/022-031/`.
''')
save('completion.json',{'iteration':32,'date':DATE,'bounded_analysis':'completed','mission':'not achieved','original_apparatus_audit':'partial access only','prior_claims_preserved':prior_count,'cumulative_claims':len(claims['claims']),'cumulative_experiments':len(experiments),'prior_sources':len(load('history/prior_registers/sources.json')),'cumulative_sources':len(sources),'validation_record':'results/validation.json'})
print(json.dumps(load('completion.json'),indent=2))

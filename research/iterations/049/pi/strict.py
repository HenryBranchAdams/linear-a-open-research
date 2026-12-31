import json,pathlib
p=pathlib.Path(__file__).resolve().parent
d=json.load((p/'../internal/blind.json').open())
# sensitivity, never a replacement critical edition. Only the audited spans are modified.
repl={
'M012':[('58 28 ? 40 60','58 28 ?')],
'M015':[('28 ? 09 ? 31','28 ? 31')],
'M017':[('29 ? 39 05 / | 43 40 28 ? 40 60','29 ? / ? 43 40 28 ?')],
'M035':[('43 40 28 40 60','? 40 28 ?')],
'M043':[('31 22 25 33 33 26 41','31 ? 25 33 33 ? ?')],
'M044':[('39 05 | 43 40 28 40 60','39 ? | 43 40 28 ?')],
'M045':[('31 29 29 39 05','31 29 29 ? 05')],
'M050':[('31 29 29 39 ? 05 | 43 40 28 40 ? 60 ? | ? 44','31 29 29 39 ? 60 ? | ? 44')],
'M001':[('30 12 09','30 12 ?')]}
for k,edits in repl.items():
 for src,alt in edits:
  assert src in d[k]
  d[k]=d[k].replace(src,alt)
(p/'../internal/strict.json').write_text(json.dumps(d,indent=1))

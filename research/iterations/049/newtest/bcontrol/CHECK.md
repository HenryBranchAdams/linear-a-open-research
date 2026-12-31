# Does the fig sign predict wine in Linear B?

**Only in part.** In uninterrupted lists with intact quantities on the same row, three Knossos pairs run from NI to VIN and one Pylos pair runs in reverse. The three forward cases are all in the Fs set, hand 139. With bare integers alone only the Pylos reversal remains. Predicting the **next** complete item after NI at Knossos gives a three-way tie among wine, oil and FAR. Treating the order of jointly occurring commodities as a forecast of the next commodity would therefore overstate the result.

## Primary count

DĀMOS uses uppercase NI for the isolated fig sign (FIC, AB 30) and VIN for the wine sign (AB 131 family). Compare the [discussion of NI](https://cris.unibo.it/retrieve/handle/11585/991476/ace556f3-9a7d-4db0-8d30-5b37fdd7ab1e/OUP_writing.pdf#page=197) and [Viniculture sign inventory](https://api.repository.cam.ac.uk/server/api/core/bitstreams/0baf8ba7-ff1b-4a4e-abba-784989616d39/content#page=5). These are transcription categories. A token VIN alone does not isolate every graphic subtype. Syllabic ni within a word does not enter.

| Site | Tablet records (empty text) | NI tokens | Records with NI and VIN | NI → VIN | VIN → NI | Other immediate successors of NI |
|---|---:|---:|---:|---:|---:|---|
| Knossos | 4,158 (1) | 20 | 11 | 3 | 0 | OLE 3, FAR 3 |
| Pylos | 961 (18) | 44 | 3 | 0 | 1 | BOS 1 |

NI and VIN columns use bare tokens. Allowing edge damage or dotted signs adds no joint record for this pair. Counts for adjacent pairs require complete amounts on both items and are by occurrence. The nine eligible KN continuations lie on eight records. The break-only sensitivity adds one NI → FAR at KN Fs 19.1–2, no NI/VIN pair in either direction. It does not resolve whether a new row starts a new list.

### Audit of all 14 joint records

The following LiBER readings were checked directly. Parallel editions of a record are a check on transcription, not an independent observation.

| Witness | Why it counts or fails |
|---|---|
| KN Fs [12.A](https://liber.cnr.it/tablet/view/4110), [23.1](https://liber.cnr.it/tablet/view/4116), [25.A](https://liber.cnr.it/tablet/view/4118) | Each NI V 3 is followed by VIN with V 1, V 2 and V 1 respectively. The V is a measure symbol. All three share hand 139 and the Clay Chest context. |
| [PY An 35.6](https://liber.cnr.it/tablet/view/4698) | VIN 10 immediately precedes NI 4. LiBER assigns lines 5–6 to a different, unidentified writer. DĀMOS gives hand 3 at record level. The correction to 3 affects the preceding *146 entry. |
| [KN Uc 161.2](https://liber.cnr.it/tablet/view/611) | NI 10 VIN 60[. The wine sign is clear, the total open at the break. This is independent hand 124. Forecasting just the next sign adds this fourth KN forward case, yielding VIN 4/10 against OLE and FAR 3 each. |
| KN Fs [4.A](https://liber.cnr.it/tablet/view/4106) and [11.A](https://liber.cnr.it/tablet/view/4109) | FAR intervenes in both. Fs 4.B repeats NI before OLE. In the five complete KN same-row runs with both NI and VIN, NI comes earlier in five, immediately earlier in three. |
| KN Fs [2](https://liber.cnr.it/tablet/view/4104), [17](https://liber.cnr.it/tablet/view/4111), [19](https://liber.cnr.it/tablet/view/4112), [22](https://liber.cnr.it/tablet/view/4115), [24](https://liber.cnr.it/tablet/view/4117) | Different rows plus intervening items or a break. A projection deleting all other commodities would manufacture adjacency. |
| PY Un [2.5–6](https://liber.cnr.it/tablet/view/5373), [47.2–3](https://liber.cnr.it/tablet/view/5375) | Several animal entries in the first. Damage, a compound and the missing wine quantity in the second. |

The sign-only and non-immediate same-row diagnostics were added after the main count. The script emits both. No randomization inference is warranted from these few dependent entries.

### Control and failure

The prespecified GRA → NI control has one qualifying event, [PY Fg 374](https://liber.cnr.it/tablet/view/4980), 1 each, with none reversed. Of 34 PY records with both bare signs, many use separate registers. For example [PY Ab 186](https://damos.hf.uio.no/4214) has GRA in .A and NI in .B following the people entries. Co-occurrence is easy to detect even when the pair test should fail.

After observing this, I also checked **HORD → NI** as a positive control. It repeats 11 times in ten KN documents, Fs 2.A, 3.A, 4.A and .B, 11.A, 17.A, 19.1, 22.A, 23.1, 24.A and 25.A, plus once in [PY Fn 187.7](https://liber.cnr.it/tablet/view/4986). No reversal qualifies. The KN cases include ten events for hand 139 and one with no hand assigned ([Fs 3](https://liber.cnr.it/tablet/view/4105)). [Fs 2](https://liber.cnr.it/tablet/view/4104) has an editorial note on an erased sign after T, outside the final-text token stream. Removing that event leaves ten KN cases. The control depends on counting measures and on recurrent layouts too.

## Source and replay

DESIGN.md was written before collecting B counts. Its SHA-256 is recorded in data.json. The Pylos and Knossos spellings had already been used for the project's comparison tests. No sign assignments were learned from this check. The script takes whitespace-delimited tokens, allows whole numbers and S, T, V, Z with numerical coefficients, blocks interrupting tokens and excludes dotted or bracket-attached amounts. A free bracket beyond a complete amount is outside the scored span. A source row is the line given in DĀMOS. The cross-line test skips an initial conventional line label only. An unnumbered line is designated by its text-row position prefixed with #. The final inventory in data.json projects each row onto four target labels solely for finding records. Ignoring omitted tokens invalidates adjacency. Event counts use the unprojected text.

Source is F. Aurora, University of Oslo, [DĀMOS](https://damos.hf.uio.no/about/database/), [pyaegean v2 extraction](https://github.com/ryanpavlicek/pyaegean/releases/download/damos-corpus-v2/damos-corpus.json), dated 11 June 2026. SHA-256 is eab9ccdfc4324b62f015bccd5e3f917f256cab8c058840842127eadecfbca2d2. The small transformed dataset is for noncommercial use under [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/). Full attribution is in data.json. Append each numeric ID to https://damos.hf.uio.no/ to locate the record. [Index used for LiBER lookup](https://github.com/Zolden/DecipherLinearA/blob/e4d7a256f2ee6c646ebe8090f1bc00fe99b6bff6/liber_tablets_index.json). No source dump or photos included.

With Python 3.9 or later, run `python3 check.py /path/to/damos-corpus.json > rerun.json` then compare to data.json.

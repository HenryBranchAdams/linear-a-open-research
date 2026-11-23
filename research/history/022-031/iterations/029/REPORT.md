# Iteration 29 — Ritual formulae, complete omissions, and independent roles

Executed 15 October 2026. Input: iteration 21's immutable discovery snapshot and independent-action/participant standard. Code: `../../code/ritual_alternative.py`; complete output: `../../results/ritual_alternative.json`.

## Decision

**The ritual route yields a real constraint but no translated sentence. A complete inscription beginning with A-TA-I-*301-WA-JA lacks all four canonical later strings.** Therefore, a mandatory six-element template cannot describe every complete inscription sharing that opening. This does not prove grammatical ellipsis or identify the opener as a verb.

**A source check also removes an apparently clean replication.** PK Za 27's full U-NA-KA-NA-SI in the discovery index is a restoration presented without damage marks, not a wholly preserved word. Correcting that treatment reduces exact, marker-filtered JA-SA-SA-RA-ME → U-NA-KA-NA-SI family pairs from one to zero. The familiar relation survives in the wider, explicitly conditional branch; it cannot be made independent of editorial reconstruction by counting the normalized index again.

## Question and competing predictions

Can a repeated, materially constrained inscription establish an action and independently assign its participant roles? We tested three narrower premises first:

1. Repeated graphical groups maintain relative order across objects.
2. Apparent omissions persist on an independently identified complete inscription.
3. Object type, findspot, commodity signs, or recurrence outside the formula identifies who acts and who receives.

The rival interpretations are a dedication of the object, an offering of contents, an invocation/prayer, and a possession or affiliation statement. They can all produce repeated formulae with variable names; ordered recurrence alone does not discriminate them.

## Executed corpus analysis

The input has 1,721 records, including 60 classified as stone vessels and 23 as metal objects. KN Zg 57b has raw signs but no transliteration and cannot enter this lexical scan. All other records with transliteration have matching raw/token array lengths. Five comparison sets were fixed in code: A = the long opening and its explicitly listed graphical variants; J = (J)A-SA-SA-RA-ME and listed longer variant; U = U-NA-(RU-)KA… variants; I = I-PI-NA-MA / I-PI-NA-MI-NA; S = SI-RU-TE. These are comparison sets, **not proven morphological families**.

| Scan branch | Matching records | A | J | U | I | S |
|---|---:|---:|---:|---:|---:|---:|
| Exact normalized tokens | 25 | 13 | 8 | 7 | 8 | 7 |
| Exclude raw damage-marked target tokens | 17 | 10 | 5 | 3 | 2 | 4 |
| Same, with PK Za 27 source correction | 16 | 10 | 4 | 2 | 2 | 4 |
| Join explicitly eligible line breaks and split attached commodity signs | 27 | 13 | 12 | 8 | 8 | 7 |
| Expanded boundary branch, damage filter and source correction | 19 | 10 | 8 | 3 | 2 | 4 |

The boundary branch joins only adjacent groups separated by a newline, without a divider, where the joined result exactly equals a registered comparison string. It also separates trailing OLIV/OLE from the relevant SY Za 2 sequences. It never fills missing signs. Every operation and original position is retained in JSON.

| Observed pair | Normalized forward / reverse | Marker-filtered, source-corrected forward / reverse | Expanded corrected forward / reverse |
|---|---:|---:|---:|
| J → U | 3 / 0 | 0 / 0 | 1 / 0 |
| U → I | 3 / 0 | 1 / 0 | 1 / 0 |
| I → S | 5 / 0 | 1 / 0 | 1 / 0 |

All forward pairs shown are adjacent among retained lexical entries, before filtering target tokens. The five normalized I→S witnesses are IO Za 2, IO Za 15, KO Za 1, TL Za 1, and VRY Za 1. KO Za 1 supplies the only instance with neither target token carrying the snapshot's damage marker. A missing marker is **not** certification of an undamaged inscription; the PK Za 27 error demonstrates that distinction. The order counts describe the index's serialization. IO Za 9 is a published diverging inscription and cannot supply secure directional evidence merely from array order. [R3]

No significance estimate is assigned: the groups were selected after inspecting the corpus and literature, observations share formulaic conventions, and fragment survival is not random.

## Complete omission control: SY Za 4

Olivier explicitly describes SY Za 4 as complete and reproduces it in figure 1.1, citing its original publication by Muhly and Olivier. The published figure was visually inspected. [R1]

Its discovery transcription is:

`A-TA-I-*301-WA-JA · JA-I-NWA-ZA · PA₃-NI-WI`

None of J, U, I or S is present. This is stronger evidence than treating the missing tail of a broken vessel as optional. It rejects **“every complete inscription with this opener must contain the canonical J/U/I/S strings.”** It does not reject a more flexible shared construction: those roles might be unexpressed, represented by other words, or irrelevant to this shorter text. The two later strings each occur only here in an exact-token scan of this snapshot. Calling them donor, recipient, divine name, or owner would supply the desired roles from the hypothesis itself.

## Source-dependent replication: PK Za 27

The first publication preserves five signs followed by three. Its reading has Ụ-NA-KA-[, possibly Ụ-NA-KA-ṆẠ[; U versus DE and the two SA identifications involve contextual reasoning. The snapshot instead prints two complete, unflagged groups. [R3] The strict branch excludes these full-word hits; the expanded normalized branch retains the conventional reconstruction as a separate assumption. The ancient sign sequences remain in the source ledger, and the snapshot itself is unchanged.

## Object context and substitution

IO Za 2 is independently catalogued as a serpentine miniature table from the Iouktas sanctuary. [R2] That supports its physical and archaeological context, not any particular word's role. Karnava's analysis emphasizes varied inscription placement and the gap between vessels' use and what their writing says; a recurring group also occurs on the Platanos metal pin. [R4] The corpus scan independently retrieves the pin's J sequence. A universal “this word names this type of stone vessel” interpretation therefore needs additional assumptions.

SY Za 2 offers the most promising semantic constraint: the independently recognizable olive and oil signs occur amid syllabic sequences. Steele discusses their possible word-like use and explicitly treats the proposed oil/I-PI-NA-MA substitution as speculative. [R5] Our boundary sensitivity restores U followed by OLE as an eligible comparison, but yields only one such object. It cannot choose between “offered substance,” “owned contents,” “material associated with a deity,” and “ritual prescription.” Nor does adjacent OLE prove that U means “offer” or that I means “oil.”

| Interpretation | Fits repeated order and variable strings? | Fits the observed object contexts? | Missing independent discriminator |
|---|---|---|---|
| Dedication of object | Yes, with variable/short forms | Compatible with sanctuary deposition | A known donor linked to a particular written group |
| Offering of contents | Yes | Compatible with cavities and SY Za 2 commodity signs | Transaction direction and the offerer's written identity |
| Invocation/prayer | Yes | Compatible across vessel and pin contexts | Independently identified divine addressee or request/action |
| Possession/affiliation | Yes | Not excluded by inscription placement or context | Owner/institution identified independently of the formula |

All eight selected candidate participant strings were searched across the full snapshot. JA-I-NWA-ZA, PA₃-NI-WI, TU-RU-SA, I-DA-A, O-SU-QA-RE, JA-DI-KI-TU, A-DI-KI-TE, and A-DI-KI-TE-TE each occur once as exact tokens. This supplies no separate administrative role anchor. It does not prove that differently spelled related forms or undiscovered occurrences do not exist.

## Outcome and next decision

The useful gains are a source-backed completeness control, a correction to apparent replication, and a reproducible separation of order from meaning. Eight validation checks passed; they establish data handling and expected witness retrieval, not decipherment.

Next, build a small source-edited comparison of **SY Za 2 / SY Za 4 / KO Za 1** with each sign's certainty, complete-versus-broken edges, inscription orientation and vessel description. Seek an independent link from one variable group to an owner, donor, workshop or institution. Do not increase confidence by applying proposed roles to the same slots whose repetition produced the proposal. The oil sign gives a content constraint worth pursuing; the complete short formula supplies the best falsification control.

Sources and retrieval limits: `SOURCES.md`. No action-and-participant sentence meets the project's acceptance gate.

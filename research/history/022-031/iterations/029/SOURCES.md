# Iteration 29 source ledger

Accessed 15 October 2026. Ancient sign transcriptions are conventional labels; no phonetic or semantic decipherment is assumed. Web refs are provided for the parent agent to reopen before citing in its own response.

| Key | Publication / authoritative record | Locator / access | Web reference |
|---|---|---|---|
| R1 | Jean-Pierre Olivier, “The development of Cypriot syllabaries, from Enkomi to Kafizin,” in P. M. Steele (ed.), *Syllabic Writing on Cyprus and its Context* (2013) | Publisher excerpt pp.8–9, figure 1.1; text read and figure visually inspected. Cites Muhly & Olivier 2008 pp.207–208. | turn23view1; screenshot turn40view1 |
| R2 | INSCRIBE / University of Bologna with Heraklion Museum, Stone vessel IO Za 2 | Record metadata read; 3D model not analyzed. Inventory L 3557; original-edition locator GORILA V pp.18–19. | turn8view2 |
| R3 | C. Knappett, M. Del Freo, J. Zurbach, “A Fragmentary Libation Table with Inscription in Linear A from Petsophas, Palaikastro (PK Za 27),” *SMEA NS* 3 (2017), 73–82 | Original paper text read through public scholarly mirror; pp.73–79 and n.22. Bibliography corroborated by CNR institutional record. Photographs not visually inspected; no independent re-reading of the artifact claimed. PDF host returned 502. | turn27view0; turn40view0; bibliographic turn16view1 |
| R4 | Artemis Karnava, “On Sacred Vocabulary and Religious Dedications: The Minoan ‘Libation Formula’,” *Aegaeum* 39 (2016), 345–355 | Author-uploaded full text, especially pp.347 and 354. | turn14view0; turn16view3 |
| R5 | Philippa M. Steele, *Exploring Writing Systems and Practices in the Bronze Age Aegean* (2024) | Author/project-hosted open-access book pp.62–63, figure 2.15 and n.95; text read, p.62 image inspected. | turn23view2; turn26view0; screenshot turn40view2 |
| D1 | mwenge/lineara.xyz, derived discovery snapshot inherited from iteration 21 | Local immutable input `data/discovery_snapshot.json`; SHA-256 recorded in JSON. Not an independent edition. | https://github.com/mwenge/lineara.xyz |

## URLs

- R1: https://assets.cambridge.org/97811070/26711/excerpt/9781107026711_excerpt.pdf
- R2: https://www.inscribercproject.com/Stone_vessel_IO_Za_2.php
- R3 primary-paper text mirror: https://www.scribd.com/document/456658793/A-Fragmentary-Libation-Table-with-Inscri-pdf
- R3 CNR bibliographic record: https://iris.cnr.it/handle/20.500.14243/375642
- R3 PDF host, unsuccessful direct open: https://davidtsiokos.com/wp-content/uploads/2023/05/A-Fragmentary-Libation-Table-in-Linear-A-rom-Petsophas.pdf
- R4: https://www.researchgate.net/publication/316285128_On_sacred_vocabulary_and_religious_dedications_the_Minoan_%27libation_formula%27
- R5: https://crewsproject.wordpress.com/wp-content/uploads/2023/10/steele-2023.pdf

## Important access distinction

Brent Davis's *Kadmos* 52 (2013), 35–52 article was located, but the publisher returned 405 and its author record offered full text only on request. Its VSO conclusion was not adopted or used as observed role evidence. The museum's separate catalogue page returned 502; INSCRIBE supplies the independently read artifact metadata instead.

## Specific source correction

PK Za 27: full `U-NA-KA-NA-SI` is not a fully preserved five-sign witness. Treat `Ụ-NA-KA-[` / possible `Ụ-NA-KA-ṆẠ[` and the debated `DE` branch separately; do not count reconstruction from the formula as a new independent complete formula. The prefix-pair evidence remains useful with its stated reading conditions.

## Reproduce

```sh
python code/ritual_alternative.py
```

The script writes only `results/ritual_alternative.json`. `iterations/029/run_summary.txt` captures the executed summary. Runtime dependency: Python standard library only.

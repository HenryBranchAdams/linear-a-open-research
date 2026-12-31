# KN Da–Dg · External reference labels

31 December 2026. The custodian made this separate reference set after
identifying the register families and consulting published interpretations.
The analyst did not receive the role assignments during development.
The twofold question is whether a rule identifies a place as distinct from
a person, and whether it separates a local individual from a second party.
It is **not** a test of who owns the animals. Scholars differ on the
institutional function of a Mycenaean 'collector'. Keep the whole object as
the sampling unit and report individual token labels within it. Collocated
roles on the same tablet are dependent.

[roles.py](roles.py) matches registry heading and word alone. It never uses
a position, amount, hand, divider or neighboring word to assign a role.
The ordering in its small source tables is conceptual, independent of
presentation order. The release record fixes the separate code and key.
The three possible roles are handler (the named local person, often called
the shepherd), place, and collector (a further named party). These compare
with a scholar's reading, not with direct observation of an office or act.
A publication may itself use position to reach an interpretation.

## Sources of direct labels

* **R**. [The pa-i-to project](https://www.paitoproject.it/en/class-d-2/),
  Sapienza and collaborating institutions. Use the record-specific text,
  translation and name comments. These are the accessible explanatory
  pages identified for pa-i-to in this registry selection. Some other
  records in the gallery have thumbnails only. The repeated general class
  descriptions do not give extra independent judgments.
  [Da 1156](https://www.paitoproject.it/en/da-1156-2/),
  [1163](https://www.paitoproject.it/en/da-1163-3/),
  [1164](https://www.paitoproject.it/en/da-1164-2/),
  [1170](https://www.paitoproject.it/en/da-1170-2/),
  [1172](https://www.paitoproject.it/en/da-1172-2/),
  [1173](https://www.paitoproject.it/en/da-1173-2/),
  [1352](https://www.paitoproject.it/en/da-1352-2/),
  [1378](https://www.paitoproject.it/en/da-1378-2/),
  [1495](https://www.paitoproject.it/en/da-1495-2/),
  [Db 1160](https://www.paitoproject.it/en/db-1160-3/),
  [1344](https://www.paitoproject.it/en/db-1344-3/),
  [Dd 1342](https://www.paitoproject.it/en/dd-1342-3/),
  [1429](https://www.paitoproject.it/en/dd-1429-3/),
  [De 1084](https://www.paitoproject.it/en/de-1084-2/) and
  [1085](https://www.paitoproject.it/en/de-1085-2/).
  For instance De 1084 names **ko-ti** at **pa-i-to** and associates
  **a-ka-i-jo** with this account. In Da 1172 the postposed
  **pe-ri-qo-te-jo** is an adjective. It is set aside even though a
  collector relation has been proposed. A location at a particular
  archaeological site is a separate issue.
* **B**. Lisa Bendall, [*Where was da-wo?* pp. 302–304 and Table 1a,
  p. 341](https://ora.ox.ac.uk/objects/uuid%3A620ea954-9260-4626-8c43-592f08e4a683/files/mc63fb45db5da68a4bdc4378e126da5ca#page=39).
  Use the 18 Da–Dg entries as classified in the table. Leave out the
  shepherd names at Da 1314 and 1315 because their rendered spellings
  disagree with the extract. Dv is outside selection, including two cases
  now indexed with another letter. No restored animal figures are imported.
  Names that include numerical sign labels use DĀMOS spelling. The article's
  fields and examples support role assignment even where the precise
  function of the second party is debated (p. 303 n. 9).
* **J**. Anna P. Judson, [*The Linear B Inscribed Stirrup Jars*, discussion
  of KN Da 1135](https://doi.org/10.1515/kadmos-2013-0005), [open
  text](https://fileserver-az.core.ac.uk/download/pdf/42337402.pdf#page=16).
  **ke-to**, **\*56-ko-we** and **u-ta-jo-jo** distinguish the local person,
  place and further party. No speculative cross-medium identification of
  people is required.
* **K**. J. T. Killen, [*The Wool Industry of Crete in the Late Bronze
  Age*, n. 51](https://doi.org/10.1017/S0068245400006031). The same
  written **wa-du-na-ro** appears with **ku-ta-to** on Dc 1118 and
  **tu-ri-so** on Db 1242. The author cautions against merging individuals.
  Retain those roles despite a change in the number on
  [Db 1242](https://liber.cnr.it/tablet/view/3081), now 80 + 20.
* **P**. T. G. Palaima, [*Harnessing Phusis*, p. 95](https://sites.utexas.edu/scripts/wp-content/uploads/sites/3428/2020/06/2014-TGP-HarnessingPhusis.pdf#page=3)
  identifies **wo-wo** as an individual in connection with **ku-ta-to**
  on Dc 5228 and Dk 1071. Compare Killen n. 53. This is authority for a
  local person, without assuming the duties of a shepherd.

## How to score

The 37 carriers in the reference list yield 71 unflagged direct labels
on 32 documents. Development has 18 handler, 24 place and 13 collector
tokens. Test has 7 handler, 7 place and 2 collector tokens on 7 objects.
Several are repetitions of familiar words. A score dominated by pa-i-to
and da-wo could be a memorization result. Check previously unseen tokens
and same-object role reversals, and distinguish failures from abstentions.
This small, place-biased primary sample cannot estimate general accuracy.

A separate **X** layer extends lexical types to the rest of the census.
It assumes the same type has the same role in this register. The additional
place list follows [Dd 1429](https://www.paitoproject.it/en/dd-1429-3/)
on u-ta-jo and [Da 1172](https://www.paitoproject.it/en/da-1172-2/)
on pe-ri-qo-te-jo, with tu-ri-so from K. Additional collector types come
from the R and B readings including the De 1084 comparison with
da-mi-ni-jo at Phaistos. X is a sensitivity test, without occurrence-level
confirmation. It adds 151 place and 38 collector tokens in development and
77 place and 14 collector tokens in test. Leave flagged material and the
adjectival group separate. A damaged fragment of a name has no restored
letters or identity in the primary score.

In the role file doc is the anonymized carrier, lineIndex and x are
zero-based line and token positions. code is the opaque word. role, source
and layer identify the comparison. See [PROTOCOL.md](PROTOCOL.md) for
the input, credit and CC BY-NC-SA 4.0 terms on derived data.

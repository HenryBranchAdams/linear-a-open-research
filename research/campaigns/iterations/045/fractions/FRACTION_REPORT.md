# Fraction constraints: a reproduced counterexample and a surviving alternative space

## Decision

GORILA I pp. 64–65 confirms that the edition presents **HT 34.3 as 2 H K**, in that order. If these are successive fractions of the same unit and the decreasing-order convention applies, **H > K**. Consequently, the particular pair **H = 1/16, K = 1/10** proposed tentatively in Corazza et al. (2021) cannot satisfy that observation under those assumptions.

This counterexample was already identified by Daniel Bourdeau in September 2026. C045 independently checks its primary-edition basis and then sharpens its scope. It is not a new decipherment or a newly discovered inscription.

The further claim that no H can work while the other proposed values are retained is too broad if “the system” means the expanded numerical domain printed in the 2021 paper. An exact-rational feasibility audit leaves **H = 1/7 and H = 1/9** as explicit countermodels. These are not proposed readings of H. They distinguish the selected ranked solutions from feasibility under the reconstructed printed constraints; no reproduction of the original solver's full search is claimed.

## The critical observation

The primary edition supplies a photograph, facsimile, and normalized transcription of HT 34. The facsimile and transcription agree on consecutive H and K after the integer 2 in line 3. GORILA V p. 72 was subsequently inspected for corrections: its HT 34 entries concern lines 1, 1–2, 4 and 5, with no correction to line 3 H–K. This does not claim that every later scholarly edition has been exhausted. The photographed tablet is low contrast. This investigation inspected the published image; it did not perform an autopsy or claim that the photograph independently resolves every stroke.

No arithmetic interpretation of the lower part of HT 34 is needed for this comparison. In particular, it does not assume that PA3 means delivered, KI-RO means a deficit, or PU F settles an earlier A amount. The line 6 erased-7/37 history remains a different issue.

The following remain explicit escape conditions: H or K could be misidentified; the two signs could have different numerical scopes; their order could be exceptional; or one of the numerical assignments could differ. The present evidence does not choose among those explanations. Under the edition and the conventional common-unit reading, the proposed pair fails.

## What the 2021 model actually says

The Version of Record was acquired from the University of Bologna's repository and inspected, including Tables 1 and 9 and pp. 3–8. The paper distinguishes hard constraints, a chosen candidate domain, and subsequent ranking. Its reported Simulation 2 has 3,794,740 feasible assignments before reduction by several goodness measures. The final discussion of H concerns 28 highly ranked solutions; it is not an enumeration of every feasible H in the original domain.

Its printed expanded domain explicitly includes 1/7 and 1/9. Those values are motivated by an earlier suggestion about D, but the text does not state a D-only restriction on their use. The original MiniZinc source has not been inspected. We therefore label the audit a reconstruction of the printed constraints, not a claim about the precise code run by the authors.

The article's p. 5 prose also contains an apparent ratio typo, visually confirmed during review: L3 = L2 × 1.5 conflicts with its immediately stated divisive series. The calculation follows constraint 6 and the published final assignments, for which L3 = L2 / 1.5. This typographic issue is not counted as a decipherment result.

The model's economic principle excludes a single sign equal to another single sign or an attested compound. It permits two compounds to have equal values. Conflating those rules would silently tighten the problem. Exclusions also matter: doubtful HHH on CHIC #068, anomalous LL2, and early YYY are not included in Simulation 2's numeral-phrase set. KH 86 follows the paper's AA rereading, rather than the older ABB sequence.

## Restricted calculation executed

The audit holds the paper's proposed J, E, F, B, D, K, L2, L3, L4, L6 and tentative A fixed. It varies only H over the 36 explicitly printed domain values. The 21 numeral-phrase combinations in Table 9 are checked for positivity, values below one, the stated ordering relations, distinct single-sign values, and single-sign/compound collisions. The divisive L-series relation is retained. H–K is then added both as an ordered pair and an additive compound.

| Audit branch | Result |
|---|---|
| Preferred H = 1/16, without adding HT 34 H–K | No violation in this restricted reconstruction |
| Same values with HT 34 H–K | Fails H > K, since 1/16 < 1/10 |
| Full 36-value H domain, other values fixed, including H–K | H = 1/7 and 1/9 survive |

Examples make the feasibility result directly checkable:

| H | J + H | H + K | Ordering relative to K and J |
|---|---|---|---|
| 1/7 | 9/14 | 17/70 | 1/10 < 1/7 < 1/2 |
| 1/9 | 11/18 | 19/90 | 1/10 < 1/9 < 1/2 |

The complete assignment, every compound value, and rejected candidates' exact reasons are retained in `fraction_constraint_results.json`. A separate investigator implemented an independent Boolean rational check and recovered the same two witnesses; see `FRACTION_INDEPENDENT_REVIEW.md` in the corpus track.

This is a feasibility result, not an optimality result. It does not reproduce the millions of original solutions, their ranking, or the authors' subsequent typological and paleographic preferences. It cannot tell us whether either witness is historically plausible. If the domain is restricted to typologically attested values alone, those two witnesses are removed—but that is a narrower domain than the paper actually printed.

With K fixed at 1/10, the order gives a conditional lower bound H > 1/10. Without fixing K, it supplies only the relation H > K. The existing J–H order supplies H < 1/2 if J = 1/2 and the same convention applies. Neither relation uniquely determines H.

## Further checks that were pursued

An exploratory scan of the frozen 1,721-record discovery index found 418 tokens containing a recognized fraction codepoint and recorded adjacent codepoint pairs. These are token-level navigation results, not an independently edited corpus or a count of complete numerical entries. The stored exploratory files deliberately retain codepoint compounds DD and JE as encoded. They must not be interpreted as 418 independent objects or used to infer strict inequalities between repetitions of the same sign.

Two apparent additional conflicts illustrate why a raw scan cannot decide the model:

- **KH 86:** the frozen index's ABB is explicitly reread AA by Corazza et al. A raw A > B test would be testing a rejected reading branch.
- **ZA 8 and HT 123:** possible E–J ordering is explicitly acknowledged and excluded as doubtful in the paper. Finding the same sequence in an index is not an unrecognized refutation.

The recent erasure preprint also derives H = s + 1/4 from one reading and column scope of HT 123a. The arithmetic implication is straightforward, but its evidential premises are not secured by the fact that the separate olive column balances. GORILA I p. 211 was inspected: it records palimpsest, additional erasures, alternative readings and broken continuation. We therefore do not use the proposed H ≥ 1/4 bound as an unconditional filter. Applying it conditionally would remove the two small-H feasibility witnesses and require another model or reading change; it would not by itself establish H = 1/3.

The KN Zg 58 six-fraction sequence was also checked against prior project work. C042 had already inspected the overview figures and found no readable detailed sequence. The overview is not counted again as new evidence, and a transcription is not invented from it.

## Consequence for further work

Retain the fractions as hypotheses with explicit source and model branches. Do not silently use tentative numerical glosses as ground truth for administrative semantics or statistical classifications. A future securely read H/F sequence would distinguish the two restricted witnesses under the same ordering assumptions: H = 1/7 lies above F = 1/8, whereas H = 1/9 lies below it. That is a conditional discriminator, not a prediction of an inscription we have not seen.

The useful advance is a sharply delimited incompatibility and reproducible countermodels. The value of H and the action-and-participant construction remain unresolved.

## Sources

1. L. Godart and J.-P. Olivier, *Recueil des inscriptions en linéaire A*, I (1976), printed pp. 64–65; HT 123a at p. 211. Access copy: https://lineara.xyz/papers/GORILA-Vol1.pdf. Full-source SHA-256: `89a38b7174893b47cf250d89f9b10bab556170d367653c44389dc6966c9b01e4`.
2. M. Corazza, S. Ferrara, B. Montecchi, F. Tamburini and M. Valério, “The mathematical values of fraction signs in the Linear A script: A computational, statistical and typological approach,” *Journal of Archaeological Science* 125 (2021), 105214. https://doi.org/10.1016/j.jas.2020.105214. University Version of Record: https://cris.unibo.it/retrieve/e1dcb336-9b0e-7715-e053-1705fe0a6cc9/Montecchi_JAS_125_2021.pdf. SHA-256: `b08c56357cda7fb1cf53b8bf6a97982b8f8fec9c6938032f00c345d8b1c83e39`.
3. M. Corazza, doctoral thesis (2023), chapter 4, https://amsdottorato.unibo.it/id/eprint/10975/1/Tesi.pdf. Dependent later account; SHA-256: `216e24ce75dff46742715ec4c291197908a07786529ad564894935765172623c`.
4. D. Bourdeau, “Linear A: how far the tablets can be read without knowing the language,” posted 24 September 2026, section 04. Explicitly labelled unchanged mirror: https://ciphers.jic.io/en/lineara.html. Prior source of the H–K counterexample; other semantic claims on that page are not adopted.
5. D. F. Gurdzhi, “Erasures, not errors,” draft v0.2, 11 June 2026, section 6; https://github.com/deemkeen/linear-a-arithmetic/blob/main/MANUSKRIPT_DRAFT_EN.md. Unreviewed proposal, not an independent critical edition.

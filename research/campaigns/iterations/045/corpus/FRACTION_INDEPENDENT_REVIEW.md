# Independent review of the C045 restricted fraction audit

Reviewer: corpus-relations track, 2026-11-11.

## Result

I independently reproduced the restricted feasibility result using exact rational arithmetic and a separate Boolean implementation: **H = 1/7 and H = 1/9 are the two surviving values** when the other eleven proposed values are held fixed, the printed 36-value expanded domain is used for H, the 21 Table 9 numeral-phrase combinations are retained, and HT34's H–K phrase and decreasing-order condition are added. The original script's violation routine and my direct checks agree.

The fixed preferred H = 1/16 fails H > K when K = 1/10. This is a conditional inconsistency between that assignment and the additional ordering assumption, not a proof that H = 1/16 is epigraphically impossible under every interpretation of the inscription.

## Source and implementation checks

- Inspected the GORILA I p.65 drawing and normalized transcription, which both show the line-3 sequence 2, the H-shaped fractional sign, then K. Nearby damage does not erase the displayed order. The low-contrast photograph is not an independent autopsy.
- Checked Corazza et al. (2021), pp.3–5, constraints 1–6, the full expanded domain on p.5, exclusions and Table 9. The script's domain has 36 distinct values, and its 21 combinations agree with Table 9.
- The paper permits two different compounds to have equal values. The script correctly does not impose compound–compound distinctness.
- The divisive L-series relations are correctly encoded with a hypothetical base 1/10 and L omitted as an independent sign. Thus K matching that base does not violate the distinct-sign condition. The p.5 prose contains an apparent reversed ratio for L3/L2, but constraint 6 and the published final values make the intended divisive series clear; the script follows that series.
- Including H–K as a new compound adds the relevant sign–compound collision check as well as the new order inequality. Omitting the collision check would be an incomplete extension; the script includes it.
- A = 1/24 is a tentative published choice that is held fixed for this restricted calculation. This does not establish its value.

## Interpretation limits to preserve

The paper's printed set explicitly includes 1/7 and 1/9. Their stated motivation concerns D, but the printed account introduces a common set of possible values for the non-L variables, rather than an explicit D-only restriction. The original MiniZinc source has not been examined, so the proper statement is feasibility within the **printed, reconstructed restricted model**, not reproduction of the original solver's complete feasible set.

The 28 ranked solutions are a selected optimal window, not an exhaustive list of all assignments permitted by the printed constraints. The two witnesses demonstrate that rejecting that window under H > K does not entail rejecting the full expanded domain. Neither witness is a decipherment or a superior ranked solution. The ordering rule has known possible exceptions, explicitly discussed by the original authors; a failure can identify a problem with an assignment, classification, ordering rule, or ancient notation without selecting which one.

## Reproduction used in review

A direct check enumerated the parent script's 36-value domain but independently rebuilt its eleven fixed fractions and the 22 compounds (the 21 published compounds plus H–K). For each candidate it tested: 12 distinct positive values below one; all compound sums below one; no compound sum equal to a single-sign value; J > E > F > K > L2 > L4; J > A; J > H > K; and E > B. It returned [1/7, 1/9], identical to the parent routine.

The executed review did not write to the parent's worktree or rerun the original optimization/ranking search.

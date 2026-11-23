# Linear A — Iteration 35 portable checkpoint

Start with `REPORT.md`. `START_HERE.md`, `NEXT.md` and `context/` give the cumulative state and concrete continuation gates. `registry/` retains all previous records and appends six claims, four experiments and the new source/access records.

## Reproduce the authored analysis

Python 3, standard library only, from the extracted checkpoint directory:

```bash
python code/production_order.py
python code/update_checkpoint.py
python code/validate.py
python agents/review/check_order_implementation.py --logical-only
```

The first program recomputes the conditional physical-order result. The second regenerates the cumulative registries from unchanged prior records and the new authored ledgers. The third checks input preservation, source references, conditional comparison and reproduction. The independent reviewer's logical mode verifies the implementation while explicitly skipping external-publication checks that require the original research inputs. It does not replace the saved with-source review.

These commands validate authored logic and preservation, not the truth of an archaeological observation or a decipherment. Paths to excluded raw publications in source ledgers document research provenance. Reinspect them through the listed legitimate public sources; do not infer that their absent bytes were tested offline.

## History and integrity

`history/Linear_A_Iteration_34.zip` is the exact previous archive and retains the earlier chain. `MANIFEST.json` records every other member's SHA-256 and size. The separate release-check JSON identifies the delivered zip and documents fresh extraction/reproduction. New third-party complete publications, images, catalogue payloads and full text extractions are excluded under `sources/PACKAGING_SCOPE.md`.

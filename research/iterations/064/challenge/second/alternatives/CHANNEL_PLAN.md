# Test a shared puncture with the opposing contours

1 January 2027 UTC. Extension of [puncture plan](PUNCTURE_PLAN.md).
The good upper run on 60 → 16 is exposed. Reuse the exact nominal
offsets and distances. Ask how a hypothetical straight upper puncture
would have to lie relative to both breaks. For the nominal cutoff use
the strips from y = 2.5 mm down through 2.5, 6.5, 10.5, 14.5, 20.5
and 30.5 mm. At each tested level require both projected breaks to lie
within the radius of the same center, with both edge and offset
allowances as before. Test radii from zero upward, keeping the error
visible. Compare allowing a free center versus the actual measured
offsets. A hole can be hidden inside the thickness, so the visible
contour need not preserve a through-going channel. This tests the
stronger projected split hypothesis only.

Use direct algebra for the lowest radius and verify transitions with
Z3. Include countermodels with two apertures. Test the submodel using
original sampled y and under shifting KH 16 ±1, ±2 mm, because its
upper corner is rounded. Applying the same assumption to the earlier
contradiction cases is a negative control. Do not infer any hole
diameter or function from the calculation.

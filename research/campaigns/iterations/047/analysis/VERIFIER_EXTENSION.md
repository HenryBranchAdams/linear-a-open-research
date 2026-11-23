# Verifier extension through Campaign 047

The extension is installed **only in the working canonical clone** at `omission_phase/work/Linear_A_Research_Current`. The recovered C046 checkpoint was read as the preservation source and was not edited. No current canonical controls, scientific registries or `verification_expectations.json` were changed by this task, apart from adding the requested preservation pin.

## New immutable pin

File: `registry/PRESERVATION_THROUGH_046.json`

SHA256: `c0034b2c98d048b3419a52615e52aeb085814d691115581b942c3acad8cc533d`

The pin was built from the frozen recovered checkpoint and contains:

- SHA256 of the exact UTF-8 bytes of each of **102 claim objects, 47 experiment objects and 168 source objects**, excluding only array separators and the enclosing registry envelope.
- Hashes of **all 213 files in `iterations/046/`**, with the same runtime-bytecode exclusion rule used by earlier preservation gates. The gate compares both content hashes and exact tree membership.
- Complete-file hashes for **all 13 raw registry files** copied byte for byte into `iterations/047/inherited_state/registry/`. These include original authority envelopes, status, queue, expectations and prior preservation pins, as well as the scientific registries.
- Prior recovered checkpoint ZIP SHA256: `c8be1735e92d7604d1075ac29810ebcb9efa93d8ab9d4d8eb1bca6f9a95f009e`.

The new `through046_preservation_check` hardcodes the pin path, pin SHA256 and historical counts. Mutable verification expectations cannot authorize rewriting the pin or inherited records. The current registry envelopes may be updated for C047, while the inherited record-object bytes must remain exact.

## Precisely changed verifier gates

1. The verifier's declared/configuration scope advances from 46 to **47**.
2. `NEW_ITERATIONS` now admits **43, 44, 45, 46 and 47**. The configured ID-pattern check remains mandatory; its diagnostic range now says C043–C047. New counts and actual regex patterns remain supplied by `verification_expectations.json`.
3. The new **through046 preservation gate** runs after the unchanged through045 gate and checks object-byte prefixes, raw registry captures, C046 file hashes and exact C046 tree membership.
4. The required authority append sequence is now exactly **C043, C044, C045, C046, C047**. The claim envelope must identify authority through047.
5. Evidence paths, experiment input IDs, claim dependencies and campaign/archive path checks extend their existing iteration ranges to include **47**. Existing checks for earlier campaigns remain active.

All earlier gate function names remain present. AST comparison confirms that ten applicable prior helper/gate bodies are unchanged, including the through044 and through045 preservation functions, analysis-artifact integrity, configured hashes, reproducible outputs, Markdown navigation and manifest coverage. The prior through042 package, frozen corpus, C041 archive and older hardcoded preservation anchors are unchanged.

## Executed validation

`verify.py` compiled successfully. The actual new nested preservation function was extracted from its AST and executed in isolation against the working root; it passed with **102/47/168 objects, 13 raw registry captures and 213 C046 files**.

Four negative tests were rejected:

- Changed whitespace inside an inherited claim object while leaving JSON values identical.
- Appended whitespace in the captured original status registry.
- Appended a newline to a temporary copy of a C046 Markdown evidence file.
- Appended whitespace to a temporary copy of the preservation pin.

All negative fixtures used temporary virtual file substitutions. No historical or frozen file was mutated. The preservation function passed again against real paths after these checks. Detailed receipt: `VERIFIER_EXTENSION_CHECK.json`.

Modified working `verify.py` SHA256:

`3fa242817299c097cb7ef698b966798638f8422ac8d2c2fb431b6ed7be61a527`

**The complete verifier has deliberately not been run before integration.** After updating C047 controls, configured patterns/counts/paths and the manifest, run from the canonical root:

```bash
python verify.py --root .
```

Any preflight using `--skip-manifest` remains a preflight; final release verification must include the manifest.

# Prefix key commitment

31 December 2026 UTC. No test photograph viewed at the time of key generation. [Selection and decision](COMPARISON_PLAN.md). 30 distinct tablets. The primary C062 comparison series are excluded in [sample.py](sample.py). A separate object check found no overlap with the C062 supplementary registers.

|File from sample.py|SHA-256|
|---|---|
|key.tsv|`db15ce1dcdd0d162cacef2fe01c49410fea2e0d1fc02a300be825eee0faa69ea`|
|masked.tsv|`6a442b1de99997a0b96c3f0fbb4fd12bfcda70c6b7f18710b2de4e9a0fd66436`|

Use `python3 -B sample.py /path/to/damos-corpus.json /existing/scratch/dir`. Both generated files go in private scratch space. The downloaded file is the [pyaegean v2](https://github.com/ryanpavlicek/pyaegean/releases/download/damos-corpus-v2/damos-corpus.json) distribution of [DĀMOS](https://damos.hf.uio.no/) by F. Aurora, University of Oslo, [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/). The script checks its SHA-256. Hand attribution and syllable extractions retain the same licence. The object crosswalk requires a unique Pylos number, matching tablet series and at least one shared inventory number with the public LiBER register. Ambiguities are grounds to abstain. The photos, prefixes and script labels are kept apart during inspection. Development tablet PY Aq 64 supplied technical metadata for locating the images.

"""AUDIT ARTIFACT: single-capture variant of the Fig-3 raw campaign file.
The ONLY transformation: every per-capture array keeps just the LAST
capture (pre-registered rule); n_repeats set accordingly. Nothing else.
"""
import numpy as np, sys
src, dst = sys.argv[1], sys.argv[2]
d = np.load(src, allow_pickle=False)
out = {}
for k in d.files:
    v = d[k]
    if v.ndim >= 2 and v.shape[0] == 2 and v.shape[1] == 3 and k.endswith("_reps"):
        v = v[:, -1:]                      # <-- the single line of data selection
    out[k] = v
out["n_repeats"] = np.array([1, 1])
np.savez(dst, **out)
print("wrote", dst)

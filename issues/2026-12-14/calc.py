# calc.py for ELIOS Guide 30 (2026-12-14)
import json
s = 70  # km, example meteor trail length
out = {"s": s}
for i, t in enumerate([1, 2, 4], 1):
    out[f"t_{i}"] = t
    out[f"v_{i}"] = round(s / t, 1)
print(json.dumps(out))

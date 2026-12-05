# calc.py for ELIOS Guide 16 (2026-12-05)
# Standard library only, no network, no files.
import json
import math

g = 9.8  # m/s^2
depths = [1.25, 2.0, 2.5]  # metres
out = {"g": g}
for i, d in enumerate(depths, 1):
    v = math.sqrt(g * d)
    out[f"depth_{i}"] = d
    out[f"speed_{i}"] = round(v, 2)

print(json.dumps(out))

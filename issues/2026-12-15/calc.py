# calc.py for ELIOS Guide 31 (2026-12-15)
import json
F = 300  # N, example upward push of wind on a roof sheet
out = {"F": F}
for i, d in enumerate([0.5, 1, 2], 1):
    out[f"d_{i}"] = d
    out[f"M_{i}"] = round(F * d)
print(json.dumps(out))

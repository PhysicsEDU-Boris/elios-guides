# calc.py for ELIOS Guide 19 (2026-12-13)
import json
m = 1500  # kg, example family car
out = {"m": m}
for i, v in enumerate([10, 20, 30], 1):
    out[f"v_{i}"] = v
    out[f"v_{i}_kmh"] = round(v * 3.6)
    out[f"p_{i}"] = m * v
print(json.dumps(out))

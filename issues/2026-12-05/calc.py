# calc.py for ELIOS Guide 25 (2026-12-05)
import json
q = 46.7  # MJ/kg, gasoline (Wikipedia, Gasoline)
out = {"q": q}
for i, m in enumerate([1, 5, 20], 1):
    out[f"m_{i}"] = m
    out[f"Q_{i}"] = round(m * q, 1)
print(json.dumps(out))

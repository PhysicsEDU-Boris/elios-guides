# calc.py for ELIOS Guide 20 (2026-12-16)
import json
V = 220  # V, Indonesian mains supply
out = {"V": V}
for i, I in enumerate([0.5, 2, 5], 1):
    out[f"I_{i}"] = I
    out[f"P_{i}"] = round(V * I)
print(json.dumps(out))

# calc.py for ELIOS Guide 18 (2026-12-09)
import json
dv = 20  # m/s, from standstill to cruising speed (example)
out = {"dv": dv, "dv_kmh": round(dv * 3.6)}
for i, t in enumerate([20, 25, 40], 1):
    out[f"t_{i}"] = t
    out[f"a_{i}"] = round(dv / t, 2)
print(json.dumps(out))

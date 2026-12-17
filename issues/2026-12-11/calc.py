# calc.py for ELIOS Guide 28 (2026-12-11)
import json
rho = 1025  # kg/m³, seawater
g = 9.8     # m/s²
out = {"rho": rho, "g": g}
for i, V in enumerate([0.01, 0.02, 0.03], 1):
    out[f"V_{i}"] = V
    out[f"V_{i}_litres"] = round(V * 1000)
    out[f"Fb_{i}"] = round(rho * g * V, 1)
print(json.dumps(out))

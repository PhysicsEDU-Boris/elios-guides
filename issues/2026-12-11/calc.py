# calc.py for ELIOS Guide 28 (2026-12-11)
# Carnot efficiency eta = 1 - Tc / Th, temperatures in kelvin. Standard library only.
import json

Tc = 30 + 273  # cold side: air at 30 C
out = {"Tc_C": 30, "Tc": Tc, "Th_C_example": 250, "add_K": 273}
for i, Th in enumerate([423, 523, 623], 1):
    out[f"Th_{i}"] = Th
    out[f"ratio_{i}"] = round(Tc / Th, 4)
    out[f"eta_{i}"] = round(1 - Tc / Th, 4)
    out[f"eta_pct_{i}"] = round(100 * (1 - Tc / Th), 1)
out["example_Th"] = 250 + 273
out["example_eta"] = round(1 - Tc / 523, 4)
out["example_pct"] = round(100 * (1 - Tc / 523), 1)
out["Th_rise_K"] = 623 - 423
print(json.dumps(out))

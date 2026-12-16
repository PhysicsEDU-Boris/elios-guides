# calc.py for ELIOS Guide 27 (2026-12-10)
# Power in the wind P = 1/2 * rho * A * v^3. Standard library only.
import json

rho = 1.225  # kg/m^3, dry air at sea level
A = 1        # m^2
out = {"rho": rho, "A": A, "half": 0.5}
for i, v in enumerate([10, 20, 40], 1):
    out[f"v_{i}"] = v
    out[f"v_{i}_cubed"] = v ** 3
    out[f"P_{i}"] = round(0.5 * rho * A * v ** 3, 1)
out["P_1_rounded"] = round(0.5 * rho * A * 10 ** 3)
out["example_v"] = 20
out["example_P"] = round(0.5 * rho * A * 20 ** 3)
out["power_ratio_double_speed"] = 8
out["knot_m_s"] = 0.514
out["trigger_knots"] = 100
out["trigger_m_s"] = round(100 * 0.514)
print(json.dumps(out))

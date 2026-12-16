# calc.py for ELIOS Guide 26 (2026-12-08)
# Darcy's law Q = K * A * dh / L for groundwater between a river and a well.
import json

K = 0.0001   # m/s, example value for sandy ground
A = 1        # m^2
dh = 2       # m
seconds_per_day = 86400
out = {"K": K, "A": A, "dh": dh}
for i, L in enumerate([10, 20, 40], 1):
    q = K * A * dh / L
    out[f"L_{i}"] = L
    out[f"Q_{i}_m3_s"] = q
    out[f"Q_{i}_L_day"] = round(q * 1000 * seconds_per_day)
out["example_L"] = 20
out["example_Q_m3_s"] = K * A * dh / 20
out["example_Q_L_day"] = round(K * A * dh / 20 * 1000 * seconds_per_day)
out["flow_ratio_double_distance"] = 0.5
out["K_A_dh"] = K * A * dh
print(json.dumps(out))

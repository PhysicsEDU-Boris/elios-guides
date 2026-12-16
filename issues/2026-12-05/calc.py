# calc.py for ELIOS Guide 25 (2026-12-05)
# Shallow-water wave speed v = sqrt(g * d). Standard library only.
import json
import math

g = 9.8  # m/s^2
depths = [2, 5, 10]  # metres
out = {"g": g}
for i, d in enumerate(depths, 1):
    out[f"depth_{i}"] = d
    out[f"speed_{i}"] = round(math.sqrt(g * d), 2)
out["example_depth"] = 5
out["example_g_times_d"] = round(g * 5, 2)
out["example_speed"] = round(math.sqrt(g * 5), 2)
out["speed_3_rounded"] = round(math.sqrt(g * 10), 1)
out["fun_fact_kmh"] = round(math.sqrt(g * 10) * 3.6)
out["warned_height_low_m"] = 1.25
out["warned_height_high_m"] = 2.5
print(json.dumps(out))

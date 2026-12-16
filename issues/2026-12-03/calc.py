# calc.py for ELIOS Guide 23 (2026-12-03)
# Torricelli's law v = sqrt(2 g h). Standard library only.
import json, math

g = 9.8  # m/s^2
out = {"g": g}
for i, h in enumerate([0.5, 1, 2], 1):
    out[f"h_{i}"] = h
    out[f"two_g_h_{i}"] = round(2 * g * h, 2)
    out[f"v_{i}"] = round(math.sqrt(2 * g * h), 2)
out["example_h"] = 1
out["example_v"] = round(math.sqrt(2 * g * 1), 2)
out["example_kmh"] = round(math.sqrt(2 * g * 1) * 3.6, 1)
out["height_ratio"] = 4
out["speed_ratio"] = round(math.sqrt(2 * g * 2) / math.sqrt(2 * g * 0.5), 2)
out["holes"] = 3
print(json.dumps(out))

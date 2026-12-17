# calc.py for ELIOS Guide 29 (2026-12-12)
# Inverse-square law I = P / (4 pi r^2). Standard library only.
import json, math

P = 1_000_000  # watts of sound, example blast
out = {"P": P}
for i, r in enumerate([1000, 2000, 4000], 1):
    area = 4 * math.pi * r ** 2
    out[f"r_{i}"] = r
    out[f"r_km_{i}"] = r // 1000
    out[f"area_{i}"] = round(area)
    out[f"I_{i}"] = round(P / area, 5)
out["example_r"] = 1000
out["example_I"] = round(P / (4 * math.pi * 1000 ** 2), 5)
out["ratio_2x"] = round(out["I_1"] / out["I_2"])
out["ratio_4x"] = round(out["I_1"] / out["I_3"])
out["torch_cm_1"] = 50
out["torch_cm_2"] = 100
print(json.dumps(out))

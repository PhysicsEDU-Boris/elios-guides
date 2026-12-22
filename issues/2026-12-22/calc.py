# calc.py for ELIOS Guide 32 (2026-12-22)
import json
t = 600  # s, each example pump runs for 10 minutes
out = {"t": t, "t_min": t // 60}
for i, V in enumerate([6, 18, 36], 1):
    out[f"V_{i}"] = V
    out[f"Q_{i}"] = round(V / t, 3)
out["Q_Ls_3"] = round(out["Q_3"] * 1000)
print(json.dumps(out))

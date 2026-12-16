# calc.py for ELIOS Guide 30 (2026-12-14)
# Work W = F * s for pushing a packaging cart. Standard library only.
import json

F = 50  # N
out = {"F": F}
for i, s in enumerate([10, 20, 40], 1):
    out[f"s_{i}"] = s
    out[f"W_{i}"] = F * s
out["example_s"] = 20
out["example_W"] = F * 20
out["joule_force_N"] = 1
out["joule_distance_m"] = 1
print(json.dumps(out))

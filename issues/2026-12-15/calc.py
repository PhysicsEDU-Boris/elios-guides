# calc.py for ELIOS Guide 31 (2026-12-15)
# Electric power P = V * I. Standard library only.
import json

V = 220  # volts, example home supply
out = {"V": V}
for i, I in enumerate([1, 5, 10], 1):
    out[f"I_{i}"] = I
    out[f"P_{i}"] = V * I
out["example_I"] = 5
out["example_P"] = V * 5
out["plant_W"] = 1_000_000
out["households"] = 200
out["W_per_household"] = 1_000_000 // 200
out["battery_V"] = 1.5
out["batteries"] = 2
print(json.dumps(out))

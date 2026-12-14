# calc.py for ELIOS Guide 20: Corporate waste reduction and work
import json

F_N = 500
s_m = 40
W_J = F_N * s_m

scenarios = [
    {"name": "Small cart", "F": 200, "s": 50},
    {"name": "Medium bin", "F": 500, "s": 40},
    {"name": "Heavy pallet", "F": 800, "s": 30},
]

out = {
    "F_N": F_N,
    "s_m": s_m,
    "W_J": W_J,
}

for i, sc in enumerate(scenarios, 1):
    w = sc["F"] * sc["s"]
    out[f"table_r{i}_F"] = sc["F"]
    out[f"table_r{i}_s"] = sc["s"]
    out[f"table_r{i}_W"] = w
    out[f"graph_{i}_raw"] = w

print(json.dumps(out))

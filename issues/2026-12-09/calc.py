# calc.py for issue 18: Rooftop Solar Efficiency
import json

capacity_mw = 3.77
generation_mln = 5.31
emissions_t = 4410

systems = {
    "solar": {"e_out": 19.12, "e_in": 95.58},
    "standard": {"e_out": 19.12, "e_in": 106.20},
    "high_end": {"e_out": 19.12, "e_in": 79.65}
}

out = {
    "capacity_mw": capacity_mw,
    "generation_mln": generation_mln,
    "emissions_t": emissions_t
}

for name, data in systems.items():
    eta = round((data["e_out"] / data["e_in"]) * 100, 1)
    out[f"e_in_{name}"] = data["e_in"]
    out[f"e_out_{name}"] = data["e_out"]
    out[f"eta_{name}"] = eta

print(json.dumps(out))

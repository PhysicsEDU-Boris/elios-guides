import json

rho_water = 1000
g = 9.8
h_example = 1.35
p_Pa = rho_water * g * h_example

h_subsidence = 0.33
p_subsidence = rho_water * g * 0.33

h_slr = 0.8
p_slr = rho_water * g * 0.8

out = {
    "rho_water": rho_water,
    "g": g,
    "h_example": h_example,
    "p_Pa": p_Pa,
    "h_subsidence": h_subsidence,
    "p_subsidence": p_subsidence,
    "h_slr": h_slr,
    "p_slr": p_slr,
    "subsidence_cm": 33,
    "budget_billion_idr": 12.7
}
print(json.dumps(out))

# calc.py for ELIOS Guide 16: Buoyancy and Drought in Papua New Guinea
import json

rho = 1000  # kg/m^3
g = 9.8     # m/s^2
V_normal = 0.5  # m^3
V_partial = 0.3 # m^3
V_severe = 0.1  # m^3

Fb_normal = rho * g * V_normal
Fb_partial = rho * g * V_partial
Fb_severe = rho * g * V_severe

out = {
    "rho": rho,
    "g": g,
    "V_normal": V_normal,
    "V_partial": V_partial,
    "V_severe": V_severe,
    "Fb_normal": round(Fb_normal, 1),
    "Fb_partial": round(Fb_partial, 1),
    "Fb_severe": round(Fb_severe, 1),
    "cost_multiplier": 5,
    "water_density_kn": round(rho * g / 1000, 2)
}
print(json.dumps(out))

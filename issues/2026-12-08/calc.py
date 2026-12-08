# calc.py for issue 18: Buoyant force in mineral-rich water
import json

rho_clean = 1000  # kg/m³
rho_polluted = 1025  # kg/m³
rho_sludge = 1150  # kg/m³
g = 9.8  # m/s²
V = 0.2  # m³

Fb_clean = round(rho_clean * g * V, 1)
Fb_polluted = round(rho_polluted * g * V, 1)
Fb_sludge = round(rho_sludge * g * V, 1)

out = {
    "rho_clean": rho_clean,
    "rho_polluted": rho_polluted,
    "rho_sludge": rho_sludge,
    "g": g,
    "V": V,
    "Fb_clean": Fb_clean,
    "Fb_polluted": Fb_polluted,
    "Fb_sludge": Fb_sludge
}
print(json.dumps(out))

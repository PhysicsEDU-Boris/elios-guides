# calc.py for issue 20: Buoyant force in smart wetlands
import json

rho = 1000  # kg/m^3
g = 9.8     # m/s^2

volumes = [1000, 2000, 3000]
out = {
    "rho": rho,
    "g": g
}

for i, V in enumerate(volumes, 1):
    Fb = rho * g * V
    out[f"V_{i}"] = V
    out[f"Fb_{i}_N"] = Fb
    out[f"Fb_{i}_MN"] = round(Fb / 1000000, 1)

print(json.dumps(out))

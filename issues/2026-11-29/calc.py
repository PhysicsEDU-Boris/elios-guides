import json

rho = 1025
g = 9.8
h_current = 0.33
h_projected = 1.35
h_surface = 0

p_current = rho * g * h_current
p_projected = rho * g * h_projected
p_surface = 0

out = {
    "rho": rho,
    "g": g,
    "h_current": h_current,
    "h_projected": h_projected,
    "h_surface": h_surface,
    "p_current": round(p_current, 1),
    "p_projected": round(p_projected, 1),
    "p_surface": p_surface,
    "year": 2050,
    "zero": 0
}
print(json.dumps(out))

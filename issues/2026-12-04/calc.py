import json

# Example inputs (not field measurements): 1,000 kg of soil at three heights on a slope.
M = 1000      # kg
G = 9.8       # m/s²
HEIGHTS = [10, 20, 30]  # m


def ep(m, g, h):
    return m * g * h


energies = [round(ep(M, G, h)) for h in HEIGHTS]
print(json.dumps({
    "stat_1": 322, "stat_2": 224, "stat_3": 61,  # from source 1
    "example": {"m": M, "g": G, "h": 20, "Ep": round(ep(M, G, 20))},
    "table": [{"h": h, "m": M, "Ep": e} for h, e in zip(HEIGHTS, energies)],
    "graph": [{"label": f"{h} m", "raw": e} for h, e in zip(HEIGHTS, energies)],
}))

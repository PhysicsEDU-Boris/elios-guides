import json

# Example inputs (not lab measurements): heat flowing through a glass wall.
K = 1.0               # W/m·K, ordinary glass
A = 0.01              # m²
DT = 10               # °C, temperature difference
D_MM = [1, 2, 4]      # wall thickness in mm


def heat_flow(k, a, dt, d):
    return k * a * dt / d


flows = [round(heat_flow(K, A, DT, d / 1000)) for d in D_MM]
print(json.dumps({
    "example": {"k": K, "A": A, "dT": DT, "d": 0.002, "P": round(heat_flow(K, A, DT, 0.002))},
    "table": [{"d_mm": d, "dT": DT, "P": p} for d, p in zip(D_MM, flows)],
    "graph": [{"label": f"{d} mm", "raw": p} for d, p in zip(D_MM, flows)],
    "stat_F": 158, "stat_C": round((158 - 32) * 5 / 9), "stat_hours": 3,  # 158°F and 3 h from source 1
    "lab_minutes": 10,
}))

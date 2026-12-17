import json

# Example inputs (not field measurements): masses of lake water that evaporate.
L = 2_260_000          # J/kg, latent heat of evaporation of water (value at 100 °C)
MASSES = [1, 5, 10]    # kg
LAMP_W = 100           # W, for the fun fact


def heat(m, l):
    return m * l


q = [heat(m, L) for m in MASSES]
print(json.dumps({
    "L": L,
    "example": {"m": 10, "Q_J": heat(10, L), "Q_MJ": heat(10, L) / 1e6},
    "table": [{"m": m, "L": L, "Q_J": x, "Q_MJ": round(x / 1e6, 2)} for m, x in zip(MASSES, q)],
    "graph": [{"label": f"{m} kg", "raw": x} for m, x in zip(MASSES, q)],
    "stat_energy_MJ": round(L / 1e6, 2),
    "fun_fact_lamp_hours": round(L / LAMP_W / 3600, 1), "fun_fact_lamp_hours_whole": int(L / LAMP_W / 3600),
    "stat_trip_factor": 5, "stat_year": 2022,  # from source 1
}))

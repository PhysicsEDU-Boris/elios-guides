# calc.py for ELIOS Guide 23 (2026-12-03)
import json
Ein = 1000  # MJ of heat put in (example)
out = {"Ein": Ein}
for i, eout in enumerate([250, 350, 420], 1):
    out[f"Eout_{i}"] = eout
    out[f"eta_{i}"] = round(eout / Ein * 100, 1)
# a 500 MW plant at 35% needs this much heat from the reactor
out["plant_MW_e"] = 500
out["eta_nuclear"] = 35
out["heat_MW"] = round(500 / 0.35)
out["lost_MW"] = round(500 / 0.35) - 500
print(json.dumps(out))

# calc.py for ELIOS Guide 27 (2026-12-10)
import json
g = 9.8  # m/s², pull of gravity near Earth
out = {"g": g}
for i, m in enumerate([8000, 16000, 24000], 1):
    out[f"m_{i}"] = m
    out[f"W_{i}_N"] = round(m * g)
    out[f"W_{i}_kN"] = round(m * g / 1000, 1)
print(json.dumps(out))

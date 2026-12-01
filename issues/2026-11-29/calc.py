import json

s_total = 33  # cm sunk, March 2020 to October 2026 (Mongabay Indonesia, 28 Nov 2026)
t_total = 6.6  # years
v = s_total / t_total
t10 = 10
t5 = 5
t1 = 1

out = {
    "s_total": s_total,
    "t_total": t_total,
    "v": round(v, 1),
    "t1": t1,
    "s1": round(v * t1, 1),
    "t5": t5,
    "s5": round(v * t5, 1),
    "t10": t10,
    "s10": round(v * t10, 1),
}
print(json.dumps(out))

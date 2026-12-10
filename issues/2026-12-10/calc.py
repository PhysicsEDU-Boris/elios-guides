# calc.py for issue 19: Hawaiian coral reef storm insurance & Newton's second law (F = m * a)
import json

m_values = [500, 1000, 2000]  # kg of moving storm water
a_ms2 = 4  # m/s2 acceleration
out = {}
for m in m_values:
    F = m * a_ms2
    out[f"m_{m}"] = m
    out[f"a"] = a_ms2
    out[f"F_{m}"] = F

# Example step values
m_ex = 500
a_ex = 4
out["example_m"] = m_ex
out["example_a"] = a_ex
out["example_F"] = m_ex * a_ex

print(json.dumps(out))

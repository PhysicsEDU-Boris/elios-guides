import json

m = 1000  # kg
a_examples = [1.0, 2.0, 3.0]  # m/s² acceleration
f_examples = [m * a for a in a_examples]

out = {
    "mass": m,
    "a_example": a_examples[0],
    "f_example": f_examples[0],
}
for i, a in enumerate(a_examples, 1):
    out[f"a_r{i}"] = a
    out[f"f_r{i}"] = round(m * a, 1)

print(json.dumps(out))

import json

def run():
    a = 9.8
    mass_vals = [500, 1000, 1500]
    forces = [m * a for m in mass_vals]
    
    res = {
        "stat_1": "322",
        "stat_2": "224",
        "stat_3": "61",
        "example_f": forces[1], # for m = 1000 kg -> 9800 N
        "table": [
            {"m": m, "a": a, "F": f} for m, f in zip(mass_vals, forces)
        ],
        "graph": [
            {"label": "500 kg", "raw": forces[0]},
            {"label": "1,000 kg", "raw": forces[1]},
            {"label": "1,500 kg", "raw": forces[2]}
        ]
    }
    print(json.dumps(res, indent=2))

if __name__ == "__main__":
    run()

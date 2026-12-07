#!/usr/bin/env python3
# calc.py for ELIOS Guide 17: Renewable energy and energy-used
import json

def main():
    time_s = 3600     # 1 hour = 3600 seconds
    
    p1 = 100000
    e1_j = p1 * time_s
    e1_gj = round(e1_j / 1_000_000_000, 2)

    p2 = 500000
    e2_j = p2 * time_s
    e2_gj = round(e2_j / 1_000_000_000, 2)

    p3 = 2000000
    e3_j = p3 * time_s
    e3_gj = round(e3_j / 1_000_000_000, 2)

    result = {
        "power_w": p2,
        "time_s": time_s,
        "energy_j": e2_j,
        "energy_gj": e2_gj,
        "power_1": p1,
        "energy_gj_1": e1_gj,
        "power_3": p3,
        "energy_gj_3": e3_gj
    }
    print(json.dumps(result))

if __name__ == "__main__":
    main()

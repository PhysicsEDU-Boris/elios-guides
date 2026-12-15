import json

V_solar = 400
I_solar = 2500
P_solar = V_solar * I_solar

V_home = 230
I_home = 21.74
P_home = 5000

V_cpo = 400
I_cpo = 375
P_cpo = V_cpo * I_cpo

out = {
    "V_solar": V_solar,
    "I_solar": I_solar,
    "P_solar": P_solar,
    "V_home": V_home,
    "I_home": I_home,
    "P_home": P_home,
    "V_cpo": V_cpo,
    "I_cpo": I_cpo,
    "P_cpo": P_cpo
}
print(json.dumps(out))

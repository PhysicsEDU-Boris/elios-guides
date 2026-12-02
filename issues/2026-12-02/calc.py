import json

Ein = 100  # energy in (units)
Eout = 85  # energy out (useful energy)
eta = (Eout / Ein) * 100
eta_trad = 40.0
eta_melt = 20.0

out = {
    "Ein": Ein,
    "Eout": Eout,
    "efficiency": round(eta, 1),
    "eta_trad": eta_trad,
    "eta_melt": eta_melt
}
print(json.dumps(out))

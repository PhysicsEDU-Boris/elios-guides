import json

m_kg = 1000
c_sea = 3990
dT_surf = 3.7
dT_sub = 8.0
dT_past = 2.6

Q_surf = m_kg * c_sea * dT_surf
Q_sub = m_kg * c_sea * dT_sub
Q_past = m_kg * c_sea * dT_past

out = {
    "m_kg": m_kg,
    "c_sea": c_sea,
    "dT_surf": dT_surf,
    "dT_sub": dT_sub,
    "dT_past": dT_past,
    "Q_surf": Q_surf,
    "Q_sub": Q_sub,
    "Q_past": Q_past,
    "Q_surf_MJ": round(Q_surf / 1000000, 2),
    "Q_sub_MJ": round(Q_sub / 1000000, 2),
    "Q_past_MJ": round(Q_past / 1000000, 2),
}
print(json.dumps(out))

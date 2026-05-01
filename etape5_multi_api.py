import requests
import pandas as pd

PAYS = ["ESP", "FRA", "DEU", "POL", "SWE"]

def get_coordonnees(code):
    url = f"https://restcountries.com/v3.1/alpha/{code}"
    r = requests.get(url, timeout=5)
    r.raise_for_status()
    data = r.json()[0]
    return {
        "pays": data["translations"]["fra"]["common"],
        "capitale": data["capital"][0],
        "lat": data["capitalInfo"]["latlng"][0],
        "lon": data["capitalInfo"]["latlng"][1],
    }

def get_temperature(lat, lon):
    url = "https://api.open-meteo.com/v1/forecast"
    params = {"latitude": lat, "longitude": lon, "current_weather": True}
    r = requests.get(url, params=params, timeout=5)
    r.raise_for_status()
    return r.json()["current_weather"]["temperature"]

resultats = []
for code in PAYS:
    info = get_coordonnees(code)
    info["temperature_C"] = get_temperature(info["lat"], info["lon"])
    resultats.append(info)
    print(f"  {info['capitale']:<12} OK")

df = pd.DataFrame(resultats)[["pays", "capitale", "temperature_C"]]
df = df.sort_values("temperature_C", ascending=False).reset_index(drop=True)

print(f"\n{'Pays':<12} {'Capitale':<12} {'Temperature (C)':>16}")
print("-" * 42)
for _, row in df.iterrows():
    print(f"{row['pays']:<12} {row['capitale']:<12} {row['temperature_C']:>16.1f}")

import requests
import pandas as pd

url = "https://api.open-meteo.com/v1/forecast"
params = {
    "latitude": 48.85,
    "longitude": 2.35,
    "hourly": "temperature_2m,windspeed_10m",
    "forecast_days": 3
}

response = requests.get(url, params=params)
data = response.json()

df = pd.DataFrame({
    "time": data["hourly"]["time"],
    "temperature": data["hourly"]["temperature_2m"],
    "vent_kmh": data["hourly"]["windspeed_10m"]
})

df["time"] = pd.to_datetime(df["time"])
df["date"] = df["time"].dt.date
df["heure"] = df["time"].dt.hour

df_jour = df[df["heure"].between(8, 20)]

resume = (
    df_jour.groupby("date")["temperature"]
    .mean()
    .round(1)
    .reset_index()
    .rename(columns={"temperature": "temp_moyenne_C"})
)

resume.to_csv("previsions_paris.csv", index=False)

print(f"{'Date':<14} {'Temp. moyenne (C)':>18}")
print("-" * 33)
for _, row in resume.iterrows():
    print(f"{str(row['date']):<14} {row['temp_moyenne_C']:>18.1f}")

print(f"\nFichier exporte : previsions_paris.csv ({len(df)} lignes brutes)")

import requests

url = "https://api.open-meteo.com/v1/forecast"
params = {
    "latitude": 48.85,
    "longitude": 2.35,
    "current_weather": True
}

response = requests.get(url, params=params)
data = response.json()

meteo = data["current_weather"]
print(f"Paris — Température : {meteo['temperature']}°C | Code météo : {meteo['weathercode']}")

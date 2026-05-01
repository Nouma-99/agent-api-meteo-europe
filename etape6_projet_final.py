import requests
import pandas as pd
import plotly.graph_objects as go
from plotly.subplots import make_subplots
from datetime import datetime

PAYS = ["ESP", "FRA", "DEU", "POL", "SWE", "ITA", "NLD", "PRT", "GRC", "AUT"]

def get_infos_pays(code):
    r = requests.get(f"https://restcountries.com/v3.1/alpha/{code}", timeout=5)
    r.raise_for_status()
    d = r.json()[0]
    return {
        "pays": d["translations"]["fra"]["common"],
        "capitale": d["capital"][0],
        "lat": d["capitalInfo"]["latlng"][0],
        "lon": d["capitalInfo"]["latlng"][1],
    }

def get_meteo(lat, lon):
    r = requests.get("https://api.open-meteo.com/v1/forecast", params={
        "latitude": lat, "longitude": lon,
        "current_weather": True,
        "hourly": "temperature_2m",
        "forecast_days": 7
    }, timeout=5)
    r.raise_for_status()
    return r.json()

print("Collecte des données...")
donnees = []
for code in PAYS:
    infos = get_infos_pays(code)
    meteo = get_meteo(infos["lat"], infos["lon"])
    cw = meteo["current_weather"]
    times = pd.to_datetime(meteo["hourly"]["time"])
    temps = meteo["hourly"]["temperature_2m"]
    df_h = pd.DataFrame({"time": times, "temp": temps})
    df_jour = df_h[df_h["time"].dt.hour.between(8, 20)]
    donnees.append({
        "pays": infos["pays"],
        "capitale": infos["capitale"],
        "temp_actuelle": cw["temperature"],
        "temp_min": round(df_jour["temp"].min(), 1),
        "temp_max": round(df_jour["temp"].max(), 1),
        "temp_moy": round(df_jour["temp"].mean(), 1),
        "times": df_h["time"].tolist(),
        "temps": df_h["temp"].tolist(),
    })
    print(f"  {infos['capitale']:<14} OK")

df = pd.DataFrame(donnees).sort_values("temp_actuelle", ascending=False).reset_index(drop=True)
df.index += 1

# --- Graphique Plotly ---
fig = make_subplots(
    rows=2, cols=1,
    row_heights=[0.45, 0.55],
    subplot_titles=("Température actuelle par capitale (°C)", "Prévisions sur 7 jours (8h–20h)"),
    vertical_spacing=0.12
)

COULEURS = [
    "#58a6ff","#3fb950","#f78166","#d2a134","#a371f7",
    "#79c0ff","#56d364","#ffa657","#ff7b72","#bc8cff"
]

# Barres température actuelle
fig.add_trace(go.Bar(
    x=df["capitale"], y=df["temp_actuelle"],
    marker_color=COULEURS[:len(df)],
    text=df["temp_actuelle"].apply(lambda t: f"{t}°C"),
    textposition="outside",
    showlegend=False,
), row=1, col=1)

# Courbes prévisions
for i, row in df.iterrows():
    fig.add_trace(go.Scatter(
        x=row["times"], y=row["temps"],
        mode="lines", name=row["capitale"],
        line=dict(color=COULEURS[(i-1) % len(COULEURS)], width=1.5),
        opacity=0.85,
    ), row=2, col=1)

fig.update_layout(
    height=820,
    paper_bgcolor="#0d1117",
    plot_bgcolor="#161b22",
    font=dict(color="#c9d1d9", family="Segoe UI, system-ui, sans-serif"),
    legend=dict(bgcolor="#161b22", bordercolor="#30363d", borderwidth=1,
                font=dict(size=11), orientation="h", y=-0.18),
    margin=dict(t=60, b=20, l=50, r=30),
)
fig.update_xaxes(gridcolor="#21262d", linecolor="#30363d")
fig.update_yaxes(gridcolor="#21262d", linecolor="#30363d")
for ann in fig.layout.annotations:
    ann.font.color = "#8b949e"
    ann.font.size = 13

plotly_html = fig.to_html(full_html=False, include_plotlyjs="cdn", config={"responsive": True})

# --- Tableau HTML ---
lignes = ""
for i, row in df.iterrows():
    couleur = COULEURS[(i-1) % len(COULEURS)]
    lignes += f"""
    <tr>
      <td><span class="dot" style="background:{couleur}"></span>{row['pays']}</td>
      <td>{row['capitale']}</td>
      <td class="num bold">{row['temp_actuelle']}°C</td>
      <td class="num">{row['temp_min']}°C</td>
      <td class="num">{row['temp_max']}°C</td>
      <td class="num">{row['temp_moy']}°C</td>
    </tr>"""

date_gen = datetime.now().strftime("%d/%m/%Y %H:%M")

html = f"""<!DOCTYPE html>
<html lang="fr">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>Météo Europe – Rapport</title>
  <style>
    *, *::before, *::after {{ box-sizing: border-box; margin: 0; padding: 0; }}
    body {{ font-family: 'Segoe UI', system-ui, sans-serif; background: #0d1117; color: #c9d1d9; padding: 2rem; }}
    .header {{ max-width: 1100px; margin: 0 auto 2rem; }}
    .badge {{ display: inline-block; background: #21262d; border: 1px solid #30363d;
              border-radius: 2rem; padding: .25rem .9rem; font-size: .72rem;
              color: #58a6ff; letter-spacing: .08em; text-transform: uppercase; margin-bottom: 1rem; }}
    h1 {{ font-size: 1.8rem; font-weight: 700; color: #f0f6fc; margin-bottom: .4rem; }}
    .meta {{ font-size: .8rem; color: #484f58; }}
    .meta span {{ color: #8b949e; }}
    .card {{ background: #161b22; border: 1px solid #30363d; border-radius: 12px;
             padding: 1.5rem; max-width: 1100px; margin: 0 auto 1.5rem; }}
    table {{ width: 100%; border-collapse: collapse; font-size: .88rem; }}
    thead tr {{ background: #21262d; }}
    th {{ padding: .65rem 1rem; text-align: left; color: #8b949e;
          font-weight: 600; font-size: .78rem; letter-spacing: .05em;
          text-transform: uppercase; border-bottom: 1px solid #30363d; }}
    td {{ padding: .6rem 1rem; border-bottom: 1px solid #21262d; vertical-align: middle; }}
    tr:last-child td {{ border-bottom: none; }}
    tr:hover td {{ background: #1c2128; }}
    .num {{ text-align: right; font-variant-numeric: tabular-nums; }}
    .bold {{ color: #f0f6fc; font-weight: 600; }}
    .dot {{ display: inline-block; width: 8px; height: 8px; border-radius: 50%;
            margin-right: .5rem; vertical-align: middle; }}
    .chart-title {{ font-size: .85rem; color: #8b949e; margin-bottom: 1rem; }}
    footer {{ text-align: center; font-size: .72rem; color: #484f58; margin-top: 2rem; }}
    footer span {{ color: #388bfd; }}
  </style>
</head>
<body>

<div class="header">
  <div class="badge">Météo Europe · Données temps réel</div>
  <h1>Rapport Météo – 10 Capitales Européennes</h1>
  <p class="meta">Généré le <span>{date_gen}</span> · Sources : <span>Open-Meteo</span> &amp; <span>RestCountries</span></p>
</div>

<div class="card">
  <table>
    <thead>
      <tr>
        <th>Pays</th>
        <th>Capitale</th>
        <th style="text-align:right">Temp. actuelle</th>
        <th style="text-align:right">Min semaine</th>
        <th style="text-align:right">Max semaine</th>
        <th style="text-align:right">Moy. journée</th>
      </tr>
    </thead>
    <tbody>{lignes}</tbody>
  </table>
</div>

<div class="card">
  {plotly_html}
</div>

<footer>Projet API Learning · <span>Mohamed</span> · Étape 6/6 complète</footer>
</body>
</html>"""

with open("rapport_meteo_europe.html", "w", encoding="utf-8") as f:
    f.write(html)

print(f"\nRapport genere : rapport_meteo_europe.html")
print(f"Capitales      : {len(df)}")
print(f"Periode        : 7 jours de previsions horaires")

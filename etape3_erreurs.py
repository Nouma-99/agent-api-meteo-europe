import requests

def appel_meteo(url, params, label):
    print(f"\n--- {label} ---")
    try:
        response = requests.get(url, params=params, timeout=5)
        response.raise_for_status()
        data = response.json()
        meteo = data["current_weather"]
        print(f"Paris — Temperature : {meteo['temperature']}C | Code meteo : {meteo['weathercode']}")
    except requests.exceptions.ConnectionError:
        print("[ERREUR RESEAU] Impossible de joindre le serveur.")
    except requests.exceptions.Timeout:
        print("[ERREUR RESEAU] Le serveur ne repond pas (timeout).")
    except requests.exceptions.HTTPError as e:
        print(f"[ERREUR API {response.status_code}] {e}")
    except requests.exceptions.RequestException as e:
        print(f"[ERREUR REQUETE] {e}")
    except KeyError:
        print("[ERREUR DONNEES] Cle 'current_weather' absente de la reponse.")

URL_VALIDE = "https://api.open-meteo.com/v1/forecast"
URL_INVALIDE = "https://api.url-inexistante-xyz.com/meteo"

appel_meteo(URL_VALIDE,   {"latitude": 48.85, "longitude": 2.35, "current_weather": True}, "Cas 1 : appel normal")
appel_meteo(URL_INVALIDE, {"latitude": 48.85, "longitude": 2.35, "current_weather": True}, "Cas 2 : URL invalide")
appel_meteo(URL_VALIDE,   {"latitude": 999,   "longitude": 2.35, "current_weather": True}, "Cas 3 : latitude hors plage")

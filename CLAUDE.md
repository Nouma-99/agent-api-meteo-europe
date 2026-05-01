# Feuille de route : Apprendre les APIs avec Claude Code

Parcours progressif en 6 étapes — de zéro à un projet multi-API fonctionnel.

---

## Étape 1 — Comprendre JSON

**Objectif** : Lire, écrire et manipuler du JSON en Python avant de toucher une API.

**Exercice** :
Crée un fichier `etape1_json.py` qui :
1. Définit un dictionnaire Python représentant un utilisateur (nom, âge, compétences)
2. Le sérialise en JSON et l'écrit dans `user.json`
3. Relit ce fichier, extrait le nom et les compétences, les affiche proprement

**Résultat attendu** :
```
Nom : Alice
Compétences : Python, SQL, Power BI
```
Fichier `user.json` présent et lisible dans un éditeur de texte.

---

## Étape 2 — Appeler une API publique

**Objectif** : Faire une requête HTTP GET et exploiter la réponse JSON.

**Exercice** :
Crée `etape2_appel_api.py` qui appelle l'API publique Open-Meteo (météo, sans clé) :
```
https://api.open-meteo.com/v1/forecast?latitude=48.85&longitude=2.35&current_weather=true
```
Extrait et affiche la température actuelle et le code météo à Paris.

**Résultat attendu** :
```
Paris — Température : 18.2°C | Code météo : 1
```
Aucune clé API requise. Utilise uniquement `requests` (ou `urllib`).

---

## Étape 3 — Gérer les erreurs

**Objectif** : Rendre le code robuste face aux pannes réseau, codes HTTP d'erreur et JSON malformé.

**Exercice** :
Modifie `etape2_appel_api.py` en `etape3_erreurs.py` :
1. Entoure la requête d'un `try/except` capturant `requests.exceptions.RequestException`
2. Vérifie le code HTTP (`response.raise_for_status()`)
3. Teste avec une URL invalide et avec `latitude=999` (hors plage)
4. Affiche un message clair pour chaque type d'erreur

**Résultat attendu** :
```
[ERREUR RÉSEAU] Impossible de joindre le serveur.
[ERREUR API 400] Paramètre invalide : latitude hors plage.
```
Le programme ne plante jamais — il gère et explique chaque échec.

---

## Étape 4 — Traiter et stocker les données

**Objectif** : Transformer une réponse API en DataFrame, la nettoyer et l'exporter.

**Exercice** :
Crée `etape4_traitement.py` qui appelle l'API Open-Meteo en mode prévisions horaires
(`hourly=temperature_2m,windspeed_10m`) pour Paris sur 3 jours :
1. Charge la réponse dans un DataFrame Pandas
2. Convertit la colonne `time` en `datetime`
3. Filtre les heures entre 8h et 20h
4. Calcule la température moyenne par jour
5. Exporte le résultat dans `previsions_paris.csv`

**Résultat attendu** :
```
Date         Temp. moyenne (°C)
2024-05-01   16.4
2024-05-02   18.1
2024-05-03   15.7
```
Fichier `previsions_paris.csv` exporté et vérifiable.

---

## Étape 5 — Connecter plusieurs APIs

**Objectif** : Orchestrer deux appels API, croiser les données et produire un résultat combiné.

**Exercice** :
Crée `etape5_multi_api.py` qui :
1. Appelle l'API **RestCountries** pour récupérer lat/lon de 5 capitales européennes :
   `https://restcountries.com/v3.1/alpha/{code}`
2. Pour chaque capitale, appelle **Open-Meteo** avec ses coordonnées
3. Construit un DataFrame comparatif : pays, capitale, température actuelle
4. Trie par température décroissante et affiche le tableau

**Résultat attendu** :
```
Pays        Capitale    Température (°C)
Espagne     Madrid      24.1
France      Paris       18.2
Allemagne   Berlin      14.6
Pologne     Varsovie    12.3
Suède       Stockholm    9.8
```
Deux APIs combinées, aucune clé requise.

---

## Étape 6 — Cas pratique final

**Objectif** : Construire un mini-pipeline complet : collecte → traitement → rapport HTML.

**Exercice** :
Crée `etape6_projet_final.py` qui produit un rapport `rapport_meteo_europe.html` :
1. Récupère les données météo de 10 capitales européennes (étape 5 étendue)
2. Ajoute les prévisions sur 7 jours pour chaque capitale
3. Nettoie et structure les données avec Pandas
4. Génère un rapport HTML autonome avec :
   - Un tableau récapitulatif (température actuelle, min/max semaine)
   - Un graphique Plotly interactif (courbes de température par pays)
   - Un titre, date de génération, et style sombre type dashboard

**Résultat attendu** :
Fichier `rapport_meteo_europe.html` autonome (tout embarqué), ouvrable dans un navigateur,
avec graphique interactif et tableau trié. Aucune dépendance externe.

---

## Récapitulatif des compétences acquises

| Étape | Compétence clé                        | Fichier produit               |
|-------|---------------------------------------|-------------------------------|
| 1     | JSON : lire / écrire                  | `etape1_json.py`, `user.json` |
| 2     | Requête HTTP GET                      | `etape2_appel_api.py`         |
| 3     | Gestion d'erreurs robuste             | `etape3_erreurs.py`           |
| 4     | Pandas + export CSV                   | `etape4_traitement.py`        |
| 5     | Multi-API + croisement de données     | `etape5_multi_api.py`         |
| 6     | Pipeline complet + rapport HTML       | `etape6_projet_final.py`      |

## Prérequis Python

```bash
pip install requests pandas plotly
```

## Règles de travail avec Claude Code

- Demande à Claude de générer **une étape à la fois**
- Exécute et valide chaque script avant de passer à la suivante
- Si une erreur survient, colle le message complet dans le chat
- Les APIs utilisées sont **publiques et sans clé** jusqu'à l'étape 5 incluse

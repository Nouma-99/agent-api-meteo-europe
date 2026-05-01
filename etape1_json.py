import json

utilisateur = {
    "nom": "Alice",
    "age": 28,
    "competences": ["Python", "SQL", "Power BI"]
}

with open("user.json", "w", encoding="utf-8") as f:
    json.dump(utilisateur, f, ensure_ascii=False, indent=2)

with open("user.json", "r", encoding="utf-8") as f:
    data = json.load(f)

print(f"Nom : {data['nom']}")
print(f"Compétences : {', '.join(data['competences'])}")

# Apprendre les APIs — du débutant au projet réel

## C'est quoi une API ?

Imagine que tu es au restaurant.

Tu ne vas pas directement en cuisine chercher ton plat toi-même.
Tu appelles le **serveur**, tu lui donnes ta commande, et il revient avec ce que tu as demandé.

Une API, c'est exactement ce serveur.

Ton programme dit : *"Je voudrais la météo de Paris, s'il te plaît."*
L'API part chercher l'information et revient avec la réponse.
Tu n'as pas besoin de savoir comment la cuisine fonctionne.

---

## Ce que fait ce projet

Ce projet apprend à parler à des APIs, étape par étape.

On commence tout petit — lire et écrire un fichier simple.
Puis on pose une première question à Internet — la météo de Paris.
Puis on pose des questions à plusieurs endroits en même temps.
Et à la fin, on fabrique un beau rapport avec tout ce qu'on a appris.

C'est comme apprendre à cuisiner : d'abord on fait bouillir de l'eau, puis on fait des pâtes, puis un repas complet pour dix personnes.

---

## Les 6 étapes du parcours

**Étape 1 — Ranger des informations**
On apprend à noter des données dans un fichier, et à les relire.
Comme écrire une liste de courses et la retrouver le lendemain.

**Étape 2 — Poser une question à Internet**
On demande à un site météo la température à Paris.
Il nous répond en quelques secondes. Automatiquement.

**Étape 3 — Prévoir les problèmes**
Que se passe-t-il si Internet est coupé ? Si on pose une mauvaise question ?
On apprend à gérer ces situations sans que le programme plante.

**Étape 4 — Trier et enregistrer les réponses**
On reçoit beaucoup de données — les températures heure par heure sur 3 jours.
On les trie, on calcule la moyenne par jour, on sauvegarde le tout dans un fichier.

**Étape 5 — Parler à deux APIs en même temps**
Un premier site nous donne les coordonnées de 5 capitales européennes.
Un deuxième site nous donne la météo de chaque capitale.
On combine les deux pour comparer les températures en Europe.

**Étape 6 — Le projet final**
On fait tout ça pour 10 capitales, sur 7 jours.
Et on fabrique un rapport visuel, avec des graphiques, qu'on peut ouvrir dans un navigateur.

---

## Pourquoi les données changent selon les jours ?

Parce qu'on ne stocke rien nous-mêmes.

Chaque fois qu'on lance le programme, il va poser la question à nouveau.
Et la météo a changé depuis hier — le site répond avec les nouvelles valeurs.

C'est comme appeler la météo au téléphone chaque matin.
La réponse dépend du jour où tu appelles.

---

## Ce qu'on obtient à la fin

Un fichier `rapport_meteo_europe.html` — une page web qu'on peut ouvrir dans un navigateur.

Elle montre un tableau avec les températures de 10 capitales européennes,
et des graphiques interactifs avec les prévisions sur 7 jours.

Tout est calculé automatiquement, à partir de vraies données météo du jour.

---

## Pour lancer le projet

Il faut avoir Python installé, puis taper dans le terminal :

```
pip install requests pandas plotly
py -3.12 etape6_projet_final.py
```

Le rapport apparaît dans le dossier sous le nom `rapport_meteo_europe.html`.

# Arbre généalogique

Visualiseur d'arbre généalogique interactif en Python, à partir d'un fichier JSON de données familiales. Développé avec `turtle` et `tkinter`.

## Fonctionnalités

- Affichage graphique de l'arbre généalogique (génération par génération)
- Classement des personnes par nombre total de descendants
- Classement des personnes par nombre de générations suivantes
- Export des métriques calculées dans un fichier `métriques.txt`

## Stack technique

- Python (bibliothèques standard `turtle`, `tkinter`, `json`)
- Calcul récursif du nombre de descendants et de la profondeur générationnelle
- Tri par sélection implémenté manuellement

## Utilisation

```bash
python genealogie.py
```

Le programme demande le chemin vers un fichier JSON contenant les données. Un exemple est fourni : [`exemple.json`](exemple.json).

Format attendu :
```json
[
  {"nom": "Jean", "enfants": ["Marie", "Paul"]},
  {"nom": "Marie", "enfants": []}
]
```

Trois boutons permettent ensuite d'afficher :
- **Arbre** : la représentation graphique de l'arbre
- **Tri par descendants** : classement par nombre total de descendants
- **Tri par génération** : classement par nombre de générations suivantes

## Auteurs

Projet réalisé par Gauthier Godeau et Emilien Jottrand.

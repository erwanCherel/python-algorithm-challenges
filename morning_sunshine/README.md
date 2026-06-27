# Compte-rendu morning_sunshine

## Le contexte

Il nous est demandé de créer un algorithme qui calcule le bénéfice annuel réalisable en augmentant de 5% le loyer des
appartements orientés à l'est (exposés au soleil levant). La difficulté réside dans la gestion de l'ombre portée par les
bâtiments les uns sur les autres, ce qui influence quels appartements sont réellement exposés au soleil levant.

Les données sont fournies sous forme d'un fichier JSON contenant une liste de bâtiments ordonnés d'ouest en est. Chaque
bâtiment est défini par sa hauteur (nombre d'étages) et la disposition des appartements à chaque étage, avec leur loyer
mensuel et leurs orientations.

## L'approche

J'ai d'abord réfléchi à comment modéliser l'ombre portée par les bâtiments sur ceux situés à l'ouest. Selon l'énoncé, un
bâtiment de N étages situé à l'est d'un bâtiment de M étages empêchera ce dernier de recevoir la lumière sur ses N
étages les plus bas.

![schema.jpg](schema.jpg)

Cette observation m'a permis de comprendre qu'il fallait parcourir les bâtiments d'est en ouest (dans l'ordre inverse de
la liste) en gardant trace du plus haut bâtiment déjà rencontré, pour déterminer quels étages sont exposés au soleil
levant.

## La solution

La logique de mon algorithme est donc la suivante :

- Je charge les données JSON qui contiennent la liste des bâtiments.
- Je parcours les bâtiments de l'est vers l'ouest (en ordre inverse).
- Pour chaque bâtiment, je calcule combien d'étages sont exposés au soleil levant.
- Pour chaque appartement orienté à l'est dans ces étages exposés, je calcule le bénéfice annuel généré par
  l'augmentation de 5% du loyer.
- J'accumule ces bénéfices pour obtenir le résultat final.

### Exemple :

Prenons un exemple simple avec deux bâtiments :

```json
[
  {
    "height": 15,
    "floor_layout": [
      {
        "monthly_rent": 1200,
        "orientations": [
          "E",
          "N"
        ]
      },
      {
        "monthly_rent": 1200,
        "orientations": [
          "S",
          "W"
        ]
      }
    ]
  },
  {
    "height": 6,
    "floor_layout": [
      {
        "monthly_rent": 2300,
        "orientations": [
          "N",
          "S",
          "E",
          "W"
        ]
      }
    ]
  }
]
```

Calcul :

- Bâtiment 2 (à l'est) : 6 étages, tous exposés au soleil levant
    - Appartement orienté E : loyer 2300€ → nouveau loyer 2415€ → bénéfice 115€/mois
    - Bénéfice annuel : 115€ × 6 étages × 12 mois = 8280€

- Bâtiment 1 (à l'ouest) : 15 étages, dont 9 exposés au soleil levant (15 - 6)
    - Appartement orienté E : loyer 1200€ → nouveau loyer 1260€ → bénéfice 60€/mois
    - Bénéfice annuel : 60€ × 9 étages × 12 mois = 6480€

Résultat final : 8280€ + 6480€ = 14760€

## Complexité algorithmique

### 1. main()

```python
def main(buildings):
    result = 0
    highest_building_seen = 0

    for building in reversed(buildings):
        height = building["height"]
        exposed_floors = max(0, height - highest_building_seen)

        if exposed_floors > 0:
            for apartment in building["floor_layout"]:
                if "E" in apartment["orientations"]:
                    current_rent = apartment["monthly_rent"]
                    result += (math.ceil(current_rent * 1.05) - current_rent) * exposed_floors * 12

        highest_building_seen = max(highest_building_seen, height)

    return result
```

Analyse :

- Nous parcourons une fois la liste des bâtiments (n bâtiments) : O(n)
- Pour chaque bâtiment, nous parcourons la liste des appartements (supposons m appartements par étage en moyenne) : O(m)
- Les opérations à l'intérieur des boucles sont toutes en O(1)

**Complexité totale : O(n * m)**

Où n est le nombre de bâtiments et m le nombre d'appartements par étage.

Dans le pire des cas, si tous les bâtiments ont un nombre similaire d'appartements, nous pouvons considérer que la
complexité est O(n), où n est le nombre total d'appartements à examiner.

### 2. Entrée/Sortie

```python
if __name__ == '__main__':
    try:
        buildings = json.loads(sys.argv[1])
        print(main(buildings) if buildings else 0)
    except (IndexError, json.JSONDecodeError):
        print("Erreur : données JSON invalides", file=sys.stderr)
        sys.exit(1)
```

Le chargement du JSON a une complexité O(n) où n est la taille du fichier JSON.

**Complexité finale : O(n * m)**

L'algorithme est donc linéaire par rapport au nombre total d'appartements à examiner, ce qui est optimal car nous devons
examiner chaque appartement au moins une fois pour déterminer s'il est orienté à l'est et calculer son nouveau loyer.

Sources : 
- Introduction à l'algorithmique, Thomas Cormen
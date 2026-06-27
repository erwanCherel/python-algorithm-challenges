# Compte-rendu tweety_one_pilots

## Le contexte

Il nous est demandé de créer un algorithme qui analyse un ensemble de tweets pour identifier les hashtags les plus
récurrents sur une période donnée.

## L'approche

J'ai découpé les étapes mentalement de la manière suivante :

- Charger les données JSON des tweets
- Extraire l'ensemble des hashtags
- Calculer leur fréquence relative
- Filtrer les hashtags selon le seuil de pourcentage

## La solution

### Exemple de traitement

**Entrée JSON**

```json
{
  "percentage_threshold": 30,
  "tweets": [
    {
      "user_id": 1234567,
      "timestamp": 1619695242,
      "hashtags": [
        "#scoobydoo",
        "#mysterymachine"
      ]
    },
    {
      "user_id": 7654321,
      "timestamp": 1619685367,
      "hashtags": [
        "#mysterymachine"
      ]
    }
  ]
}
```

Calcul :

- Total des hashtags : 3
- Seuil de 30% : 0.9 hashtag (score minimum d'apparition requis pour que le hashtag soit retourné)
- Décompte :
    - #mysterymachine : 2 fois (66.7%)
    - #scoobydoo : 1 fois (33.3%)

Résultat : `["#mysterymachine", "#scoobydoo"]`, car les deux hashtag ont une fréquence d'apparition supérieure à 30%
(0.9).

## Complexité algorithmique

### 1. analyze_hashtags()

```python
def analyze_hashtags(file_path: str):
    try:
        with open(file_path, 'r', encoding='utf-8') as file:
            data = json.load(file)
    except Exception as e:
        print(f"Erreur lors de la lecture du fichier: {e}", file=sys.stderr)
        sys.exit(1)

    percentage_threshold = data.get("percentage_threshold", 0)
    tweets = data.get("tweets", [])

    all_hashtags = []
    for tweet in tweets:
        all_hashtags.extend(tweet.get("hashtags", []))

    if not all_hashtags:
        return []

    hashtag_counts = Counter(all_hashtags)

    total_hashtags = len(all_hashtags)

    threshold_count = (percentage_threshold / 100) * total_hashtags

    result = [hashtag for hashtag, count in hashtag_counts.items()
              if count >= threshold_count]

    return result
```

Analyse :

1. Extraction des hashtags :
    - Itération sur tous les tweets : O(t), où t est le nombre de tweets
    - Méthode `extend()` pour chaque tweet : complexité O(h), où h est le nombre moyen de hashtags par tweet
    - Complexité globale de cette étape : O(t * h)
    - Exemple : Si 100 tweets avec 3 hashtags en moyenne, on aura O(100 * 3) = O(300)

2. Création du Counter :
    - `Counter(all_hashtags)` : Complexité O(u), où u est le nombre total de hashtags uniques
    - Opération de comptage interne : O(u)
    - Cette étape parcourt tous les hashtags pour compter leurs occurrences

3. Vérification du seuil :
    - Calcul du seuil : O(1)
    - Opération mathématique constante indépendante de la taille des données
    - Calcul rapide : `(percentage_threshold / 100) * total_hashtags`

4. Filtrage des hashtags :
    - Itération sur les hashtags uniques : O(u)
    - Vérification du seuil pour chaque hashtag : O(1)
    - Création de la liste de résultat : O(u)

**Complexité totale :** O(t * h), où :

- t est le nombre de tweets
- h est le nombre moyen de hashtags par tweet


### 2. Fonction `main()`

```python
def main():
    if len(sys.argv) != 2:
        print("Usage: python script.py chemin_vers_fichier_json", file=sys.stderr)
        sys.exit(1)

    file_path = sys.argv[1]

    result = analyze_hashtags(file_path)

    print(json.dumps(result, indent=2))
```

#### Analyse de la complexité de `main()`

1. **Vérification des arguments** :
    - La vérification du nombre d'arguments, `len(sys.argv)`, est une opération constante, donc O(1)

2. **Appel de `analyze_hashtags()`** :
    - La complexité est de 0(n), comme développé précédemment

3. **Sérialisation JSON** :
    - `json.dumps()` avec indentation : O(u), où u est le nombre de hashtags uniques
    - Conversion de la liste de résultats en chaîne JSON

**Complexité finale :** O(n), c'est-à-dire linéaire par rapport à la taille du fichier d'entrée.

### Sources et références

- Documentation Python sur `json`
- Documentation Python sur `collections.Counter`
- "Introduction to Algorithms", Thomas H. Cormen
- Python Time Complexity: https://wiki.python.org/moin/TimeComplexity
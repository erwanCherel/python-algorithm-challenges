# Compte-rendu 

## Le contexte

### Problème à résoudre

Je suis en charge d'optimisser les placements boursiers d'un investisseur qen planifiant la stratégie de vente et d'achat la plus judicieuse à court terme afin qu'il puisse obtenir un maximum de gains sur une période donnée. Avant d'effectuer un achat, il souhaite que soit d'abord vendu des actions.

### Format des données

Le format des données en entrée comme en sortie doivent être une liste de nombres entiers au format JSON.

Exemple:

```json

[108, 45, 216, 215, 213, 96, 167, 245]

```

### Contraintes

Les différents contrainte de l'exercice réside dans un premier temps de pouvoir vendre un produit boursier avant de pouvoir effectuer un achat et de prendre en compte le fait est que si il n'y a pas d'achat ou de vente, on doit afficher une liste vide.

```python

if not prix or len(prix) < 2:
    return []
``` 

Si la liste est vide (not prix) ou a moins de 2 éléments (len(prix) < 2), on retourne une liste vide car aucun achat/vente n'est possible.

## L'approche

Mon approche dans un premier temps est de prendre en compte les prédictions de l'évolution des prix du produit boursiers en identifiant les creux et les pics tout en parcourant une seule fois la liste des prix (complexité O(n)).

L’objectif étant de maximiser le profit total en trouvant les meilleures périodes d’achat et de vente.

On achète lorsque l'on atteint un creux et on vend lorsque l'on atteint un pic. Si il n'y a pas d'opportunité, on retourne une liste vide.

## Solution

En prenant l'exemple de la liste fournit dans l'exercie, on parcout celle-ci une seule fois et on achète lorsqu'on trouve un creux et on vend lorsque l'on trouve un pic.

Exemple d’une liste de prix sur une période donnée :

| Prédiction | Vendre | Acheter |
| ---------- |------- | ------- |
| 108        |        |         |
| 45         |        |    X    |
| 216        |    X   |         |
| 215        |        |         |
| 213        |        |         |
| 96         |        |     X   |
| 167        |        |         |
| 245        |    X   |         |

Résultat de notre stratégie d'achat:

On détecte un creux à l’index 1 (45) → Achat
On détecte un pic à l’index 2 (216) → Vente
On détecte un creux à l’index 5 (96) → Achat
On détecte un pic à l’index 7 (245) → Vente

Sortie attendue en partant de l'exemple:

```json

[1, 2, 5, 7]

```

## Complexité algoritmique

L'algorithme parcourt la liste des prix une seule fois ```(O(n))``` pour identifier les moments d'achat et de vente optimaux. J'utilise une liste ```transactions``` pour stocker ces indices, ce qui peut nécessiter jusqu'à ```O(n)``` d'espace dans le pire cas. Voici un extrait montrant la boucle principale en ```O(n)``` :

``` python

for i in range(len(prices) - 1):  
    if not holding and prices[i] < prices[i + 1]:  
        transactions.append(i)  
        holding = True  
    elif holding and prices[i] > prices[i + 1]:  
        transactions.append(i)  
        holding = False  

```
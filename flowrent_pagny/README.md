# Compte-rendu flowrent_pagny

## Le contexte

L'objectif est de créer un algorithme qui déclenche automatiquement une succession de tâches. Le workflow ainsi que les
tâches disponibles sont fournies en entrée, au format JSON.

## L'approche et la solution

J'ai d'abord commencé par écrire grossièrement la logique de l'algorithme :

```
Gérer le cas où il n'y a pas d'input.
Gérer le cas où il n'y a pas de workflow.

- Lire les entrées JSON : les tâches et la liste des exécutions à effectuer.
- Créer une structure de données pour stocker les tâches et leur relation.
- Exécuter chaque workflow :
  - Si c'est une primitive → hash MD5 de l'input.
  - Si c'est un workflow → exécuter ses sous-tâches et concaténer leurs résultats avant de re-hasher.
- Afficher le résultat en format JSON.
```

Je me suis également représenté le sujet sous une forme de schéma afin de mieux le visualiser

![alt text](image-1.png)

Puis j'ai rédigé l'algorithme sous forme de pseudo code, dont voici la forme finale assez élaborée.
En parallèle de l'écriture de l'algorithme, j'itérais à l'aide de print() afin de m'assurer d'être sur la bonne voie.

### PSEUDOCODE

```
Lire la liste des tâches;
Lire la liste des workflows à exécuter;
Déclarer un dictionnaire `tasks_dict` pour associer chaque ID de tâche à sa définition;
Déclarer un tableau `results` pour enregistrer les hash;

Définir une fonction `exec_task(id_tache, input)`:
    Récupérer la tâche correspondant à `id_tache` depuis `tasks_dict`;

    Si la tâche est de type "primitive":
        Définir une fonction `primitive_task(input)`
            Hasher l'input avec MD5;
            Retourner le hash sous forme de bytes;

    Si la tâche est de type "workflow":
        Initialiser une liste `hashes` pour stocker les résultats des tâches incluses;

        Pour chaque sous-tâche dans la liste des tâches du workflow:
            Exécuter `exec_task(sous_tache, input)`;
            Ajouter le résultat à `hashes`;

        Si la liste `hashes` est vide:
            Retourner le hash MD5 d'une séquence de bytes vide;

        Concaténer tous les éléments de `hashes`;
        Hasher la concaténation avec MD5;
        Retourner le résultat;

Pour chaque exécution demandée dans la liste des workflows à exécuter:
    Récupérer l'ID du workflow et son input;
    Exécuter `exec_task(ID_workflow, input)`;
    Enregistrer le résultat sous forme hexadécimale dans `results`;

Afficher `results` au format JSON;

```

Néanmoins, une fois cette première version de l'algorithme rédigée, je me suis aperçu qu'il était possible de l'
optimiser en introduisant une logique de cache, afin d'éviter certains appels inutiles, notamment du fait que l'input
est identique entre plusieurs sous-tâches primitives d'une même tâche workflow. J'ai donc introduit cette logique dans
le pseudocode.

```
Lire la liste des tâches;
Lire la liste des workflows à exécuter;
Déclarer un dictionnaire `tasks_dict` pour associer chaque ID de tâche à sa définition;
Déclarer un tableau `results` pour enregistrer les hash;
Déclarer un dictionnaire `cache` pour stocker les résultats déjà calculés;

Définir une fonction `exec_task(id_tache, input)`:
    Si `id_tache` existe dans `cache`:
        Retourner la valeur enregistrée dans `cache`;

    Récupérer la tâche correspondant à `id_tache` depuis `tasks_dict`;

    Si la tâche est de type "primitive":
        Définir une fonction `primitive_task(input)`:
            Hasher l'input avec MD5;
            Retourner le hash sous forme de bytes;
        Enregistrer le résultat dans `cache[id_tache]`;
        Retourner le résultat;

    Si la tâche est de type "workflow":
        Initialiser une liste `hashes` pour stocker les résultats des tâches incluses;

        Pour chaque sous-tâche dans la liste des tâches du workflow:
            Exécuter `exec_task(sous_tache, input)`;
            Ajouter le résultat à `hashes`;

        Si la liste `hashes` est vide:
            Retourner le hash MD5 d'une séquence de bytes vide;

        Concaténer tous les éléments de `hashes`;
        Hasher la concaténation avec MD5;
        Stocker le résultat dans `cache[id_tache]`;
        Retourner le résultat;

Pour chaque exécution demandée dans la liste des workflows à exécuter:
    Récupérer l'ID du workflow et son input;
    Exécuter `exec_task(ID_workflow, input)`;
    Enregistrer le résultat sous forme hexadécimale dans `results`;

Afficher `results` au format JSON;
```

## Complexité algorithmique

### 1. exec_task()

```python
def exec_task(tasks_dict, task_id, input_data, memo):
    if task_id in memo:
        return memo[task_id]

    task = tasks_dict[task_id]

    if task['task_type'] == 'primitive':
        result = primitive_task(input_data)
    elif task['task_type'] == 'workflow':
        hashes = [exec_task(tasks_dict, sub_task_id, input_data, memo)
                  for sub_task_id in task['tasks']]

        if not hashes:
            result = hashlib.md5(b'').digest()
        else:
            concat_bytes = b''.join(hashes)
            result = hashlib.md5(concat_bytes).digest()

    memo[task_id] = result
    return result
```

- On vérifie si la tâche a déjà été exécutée avec les mêmes entrées (si task_id et input_data sont présents dans memo).
  Si c'est le cas, la complexité est de 0(1) car c'est une recherche dans un dictionnaire.
- On récupère la tâche correspondante dans tasks_dict via le task_id. Cela est également effectué en O(1).
- Ensuite :
    - Si la tâche est de type 'primitive', on appelle primitive_task() qui a une complexité de O(m), où m est la
      taille de l'entrée.
    - Si la tâche est un 'workflow', la complexité dépend de plusieurs facteurs :
        - Le nombre de sous-tâches k dans le workflow.
        - La nature de ces sous-tâches (primitives ou workflows).
        - La profondeur de la récursion d.
- Grâce à la memoization, chaque combinaison unique (task_id, input) n'est calculée qu'une seule fois. Si t est le
  nombre total de tâches uniques dans tous les workflows, la complexité devient O(t * m).
- Pour la concaténation des résultats et le calcul du hash MD5 final:
    - Concaténation de k hashes : O(k)
    - Calcul MD5 sur la concaténation : O(k) car la taille des hashes est constante

**Complexité totale :** O(t * m), où t est le nombre total de tâches uniques, et m est la taille de l'entrée

### 2. primitive_task()

```python
def primitive_task(input_data):
    return hashlib.md5(input_data.encode('utf-8')).digest()
```

- Convertir une chaîne en bytes : O(m), avec m est la taille de la chaîne.
- Hachage MD5 : le hashage md5 est défini dans la publication RFC 1321, de Ronald Rivest. Nous pouvons nous appuyer
  sur la section 3 pour démontrer sa complexité algorithmique :

1. Découpage des données (Section 3.1) :
    - L'entrée est divisée en blocs de 512 bits (64 octets).
    - Pour une entrée de taille m bits, on traite O(m/512) blocs.
2. Traitement de chaque bloc (Sections 3.2 - 3.4) :
    - Chaque bloc passe par 64 itérations d'opérations élémentaires.
    - Ces opérations sont en O(1) par bloc.

**Complexité totale :** O(m)

### 3. main()

```python
def main():
    if len(sys.argv) < 3:
        print('Erreur : veuillez fournir les chemins des fichiers JSON.')
        sys.exit(1)

    tasks_list = load_json(sys.argv[1])
    workflow_list = load_json(sys.argv[2])

    tasks_dict = {task['id']: task for task in tasks_list}
    memo = {}

    results = [exec_task(tasks_dict, workflow['workflow_id'],
                         workflow['input'], memo).hex() for workflow in workflow_list]

    print(json.dumps(results))
```

- Chargement des fichiers JSON : O(n + m), où n est la taille du premier fichier JSON (les tâches) et m la taille du
  second (les workflows).
- Création du dictionnaire tasks_dict : O(t) où t est le nombre de tâches.
- Exécution des workflows : Pour w workflows, avec t tâches uniques possibles et des entrées de taille m, la
  complexité est O(w * t * m).
- Conversion en hexadécimal et formatage JSON : O(w) car les hashes ont une taille fixe.

**Complexité finale :** O(n + m + t + w * t * m)

Que l'on peut simplifier en **O(w * t * m)** où :

- w est le nombre de workflows à exécuter
- t est le nombre total de tâches uniques
- m est la taille moyenne des entrées

Sources :
- Sur l'analyse algorithmique, les fonctions récursives : Introduction à l'algorithmique, Thomas Cormen
- Sur le hashage MD5 : https://www.ietf.org/rfc/rfc1321.txt
- Sur le hashage MD5 : https://iopscience.iop.org/article/10.1088/1742-6596/978/1/012116 
- Sur la recherche dans un dictionnaire python : https://wiki.python.org/moin/TimeComplexity
 
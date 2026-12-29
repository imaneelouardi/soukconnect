# Rapport de mesures · TP5

**Étudiante :** Imane Elouardi  
**Date :** 29/12/2026  
**Machine :** MacBook Pro — processeur i5, mémoire : 8 Go, Python 3.15.3.

## 1. Prédictions (avant les mesures)

Avant de lancer les tests, voici les prédictions concernant les trois méthodes de recherche des produits dans une fourchette de prix.

| Méthode | Complexité prévue | Prédiction |
|---|---|---|
| Filtre linéaire | O(n) | Le temps de recherche devrait augmenter proportionnellement au nombre de produits, car chaque produit doit être examiné. |
| Arbre binaire de recherche | O(h + k) | La recherche devrait être rapide si l'arbre reste équilibré. Cependant, si l'arbre devient déséquilibré, ses performances peuvent se dégrader jusqu'à O(n + k). |
| Liste triée avec bisect | O(log n + k) | Cette méthode devrait être efficace, car la recherche des limites utilise la dichotomie. Le temps nécessaire pour récupérer les résultats dépend également du nombre de produits trouvés. |

**Prédiction générale :**

Lorsque le nombre de produits augmente, le filtre linéaire devrait devenir progressivement plus lent. La liste triée avec `bisect` devrait offrir de bonnes performances pour rechercher une fourchette de prix. L'arbre binaire devrait également être performant si sa hauteur reste faible, mais il peut devenir moins efficace lorsqu'il est dégénéré.

Pour la construction de l'arbre, je prévois une complexité moyenne de O(n log n) avec des insertions dans un ordre aléatoire, mais une complexité de O(n²) dans le pire cas, lorsque les prix sont insérés dans un ordre croissant.

## 2. Résultats des mesures

Les mesures ont été réalisées avec Python 3.15.3 sur MacBook Pro. Chaque temps de recherche correspond au temps moyen par requête, calculé à partir de la médiane des séries de mesures.

### 2.1 Comparaison des méthodes de recherche

| Nombre de produits | Hauteur de l'arbre | Construction de l'arbre (ms) | Filtre linéaire (ms) | Arbre (ms) | Bisect (ms) |
|---:|---:|---:|---:|---:|---:|
| 1 000 | 23 | 9,8 | 0,27817 | 0,00989 | 0,00303 |
| 10 000 | 30 | 75,9 | 1,51600 | 0,00469 | 0,00211 |
| 100 000 | 39 | 490,3 | 12,27656 | 0,00326 | 0,00160 |

### 2.2 Mesure de l'arbre dégénéré

Les produits sont insérés dans un ordre croissant de prix.

| Nombre de produits | Hauteur de l'arbre | Temps de construction (ms) |
|---:|---:|---:|
| 1 000 | 1 000 | 80,5 |
| 2 000 | 2 000 | 292,7 |
| 4 000 | 4 000 | 1 237,9 |

### 2.3 Courbe des performances

![Courbe des performances TP5](courbe_tp5.png)

## 3. Analyse et interprétation

Les résultats montrent que le filtre linéaire devient beaucoup plus lent lorsque le nombre de produits augmente : son temps passe de 0,27817 ms pour 1 000 produits à 12,27656 ms pour 100 000 produits. En comparaison, la recherche dans l'arbre et la recherche par dichotomie restent très rapides dans les mesures réalisées, et la méthode `bisect` obtient les meilleurs temps.

Pour les données aléatoires, la hauteur de l'arbre augmente modérément, de 23 à 39, ce qui explique ses bonnes performances de recherche. En revanche, lorsque les produits sont insérés dans un ordre croissant, l'arbre devient dégénéré : sa hauteur est égale au nombre de produits et son temps de construction augmente fortement. Cela confirme que les performances d'un arbre binaire de recherche dépendent de son équilibre.

Les temps mesurés peuvent également être influencés par les constantes d'exécution, le cache du processeur, le ramasse-miettes de Python et le coût des opérations sur les objets `Decimal`. Enfin, pour rechercher des produits dont le prix est compris entre 100 et 300 DH, je recommande une liste triée avec `bisect`, car elle offre ici les meilleurs résultats. Un arbre binaire peut aussi être adapté à condition de maintenir son équilibre, par exemple avec un arbre auto-équilibré.
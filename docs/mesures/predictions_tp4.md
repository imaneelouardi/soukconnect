# Prédictions · TP4 (IA éteinte)

| Besoin de SoukConnect | Structure choisie | Opération dominante | Complexité prédite |
|---|---|---|---|
| Annuler la dernière modification du panier | Pile (LIFO) | Dépiler la dernière action | O(1) |
| Préparer les commandes dans l'ordre d'arrivée | File (FIFO) | Ajouter et retirer une commande | O(1) |
| Retrouver un produit par sa référence (SKU) | Table de hachage (`dict`) | Recherche par clé SKU | O(1) en moyenne |
| Retirer le premier élément d'une liste Python (`list.pop(0)`) | — | Décaler les éléments restants | O(n) |

**Prédiction :** si la recherche linéaire prend 1 unité pour 1 000 produits, elle prendra environ **100 unités** pour 100 000 produits.


## Résultats des mesures

| n | Recherche linéaire (ms) | Index dict (ms) | list.pop(0) (ms) | deque.popleft() (ms) |
|---:|---:|---:|---:|---:|
| 1 000 | 0.06586 | 0.00011 | 0.07942 | 0.03376 |
| 10 000 | 0.75520 | 0.00011 | 6.28443 | 0.50099 |
| 100 000 | 6.34316 | 0.00011 | 961.66633 | 6.53506 |

## Analyse des résultats

Les mesures confirment globalement les prédictions théoriques.

- La recherche linéaire augmente avec le nombre de produits : sa complexité est O(n).
- La recherche par dictionnaire (`dict`) reste presque constante : O(1) en moyenne.
- La suppression avec `list.pop(0)` devient très coûteuse lorsque la liste grandit, car les éléments restants doivent être décalés.
- La suppression avec `deque.popleft()` est beaucoup plus efficace, avec une complexité O(1).

**Conclusion :** pour SoukConnect, le dictionnaire est adapté à la recherche rapide des produits par SKU et `deque` est adapté à la gestion des commandes dans leur ordre d'arrivée.
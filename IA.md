# Journal IA

Règle d'or : je dois pouvoir expliquer chaque ligne que je commite.
Une entrée par usage en zone orange (et par usage notable en zone verte).

| Date | TP | Outil | Prompt (résumé) | Gardé | Modifié ou rejeté, et pourquoi | Vérifié par |
|---|---|---|---|---|---|---|
| 2026-09-15 | TP1 | Assistant de l'établissement | « Explique la différence entre git add et git commit » | L'explication des zones | Rien : confirmée par le chapitre 2 de Pro Git | Lecture de la doc |

2026-12-20 | TP2 – Partie 6 | ChatGPT | Aider à créer la classe Client en Python selon le contrat du TP : validation et normalisation de l'e-mail, propriétés, méthode est_pro(), égalité et hachage. | La structure de la classe, l'expression régulière pour valider l'e-mail, sa conversion en minuscules et les méthodes __eq__ et __hash__. | Je n'ai pas relevé de modification ou de rejet particulier dans la version testée. J'ai conservé le code en vérifiant qu'il respecte le contrat demandé. | Lecture du code et exécution des tests pytest.

| 2026-12-20 | TP2 – Partie 7 | ChatGPT | Aider à implémenter les classes `Panier` et `LignePanier` en respectant les règles de gestion du panier. | La vérification de disponibilité avec `verifier_disponibilite()`, le cumul des quantités, la validation avec `verifier_quantite()` et le calcul du sous-total avec `Decimal`. | J'ai conservé la logique proposée en vérifiant qu'elle respecte les règles du TP : le panier vérifie le stock sans le réserver, et une quantité retirée supérieure ou égale à celle de la ligne supprime cette ligne. | Lecture du code et exécution des tests pytest. |

2026-12-20	| TP2-partie 9|	ChatGPT |	Modéliser les produits et les paiements de SoukConnect en Python orienté objet. |	Les idées de séparation des classes et l'utilisation de Decimal pour les prix.	| La conception proposée a été simplifiée et certains choix ont été rejetés : héritage non nécessaire, validation insuffisante et gestion incomplète du stock et des paiements. |	Analyse personnelle et comparaison avec le modèle du TP.

## Utilisation de l'IA — TP2, partie 6 : classe Client

### 1. Prompt utilisé (résumé)

Demander à ChatGPT de m'aider à créer la classe `Client` dans le fichier `soukconnect/client.py`, en respectant les consignes du TP :

- Créer un constructeur `Client(nom, email, ville, est_pro=False)`.
- Vérifier que le nom est obligatoire.
- Valider l'adresse e-mail avec une expression régulière.
- Convertir l'e-mail en minuscules.
- Ajouter les propriétés en lecture seule `nom`, `email` et `ville`.
- Ajouter la méthode `est_pro()`.
- Comparer deux clients selon leur adresse e-mail avec `__eq__` et `__hash__`.

### 2. Défauts trouvés

Après vérification de la proposition, je n'ai pas relevé de défaut bloquant par rapport au contrat demandé.

J'ai néanmoins vérifié les points importants :
- La validation de l'e-mail avec une expression régulière.
- La conversion de l'e-mail en minuscules.
- La protection des propriétés en lecture seule.
- L'égalité et le hachage basés sur l'e-mail.
- Le respect du constructeur et de la méthode `est_pro()`.

### 3. Ce que j'aurais fait autrement

J'aurais essayé de réaliser cette classe moi-même avant de demander de l'aide à l'IA, puis de comparer ma solution avec sa proposition.

J'aurais également testé chaque fonctionnalité séparément, notamment les e-mails invalides, les e-mails écrits en majuscules et l'égalité entre deux clients ayant la même adresse e-mail.

### 4. Vérification

J'ai vérifié le code en le comparant aux exigences du TP et en exécutant les tests automatisés avec pytest.

## Utilisation de l'IA — TP2, partie 7 : règles du panier

### 1. Prompt utilisé (résumé)

Demander à ChatGPT de m'aider à implémenter les classes `Panier` et `LignePanier` dans le fichier `soukconnect/panier.py`, en respectant les consignes suivantes :

- La méthode `ajouter()` cumule les quantités si le produit existe déjà dans le panier.
- Vérifier la disponibilité de la quantité totale avec `produit.verifier_disponibilite(...)`.
- Ne pas réserver le stock lors de l'ajout au panier.
- Valider toutes les quantités avec `verifier_quantite()`.
- La méthode `retirer()` supprime toute la ligne si aucune quantité n'est précisée ou si la quantité demandée est supérieure ou égale à celle présente.
- La méthode `sous_total()` retourne un montant de type `Decimal`.

### 2. Défauts trouvés

Lors de la vérification, les points importants à contrôler étaient :

- Ne pas confondre la vérification de disponibilité et la réservation du stock.
- Vérifier la disponibilité de la quantité cumulée et non uniquement de la nouvelle quantité ajoutée.
- Ne pas accepter les quantités nulles, négatives ou invalides.
- Retourner un résultat de type `Decimal` pour le sous-total, notamment en utilisant `sum(..., Decimal("0"))`.

Je n'ai pas relevé de défaut bloquant dans la logique conservée après vérification des tests.

### 3. Ce que j'aurais fait autrement

J'aurais commencé par écrire les méthodes une par une, puis testé les différents cas :

- Ajouter un nouveau produit.
- Ajouter une deuxième fois le même produit.
- Dépasser le stock disponible.
- Retirer une partie de la quantité.
- Retirer toute la quantité ou une quantité supérieure.
- Vérifier le sous-total lorsque le panier est vide et lorsqu'il contient plusieurs produits.

J'aurais aussi fait attention à séparer clairement la gestion du panier de la gestion du stock.

### 4. Vérification

J'ai comparé l'implémentation avec les règles du TP et vérifié son fonctionnement à l'aide des tests automatisés avec pytest.

## Audit d'une hiérarchie générée par l'IA — TP2

### 1. Prompt utilisé

« Modélise les produits et les paiements de SoukConnect en Python orienté objet. Propose une hiérarchie de classes avec les attributs, les méthodes et les relations entre les classes. Donne un exemple de code Python. »

### 2. Défauts trouvés

Après analyse de la proposition générée par ChatGPT, j'ai identifié plusieurs points à améliorer :

- **Héritage :** la classe `PaiementEnLigne` hérite de `Paiement`, mais la proposition ne présente pas suffisamment de moyens de paiement différents pour justifier cette hiérarchie.
- **Encapsulation insuffisante :** les attributs sont directement accessibles et modifiables, sans validation adaptée.
- **Gestion du stock :** la classe `Commande` ne vérifie pas correctement la disponibilité des produits avant la commande.
- **Validation insuffisante :** les prix, les noms et les quantités ne sont pas suffisamment contrôlés.
- **Gestion du paiement :** la méthode `effectuer()` modifie directement le statut du paiement sans vérifier réellement son traitement.
- **Responsabilités :** certaines fonctionnalités métier sont trop simplifiées et ne couvrent pas tous les besoins de la plateforme.

### 3. Ce que j'aurais fait autrement

Pour améliorer cette conception, j'aurais :

- Séparé clairement les responsabilités des classes `Produit`, `Cooperative`, `Client`, `Panier`, `Commande` et `Paiement`.
- Utilisé l'encapsulation pour protéger les données importantes, notamment le stock.
- Utilisé `Decimal` pour tous les montants financiers afin d'éviter les imprécisions.
- Ajouté des validations pour les prix, les quantités et les informations des clients.
- Vérifié la disponibilité du stock avant de confirmer une commande.
- Mis en place une gestion cohérente des statuts de commande et de paiement.
- Évité les relations d'héritage inutiles et privilégié une conception simple et facile à maintenir.

### 4. Conclusion personnelle

Cet audit m'a permis de comprendre que le code généré par l'intelligence artificielle peut constituer une base de travail, mais qu'il doit être vérifié et amélioré avant son utilisation. Une bonne conception orientée objet doit respecter l'encapsulation, la séparation des responsabilités, la validation des données et la cohérence des règles métier.

J'ai également compris l'importance de pouvoir expliquer chaque choix de conception et chaque partie du code utilisé dans le projet SoukConnect.
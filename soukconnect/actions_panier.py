
"""Annuler et rétablir les actions du panier : pattern Command."""

from __future__ import annotations

from typing import Protocol

from soukconnect.panier import Panier
from soukconnect.pile import Pile
from soukconnect.produit import Produit


class Action(Protocol):
    """Interface commune des actions du panier."""

    description: str

    def executer(self) -> None:
        ...

    def annuler(self) -> None:
        ...


class AjouterArticle:
    """Action d'ajout d'un produit au panier."""

    def __init__(
        self, panier: Panier, produit: Produit, quantite: int = 1
    ) -> None:
        self.panier = panier
        self.produit = produit
        self.quantite = quantite
        self.description = f"Ajout de {quantite} × {produit.nom}"

    def executer(self) -> None:
        self.panier.ajouter(self.produit, self.quantite)

    def annuler(self) -> None:
        self.panier.retirer(self.produit, self.quantite)


class RetirerArticle:
    """Action de retrait d'un produit du panier."""

    def __init__(self, panier: Panier, produit: Produit) -> None:
        self.panier = panier
        self.produit = produit
        self.description = f"Retrait de {produit.nom}"
        self._quantite_retiree = 0

    def executer(self) -> None:
        self._quantite_retiree = self.panier.quantite_de(self.produit)

        if self._quantite_retiree > 0:
            self.panier.retirer(self.produit)

    def annuler(self) -> None:
        if self._quantite_retiree > 0:
            self.panier.ajouter(self.produit, self._quantite_retiree)


class ChangerQuantite:
    """Action de modification de la quantité d'un produit."""

    def __init__(
        self, panier: Panier, produit: Produit, nouvelle_quantite: int
    ) -> None:
        self.panier = panier
        self.produit = produit
        self.nouvelle_quantite = nouvelle_quantite
        self.description = (
            f"Quantité de {produit.nom} passée à {nouvelle_quantite}"
        )
        self._ancienne_quantite = 0

    def executer(self) -> None:
        self._ancienne_quantite = self.panier.quantite_de(self.produit)
        self.panier.changer_quantite(self.produit, self.nouvelle_quantite)

    def annuler(self) -> None:
        if self._ancienne_quantite > 0:
            self.panier.changer_quantite(
                self.produit, self._ancienne_quantite
            )


class Historique:
    """Gère l'annulation et le rétablissement des actions."""

    def __init__(self) -> None:
        self._annulables: Pile[Action] = Pile()
        self._retablissables: Pile[Action] = Pile()

    def executer(self, action: Action) -> None:
        action.executer()
        self._annulables.empiler(action)
        self._retablissables.vider()

    def annuler(self) -> str | None:
        if self._annulables.est_vide():
            return None

        action = self._annulables.depiler()
        action.annuler()
        self._retablissables.empiler(action)
        return action.description

    def retablir(self) -> str | None:
        if self._retablissables.est_vide():
            return None

        action = self._retablissables.depiler()
        action.executer()
        self._annulables.empiler(action)
        return action.description

    def peut_annuler(self) -> bool:
        return not self._annulables.est_vide()

    def peut_retablir(self) -> bool:
        return not self._retablissables.est_vide()

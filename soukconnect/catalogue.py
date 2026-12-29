
"""Catalogue des produits : indexation rapide par SKU."""

from __future__ import annotations

from collections import defaultdict
from collections.abc import Iterator

from soukconnect.exceptions import SoukConnectError
from soukconnect.produit import Produit


class ProduitIntrouvableError(SoukConnectError):
    """Le produit demandé n'existe pas dans le catalogue."""


class Catalogue:
    """Catalogue permettant de retrouver rapidement les produits par SKU."""

    def __init__(self) -> None:
        self._par_sku: dict[str, Produit] = {}
        self._par_cooperative: defaultdict[str, list[Produit]] = defaultdict(list)

    def ajouter(self, produit: Produit) -> None:
        """Ajoute un produit au catalogue."""
        if produit.sku in self._par_sku:
            raise ValueError(f"Le SKU {produit.sku} existe déjà.")

        self._par_sku[produit.sku] = produit

        if produit.cooperative is not None:
            self._par_cooperative[produit.cooperative.nom].append(produit)

    def trouver(self, sku: str) -> Produit:
        """Recherche un produit par son SKU."""
        try:
            return self._par_sku[sku]
        except KeyError:
            raise ProduitIntrouvableError(
                f"Aucun produit trouvé pour le SKU {sku}."
            ) from None

    def rechercher_lineaire(self, sku: str) -> Produit | None:
        """Recherche un produit en parcourant tous les produits."""
        for produit in self._par_sku.values():
            if produit.sku == sku:
                return produit

        return None

    def retirer(self, sku: str) -> Produit:
        """Retire un produit du catalogue et le renvoie."""
        produit = self.trouver(sku)
        del self._par_sku[sku]

        if produit.cooperative is not None:
            produits = self._par_cooperative[produit.cooperative.nom]
            produits.remove(produit)

            if not produits:
                del self._par_cooperative[produit.cooperative.nom]

        return produit

    def par_cooperative(self, nom: str) -> list[Produit]:
        """Renvoie les produits d'une coopérative."""
        return list(self._par_cooperative.get(nom, []))

    def __contains__(self, sku: object) -> bool:
        return sku in self._par_sku

    def __len__(self) -> int:
        return len(self._par_sku)

    def __iter__(self) -> Iterator[Produit]:
        return iter(self._par_sku.values())


# Alias conservé pour compatibilité avec les tests.
ProduitIntrouvable = ProduitIntrouvableError


"""Arbre binaire de recherche (ABR) des produits, ordonné par prix."""

from __future__ import annotations

from decimal import Decimal

from soukconnect.produit import Produit


class _Noeud:
    """Un nœud contient un prix et les produits ayant ce prix."""

    __slots__ = ("droite", "gauche", "prix", "produits")

    def __init__(self, produit: Produit):
        self.prix = produit.prix
        self.produits = [produit]
        self.gauche: _Noeud | None = None
        self.droite: _Noeud | None = None


class ArbrePrix:
    """Arbre binaire de recherche ordonné par prix."""

    def __init__(self) -> None:
        self._racine: _Noeud | None = None
        self._taille = 0

    def inserer(self, produit: Produit) -> None:
        """Insérer un produit selon son prix."""
        self._taille += 1

        if self._racine is None:
            self._racine = _Noeud(produit)
            return

        noeud = self._racine

        while True:
            if produit.prix == noeud.prix:
                noeud.produits.append(produit)
                return

            if produit.prix < noeud.prix:
                if noeud.gauche is None:
                    noeud.gauche = _Noeud(produit)
                    return
                noeud = noeud.gauche
            else:
                if noeud.droite is None:
                    noeud.droite = _Noeud(produit)
                    return
                noeud = noeud.droite

    def rechercher_intervalle(
        self,
        prix_min: Decimal,
        prix_max: Decimal,
    ) -> list[Produit]:
        """Trouver les produits dans une fourchette de prix, triés."""
        resultat: list[Produit] = []
        pile: list[_Noeud] = []
        noeud = self._racine

        while pile or noeud is not None:
            while noeud is not None:
                if noeud.prix >= prix_min:
                    pile.append(noeud)
                    noeud = noeud.gauche
                else:
                    noeud = noeud.droite

            if not pile:
                break

            noeud = pile.pop()

            if noeud.prix > prix_max:
                break

            resultat.extend(noeud.produits)
            noeud = noeud.droite

        return resultat

    def minimum(self) -> Decimal | None:
        """Retourner le plus petit prix."""
        if self._racine is None:
            return None

        noeud = self._racine

        while noeud.gauche is not None:
            noeud = noeud.gauche

        return noeud.prix

    def maximum(self) -> Decimal | None:
        """Retourner le plus grand prix."""
        if self._racine is None:
            return None

        noeud = self._racine

        while noeud.droite is not None:
            noeud = noeud.droite

        return noeud.prix

    def hauteur(self) -> int:
        """Calculer la hauteur sans récursion."""
        if self._racine is None:
            return 0

        file = [(self._racine, 1)]
        hauteur_max = 0

        while file:
            noeud, niveau = file.pop()
            hauteur_max = max(hauteur_max, niveau)

            if noeud.gauche is not None:
                file.append((noeud.gauche, niveau + 1))

            if noeud.droite is not None:
                file.append((noeud.droite, niveau + 1))

        return hauteur_max

    def __len__(self) -> int:
        return self._taille


def filtrer_lineaire(
    produits: list[Produit],
    prix_min: Decimal,
    prix_max: Decimal,
) -> list[Produit]:
    """Filtrer une liste de produits puis trier par prix."""
    trouves = [
        produit
        for produit in produits
        if prix_min <= produit.prix <= prix_max
    ]

    return sorted(trouves, key=lambda produit: produit.prix)

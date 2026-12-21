
"""Modèle des produits vendus par une coopérative."""

from __future__ import annotations

import re
from abc import ABC, abstractmethod
from decimal import Decimal
from typing import TYPE_CHECKING

from soukconnect.exceptions import QuantiteInvalideError, StockInsuffisantError
from soukconnect.outils import arrondir

if TYPE_CHECKING:
    from soukconnect.cooperative import Cooperative

MOTIF_SKU = re.compile(r"^[A-Z]{3}-[0-9]{2,4}$")
DELAI_EXPEDITION_JOURS = 3


def verifier_quantite(quantite: int) -> None:
    """Refuse toute quantité qui n'est pas un entier strictement positif."""
    if isinstance(quantite, bool) or not isinstance(quantite, int) or quantite <= 0:
        raise QuantiteInvalideError(f"Quantité invalide : {quantite!r}")


class Produit(ABC):
    """Classe abstraite représentant un produit du catalogue."""

    def __init__(
        self,
        sku: str,
        nom: str,
        prix: Decimal,
        cooperative: Cooperative | None = None,
    ):
        if not MOTIF_SKU.match(sku):
            raise ValueError(f"SKU invalide : {sku!r} (attendu : ABC-123)")

        self._sku = sku
        self.nom = nom
        self.prix = prix
        self._cooperative = cooperative

    @property
    def sku(self) -> str:
        return self._sku

    @property
    def nom(self) -> str:
        return self._nom

    @nom.setter
    def nom(self, valeur: str) -> None:
        if not valeur or not valeur.strip():
            raise ValueError("Le nom du produit est obligatoire")
        self._nom = valeur.strip()

    @property
    def prix(self) -> Decimal:
        return self._prix

    @prix.setter
    def prix(self, valeur: Decimal) -> None:
        if not isinstance(valeur, Decimal):
            raise TypeError(
                "Le prix doit être un Decimal, par exemple Decimal('149.90')"
            )
        if valeur <= 0:
            raise ValueError("Le prix doit être strictement positif")
        self._prix = arrondir(valeur)

    @property
    def cooperative(self) -> Cooperative | None:
        return self._cooperative

    @property
    @abstractmethod
    def poids_kg(self) -> Decimal:
        """Poids du produit en kilogrammes."""

    @abstractmethod
    def delai_livraison_jours(self) -> int:
        """Délai de livraison du produit en jours."""

    def est_disponible(self, quantite: int = 1) -> bool:
        """Par défaut, le produit est disponible."""
        return True

    def verifier_disponibilite(self, quantite: int) -> None:
        if not self.est_disponible(quantite):
            raise StockInsuffisantError(self._sku, quantite, 0)

    def reserver(self, quantite: int) -> None:
        verifier_quantite(quantite)
        self.verifier_disponibilite(quantite)

    def liberer(self, quantite: int) -> None:
        verifier_quantite(quantite)

    def valeur_stock(self) -> Decimal:
        """Valeur du stock du produit."""
        return Decimal("0")

    def __eq__(self, autre: object) -> bool:
        return isinstance(autre, Produit) and self._sku == autre._sku

    def __hash__(self) -> int:
        return hash(self._sku)

    def __repr__(self) -> str:
        return (
            f"{type(self).__name__}(sku={self._sku!r}, nom={self._nom!r}, "
            f"prix=Decimal('{self._prix}'))"
        )


class ProduitEnStock(Produit):
    """Produit physique disponible dans un stock."""

    def __init__(
        self,
        sku: str,
        nom: str,
        prix: Decimal,
        stock: int = 0,
        cooperative: Cooperative | None = None,
        *,
        poids_kg: Decimal = Decimal("1"),
    ):
        super().__init__(sku, nom, prix, cooperative)

        if isinstance(stock, bool) or not isinstance(stock, int) or stock < 0:
            raise ValueError("Le stock initial doit être un entier positif ou nul")

        if not isinstance(poids_kg, Decimal) or poids_kg <= 0:
            raise ValueError("Le poids doit être un Decimal strictement positif")

        self._stock = stock
        self._poids_kg = poids_kg

    @property
    def stock(self) -> int:
        return self._stock

    @property
    def poids_kg(self) -> Decimal:
        return self._poids_kg

    def delai_livraison_jours(self) -> int:
        return DELAI_EXPEDITION_JOURS

    def est_disponible(self, quantite: int = 1) -> bool:
        return quantite <= self._stock

    def verifier_disponibilite(self, quantite: int) -> None:
        if not self.est_disponible(quantite):
            raise StockInsuffisantError(self._sku, quantite, self._stock)

    def reserver(self, quantite: int) -> None:
        super().reserver(quantite)
        self._stock -= quantite

    def liberer(self, quantite: int) -> None:
        super().liberer(quantite)
        self._stock += quantite

    def reapprovisionner(self, quantite: int) -> None:
        verifier_quantite(quantite)
        self._stock += quantite

    def valeur_stock(self) -> Decimal:
        return arrondir(self._prix * self._stock)

    def __repr__(self) -> str:
        return (
            f"{type(self).__name__}(sku={self._sku!r}, nom={self._nom!r}, "
            f"prix=Decimal('{self._prix}'), stock={self._stock})"
        )


class ProduitSurMesure(Produit):
    """Produit fabriqué à la demande du client."""

    def __init__(
        self,
        sku: str,
        nom: str,
        prix: Decimal,
        delai_fabrication_jours: int,
        poids_kg: Decimal,
        cooperative: Cooperative | None = None,
    ):
        super().__init__(sku, nom, prix, cooperative)

        if (
            isinstance(delai_fabrication_jours, bool)
            or not isinstance(delai_fabrication_jours, int)
            or delai_fabrication_jours < 1
        ):
            raise ValueError("Le délai de fabrication doit être d'au moins un jour")

        if not isinstance(poids_kg, Decimal) or poids_kg <= 0:
            raise ValueError("Le poids doit être un Decimal strictement positif")

        self._delai_fabrication_jours = delai_fabrication_jours
        self._poids_kg = poids_kg

    @property
    def poids_kg(self) -> Decimal:
        return self._poids_kg

    def delai_livraison_jours(self) -> int:
        return self._delai_fabrication_jours + DELAI_EXPEDITION_JOURS


class ProduitNumerique(Produit):
    """Produit numérique livré sans transport physique."""

    @property
    def poids_kg(self) -> Decimal:
        return Decimal("0")

    def delai_livraison_jours(self) -> int:
        return 0

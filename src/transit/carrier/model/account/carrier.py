# src/transit/carrier/model/Account/carrier.py

"""
Module: transit.carrier.model.Account.carrier
Author: Banji Lawal
Created: 2026-04-03
version: 0.0.2
"""

from __future__ import annotations

from typing import Generic, Optional, TypeVar, cast

from domain import Account, AccountBlueprint
from transit import AccountBlueprintExtractor, ModelCarrier

T = TypeVar("T", bound="Account")


class AccountCarrier(ModelCarrier[T], Generic[T]):
    """
    Role:
        -   Boundary Carrier Interface

    Responsibilities:
        1.  Transport a hydrated Account or its Blueprint.

    Attributes:
        model: Optional[T]
        blueprint: Optional[AccountBlueprint[T]]

    Provides:
        -   def extract_blueprint() -> Optional[AccountBlueprint]

    Super Class:
        ModelCarrier
    """
    _extractor: AccountBlueprintExtractor
    _concrete: Optional[T]
    _blueprint: Optional[AccountBlueprint[T]]
    
    def __init__(
            self,
            concrete: Optional[T] | None = None,
            blueprint: Optional[AccountBlueprint[T]] | None = None,
            extractor: Optional[AccountBlueprintExtractor] | None = None,
    ):
        """
        Args:
            concrete: Optional[T]
            blueprint: Optional[AccountBlueprint[T]]
            extractor: Optional[AccountBlueprintExtractor]
        """
        super().__init__()
        self._concrete = concrete
        self._blueprint = blueprint
        self._extractor = extractor or AccountBlueprintExtractor()
    
    @property
    def entity(self) -> Optional[T | AccountBlueprint[T]]:
        if self.is_empty:
            return None
        if self.has_concrete_item:
            return self._concrete
        return self._blueprint
    
    @property
    def has_concrete_item(self) -> bool:
        return (
                self._concrete is not None and
                self._blueprint is None and
                isinstance(self._concrete, Account)
        )
    
    @property
    def has_blueprint(self) -> bool:
        return (
                self._concrete is None and
                self._blueprint is not None and
                isinstance(self._blueprint, AccountBlueprint)
        )
    
    def extract_blueprint(self) -> Optional[AccountBlueprint[T]]:
        if self.is_empty:
            return None
        if self.has_blueprint:
            return self._blueprint
        model = cast(Account, self._concrete)
        return self._extractor.execute(model)
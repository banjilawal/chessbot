# src/transit/carrier/model/rank/carrier.py

"""
Module: transit.carrier.model.rank.carrier
Author: Banji Lawal
Created: 2026-04-03
version: 0.0.2
"""

from __future__ import annotations

from typing import Optional, cast

from domain import Bishop, BishopBlueprint, Rank
from transit import RankCarrier


class BishopCarrier(RankCarrier[Bishop]):
    """
    Role:
        -   Boundary Carrier Interface

    Responsibilities:
        1.  Transport a hydrated Bishop or its Blueprint.

    Attributes:
        size: int
        is_empty: bool
        is_not_consistent: bool
        has_model: bool
        has_blueprint: bool
        entity: [Rank|BishopBlueprint]

    Provides:
        -   def extract_blueprint() -> Optional[BishopBlueprint]

    Super Class:
        ModelCarrier
    """
    
    _model: Optional[Bishop]
    _blueprint: Optional[BishopBlueprint]
    
    def __init__(
            self,
            model: Optional[Bishop] | None = None,
            blueprint: Optional[BishopBlueprint] | None = None,
    ):
        """
        Args:
            model: Optional[Rank]
            blueprint: Optional[BishopBlueprint]
        """
        super().__init__()
        self._model = model
        self._blueprint = blueprint
    
    @property
    def entity(self) -> Optional[Rank|BishopBlueprint]:
        if self.is_empty:
            return None
        if self.has_concrete_item:
            return self._model
        return self._blueprint
    
    @property
    def has_concrete_item(self) -> bool:
        return (
                self._model is not None and
                self._blueprint is None and
                isinstance(self._model, Rank)
        )
    
    @property
    def has_blueprint(self) -> bool:
        return (
                not self.has_concrete_item and
                isinstance(self._blueprint, BishopBlueprint)
        )
    
    @property
    def size(self) -> int:
        return len([self._model, self._blueprint])
    
    @property
    def is_empty(self) -> bool:
        return self.size == 0
    
    @property
    def is_not_consistent(self) -> bool:
        return self.size > 1
    
    def extract_blueprint(self) -> Optional[BishopBlueprint]:
        if self.is_empty: return None
        if self.has_blueprint: return self._blueprint
        
        model = cast(Bishop, self._model)
        return BishopBlueprint(
            persona=model.persona,
        )

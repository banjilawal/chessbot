# src/transit/carrier/model/square/carrier.py

"""
Module: transit.carrier.model.square.carrier
Author: Banji Lawal
Created: 2026-04-03
version: 0.0.2
"""

from __future__ import annotations

from typing import Optional, cast

from domain import HomeSquare, Square, SquareBlueprint
from transit import ModelCarrier


class SquareCarrier(ModelCarrier[Square]):
    """
    Role:
        -   Boundary Carrier Interface

    Responsibilities:
        1.  Transport a hydrated Square or its Blueprint.

    Attributes:
        size: int
        is_empty: bool
        is_not_consistent: bool
        has_model: bool
        has_blueprint: bool
        entity: [Square|SquareBlueprint]

    Provides:
        -   def extract_blueprint() -> Optional[SquareBlueprint]

    Super Class:
        ModelCarrier
    """
    def __init__(
            self,
            model: Optional[Square] | None = None,
            blueprint: Optional[SquareBlueprint] | None = None,
    ):
        """
        Args:
            model: Optional[Square]
            blueprint: Optional[SquareBlueprint]
        """
        super().__init__()
        self._model = model
        self._blueprint = blueprint
    
    @property
    def entity(self) -> Optional[Square | SquareBlueprint]:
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
                isinstance(self._model, Square)
        )
    
    @property
    def has_blueprint(self) -> bool:
        return (
                not self.has_concrete_item and
                isinstance(self._blueprint, SquareBlueprint)
        )
    

    def extract_blueprint(self) -> Optional[SquareBlueprint]:
        if self.is_empty: return None
        if self.has_blueprint: return self._blueprint
        model = cast(Square, self._model)
        return SquareBlueprint(
            id=model.id,
            name=model.name,
            board=model.board,
            coord=model.coord,
            occupant=model.occupant,
            validation_state=model.state,
        )


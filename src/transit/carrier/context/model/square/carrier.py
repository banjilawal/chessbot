# src/transit/carrier/context/model/square/carrier.py

"""
Module: transit.carrier.context.model.square.carrier
Author: Banji Lawal
Created: 2026-04-03
version: 0.0.2
"""

from __future__ import annotations

from typing import Optional, cast

from domain import SquareContext, SquareContextBlueprint
from transit import ModelContextCarrier


class SquareContextCarrier(ModelContextCarrier[SquareContext]):
    """
    Role:
        - Boundary Carrier Interface

    Responsibilities:
        1.  Transport a hydrated SquareContext or its Blueprint.

    Attributes:
        size: int
        is_empty: bool
        is_not_consistent: bool
        has_model: bool
        has_blueprint: bool
        entity: [Square|SquareContextBlueprint]

    Provides:
        -   def extract_blueprint() -> Optional[SquareContextBlueprint]

    Super Class:
        ModelContextCarrier
    """
    
    _model: Optional[SquareContext]
    _blueprint: Optional[SquareContextBlueprint]
    
    def __init__(
            self,
            model: Optional[SquareContext] | None = None,
            blueprint: Optional[SquareContextBlueprint] | None = None,
    ):
        """
        Args:
            model: Optional[SquareContext]
            blueprint: Optional[SquareContextBlueprint]
        """
        super().__init__()
        self._model = model
        self._blueprint = blueprint
    
    @property
    def entity(self) -> Optional[SquareContext | SquareContextBlueprint]:
        if self.is_empty:
            return None
        if self.has_model:
            return self._model
        return self._blueprint
    
    @property
    def has_model(self) -> bool:
        return (
                self._model is not None and
                self._blueprint is None and
                isinstance(self._model, SquareContext)
        )
    
    @property
    def has_blueprint(self) -> bool:
        return (
                self._model is None and
                self._blueprint is not None and
                isinstance(self._blueprint, SquareContextBlueprint)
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
    
    def extract_blueprint(self) -> Optional[SquareContextBlueprint]:
        if self.is_empty: return None
        if self.has_blueprint: return self._blueprint

        model = cast(SquareContext, self._model)
        return SquareContextBlueprint(
            id=model.id,
            name=model.name,
            board=model.board,
            coord=model.coord,
            occupant=model.occupant,
            square_type=model.square_type,
        )


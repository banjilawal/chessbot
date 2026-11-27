# src/transit/carrier/context/model/arena/carrier.py

"""
Module: transit.carrier.context.model.arena.carrier
Author: Banji Lawal
Created: 2026-04-03
version: 0.0.2
"""

from __future__ import annotations

from typing import Optional, cast

from domain import ArenaContext, ArenaContextBlueprint
from transit import ModelContextCarrier


class ArenaContextCarrier(ModelContextCarrier[ArenaContext]):
    """
    Role:
        - Boundary Carrier Interface

    Responsibilities:
        1.  Transport a hydrated ArenaContext or its Blueprint.

    Attributes:
        size: int
        is_empty: bool
        is_not_consistent: bool
        has_model: bool
        has_blueprint: bool
        entity: [ArenaContext | ArenaContextBlueprint]

    Provides:
        -   def extract_blueprint() -> Optional[ArenaContextBlueprint]

    Super Class:
        ModelContextCarrier
    """
    
    _model: Optional[ArenaContext]
    _blueprint: Optional[ArenaContextBlueprint]
    
    def __init__(
            self,
            model: Optional[ArenaContext] | None = None,
            blueprint: Optional[ArenaContextBlueprint] | None = None,
    ):
        """
        Args:
            model: Optional[ArenaContext]
            blueprint: Optional[ArenaContextBlueprint]
        """
        super().__init__()
        self._model = model
        self._blueprint = blueprint
    
    @property
    def entity(self) -> Optional[ArenaContext | ArenaContextBlueprint]:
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
                isinstance(self._model, ArenaContext)
        )
    
    @property
    def has_blueprint(self) -> bool:
        return (
                self._model is None and
                self._blueprint is not None and
                isinstance(self._blueprint, ArenaContextBlueprint)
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
    
    def extract_blueprint(self) -> Optional[ArenaContextBlueprint]:
        if self.is_empty: return None
        if self.has_blueprint: return self._blueprint
        
        model = cast(ArenaContext, self._model)
        return ArenaContextBlueprint(
            id=model.id,
            game=model.game,
            board=model.board,
            player=model.player,
        )


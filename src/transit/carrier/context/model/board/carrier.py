# src/transit/carrier/context/model/board/carrier.py

"""
Module: transit.carrier.context.model.board.carrier
Author: Banji Lawal
Created: 2026-04-03
version: 0.0.2
"""

from __future__ import annotations

from typing import Optional, cast

from domain import BoardContext, BoardContextBlueprint
from transit import ModelContextCarrier


class BoardContextCarrier(ModelContextCarrier[BoardContext]):
    """
    Role:
        - Boundary Carrier Interface

    Responsibilities:
        1.  Transport a hydrated BoardContext or its Blueprint.

    Attributes:
        size: int
        is_empty: bool
        is_not_consistent: bool
        has_model: bool
        has_blueprint: bool
        entity: [Board|BoardContextBlueprint]

    Provides:
        -   def extract_blueprint() -> Optional[BoardContextBlueprint]

    Super Class:
        ModelContextCarrier
    """
    
    _model: Optional[BoardContext]
    _blueprint: Optional[BoardContextBlueprint]
    
    def __init__(
            self,
            model: Optional[BoardContext] | None = None,
            blueprint: Optional[BoardContextBlueprint] | None = None,
    ):
        """
        Args:
            model: Optional[BoardContext]
            blueprint: Optional[BoardContextBlueprint]
        """
        super().__init__()
        self._model = model
        self._blueprint = blueprint
    
    @property
    def entity(self) -> Optional[BoardContext | BoardContextBlueprint]:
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
                isinstance(self._model, BoardContext)
        )
    
    @property
    def has_blueprint(self) -> bool:
        return (
                self._model is None and
                self._blueprint is not None and
                isinstance(self._blueprint, BoardContextBlueprint)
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
    
    def extract_blueprint(self) -> Optional[BoardContextBlueprint]:
        if self.is_empty: return None
        if self.has_blueprint: return self._blueprint
        
        model = cast(BoardContext, self._model)
        return BoardContextBlueprint(
            id=model.id,
            arena=model.arena,
            validation_state=model.state,
        )


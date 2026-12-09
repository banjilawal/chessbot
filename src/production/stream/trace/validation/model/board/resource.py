# src/production/stream/trace/validation/model/board/resource.py

"""
Module: production.stream.trace.validation.model.board.resource
Author: Banji Lawal
Created: 2026-04-03
version: 0.0.2
"""

from __future__ import annotations

from typing import Optional, cast

from domain import Board, BoardBlueprint
from production import ModelValidationTrace
from transit import BoardCarrier


class BoardConsumable(ModelValidationTrace[Board]):
    """
    Role
        - Data Holder

    Responsibilities:
        1.  Persist Blueprint and Carrier data for BoardValidator.

    Attributes:
        carrier: BoardCarrier
        blueprint: Optional[BoardBlueprint]

    Provides:

    Super Class:
        ModelConsumable
    """

    def __init__(
            self,
            reference: BoardCarrier,
            blueprint: Optional[BoardBlueprint] | None = None,
    ):
        """
        Args:
            reference: BoardCarrier
            blueprint: Optional[Blueprint[Board]]
        """
        super().__init__(reference=reference, blueprint=blueprint)
        
    @property
    def reference(self) -> BoardCarrier:
        return cast(BoardCarrier, super().reference)
    
    @property
    def blueprint(self) -> Optional[BoardBlueprint]:
        return cast(BoardBlueprint, super().blueprint)
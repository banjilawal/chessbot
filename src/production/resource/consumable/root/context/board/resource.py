# src/production/resource/root/context/board/resource.py

"""
Module: production.resource.root.context.board.resource
Author: Banji Lawal
Created: 2026-04-03
version: 0.0.2
"""

from __future__ import annotations

from typing import Optional, cast

from domain import BoardContext
from production import ContextConsumable
from transit import BoardContextCarrier


class BoardContextConsumable(ContextConsumable[BoardContext]):
    """
    Role
        - Data Holder

    Responsibilities:
        1.  Persist ContextBlueprint and ContextCarrier data for BoardValidator.

    Attributes:
        contextCarrier: BoardContextCarrier
        blueprint: Optional[BoardContextBlueprint]

    Provides:

    Super Class:
        ContextConsumable
    """

    def __init__(
            self,
            reference: BoardContextCarrier,
            blueprint: Optional[BoardContextBlueprint] | None = None,
    ):
        """
        Args:
            reference: BoardContextCarrier
            blueprint: Optional[ContextBlueprint[Board]]
        """
        super().__init__(reference=reference, blueprint=blueprint)
        
    @property
    def reference(self) -> BoardContextCarrier:
        return cast(BoardContextCarrier, super().reference)
    
    @property
    def blueprint(self) -> Optional[BoardContextBlueprint]:
        return cast(BoardContextBlueprint, super().blueprint)
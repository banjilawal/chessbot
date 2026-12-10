# src/trace/validation/model/game/trace.py

"""
Module: trace.validation.model.game.trace
Author: Banji Lawal
Created: 2026-04-03
version: 0.0.2
"""

from __future__ import annotations

from typing import Optional, cast

from domain import Game, GameBlueprint
from trace import ModelValidationTrace
from transit import GameCarrier


class GameValidationTrace(ModelValidationTrace[Game]):
    """
    Role
        - Data Holder

    Responsibilities:
        1.  Persist Blueprint and Carrier data for GameValidator.

    Attributes:
        carrier: GameCarrier
        blueprint: Optional[GameBlueprint]

    Provides:

    Super Class:
        ModelValidationTrace
    """

    def __init__(
            self,
            reference: GameCarrier,
            blueprint: Optional[GameBlueprint] | None = None,
    ):
        """
        Args:
            reference: GameCarrier
            blueprint: Optional[Blueprint[Game]]
        """
        super().__init__(reference=reference, blueprint=blueprint)
        
    @property
    def reference(self) -> GameCarrier:
        return cast(GameCarrier, super().reference)
    
    @property
    def blueprint(self) -> Optional[GameBlueprint]:
        return cast(GameBlueprint, super().blueprint)
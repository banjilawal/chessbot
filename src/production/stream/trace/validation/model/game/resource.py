# src/production/stream/trace/validation/model/game/resource.py

"""
Module: production.stream.trace.validation.model.game.resource
Author: Banji Lawal
Created: 2026-04-03
version: 0.0.2
"""

from __future__ import annotations

from typing import Optional, cast

from domain import Game, GameBlueprint
from production import ModelValidationTrace
from transit import GameCarrier


class GameConsumable(ModelValidationTrace[Game]):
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
        ModelConsumable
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
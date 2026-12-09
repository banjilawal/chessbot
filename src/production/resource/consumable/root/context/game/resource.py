# src/production/resource/root/context/game/resource.py

"""
Module: production.resource.root.context.game.resource
Author: Banji Lawal
Created: 2026-04-03
version: 0.0.2
"""

from __future__ import annotations

from typing import Optional, cast

from domain import GameContext, GameContextBlueprint
from production import ContextConsumable
from transit import GameContextCarrier


class GameContextConsumable(ContextConsumable[GameContext]):
    """
    Role
        - Data Holder

    Responsibilities:
        1.  Persist ContextBlueprint and ContextCarrier data for GameValidator.

    Attributes:
        contextCarrier: GameContextCarrier
        blueprint: Optional[GameContextBlueprint]

    Provides:

    Super Class:
        ContextConsumable
    """

    def __init__(
            self,
            reference: GameContextCarrier,
            blueprint: Optional[GameContextBlueprint] | None = None,
    ):
        """
        Args:
            reference: GameContextCarrier
            blueprint: Optional[ContextBlueprint[Game]]
        """
        super().__init__(reference=reference, blueprint=blueprint)
        
    @property
    def reference(self) -> GameContextCarrier:
        return cast(GameContextCarrier, super().reference)
    
    @property
    def blueprint(self) -> Optional[GameContextBlueprint]:
        return cast(GameContextBlueprint, super().blueprint)
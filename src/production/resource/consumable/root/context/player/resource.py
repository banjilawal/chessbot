# src/production/resource/root/context/player/resource.py

"""
Module: production.resource.root.context.player.resource
Author: Banji Lawal
Created: 2026-04-03
version: 0.0.2
"""

from __future__ import annotations

from typing import Optional, cast


from domain import PlayerContext, PlayerContextBlueprint
from production import ContextConsumable
from transit import PlayerContextCarrier


class PlayerContextConsumable(ContextConsumable[PlayerContext]):
    """
    Role
        - Data Holder

    Responsibilities:
        1.  Persist ContextBlueprint and ContextCarrier data for PlayerValidator.

    Attributes:
        contextCarrier: PlayerContextCarrier
        blueprint: Optional[PlayerContextBlueprint]

    Provides:

    Super Class:
        ContextConsumable
    """

    def __init__(
            self,
            reference: PlayerContextCarrier,
            blueprint: Optional[PlayerContextBlueprint] | None = None,
    ):
        """
        Args:
            reference: ContextCarrier[Player]
            blueprint: Optional[ContextBlueprint[Player]]
        """
        super().__init__(reference=reference, blueprint=blueprint)
        
    @property
    def reference(self) -> PlayerContextCarrier:
        return cast(PlayerContextCarrier, super().reference)
    
    @property
    def blueprint(self) -> Optional[PlayerContextBlueprint]:
        return cast(PlayerContextBlueprint, super().blueprint)
# src/production/stream/trace/struct/binder/player/resource.py

"""
Module: production.stream.trace.struct.binder.player.resource
Author: Banji Lawal
Created: 2026-04-03
version: 0.0.2
"""

from __future__ import annotations

from typing import Optional, cast

from domain import PlayerBinder, PlayerBinderBlueprint
from production import BinderValidationTrace
from transit import PlayerBinderCarrier


class PlayerBinderTrace(BinderValidationTrace[PlayerBinder]):
    """
    Role
        - Data Holder

    Responsibilities:
        1.  Persist Blueprint and Carrier data for PlayerBinderValidator.

    Attributes:
        carrier: PlayerBinderCarrier
        blueprint: Optional[PlayerBinderBlueprint]

    Provides:

    Super Class:
        BinderConsumable
    """

    def __init__(
            self,
            reference: PlayerBinderCarrier,
            blueprint: Optional[PlayerBinderBlueprint] | None = None,
    ):
        """
        Args:
            reference: PlayerBinderCarrier
            blueprint: Optional[PlayerBinderBlueprint]
        """
        super().__init__(reference=reference, blueprint=blueprint)
        
    @property
    def reference(self) -> PlayerBinderCarrier:
        return cast(PlayerBinderCarrier, super().reference)
    
    @property
    def blueprint(self) -> Optional[PlayerBinderBlueprint]:
        return cast(PlayerBinderBlueprint, super().blueprint)
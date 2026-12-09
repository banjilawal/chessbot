# src/production/resource/root/context/arena/resource.py

"""
Module: production.resource.root.context.arena.resource
Author: Banji Lawal
Created: 2026-04-03
version: 0.0.2
"""

from __future__ import annotations

from typing import Optional, cast

from domain import ArenaContext
from production import ContextConsumable


class ArenaContextConsumable(ContextConsumable[ArenaContext]):
    """
    Role
        - Data Holder

    Responsibilities:
        1.  Persist ContextBlueprint and ContextCarrier data for ArenaValidator.

    Attributes:
        contextCarrier: ArenaContextCarrier
        blueprint: Optional[ArenaContextBlueprint]

    Provides:

    Super Class:
        ContextConsumable
    """

    def __init__(
            self,
            reference: ArenaContextCarrier,
            blueprint: Optional[ArenaContextBlueprint] | None = None,
    ):
        """
        Args:
            reference: ArenaContextCarrier
            blueprint: Optional[ContextBlueprint[Arena]]
        """
        super().__init__(reference=reference, blueprint=blueprint)
        
    @property
    def reference(self) -> ArenaContextCarrier:
        return cast(ArenaContextCarrier, super().reference)
    
    @property
    def blueprint(self) -> Optional[ArenaContextBlueprint]:
        return cast(ArenaContextBlueprint, super().blueprint)
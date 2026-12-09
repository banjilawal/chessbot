# src/production/stream/trace/validation/model/arena/resource.py

"""
Module: production.stream.trace.validation.model.arena.resource
Author: Banji Lawal
Created: 2026-04-03
version: 0.0.2
"""

from __future__ import annotations

from typing import Optional, cast

from domain import Arena, ArenaBlueprint
from production import ModelValidationTrace
from transit import ArenaCarrier


class ArenaConsumable(ModelValidationTrace[Arena]):
    """
    Role
        - Data Holder

    Responsibilities:
        1.  Persist Blueprint and Carrier data for ArenaValidator.

    Attributes:
        carrier: ArenaCarrier
        blueprint: Optional[ArenaBlueprint]

    Provides:

    Super Class:
        ModelConsumable
    """

    def __init__(
            self,
            reference: ArenaCarrier,
            blueprint: Optional[ArenaBlueprint] | None = None,
    ):
        """
        Args:
            reference: ArenaCarrier
            blueprint: Optional[Blueprint[Arena]]
        """
        super().__init__(reference=reference, blueprint=blueprint)
        
    @property
    def reference(self) -> ArenaCarrier:
        return cast(ArenaCarrier, super().reference)
    
    @property
    def blueprint(self) -> Optional[ArenaBlueprint]:
        return cast(ArenaBlueprint, super().blueprint)
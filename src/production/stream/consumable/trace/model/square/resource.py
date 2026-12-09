# src/production/stream/consumable/trace/model/square/resource.py

"""
Module: production.stream.consumable.trace.model.square.resource
Author: Banji Lawal
Created: 2026-04-03
version: 0.0.2
"""

from __future__ import annotations

from typing import Optional, cast

from domain import Square, SquareBlueprint
from production import ModelTrace
from transit import SquareCarrier


class SquareTrace(ModelTrace[Square]):
    """
    Role
        - Data Holder

    Responsibilities:
        1.  Persist Blueprint and Carrier data for SquareValidator.

    Attributes:
        carrier: SquareCarrier
        blueprint: Optional[SquareBlueprint]

    Provides:

    Super Class:
        ModelConsumable
    """

    def __init__(
            self,
            reference: SquareCarrier,
            blueprint: Optional[SquareBlueprint] | None = None,
    ):
        """
        Args:
            reference: SquareCarrier
            blueprint: Optional[SquareBlueprint]
        """
        super().__init__(reference=reference, blueprint=blueprint)
        
    @property
    def reference(self) -> SquareCarrier:
        return cast(SquareCarrier, super().reference)
    
    @property
    def blueprint(self) -> Optional[SquareBlueprint]:
        return cast(SquareBlueprint, super().blueprint)
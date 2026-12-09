# src/production/stream/trace/validation/model/vector/resource.py

"""
Module: production.stream.trace.validation.model.vector.resource
Author: Banji Lawal
Created: 2026-04-03
version: 0.0.2
"""

from __future__ import annotations

from typing import Optional, cast

from domain import Vector, VectorBlueprint
from production import ModelValidationTrace
from transit import VectorCarrier


class VectorConsumable(ModelValidationTrace[Vector]):
    """
    Role
        - Data Holder

    Responsibilities:
        1.  Persist Blueprint and Carrier data for VectorValidator.

    Attributes:
        carrier: VectorCarrier
        blueprint: Optional[VectorBlueprint]

    Provides:

    Super Class:
        ModelConsumable
    """

    def __init__(
            self,
            reference: VectorCarrier,
            blueprint: Optional[VectorBlueprint] | None = None,
    ):
        """
        Args:
            reference: EntityCarrier[Vector]
            blueprint: Optional[Blueprint[Vector]]
        """
        super().__init__(reference=reference, blueprint=blueprint)
        
    @property
    def reference(self) -> VectorCarrier:
        return cast(VectorCarrier, super().reference)
    
    @property
    def blueprint(self) -> Optional[VectorBlueprint]:
        return cast(VectorBlueprint, super().blueprint)
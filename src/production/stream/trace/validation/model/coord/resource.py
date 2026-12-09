# src/production/stream/trace/validation/model/coord/resource.py

"""
Module: production.stream.trace.validation.model.coord.resource
Author: Banji Lawal
Created: 2026-04-03
version: 0.0.2
"""

from __future__ import annotations

from typing import Optional, cast

from domain import Coord, CoordBlueprint
from production import ModelValidationTrace
from transit import CoordCarrier


class CoordConsumable(ModelValidationTrace[Coord]):
    """
    Role
        - Data Holder

    Responsibilities:
        1.  Persist Blueprint and Carrier data for CoordValidator.

    Attributes:
        carrier: CoordCarrier
        blueprint: Optional[CoordBlueprint]

    Provides:

    Super Class:
        ModelConsumable
    """

    def __init__(
            self,
            reference: CoordCarrier,
            blueprint: Optional[CoordBlueprint] | None = None,
    ):
        """
        Args:
            reference: CoordCarrier
            blueprint: Optional[Blueprint[Coord]]
        """
        super().__init__(reference=reference, blueprint=blueprint)
        
    @property
    def reference(self) -> CoordCarrier:
        return cast(CoordCarrier, super().reference)
    
    @property
    def blueprint(self) -> Optional[CoordBlueprint]:
        return cast(CoordBlueprint, super().blueprint)
# src/trace/validation/context/coord/trace.py

"""
Module: trace.validation.context.coord.trace
Author: Banji Lawal
Created: 2026-04-03
version: 0.0.2
"""

from __future__ import annotations

from typing import Optional, cast

from domain import CoordContext
from production import ContextTrace
from transit import CoordContextCarrier


class CoordContextTrace(ContextTrace[CoordContext]):
    """
    Role
        - Data Holder

    Responsibilities:
        1.  Persist ContextBlueprint and ContextCarrier data for CoordValidator.

    Attributes:
        contextCarrier: CoordContextCarrier
        blueprint: Optional[CoordContextBlueprint]

    Provides:

    Super Class:
        ContextValidationTrace
    """

    def __init__(
            self,
            reference: CoordContextCarrier,
            blueprint: Optional[CoordContextBlueprint] | None = None,
    ):
        """
        Args:
            reference: CoordContextCarrier
            blueprint: Optional[ContextBlueprint[Coord]]
        """
        super().__init__(reference=reference, blueprint=blueprint)
        
    @property
    def reference(self) -> CoordContextCarrier:
        return cast(CoordContextCarrier, super().reference)
    
    @property
    def blueprint(self) -> Optional[CoordContextBlueprint]:
        return cast(CoordContextBlueprint, super().blueprint)
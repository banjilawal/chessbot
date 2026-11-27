# src/domain/extract/context/node/vector/extract.py

"""
Module: domain.extract.context.node.vector.extract
Author: Banji Lawal
Created: 2026-04-03
version: 0.0.2
"""

from __future__ import annotations

from typing import Optional, cast

from domain import ContextPrimeExtract, VectorNodeContext, VectorNodeContextBlueprint
from transit import VectorNodeContextCarrier


class VectorNodeContextPrimeExtract(ContextPrimeExtract[VectorNodeContext]):
    """
    Role
        - Data Holder

    Responsibilities:
        1.  Persist ContextBlueprint and ContextCarrier data for VectorNodeValidator.

    Attributes:
        contextCarrier: VectorNodeContextCarrier
        blueprint: Optional[VectorNodeContextBlueprint]

    Provides:

    Super Class:
        ContextPrimeExtract
    """

    def __init__(
            self,
            reference: VectorNodeContextCarrier,
            blueprint: Optional[VectorNodeContextBlueprint] | None = None,
    ):
        """
        Args:
            reference: ContextCarrier[VectorNode]
            blueprint: Optional[ContextBlueprint[VectorNode]]
        """
        super().__init__(reference=reference, blueprint=blueprint)
        
    @property
    def reference(self) -> VectorNodeContextCarrier:
        return cast(VectorNodeContextCarrier, super().reference)
    
    @property
    def blueprint(self) -> Optional[VectorNodeContextBlueprint]:
        return cast(VectorNodeContextBlueprint, super().blueprint)
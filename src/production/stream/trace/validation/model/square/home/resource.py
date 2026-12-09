# src/production/stream/trace/validation/model/square/home/resource.py

"""
Module: production.stream.trace.validation.model.square.home.resource
Author: Banji Lawal
Created: 2026-04-03
version: 0.0.2
"""

from __future__ import annotations

from typing import Optional, cast

from domain import HomeSquare, HomeSquareBlueprint
from production import ModelValidationTrace
from transit import HomeSquareCarrier


class HomeSquareConsumable(ModelValidationTrace[HomeSquare]):
    """
    Role
        - Data Holder

    Responsibilities:
        1.  Persist Blueprint and Carrier data for HomeSquareValidator.

    Attributes:
        carrier: HomeSquareCarrier
        blueprint: Optional[HomeSquareBlueprint]

    Provides:

    Super Class:
        ModelConsumable
    """

    def __init__(
            self,
            reference: HomeSquareCarrier,
            blueprint: Optional[HomeSquareBlueprint] | None = None,
    ):
        """
        Args:
            reference: HomeSquareCarrier
            blueprint: Optional[HomeSquareBlueprint]
        """
        super().__init__(reference=reference, blueprint=blueprint)
        
    @property
    def reference(self) -> HomeSquareCarrier:
        return cast(HomeSquareCarrier, super().reference)
    
    @property
    def blueprint(self) -> Optional[HomeSquareBlueprint]:
        return cast(HomeSquareBlueprint, super().blueprint)
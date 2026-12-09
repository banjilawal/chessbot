# src/production/stream/trace/struct/register/square/resource.py

"""
Module: production.stream.trace.struct.register.square.resource
Author: Banji Lawal
Created: 2026-04-03
version: 0.0.2
"""

from __future__ import annotations

from typing import Optional, cast

from domain import SquareRegister, SquareRegisterBlueprint
from production import RegisterValidationTrace
from transit import SquareRegisterCarrier


class SquareRegisterTrace(RegisterValidationTrace[SquareRegister]):
    """
    Role
        - Data Holder

    Responsibilities:
        1.  Persist Blueprint and Carrier data for SquareRegisterValidator.

    Attributes:
        carrier: SquareRegisterCarrier
        blueprint: Optional[SquareRegisterBlueprint]

    Provides:

    Super Class:
        RegisterConsumable
    """

    def __init__(
            self,
            reference: SquareRegisterCarrier,
            blueprint: Optional[SquareRegisterBlueprint] | None = None,
    ):
        """
        Args:
            reference: SquareRegisterCarrier
            blueprint: Optional[SquareRegisterBlueprint]
        """
        super().__init__(reference=reference, blueprint=blueprint)
        
    @property
    def reference(self) -> SquareRegisterCarrier:
        return cast(SquareRegisterCarrier, super().reference)
    
    @property
    def blueprint(self) -> Optional[SquareRegisterBlueprint]:
        return cast(SquareRegisterBlueprint, super().blueprint)
# src/trace/validation/struct/register/vector/trace.py

"""
Module: trace.validation.struct.register.vector.trace
Author: Banji Lawal
Created: 2026-04-03
version: 0.0.2
"""

from __future__ import annotations

from typing import Optional, cast

from domain import VectorRegister, VectorRegisterBlueprint
from production import RegisterValidationTrace
from transit import VectorRegisterCarrier


class VectorRegisterTrace(RegisterValidationTrace[VectorRegister]):
    """
    Role
        - Data Holder

    Responsibilities:
        1.  Persist Blueprint and Carrier data for VectorRegisterValidator.

    Attributes:
        carrier: VectorRegisterCarrier
        blueprint: Optional[VectorRegisterBlueprint]

    Provides:

    Super Class:
        RegisterValidationTrace
    """

    def __init__(
            self,
            reference: VectorRegisterCarrier,
            blueprint: Optional[VectorRegisterBlueprint] | None = None,
    ):
        """
        Args:
            reference: VectorRegisterCarrier
            blueprint: Optional[VectorRegisterBlueprint]
        """
        super().__init__(reference=reference, blueprint=blueprint)
        
    @property
    def reference(self) -> VectorRegisterCarrier:
        return cast(VectorRegisterCarrier, super().reference)
    
    @property
    def blueprint(self) -> Optional[VectorRegisterBlueprint]:
        return cast(VectorRegisterBlueprint, super().blueprint)
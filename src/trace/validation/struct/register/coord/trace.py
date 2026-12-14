# src/trace/validation/struct/register/coord/trace.py

"""
Module: trace.validation.struct.register.coord.trace
Author: Banji Lawal
Created: 2026-04-03
version: 0.0.2
"""

from __future__ import annotations

from typing import Optional, cast

from domain import CoordRegister, CoordRegisterBlueprint
from production import RegisterValidationTrace
from transit import CoordRegisterCarrier


class CoordRegisterTrace(RegisterValidationTrace[CoordRegister]):
    """
    Role
        - Data Holder

    Responsibilities:
        1.  Persist Blueprint and Carrier data for CoordRegisterValidator.

    Attributes:
        carrier: CoordRegisterCarrier
        blueprint: Optional[CoordRegisterBlueprint]

    Provides:

    Super Class:
        RegisterValidationTrace
    """

    def __init__(
            self,
            reference: CoordRegisterCarrier,
            blueprint: Optional[CoordRegisterBlueprint] | None = None,
    ):
        """
        Args:
            reference: CoordRegisterCarrier
            blueprint: Optional[CoordRegisterBlueprint]
        """
        super().__init__(reference=reference, blueprint=blueprint)
        
    @property
    def reference(self) -> CoordRegisterCarrier:
        return cast(CoordRegisterCarrier, super().reference)
    
    @property
    def blueprint(self) -> Optional[CoordRegisterBlueprint]:
        return cast(CoordRegisterBlueprint, super().blueprint)
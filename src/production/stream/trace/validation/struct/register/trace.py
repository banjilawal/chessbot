# src/production/stream/trace/struct/register/resource.py

"""
Module: production.stream.trace.struct.register.resource
Author: Banji Lawal
Created: 2026-04-03
version: 0.0.2
"""

from __future__ import annotations

from abc import ABC
from typing import Generic, Optional, TypeVar, cast

from domain import Register, RegisterBlueprint
from production import StructValidationTrace
from transit import RegisterCarrier

T = TypeVar("T", bound="Register")

class RegisterValidationTrace(StructValidationTrace[T], ABC, Generic[T]):
    """
    Role
        - Data Holder

    Responsibilities:
        1.  Persist Blueprint and Carrier data for RegisterValidator.

    Attributes:
        carrier: RegisterCarrier
        blueprint: Optional[RegisterBlueprint]

    Provides:

    Super Class:
        StructConsumable
    """

    def __init__(
            self,
            reference: RegisterCarrier[T],
            blueprint: Optional[RegisterBlueprint[T]] | None = None,
    ):
        """
        Args:
            reference: RegisterCarrier[T]
            blueprint: Optional[RegisterBlueprint[T]]
        """
        super().__init__(reference=reference, blueprint=blueprint)
        
    @property
    def reference(self) -> RegisterCarrier[T]:
        return cast(RegisterCarrier, super().reference)
    
    @property
    def blueprint(self) -> Optional[RegisterBlueprint[T]]:
        return cast(RegisterBlueprint, super().blueprint)
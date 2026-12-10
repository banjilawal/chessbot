# src/trace/validation/struct/trace.py

"""
Module: trace.validation.struct.trace
Author: Banji Lawal
Created: 2026-04-03
version: 0.0.2
"""

from __future__ import annotations

from abc import ABC
from typing import Generic, Optional, TypeVar, cast

from domain import Struct, StructBlueprint
from trace import ValidationTrace

from transit import StructCarrier

T = TypeVar("T", bound="Struct")

class StructValidationTrace(ValidationTrace[T], ABC, Generic[T]):
    """
    Role
        - Data Holder

    Responsibilities:
        1.  Persist Blueprint and Carrier data for StructValidator.

    Attributes:
        carrier: StructCarrier[T]
        blueprint: Optional[StructBlueprint[T]]

    Provides:

    Super Class:
        ValidationTrace
    """

    def __init__(
            self,
            reference: StructCarrier[T],
            blueprint: Optional[StructBlueprint[T]] | None = None,
    ):
        """
        Args:
            reference: EntityCarrier[T]
            blueprint: Optional[Blueprint[T]]
        """
        super().__init__(reference=reference, blueprint=blueprint)
        
    @property
    def reference(self) -> StructCarrier[T]:
        return cast(StructCarrier[T], super().reference)
    
    @property
    def blueprint(self) -> Optional[StructBlueprint[T]]:
        return cast(StructBlueprint[T], super().blueprint)
    

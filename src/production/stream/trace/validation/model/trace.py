# src/production/stream/trace/validation/model/resource.py

"""
Module: production.stream.trace.validation.model.resource
Author: Banji Lawal
Created: 2026-04-03
version: 0.0.2
"""

from __future__ import annotations

from abc import ABC
from typing import Generic, Optional, TypeVar, cast

from domain import Model, ModelBlueprint
from production import ValidationTrace

T = TypeVar("T", bound="Model")

class ModelValidationTrace(ValidationTrace[T], ABC, Generic[T]):
    """
    Role
        - Data Holder

    Responsibilities:
        1.  Persist Blueprint and Carrier data for ModelValidator.

    Attributes:
        carrier: ModelCarrier[T]
        blueprint: Optional[ModelBlueprint[T]]

    Provides:

    Super Class:
        Consumable
    """

    def __init__(
            self,
            reference: ModelCarrier[T],
            blueprint: Optional[ModelBlueprint[T]] | None = None,
    ):
        """
        Args:
            reference: EntityCarrier[T]
            blueprint: Optional[Blueprint[T]]
        """
        super().__init__(reference=reference, blueprint=blueprint)
        
    @property
    def reference(self) -> ModelCarrier[T]:
        return cast(ModelCarrier[T], super().reference)
    
    @property
    def blueprint(self) -> Optional[ModelBlueprint[T]]:
        return cast(ModelBlueprint[T], super().blueprint)
    

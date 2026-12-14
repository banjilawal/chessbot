# src/trace/validation/context/trace.py

"""
Module: trace.validation.context.trace
Author: Banji Lawal
Created: 2026-04-03
version: 0.0.2
"""

from __future__ import annotations

from abc import ABC

from typing import Generic, Optional, TypeVar, cast

from domain import Context, ContextBlueprint
from trace import ValidationTrace
from transit import ContextCarrier

T = TypeVar("T", bound="Context")

class ContextTrace(ValidationTrace[T], ABC, Generic[T]):
    """
    Role
        - Data Holder

    Responsibilities:
        1.  Persist ContextBlueprint and ContextCarrier data for ContextValidator.

    Attributes:
        request_id: int
        reference: ContextCarrier[T]
        blueprint: Optional[ContextBlueprint[T]]

    Provides:

    Super Class:
        ContextValidationTrace
    """
    _request_id: int
    

    def __init__(
            self,
            request_id: int,
            reference: ContextCarrier[T],
            blueprint: Optional[ContextBlueprint[T]] | None = None,
    ):
        """
        Args:
            request_id: int
            reference: ContextCarrier[T]
            blueprint: Optional[ContextBlueprint[T]]
        """
        super().__init__(reference=reference, blueprint=blueprint)
        self._request_id = request_id
        
    @property
    def request_id(self) -> int:
        return self._request_id
        
    @property
    def reference(self) -> ContextCarrier[T]:
        return cast(ContextCarrier[T], super().reference)
    
    @property
    def blueprint(self) -> Optional[ContextBlueprint[T]]:
        return cast(ContextBlueprint[T], super().blueprint)
        
    @property
    def is_valid_size(self) -> bool:
        blueprint = self.blueprint
        if blueprint is None:
            return False
        return blueprint.is_valid_size
    
    @property
    def has_wrong_context_size(self) -> bool:
        return not self.is_valid_size
        
 
    

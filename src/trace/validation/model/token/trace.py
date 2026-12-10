# src/trace/validation/validation/model/token/trace.py

"""
Module: trace.validation.validation.model.token.trace
Author: Banji Lawal
Created: 2026-04-03
version: 0.0.2
"""

from __future__ import annotations

from typing import Generic, Optional, TypeVar, cast

from domain import Token, TokenBlueprint
from production import ModelValidationTrace
from transit import TokenCarrier

T = TypeVar("T", bound="Token")


class TokenTrace(ModelValidationTrace[T], Generic[T]):
    """
    Role
        - Data Holder

    Responsibilities:
        1.  Persist Blueprint and Carrier data for TokenValidator.

    Attributes:
        carrier: TokenCarrier
        blueprint: Optional[TokenBlueprint]

    Provides:

    Super Class:
        ModelConsumable
    """
    
    def __init__(
            self,
            reference: TokenCarrier[T],
            blueprint: Optional[TokenBlueprint[T]] | None = None,
    ):
        """
        Args:
            reference: TokenCarrier[T]
            blueprint: Optional[TokenBlueprint[T]]
        """
        super().__init__(reference=reference, blueprint=blueprint)
    
    @property
    def reference(self) -> TokenCarrier[T]:
        return cast(TokenCarrier, super().reference)
    
    @property
    def blueprint(self) -> Optional[TokenBlueprint[T]]:
        return cast(TokenBlueprint[T], super().blueprint)
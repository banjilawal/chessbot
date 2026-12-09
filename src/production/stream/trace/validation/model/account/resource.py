# src/production/stream/trace/validation/model/account/resource.py

"""
Module: production.stream.trace.validation.model.account.resource
Author: Banji Lawal
Created: 2026-04-03
version: 0.0.2
"""

from __future__ import annotations

from typing import Generic, Optional, TypeVar, cast

from domain import Account, AccountBlueprint
from production import ModelValidationTrace
from transit import AccountCarrier

T = TypeVar("T", bound="Account")

class AccountTrace(ModelValidationTrace[T], Generic[T]):
    """
    Role
        - Data Holder

    Responsibilities:
        1.  Persist Blueprint and Carrier data for AccountValidator.

    Attributes:
        carrier: AccountCarrier[T]
        blueprint: Optional[AccountBlueprint]

    Provides:

    Super Class:
        ModelConsumable
    """

    def __init__(
            self,
            reference: AccountCarrier[T],
            blueprint: Optional[AccountBlueprint[T]] | None = None,
    ):
        """
        Args:
            reference: AccountCarrier[T]
            blueprint: Optional[AccountBlueprint[T]]
        """
        super().__init__(reference=reference, blueprint=blueprint)
        
    @property
    def reference(self) -> AccountCarrier[T]:
        return cast(AccountCarrier[T], super().reference)
    
    @property
    def blueprint(self) -> Optional[AccountBlueprint[T]]:
        return cast(AccountBlueprint[T], super().blueprint)
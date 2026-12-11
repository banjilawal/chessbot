# src/trace/validation/context/account/trace.py

"""
Module: trace.validation.context.account.trace
Author: Banji Lawal
Created: 2026-04-03
version: 0.0.2
"""

from __future__ import annotations

from typing import Optional, cast

from domain import AccountContext, AccountContextBlueprint
from trace import ContextTrace
from transit import AccountContextCarrier


class AccountContextTrace(ContextTrace[AccountContext]):
    """
    Role
        - Data Holder

    Responsibilities:
        1.  Persist ContextBlueprint and ContextCarrier data for AccountValidator.

    Attributes:
        contextCarrier: AccountContextCarrier
        blueprint: Optional[AccountContextBlueprint]

    Provides:

    Super Class:
        ContextValidationTrace
    """

    def __init__(
            self,
            request_id: int,
            reference: AccountContextCarrier,
            blueprint: Optional[AccountContextBlueprint] | None = None,
    ):
        """
        Args:
            request_id: int
            reference: AccountContextCarrier
            blueprint: Optional[AccountContextBlueprint]
        """
        super().__init__(request_id=request_id, reference=reference, blueprint=blueprint)
        
    @property
    def reference(self) -> AccountContextCarrier:
        return cast(AccountContextCarrier, super().reference)
    
    @property
    def blueprint(self) -> Optional[AccountContextBlueprint]:
        return cast(AccountContextBlueprint, super().blueprint)
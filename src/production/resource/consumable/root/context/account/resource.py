# src/production/resource/root/context/account/resource.py

"""
Module: production.resource.root.context.account.resource
Author: Banji Lawal
Created: 2026-04-03
version: 0.0.2
"""

from __future__ import annotations

from typing import Optional, cast

from domain import AccountContext, AccountContextBlueprint
from production import ContextConsumable
from transit import AccountContextCarrier


class AccountContextConsumable(ContextConsumable[AccountContext]):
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
        ContextConsumable
    """

    def __init__(
            self,
            reference: AccountContextCarrier,
            blueprint: Optional[AccountContextBlueprint] | None = None,
    ):
        """
        Args:
            reference: AccountContextCarrier
            blueprint: Optional[AccountContextBlueprint]
        """
        super().__init__(reference=reference, blueprint=blueprint)
        
    @property
    def reference(self) -> AccountContextCarrier:
        return cast(AccountContextCarrier, super().reference)
    
    @property
    def blueprint(self) -> Optional[AccountContextBlueprint]:
        return cast(AccountContextBlueprint, super().blueprint)
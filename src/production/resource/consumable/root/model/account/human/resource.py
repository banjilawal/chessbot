# src/production/resource/consumable/root/model/account/human/resource.py

"""
Module: production.resource.consumable.root.model.account.human.resource
Author: Banji Lawal
Created: 2026-04-03
version: 0.0.2
"""

from __future__ import annotations

from typing import Optional, cast

from domain import HumanAccount, HumanAccountBlueprint
from production import AccountConsumable
from transit import HumanAccountCarrier


class HumanAccountConsumable(AccountConsumable[HumanAccount]):
    """
    Role
        - Data Holder

    Responsibilities:
        1.  Persist Blueprint and Carrier data for HumanAccountValidator.

    Attributes:
        carrier: HumanAccountCarrier
        blueprint: Optional[HumanAccountBlueprint]

    Provides:

    Super Class:
        AccountConsumable
    """

    def __init__(
            self,
            reference: HumanAccountCarrier,
            blueprint: Optional[HumanAccountBlueprint] | None = None,
    ):
        """
        Args:
            reference: HumanAccountCarrier
            blueprint: Optional[HumanAccountBlueprint]
        """
        super().__init__(reference=reference, blueprint=blueprint)
        
    @property
    def reference(self) -> HumanAccountCarrier:
        return cast(HumanAccountCarrier, super().reference)
    
    @property
    def blueprint(self) -> Optional[HumanAccountBlueprint]:
        return cast(HumanAccountBlueprint, super().blueprint)
# src/production/resource/consumable/root/model/account/machine/resource.py

"""
Module: production.resource.consumable.root.model.account.machine.resource
Author: Banji Lawal
Created: 2026-04-03
version: 0.0.2
"""

from __future__ import annotations

from typing import Optional, cast

from domain import MachineAccount, MachineAccountBlueprint
from production import AccountConsumable
from transit import MachineAccountCarrier


class MachineAccountConsumable(AccountConsumable[MachineAccount]):
    """
    Role
        - Data Holder

    Responsibilities:
        1.  Persist Blueprint and Carrier data for MachineAccountValidator.

    Attributes:
        carrier: MachineAccountCarrier
        blueprint: Optional[MachineAccountBlueprint]

    Provides:

    Super Class:
        AccountConsumable
    """

    def __init__(
            self,
            reference: MachineAccountCarrier,
            blueprint: Optional[MachineAccountBlueprint] | None = None,
    ):
        """
        Args:
            reference: MachineAccountCarrier
            blueprint: Optional[MachineAccountBlueprint]
        """
        super().__init__(reference=reference, blueprint=blueprint)
        
    @property
    def reference(self) -> MachineAccountCarrier:
        return cast(MachineAccountCarrier, super().reference)
    
    @property
    def blueprint(self) -> Optional[MachineAccountBlueprint]:
        return cast(MachineAccountBlueprint, super().blueprint)
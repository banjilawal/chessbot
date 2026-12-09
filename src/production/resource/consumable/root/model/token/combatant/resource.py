# src/production/resource/consumable/root/model/token/combatant/resource.py

"""
Module: production.resource.consumable.root.model.token.combatant.resource
Author: Banji Lawal
Created: 2026-04-03
version: 0.0.2
"""

from __future__ import annotations

from typing import Optional, cast

from domain import CombatantToken, CombatantTokenBlueprint
from production import TokenConsumable
from transit import CombatantTokenCarrier


class CombatantTokenConsumable(TokenConsumable[CombatantToken]):
    """
    Role
        - Data Holder

    Responsibilities:
        1.  Persist Blueprint and Carrier data for CombatantTokenValidator.

    Attributes:
        carrier: CombatantTokenCarrier
        blueprint: Optional[CombatantTokenBlueprint]

    Provides:

    Super Class:
        TokenConsumable
    """

    def __init__(
            self,
            reference: CombatantTokenCarrier,
            blueprint: Optional[CombatantTokenBlueprint] | None = None,
    ):
        """
        Args:
            reference: CombatantTokenCarrier
            blueprint: Optional[CombatantTokenBlueprint]
        """
        super().__init__(reference=reference, blueprint=blueprint)
        
    @property
    def reference(self) -> CombatantTokenCarrier:
        return cast(CombatantTokenCarrier, super().reference)
    
    @property
    def blueprint(self) -> Optional[CombatantTokenBlueprint]:
        return cast(CombatantTokenBlueprint, super().blueprint)
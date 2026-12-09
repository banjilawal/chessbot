# src/production/resource/root/context/token/combatant/resource.py

"""
Module: production.resource.root.context.token.combatant.resource
Author: Banji Lawal
Created: 2026-04-03
version: 0.0.2
"""

from __future__ import annotations

from typing import Optional, cast



class CombatantTokenContextConsumable(TokenContextConsumable[CombatantTokenContext]):
    """
    Role
        - Data Holder

    Responsibilities:
        1.  Persist ContextBlueprint and ContextCarrier data for CombatantTokenValidator.

    Attributes:
        contextCarrier: CombatantTokenContextCarrier
        blueprint: Optional[CombatantTokenContextBlueprint]

    Provides:

    Super Class:
        TokenContextConsumable
    """

    def __init__(
            self,
            reference: CombatantTokenContextCarrier,
            blueprint: Optional[CombatantTokenContextBlueprint] | None = None,
    ):
        """
        Args:
            reference: CombatantTokenContextCarrier
            blueprint: Optional[CombatantTokenContextBlueprint]
        """
        super().__init__(reference=reference, blueprint=blueprint)
        
    @property
    def reference(self) -> CombatantTokenContextCarrier:
        return cast(CombatantTokenContextCarrier, super().reference)
    
    @property
    def blueprint(self) -> Optional[CombatantTokenContextBlueprint]:
        return cast(CombatantTokenContextBlueprint, super().blueprint)
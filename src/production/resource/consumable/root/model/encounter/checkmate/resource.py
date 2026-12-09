# src/production/resource/consumable/root/model/encounter/checkmate/resource.py

"""
Module: production.resource.consumable.root.model.encounter.checkmate.resource
Author: Banji Lawal
Created: 2026-04-03
version: 0.0.2
"""

from __future__ import annotations

from typing import Optional, cast

from domain import CheckmateEncounterBlueprint
from production import EncounterConsumable
from transit import CheckmateEncounterCarrier


class CheckmateEncounterConsumable(EncounterConsumable[CheckmateEncounter]):
    """
    Role
        - Data Holder

    Responsibilities:
        1.  Persist Blueprint and Carrier data for CheckmateEncounterValidator.

    Attributes:
        carrier: CheckmateEncounterCarrier
        blueprint: Optional[CheckmateEncounterBlueprint]

    Provides:

    Super Class:
        EncounterConsumable
    """

    def __init__(
            self,
            reference: CheckmateEncounterCarrier,
            blueprint: Optional[CheckmateEncounterBlueprint] | None = None,
    ):
        """
        Args:
            reference: CheckmateEncounterCarrier
            blueprint: Optional[CheckmateEncounterBlueprint]
        """
        super().__init__(reference=reference, blueprint=blueprint)
        
    @property
    def reference(self) -> CheckmateEncounterCarrier:
        return cast(CheckmateEncounterCarrier, super().reference)
    
    @property
    def blueprint(self) -> Optional[CheckmateEncounterBlueprint]:
        return cast(CheckmateEncounterBlueprint, super().blueprint)